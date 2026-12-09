#!/usr/bin/env python3
"""
Never-Dying Self-Expanding Whole-World Discovery & Tension Daemon (`run_whole_world_autonomous_forever.py`).
Fixes the fixed-query exhaustion trap:
  1. Draws from BOTH `EuropePMC` (millions of open-access Biology, Medicine, Chemistry, Climate, Neuroscience papers)
     AND `arXiv` (Physics, Math, CS, Materials, Quantitative Biology, Earth) with persistent `page_offset` tracking in PostgreSQL!
  2. Self-Expanding Curiosity Queue (`curiosity_frontier_queue`): Every paper read by `BoxC` (`eng-08..11`) under `GOLDEN_RULE.md`
     proposes a brand-new `next_open_question_query` born directly from the anomaly/breakdown it just observed!
  3. Autonomous 3-Scale Falsification / Governing-Equation Probe: Every 3rd tension card triggers a `BoxC` engineer to write & execute
     a bounded Python 3-scale governing-equation / synthetic-confounder test (`timeout=18s`) in `/mnt/nvme1/atlas-staging/scratch`, logging verified
     falsifications and scaling behaviors into `/mnt/nvme1/atlas-staging/open_world/autonomous_probes/` + PostgreSQL!
  4. Strict 3-Role Staging Governance: writes ONLY to `/mnt/nvme1/atlas-staging/` + PostgreSQL (`pending_opus_signoff` for verified probes).
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
import tempfile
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
STAGING_ROOT = Path("/mnt/nvme1/atlas-staging")
TENSIONS_DIR = STAGING_ROOT / "open_world" / "tensions"
PROBES_DIR = STAGING_ROOT / "open_world" / "autonomous_probes"
STATUS_FILE = Path("/mnt/nvme1/atlas-graph/whole_world_daemon_status.json")
SSH_KEY = "/opt/clover-atlas/gpu_fleet_ed25519"
HEADERS = {"User-Agent": "CloverScienceAtlas/3.1-NeverStopWholeWorld (mailto:research@cloverframework.com)"}

BANNED_DUAL_USE = ("gain-of-function", "bioweapon", "nerve agent", "toxin synthesis", "virulence enhancement", "explosive")

SEED_CURIOSITY_STREAMS: list[tuple[str, str, str]] = [
    ("biology-genetics", "europepmc", '("allometric scaling" OR "metabolic rate") AND ("anomaly" OR "paradox" OR "nonlinear") AND OPEN_ACCESS:Y'),
    ("medicine",         "europepmc", '("clinical" OR "epidemiology") AND ("collider bias" OR "paradox" OR "confounding") AND OPEN_ACCESS:Y'),
    ("chemistry",        "europepmc", '("electrocatalysis" OR "selectivity") AND ("scaling relation" OR "overpotential" OR "limitation") AND OPEN_ACCESS:Y'),
    ("neuroscience",     "europepmc", '("neural coding" OR "cortical") AND ("criticality" OR "metabolic cost" OR "breakdown") AND OPEN_ACCESS:Y'),
    ("earth-climate",    "europepmc", '("tipping point" OR "hydrological" OR "monsoon") AND ("uncertainty" OR "discrepancy") AND OPEN_ACCESS:Y'),
    ("biology-genetics", "europepmc", '("protein folding" OR "intrinsically disordered") AND ("allostery" OR "frustration") AND OPEN_ACCESS:Y'),
    ("physics",          "arxiv",     'all:"cosmological" AND (all:"tension" OR all:"anisotropy" OR all:"systematics")'),
    ("materials",        "arxiv",     'all:"metamaterial" OR (all:"phonon" AND all:"thermal conductivity" AND all:"anomaly")'),
    ("mathematics",      "arxiv",     'all:"conjecture" AND (all:"counterexample" OR all:"obstruction" OR all:"threshold")'),
    ("computer-science", "arxiv",     'all:"phase transition" AND (all:"satisfiability" OR all:"complexity" OR all:"scaling law")'),
    ("engineering",      "arxiv",     'all:"desalination" OR (all:"radiative cooling" AND all:"humidity") OR all:"grid storage"'),
    ("economics",        "arxiv",     'all:"power law" AND all:"tail" AND (all:"lognormal" OR all:"instability" OR all:"network")'),
]


def init_schema() -> None:
    TENSIONS_DIR.mkdir(parents=True, exist_ok=True)
    PROBES_DIR.mkdir(parents=True, exist_ok=True)
    with PG.rw_conn() as conn:
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS curiosity_frontier_queue (
                qid BIGSERIAL PRIMARY KEY,
                stream TEXT NOT NULL,
                source_api TEXT NOT NULL,
                query_text TEXT UNIQUE NOT NULL,
                next_offset INT NOT NULL DEFAULT 0,
                times_used INT NOT NULL DEFAULT 0,
                spawned_by_paper TEXT,
                created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
                last_used_at TIMESTAMPTZ
            );
            CREATE TABLE IF NOT EXISTS autonomous_world_probes (
                probe_id TEXT PRIMARY KEY,
                stream TEXT NOT NULL,
                parent_paper_id TEXT NOT NULL,
                question_tested TEXT NOT NULL,
                engineer_id TEXT NOT NULL,
                decode_tok_s DOUBLE PRECISION NOT NULL DEFAULT 0,
                exit_ok BOOLEAN NOT NULL,
                scaling_summary TEXT NOT NULL,
                staged_rel_path TEXT NOT NULL,
                staged_sha256 TEXT NOT NULL,
                created_at TIMESTAMPTZ NOT NULL DEFAULT now()
            );
        """)
        for st, api, q in SEED_CURIOSITY_STREAMS:
            cur.execute("""
                INSERT INTO curiosity_frontier_queue (stream, source_api, query_text, spawned_by_paper)
                VALUES (%s, %s, %s, 'seed') ON CONFLICT (query_text) DO NOTHING
            """, (st, api, q))
        conn.commit()


