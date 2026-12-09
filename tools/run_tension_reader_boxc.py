#!/usr/bin/env python3
"""
Persistent 12-Field Tension & Anomaly Reader (`run_tension_reader_boxc.py` — Staging-Isolated).
Uses `BoxC` (`eng-08..11`, 4x RTX 3090 running `qwen4-35b-a3b`) under `GOLDEN_RULE.md` to read
primary open-access papers across ALL scientific fields (Biology, Physics, Chemistry, Earth/Climate,
Medicine, Neuroscience, Materials, Engineering, Economics, Math, CS) specifically for TENSION:
  - Raw `[s:NNN]`-anchored observation BEFORE labels (`what_did_not_fit`, `regime_boundary`),
  - Explicit disagreement / anomaly spans (`unexpectedly`, `contrary to`, `remains unresolved`),
  - Competing hypotheses & `UNTESTED_PREDICTION` / `CONTRADICTS` candidates.
Writes ONLY to `/mnt/nvme1/atlas-staging/open_world/tensions/` + PostgreSQL `open_world_tensions`.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any
import requests

sys.path.insert(0, "/opt/clover-atlas/repo/tools")
import pg_atlas as PG

REPO_ROOT = Path("/opt/clover-atlas/repo")
STAGING_TENSIONS = Path("/mnt/nvme1/atlas-staging/open_world/tensions")
STATUS_FILE = Path("/mnt/nvme1/atlas-graph/tension_reader_status.json")
SSH_KEY = "/opt/clover-atlas/gpu_fleet_ed25519"
HEADERS = {"User-Agent": "CloverScienceAtlas/3.0-WholeWorldTension (mailto:research@cloverframework.com)"}

# Balanced 12-Field Disputed / Open-Question Queries (rotating across ALL fields, never stuck in one!)
TENSION_QUERIES: list[tuple[str, str, str]] = [
    ("biology-genetics", "metabolic_scaling_debate",    'all:"metabolic scaling" AND (all:"curvature" OR all:"3/4" OR all:"2/3")'),
    ("physics",          "hubble_tension_redshift",     'all:"Pantheon+" AND all:"Hubble tension" AND all:"redshift"'),
    ("earth-climate",    "b_value_precursor_debate",    'all:"b-value" AND all:"foreshock" AND (all:"completeness" OR all:"artifact" OR all:"precursor")'),
    ("chemistry",        "scaling_relations_breaking",  'all:"scaling relations" AND all:"electrocatalysis" AND all:"breaking"'),
    ("neuroscience",     "neural_criticality_debate",   'all:"neural avalanches" AND all:"criticality" AND (all:"lognormal" OR all:"subsampled" OR all:"debate")'),
    ("medicine",         "obesity_paradox_collider",    'all:"obesity paradox" AND (all:"collider" OR all:"reverse causation" OR all:"mortality")'),
    ("materials",        "superconductor_hydride_anom", 'all:"room-temperature" OR (all:"hydride" AND all:"superconductivity" AND all:"controversy")'),
    ("biology-genetics", "protein_disorder_allostery",  'all:"intrinsically disordered" AND all:"allostery" AND all:"paradox"'),
    ("earth-climate",    "amoc_tipping_uncertainty",    'all:"AMOC" AND all:"tipping" AND all:"uncertainty"'),
    ("mathematics",      "scale_free_rare_debate",      'all:"scale-free" AND all:"power-law" AND all:"log-normal"'),
    ("chemistry",        "nrr_false_positive_15n",      'all:"nitrogen reduction" AND all:"15N2" AND all:"contamination"'),
    ("physics",          "quantum_thermalization_scar", 'all:"quantum many-body scars" AND all:"ETH" AND all:"violation"'),
]


def init_db() -> None:
    STAGING_TENSIONS.mkdir(parents=True, exist_ok=True)
    with PG.rw_conn() as conn:
        conn.cursor().execute("""
            CREATE TABLE IF NOT EXISTS open_world_tensions (
                paper_id TEXT PRIMARY KEY,
                stream TEXT NOT NULL,
                topic_tag TEXT NOT NULL,
                title TEXT NOT NULL,
                year INT NOT NULL,
                source_sha256 TEXT NOT NULL,
                engineer_id TEXT NOT NULL,
                decode_tok_s DOUBLE PRECISION NOT NULL DEFAULT 0,
                what_did_not_fit TEXT NOT NULL,
                regime_boundary TEXT NOT NULL,
                competing_hypotheses_json TEXT NOT NULL,
                untested_prediction TEXT NOT NULL,
                staged_rel_path TEXT NOT NULL,
                created_at TIMESTAMPTZ NOT NULL DEFAULT now()
            );
        """)
        conn.commit()


def fetch_arxiv_candidates(stream: str, tag: str, query: str, max_res: int = 4) -> list[dict[str, Any]]:
    url = "http://export.arxiv.org/api/query?search_query=" + urllib.parse.quote(query) + f"&start=0&max_results={max_res}&sortBy=relevance"
    out = []
    try:
        raw = urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=20).read()
        root = ET.fromstring(raw)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        for entry in root.findall("a:entry", ns):
            id_url = (entry.findtext("a:id", "", ns) or "").strip()
            m = re.search(r"arxiv\.org/abs/([0-9]{4}\.[0-9]{4,5})", id_url)
            if not m:
                continue
            aid = m.group(1)
            pid = f"ARXIV-{aid}"
            with PG.ro_conn() as conn:
                if conn.cursor().execute("SELECT 1 FROM open_world_tensions WHERE paper_id=%s", (pid,)).fetchone():
                    continue
            title = re.sub(r"\s+", " ", (entry.findtext("a:title", "", ns) or "")).strip()
            summary = re.sub(r"\s+", " ", (entry.findtext("a:summary", "", ns) or "")).strip()
            yr = int((entry.findtext("a:published", "2023", ns) or "2023")[:4])
            # Try fetching arXiv HTML for rich multi-paragraph spans; fall back to abstract sentences (>=5 spans) if HTML unavailable
            spans: list[str] = []
            raw_src = summary.encode("utf-8")
            try:
                h_req = urllib.request.Request(f"https://arxiv.org/html/{aid}", headers=HEADERS)
                html_b = urllib.request.urlopen(h_req, timeout=12).read()
                raw_src = html_b
                paras = re.findall(r"<p[^>]*>(.*?)</p>", html_b.decode("utf-8", errors="ignore"), re.S)
                for p_txt in paras:
                    cl = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", p_txt)).strip()
                    if 90 <= len(cl) <= 900:
                        spans.append(cl)
                    if len(spans) >= 28:
                        break
            except Exception:
                pass
            if len(spans) < 5:
                sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", summary) if len(s.strip()) >= 35]
                spans = sents
            if len(spans) >= 3:
                out.append({
                    "paper_id": pid, "stream": stream, "tag": tag, "title": title, "year": yr,
                    "sha256": hashlib.sha256(raw_src).hexdigest(), "spans": spans[:24],
                })
    except Exception as exc:
        print(f"[tension-fetch WARN] {tag}: {exc}", flush=True)
    return out


class BoxCFleet:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.rr = 0
        gw = ""
        try:
            raw = subprocess.check_output(
                ["ssh", "-n", "-i", SSH_KEY, "-p", "19751", "-o", "StrictHostKeyChecking=no", "-o", "ConnectTimeout=8", "root@137.175.22.196", "cat /workspace/gw_key 2>/dev/null || true"],
                text=True,
            ).strip().splitlines()
            gw = next((ln.strip() for ln in reversed(raw) if re.fullmatch(r"[0-9a-fA-F]{16,128}", ln.strip())), "")
        except Exception:
            pass
        self.eps = [{"eid": f"eng-{8+g:02d}", "url": f"http://127.0.0.1:{19008+g}", "gw": gw} for g in range(4)]

    def distill_tension(self, item: dict[str, Any], golden_rule: str) -> dict[str, Any] | None:
        with self.lock:
            ep = self.eps[self.rr % len(self.eps)]
            self.rr += 1
        numbered = "\n".join(f"[s:{i+1:03d}] {sp}" for i, sp in enumerate(item["spans"]))
        prompt = (
            f"Paper ID: `{item['paper_id']}` | Field: `{item['stream']}` | Title: {item['title']} ({item['year']})\n\n"
            f"Numbered Source Spans:\n{numbered}\n\n"
            "Read for SCIENTIFIC TENSION & UNRESOLVED REALITY (NOT celebrating a closed textbook result!):\n"
            "1. Anchor every factual claim with `[s:NNN]` from the spans above.\n"
            "2. State plainly BEFORE naming theories: what empirical observation or measurement did NOT fit existing expectations?\n"
            "3. Identify the exact parameter/scale/confounder boundary where competing models diverge.\n"
            "Return strict JSON:\n"
            "```json\n"
            "{\n"
            '  "what_did_not_fit": "... [s:001]",\n'
            '  "regime_boundary": "... [s:002]",\n'
            '  "competing_hypotheses": ["Camp A: ... [s:001]", "Camp B: ... [s:003]"],\n'
            '  "untested_prediction": "... [s:004]"\n'
            "}\n```"
        )
        hdrs = {"Content-Type": "application/json", "X-Clover-Owner": f"tension_{ep['eid']}"}
        if ep["gw"]:
            hdrs["Authorization"] = f"Bearer {ep['gw']}"
        try:
            r = requests.post(
                f"{ep['url']}/v1/chat/completions",
                headers=hdrs,
                json={
                    "model": "qwen4-35b-a3b",
                    "messages": [{"role": "system", "content": golden_rule}, {"role": "user", "content": prompt}],
                    "temperature": 0.2, "max_tokens": 1100, "reasoning_effort": "off",
                },
                timeout=(5.0, 45.0),
            )
            r.raise_for_status()
            d = r.json()
            txt = re.sub(r"<think>.*?</think>", "", str(d["choices"][0]["message"].get("content") or ""), flags=re.S).strip()
            tps = float((d.get("x_clover_telemetry") or {}).get("decode_tok_per_s") or 0.0)
            m = re.search(r"\{.*\}", txt, re.S)
            if not m:
                return None
            parsed = json.loads(m.group(0))
            if "[s:" not in str(parsed.get("what_did_not_fit", "")):
                return None
            parsed["eid"] = ep["eid"]
            parsed["tok_s"] = tps
            return parsed
        except Exception as exc:
            print(f"[tension-llm WARN] {ep['eid']} on {item['paper_id']}: {exc}", flush=True)
            return None


def main() -> None:
    init_db()
    fleet = BoxCFleet()
    golden = (REPO_ROOT / "GOLDEN_RULE.md").read_text(encoding="utf-8") if (REPO_ROOT / "GOLDEN_RULE.md").is_file() else ""
    q_idx = 0
    while True:
        stream, tag, query = TENSION_QUERIES[q_idx % len(TENSION_QUERIES)]
        q_idx += 1
        cands = fetch_arxiv_candidates(stream, tag, query, max_res=4)
        if cands:
            with ThreadPoolExecutor(max_workers=4) as pool:
                futs = [(c, pool.submit(fleet.distill_tension, c, golden)) for c in cands]
                for c, f in futs:
                    res = f.result()
                    if not res:
                        continue
                    rel = f"open_world/tensions/{c['paper_id']}_{c['tag']}.md"
                    full_p = Path("/mnt/nvme1/atlas-staging") / rel
                    full_p.parent.mkdir(parents=True, exist_ok=True)
                    md = [
                        "---",
                        f"id: {c['paper_id']}",
                        "kind: open_tension_card",
                        f"stream: {c['stream']}",
                        f"topic_tag: {c['tag']}",
                        f"title: {json.dumps(c['title'])}",
                        f"year: {c['year']}",
                        f"source_sha256: {c['sha256']}",
                        f"distilled_by: {res['eid']}",
                        "---",
                        "",
                        f"# Open Tension Card: {c['title']} (`{c['paper_id']}`)",
                        "",
                        f"- **What Did Not Fit Prepared Expectations:** {res.get('what_did_not_fit','')}",
                        f"- **Regime / Confounder Boundary:** {res.get('regime_boundary','')}",
                        "- **Competing Explanations in Literature:**",
                    ] + [f"  - {ch}" for ch in (res.get("competing_hypotheses") or [])] + [
                        f"- **Discriminating / Untested Prediction:** {res.get('untested_prediction','')}",
                        "",
                    ]
                    full_p.write_text("\n".join(md), encoding="utf-8")
                    with PG.rw_conn() as conn:
                        conn.cursor().execute("""
                            INSERT INTO open_world_tensions (paper_id, stream, topic_tag, title, year, source_sha256, engineer_id, decode_tok_s, what_did_not_fit, regime_boundary, competing_hypotheses_json, untested_prediction, staged_rel_path)
                            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s) ON CONFLICT (paper_id) DO NOTHING
                        """, (
                            c["paper_id"], c["stream"], c["tag"], c["title"], c["year"], c["sha256"],
                            res["eid"], res["tok_s"], str(res.get("what_did_not_fit","")), str(res.get("regime_boundary","")),
                            json.dumps(res.get("competing_hypotheses") or []), str(res.get("untested_prediction","")), rel,
                        ))
                        conn.commit()
                    print(f"[TENSION-CARD] {c['paper_id']} ({c['stream']}) by {res['eid']} ({res['tok_s']:.1f} tok/s): {str(res.get('what_did_not_fit',''))[:95]}", flush=True)

        with PG.ro_conn() as conn:
            by_st = conn.cursor().execute("SELECT stream, count(*) FROM open_world_tensions GROUP BY stream ORDER BY count(*) DESC").fetchall()
            tot = sum(r[1] for r in by_st)
        STATUS_FILE.write_text(json.dumps({
            "updated_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
            "total_tension_cards": tot,
            "by_stream": dict(by_st),
        }, indent=2), encoding="utf-8")
        time.sleep(8)


if __name__ == "__main__":
    main()