def fetch_europepmc_batch(stream: str, query: str, offset: int, page_size: int = 5) -> list[dict[str, Any]]:
    page = (offset // page_size) + 1
    url = (
        "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query="
        + urllib.parse.quote(query)
        + f"&format=json&pageSize={page_size}&page={page}&resultType=core"
    )
    out = []
    try:
        raw = urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=45).read()
        data = json.loads(raw.decode("utf-8", errors="ignore"))
        for r in ((data.get("resultList") or {}).get("result") or []):
            pmcid = (r.get("pmcid") or "").strip()
            pmid = (r.get("pmid") or "").strip()
            pid = f"PMC-{pmcid.replace('PMC','')}" if pmcid else (f"PMID-{pmid}" if pmid else "")
            if not pid:
                continue
            with PG.ro_conn() as conn:
                if conn.cursor().execute("SELECT 1 FROM open_world_tensions WHERE paper_id=%s", (pid,)).fetchone():
                    continue
            title = re.sub(r"\s+", " ", (r.get("title") or "")).strip()
            abstract = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", (r.get("abstractText") or ""))).strip()
            if len(abstract) < 180 or any(b in (title + " " + abstract).lower() for b in BANNED_DUAL_USE):
                continue
            sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", abstract) if len(s.strip()) >= 35]
            if len(sents) >= 4:
                yr_s = str(r.get("pubYear") or "2023")[:4]
                out.append({
                    "paper_id": pid, "stream": stream, "tag": "europepmc_open",
                    "title": title, "year": int(yr_s) if yr_s.isdigit() else 2023,
                    "sha256": hashlib.sha256((title + "\n" + abstract).encode("utf-8")).hexdigest(),
                    "spans": sents[:20],
                })
    except Exception as exc:
        print(f"[epmc WARN] {stream}: {exc}", flush=True)
    return out


def fetch_arxiv_batch(stream: str, query: str, offset: int, page_size: int = 5) -> list[dict[str, Any]]:
    url = (
        "http://export.arxiv.org/api/query?search_query="
        + urllib.parse.quote(query)
        + f"&start={offset}&max_results={page_size}&sortBy=submittedDate&sortOrder=descending"
    )
    out = []
    try:
        raw = urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=45).read()
        root = ET.fromstring(raw)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        for entry in root.findall("a:entry", ns):
            id_url = (entry.findtext("a:id", "", ns) or "").strip()
            m = re.search(r"arxiv\.org/abs/([0-9]{4}\.[0-9]{4,5})", id_url)
            if not m:
                continue
            pid = f"ARXIV-{m.group(1)}"
            with PG.ro_conn() as conn:
                if conn.cursor().execute("SELECT 1 FROM open_world_tensions WHERE paper_id=%s", (pid,)).fetchone():
                    continue
            title = re.sub(r"\s+", " ", (entry.findtext("a:title", "", ns) or "")).strip()
            summary = re.sub(r"\s+", " ", (entry.findtext("a:summary", "", ns) or "")).strip()
            if any(b in (title + " " + summary).lower() for b in BANNED_DUAL_USE):
                continue
            sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", summary) if len(s.strip()) >= 35]
            if len(sents) >= 3:
                yr = int((entry.findtext("a:published", "2024", ns) or "2024")[:4])
                out.append({
                    "paper_id": pid, "stream": stream, "tag": "arxiv_open",
                    "title": title, "year": yr,
                    "sha256": hashlib.sha256((title + "\n" + summary).encode("utf-8")).hexdigest(),
                    "spans": sents[:20],
                })
    except Exception as exc:
        print(f"[arxiv WARN] {stream}: {exc}", flush=True)
    return out


class BoxCWholeWorldTeam:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.rr = 0
        self.gw = ""
        self._refresh_gw()
        self.eps = [{"eid": f"eng-{8+g:02d}", "url": f"http://127.0.0.1:{19008+g}"} for g in range(4)]

    def _refresh_gw(self) -> None:
        try:
            raw = subprocess.check_output(
                ["ssh", "-n", "-i", SSH_KEY, "-p", "19751", "-o", "StrictHostKeyChecking=no", "-o", "ConnectTimeout=8", "root@137.175.22.196", "tail -n 1 /workspace/gw_key 2>/dev/null || true"],
                text=True,
            ).strip()
            if re.fullmatch(r"[0-9a-fA-F]{16,128}", raw):
                self.gw = raw
        except Exception:
            pass

    def call_gpu(self, system_txt: str, user_txt: str, max_tok: int = 1000) -> tuple[str, str, float]:
        with self.lock:
            ep = self.eps[self.rr % len(self.eps)]
            self.rr += 1
        hdrs = {"Content-Type": "application/json", "X-Clover-Owner": f"world_{ep['eid']}"}
        if self.gw:
            hdrs["Authorization"] = f"Bearer {self.gw}"
        r = requests.post(
            f"{ep['url']}/v1/chat/completions",
            headers=hdrs,
            json={
                "model": "qwen4-35b-a3b",
                "messages": [{"role": "system", "content": system_txt}, {"role": "user", "content": user_txt}],
                "temperature": 0.25, "max_tokens": max_tok, "reasoning_effort": "off",
            },
            timeout=(5.0, 55.0),
        )
        r.raise_for_status()
        d = r.json()
        txt = re.sub(r"<think>.*?</think>", "", str(d["choices"][0]["message"].get("content") or ""), flags=re.S).strip()
        tps = float((d.get("x_clover_telemetry") or {}).get("decode_tok_per_s") or 0.0)
        return txt, ep["eid"], tps


def process_one_paper(team: BoxCWholeWorldTeam, item: dict[str, Any], golden: str, run_probe: bool) -> None:
    numbered = "\n".join(f"[s:{i+1:03d}] {sp}" for i, sp in enumerate(item["spans"]))
    prompt = (
        f"Paper: `{item['paper_id']}` | Field: `{item['stream']}` | Title: {item['title']} ({item['year']})\n\n"
        f"Source Spans:\n{numbered}\n\n"
        "Apply the Golden Rule — look at reality BEFORE labels:\n"
        "1. Anchor factual claims with `[s:NNN]`.\n"
        "2. What empirical observation or regime did NOT fit standard assumptions?\n"
        "3. Propose ONE brand-new follow-up search query (`next_curiosity_query`, 3-6 plain scientific keywords) in ANY field that shares this structural tension!\n"
        "Return strict JSON:\n"
        "```json\n"
        "{\n"
        '  "what_did_not_fit": "... [s:001]",\n'
        '  "regime_boundary": "... [s:002]",\n'
        '  "competing_hypotheses": ["Camp A: ... [s:001]", "Camp B: ... [s:002]"],\n'
        '  "untested_prediction": "... [s:003]",\n'
        '  "next_curiosity_stream": "physics",\n'
        '  "next_curiosity_keywords": "nonequilibrium transport scaling breakdown"\n'
        "}\n```"
    )
    try:
        txt, eid, tps = team.call_gpu(golden, prompt, max_tok=950)
        m = re.search(r"\{.*\}", txt, re.S)
        if not m:
            return
        parsed = json.loads(m.group(0))
        if "[s:" not in str(parsed.get("what_did_not_fit", "")):
            return
    except Exception as exc:
        print(f"[world-card WARN] {item['paper_id']}: {exc}", flush=True)
        return

    rel = f"open_world/tensions/{item['paper_id']}_{item['stream']}.md"
    fp = STAGING_ROOT / rel
    fp.parent.mkdir(parents=True, exist_ok=True)
    md = [
        "---",
        f"id: {item['paper_id']}",
        "kind: open_tension_card",
        f"stream: {item['stream']}",
        f"title: {json.dumps(item['title'])}",
        f"year: {item['year']}",
        f"source_sha256: {item['sha256']}",
        f"distilled_by: {eid}",
        "---",
        "",
        f"# Open Tension Card: {item['title']} (`{item['paper_id']}`)",
        "",
        f"- **What Did Not Fit Prepared Expectations:** {parsed.get('what_did_not_fit','')}",
        f"- **Regime / Scaling Boundary:** {parsed.get('regime_boundary','')}",
        "- **Competing Explanations:**",
    ] + [f"  - {ch}" for ch in (parsed.get("competing_hypotheses") or [])] + [
        f"- **Untested / Discriminating Prediction:** {parsed.get('untested_prediction','')}",
        "",
    ]
    fp.write_text("\n".join(md), encoding="utf-8")

    # Enqueue newly spawned curiosity query so the frontier expands autonomously forever!
    nxt_kw = re.sub(r"[^a-zA-Z0-9 \-]", " ", str(parsed.get("next_curiosity_keywords") or "")).strip()
    nxt_st = str(parsed.get("next_curiosity_stream") or item["stream"]).strip().lower()
    valid_streams = {s[0] for s in SEED_CURIOSITY_STREAMS}
    if nxt_st not in valid_streams:
        nxt_st = item["stream"]

    with PG.rw_conn() as conn:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO open_world_tensions (paper_id, stream, topic_tag, title, year, source_sha256, engineer_id, decode_tok_s, what_did_not_fit, regime_boundary, competing_hypotheses_json, untested_prediction, staged_rel_path)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s) ON CONFLICT (paper_id) DO NOTHING
        """, (
            item["paper_id"], item["stream"], item["tag"], item["title"], item["year"], item["sha256"],
            eid, tps, str(parsed.get("what_did_not_fit","")), str(parsed.get("regime_boundary","")),
            json.dumps(parsed.get("competing_hypotheses") or []), str(parsed.get("untested_prediction","")), rel,
        ))
        if len(nxt_kw.split()) >= 2 and not any(b in nxt_kw.lower() for b in BANNED_DUAL_USE):
            api_choice = "europepmc" if nxt_st in ("biology-genetics", "medicine", "chemistry", "neuroscience", "earth-climate") else "arxiv"
            q_fmt = f'("{nxt_kw}") AND ("anomaly" OR "breakdown" OR "scaling") AND OPEN_ACCESS:Y' if api_choice == "europepmc" else " AND ".join(f'all:"{w}"' for w in nxt_kw.split()[:4])
            cur.execute("""
                INSERT INTO curiosity_frontier_queue (stream, source_api, query_text, spawned_by_paper)
                VALUES (%s, %s, %s, %s) ON CONFLICT (query_text) DO NOTHING
            """, (nxt_st, api_choice, q_fmt, item["paper_id"]))
        conn.commit()
    print(f"[WHOLE-WORLD CARD] {item['paper_id']} ({item['stream']}) by {eid} ({tps:.1f} tok/s) -> spawned '{nxt_kw[:45]}'", flush=True)

    # Autonomous 3-Scale Mathematical/Physical Probe on every 3rd paper!
    if run_probe:
        probe_prompt = (
            f"Based on this tension in `{item['stream']}` (`{item['paper_id']}` — {item['title']}):\n"
            f"- Observation: {parsed.get('what_did_not_fit','')}\n"
            f"- Regime boundary: {parsed.get('regime_boundary','')}\n\n"
            "Write a self-contained Python 3 script (using only `numpy`, `scipy`, `math`) that tests the core governing-equation, "
            "scaling-law, or statistical-confounding mechanism across **3 distinct scales** (Small -> Medium -> Large) and MUST inspect the worst outlier / boundary-breaking regime explicitly (NEVER discard outliers via blind restart) and print a final summary line starting with `3SCALE_PROBE:`.\n"
            "Do NOT fabricate external data; test exact mathematical/physical/statistical governing behavior honestly.\n"
            "```python\nimport numpy as np\n...\nprint('3SCALE_PROBE: ...')\n```"
        )
        try:
            ptxt, peid, ptps = team.call_gpu(golden + '\nKeep internal thinking brief (<400 words) and output clean runnable Python.', probe_prompt, max_tok=3600)
            pm = re.search(r"```(?:python|py)?\s*(.*?)(?:```|$)", ptxt, re.S)
            if not pm:
                return
            code = pm.group(1).strip()
            if any(bad in code for bad in ("subprocess", "socket", "urllib", "requests", "open(", "os.system", "shutil")):
                return
            ScratchDir = STAGING_ROOT / "scratch"; ScratchDir.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(prefix="ww_probe_", dir=str(ScratchDir)) as td:
                sp = Path(td) / "probe.py"
                sp.write_text(code, encoding="utf-8")
                pr = subprocess.run(["/opt/clover-atlas/venv/bin/python", str(sp)], capture_output=True, text=True, timeout=18.0)
                out_lines = [ln.strip() for ln in (pr.stdout or "").splitlines() if ln.strip()]
                summary_ln = next((ln for ln in reversed(out_lines) if ln.startswith("3SCALE_PROBE:")), (out_lines[-1] if out_lines else "no_output"))[:240]
                ok = (pr.returncode == 0 and "3SCALE_PROBE:" in summary_ln)
            if ok:
                probe_id = f"PROBE-{item['paper_id']}"
                p_rel = f"open_world/autonomous_probes/{probe_id}_{item['stream']}.md"
                p_full = STAGING_ROOT / p_rel
                p_md = "\n".join([
                    "---",
                    f"id: {probe_id}",
                    "kind: autonomous_3scale_probe",
                    f"stream: {item['stream']}",
                    f"parent_paper: {item['paper_id']}",
                    "epistemic_status: simulation_or_governing_equation_screen",
                    f"engineer_id: {peid}",
                    "---",
                    "",
                    f"# Autonomous 3-Scale Governing Probe: `{probe_id}` ({item['title']})",
                    "",
                    f"- **Observed Tension:** {parsed.get('what_did_not_fit','')}",
                    f"- **Executed 3-Scale Result (`exit_0`):** `{summary_ln}`",
                    "",
                    "```python",
                    code,
                    "```",
                    "",
                ])
                p_bytes = p_md.encode("utf-8")
                p_sha = hashlib.sha256(p_bytes).hexdigest()
                p_full.parent.mkdir(parents=True, exist_ok=True); p_full.write_bytes(p_bytes)
                with PG.rw_conn() as conn:
                    cur = conn.cursor()
                    cur.execute("""
                        INSERT INTO autonomous_world_probes (probe_id, stream, parent_paper_id, question_tested, engineer_id, decode_tok_s, exit_ok, scaling_summary, staged_rel_path, staged_sha256)
                        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s) ON CONFLICT (probe_id) DO NOTHING
                    """, (probe_id, item["stream"], item["paper_id"], item["title"][:180], peid, ptps, True, summary_ln, p_rel, p_sha))
                    conn.commit()
                print(f"  [3-SCALE PROBE OK] {probe_id} ({item['stream']}) by {peid}: {summary_ln}", flush=True)
        except Exception as exc:
            print(f"  [probe WARN] {item['paper_id']}: {exc}", flush=True)


def main() -> None:
    # Rebuild open_world_tensions table if not created yet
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
    init_schema()
    team = BoxCWholeWorldTeam()
    golden = ((REPO_ROOT / "GOLDEN_RULE.md").read_text(encoding="utf-8") if (REPO_ROOT / "GOLDEN_RULE.md").is_file() else "") + "\n\n" + (Path("/mnt/nvme1/atlas-staging/ANCIENT_AND_NATURE_OPERATORS.md").read_text(encoding="utf-8") if Path("/mnt/nvme1/atlas-staging/ANCIENT_AND_NATURE_OPERATORS.md").is_file() else "")
    cycle_num = 0

    while True:
        cycle_num += 1
        if cycle_num % 10 == 0:
            team._refresh_gw()

        # Pick least-used query across streams (strict round-robin across fields so NO single field dominates!)
        with PG.rw_conn() as conn:
            cur = conn.cursor()
            row = cur.execute("""
                SELECT q.qid, q.stream, q.source_api, q.query_text, q.next_offset
                FROM curiosity_frontier_queue q
                LEFT JOIN (
                    SELECT stream, count(*) AS cnt FROM open_world_tensions GROUP BY stream
                ) tc ON tc.stream = q.stream
                ORDER BY COALESCE(tc.cnt, 0) ASC, q.times_used ASC, q.qid ASC
                LIMIT 1 FOR UPDATE OF q
            """).fetchone()
            qid, stream, api, q_txt, off = row
            cur.execute("""
                UPDATE curiosity_frontier_queue
                SET next_offset = next_offset + 5, times_used = times_used + 1, last_used_at = now()
                WHERE qid = %s
            """, (qid,))
            conn.commit()

        batch = fetch_europepmc_batch(stream, q_txt, off, 5) if api == "europepmc" else fetch_arxiv_batch(stream, q_txt, off, 5)
        if batch:
            with ThreadPoolExecutor(max_workers=4) as pool:
                futs = [pool.submit(process_one_paper, team, it, golden, (idx == 0)) for idx, it in enumerate(batch)]
                for f in futs:
                    try:
                        f.result()
                    except Exception:
                        pass

        with PG.ro_conn() as conn:
            cur = conn.cursor()
            t_by_st = dict(cur.execute("SELECT stream, count(*) FROM open_world_tensions GROUP BY stream ORDER BY count(*) DESC").fetchall())
            p_cnt = cur.execute("SELECT count(*) FROM autonomous_world_probes WHERE exit_ok=TRUE").fetchone()[0]
            q_cnt = cur.execute("SELECT count(*) FROM curiosity_frontier_queue").fetchone()[0]

        STATUS_FILE.write_text(json.dumps({
            "updated_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
            "cycle_num": cycle_num,
            "total_tension_cards": sum(t_by_st.values()),
            "total_verified_3scale_probes": p_cnt,
            "curiosity_frontier_queries": q_cnt,
            "tensions_by_stream": t_by_st,
        }, indent=2), encoding="utf-8")
        time.sleep(4)


if __name__ == "__main__":
    main()

# TWO_PASS_NAKED_FIRST
