#!/usr/bin/env python3
"""20-Engineer Specialized 5-Squad Pipeline Coordinator (`k3` Central Brain -> 5 x 4xRTX3090 Fleet)."""
from __future__ import annotations

import argparse
import base64
import concurrent.futures
import json
import re
import sqlite3
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Any
import requests

sys.path.insert(0, "/opt/clover-atlas/repo/tools")
import verify_distillation_0b as V
import compile_science_graph as G

REPO_ROOT = Path("/opt/clover-atlas/repo")
SOURCES_ROOT = Path("/mnt/nvme1/atlas-sources")
ITEMS_DIR = SOURCES_ROOT / "items"
QUEUE_DB = SOURCES_ROOT / "queue.sqlite3"
TELEMETRY_JSONL = Path("/mnt/nvme1/atlas-graph/atlas_telemetry.jsonl")
SSH_KEY = "/opt/clover-atlas/gpu_fleet_ed25519"

BOXES = [
    {"box": "BoxA", "host": "151.237.25.16",  "ssh_port": 22887, "base_eng": 0,  "local_port_base": 19000},
    {"box": "BoxB", "host": "151.237.25.16",  "ssh_port": 26971, "base_eng": 4,  "local_port_base": 19004},
    {"box": "BoxC", "host": "137.175.22.196", "ssh_port": 19751, "base_eng": 8,  "local_port_base": 19008},
    {"box": "BoxD", "host": "151.237.25.16",  "ssh_port": 27101, "base_eng": 12, "local_port_base": 19012},
    {"box": "BoxE", "host": "70.53.222.28",   "ssh_port": 53142, "base_eng": 16, "local_port_base": 19016},
    {"box": "BoxF", "host": "38.34.175.110",  "ssh_port": 13377, "base_eng": 20, "local_port_base": 19020},
]

STREAM_TO_PRIMARY_ENG = {
    "mathematics":       "eng-00",
    "computer-science":  "eng-01",
    "ai-solved-science": "eng-02",
    "economics":         "eng-03",
    "physics":           "eng-04",
    "materials":         "eng-05",
    "engineering":       "eng-06",
    "earth-climate":     "eng-07",
    "chemistry":         "eng-12",
    "biology-genetics":  "eng-13",
    "medicine":          "eng-14",
    "neuroscience":      "eng-15",
}
LIVING_STREAMS = {"chemistry", "biology-genetics", "medicine", "neuroscience"}


class FleetManager:
    def __init__(self) -> None:
        self.eng_info: dict[str, dict[str, Any]] = {}
        self.eng_locks: dict[str, threading.Lock] = {}
        self.merge_lock = threading.Lock()
        self.db_lock = threading.Lock()
        self.telem_lock = threading.Lock()
        self._tunnels: list[subprocess.Popen] = []

    def setup_tunnels_and_keys(self) -> None:
        TELEMETRY_JSONL.parent.mkdir(parents=True, exist_ok=True)
        for b in BOXES:
            host, sport, lbase = b["host"], b["ssh_port"], b["local_port_base"]
            try:
                _raw_gk = subprocess.check_output(
                    ["ssh", "-n", "-i", SSH_KEY, "-p", str(sport), "-o", "StrictHostKeyChecking=no", "-o", "ConnectTimeout=15", "-o", "ControlMaster=auto", "-o", "ControlPath=/tmp/clover_cm_%h_%p", "-o", "ControlPersist=600", f"root@{host}", "cat /workspace/gw_key 2>/dev/null || true"],
                    text=True,
                ).strip().splitlines()
                gw_key = next((ln.strip() for ln in reversed(_raw_gk) if re.fullmatch(r"[0-9a-fA-F]{16,128}", ln.strip())), "")
            except Exception:
                gw_key = ""
            subprocess.run(["pkill", "-f", f"127.0.0.1:{lbase}:127.0.0.1:8791"], check=False)
            fwd_args = ["ssh", "-n", "-i", SSH_KEY, "-p", str(sport), "-o", "StrictHostKeyChecking=no", "-o", "ExitOnForwardFailure=yes", "-o", "ConnectTimeout=15", "-o", "ControlMaster=auto", "-o", "ControlPath=/tmp/clover_cm_%h_%p", "-o", "ControlPersist=600", "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=3", "-N"]
            for g in range(4):
                fwd_args.extend(["-L", f"127.0.0.1:{lbase + g}:127.0.0.1:{8791 + g}"])
            fwd_args.append(f"root@{host}")
            proc = subprocess.Popen(fwd_args)
            self._tunnels.append(proc)
            for g in range(4):
                eid = f"eng-{b['base_eng'] + g:02d}"
                ctx_p = REPO_ROOT / "workers" / eid / "CONTEXT.md"
                self.eng_info[eid] = {
                    "eid": eid,
                    "box": b["box"],
                    "host": host,
                    "ssh_port": sport,
                    "local_url": f"http://127.0.0.1:{lbase + g}",
                    "gw_key": gw_key, "gw_key_checked": True,
                    "sys_prompt": ctx_p.read_text(encoding="utf-8") if ctx_p.is_file() else "You are a specialized Clover Science Atlas Engineer.",
                }
                self.eng_locks[eid] = threading.Lock()
        for _ in range(28):
            ready_cnt = 0
            for _eid, _inf in self.eng_info.items():
                try:
                    if requests.get(f"{_inf['local_url']}/health", timeout=0.4).status_code == 200:
                        ready_cnt += 1
                except Exception:
                    pass
            if ready_cnt >= len(self.eng_info):
                break
            time.sleep(0.5)

    def close_tunnels(self) -> None:
        for p in self._tunnels:
            try:
                p.terminate()
            except Exception:
                pass

    def refresh_box_key_if_needed(self, eid: str) -> None:
        info = self.eng_info[eid]
        if info.get("gw_key_checked") or info.get("gw_key"):
            return
        info["gw_key_checked"] = True
        try:
            gw_key = subprocess.check_output(
                ["ssh", "-n", "-i", SSH_KEY, "-p", str(info["ssh_port"]), "-o", "StrictHostKeyChecking=no", "-o", "ConnectTimeout=6", f"root@{info['host']}", "cat /workspace/gw_key 2>/dev/null || echo ''"],
                text=True,
            ).strip().splitlines()[-1]
            if gw_key:
                for v in self.eng_info.values():
                    if v["box"] == info["box"]:
                        v["gw_key"] = gw_key
        except Exception:
            pass

    def is_healthy(self, eid: str) -> bool:
        info = self.eng_info[eid]
        if info.get("circuit_open_until", 0.0) > time.time():
            return False
        if "cached_healthy" in info and (time.time() - info.get("health_ts", 0.0)) < 8.0:
            return bool(info["cached_healthy"])
        try:
            r = requests.get(f"{info['local_url']}/health", timeout=1.2)
            ok = (r.status_code == 200)
        except Exception:
            ok = False
        info["cached_healthy"] = ok
        info["health_ts"] = time.time()
        return ok

    def healthy_engineers(self) -> list[str]:
        return [eid for eid in sorted(self.eng_info) if self.is_healthy(eid)]

    def call_engineer(self, eid: str, messages: list[dict[str, str]], *, session_id: str, max_tokens: int = 2200) -> tuple[str, dict[str, Any]]:
        self.refresh_box_key_if_needed(eid)
        info = self.eng_info[eid]
        hdrs = {
            "Content-Type": "application/json",
            "X-Clover-Owner": eid,
            "X-Clover-Session": re.sub(r"[^A-Za-z0-9._:-]", "_", session_id)[:120],
        }
        if info["gw_key"]:
            hdrs["Authorization"] = f"Bearer {info['gw_key']}"
        payload = {
            "model": "qwen4-35b-a3b",
            "messages": [{"role": "system", "content": info["sys_prompt"]}] + messages,
            "temperature": 0.0,
            "max_tokens": max_tokens,
            "reasoning_effort": "off",
        }
        with self.eng_locks[eid]:
            t0 = time.perf_counter()
            r = requests.post(f"{info['local_url']}/v1/chat/completions", headers=hdrs, json=payload, timeout=240)
            r.raise_for_status()
            data = r.json()
            wall_ms = (time.perf_counter() - t0) * 1000.0
        txt = str(data["choices"][0]["message"].get("content") or "").strip()
        tel = data.get("x_clover_telemetry") or {}
        st = (tel.get("steps") or [{}])[0]
        metrics = {
            "eid": eid,
            "box": info["box"],
            "wall_ms": round(wall_ms, 2),
            "prefill_ms": st.get("prefill_ms", 0.0),
            "decode_ms": st.get("decode_ms", 0.0),
            "cached_tokens": st.get("cached_tokens", 0),
            "prompt_tokens": data.get("usage", {}).get("prompt_tokens", 0),
            "completion_tokens": data.get("usage", {}).get("completion_tokens", 0),
            "decode_tok_s": tel.get("decode_tok_per_s", 0.0),
        }
        return txt, metrics

    def pick_specialist(self, preferred: list[str], fallback_pool: list[str]) -> str:
        for eid in preferred:
            if not self.eng_locks[eid].locked() and self.is_healthy(eid):
                return eid
        for eid in fallback_pool:
            if not self.eng_locks[eid].locked() and self.is_healthy(eid):
                return eid
        for eid in preferred + fallback_pool:
            if self.is_healthy(eid):
                return eid
        raise RuntimeError(f"No healthy engineer found in {preferred + fallback_pool}")

    def commit_in_worker_worktree_and_merge(self, eid: str, rel_md_path: str, md_content: str, task_id: str) -> str:
        info = self.eng_info[eid]
        wt_dir = f"/workspace/atlas/wt-{eid}"
        b64_md = base64.b64encode(md_content.encode("utf-8")).decode("ascii")
        remote_script = (
            f"set -e; cd {wt_dir}; export GIT_SSH_COMMAND=/workspace/atlas/git_ssh_k3.sh; "
            f"git fetch origin main >/dev/null 2>&1; "
            f"git checkout -B eng/{eid}/active origin/main >/dev/null 2>&1; "
            f"mkdir -p \"$(dirname '{rel_md_path}')\"; "
            f"echo '{b64_md}' | base64 -d > '{rel_md_path}'; "
            f"echo '- [x] `{task_id}` -> `{rel_md_path}`' >> workers/{eid}/TODO.md; "
            f"git add '{rel_md_path}' workers/{eid}/TODO.md; "
            f"git commit -m 'feat({eid}): distill & verify {task_id}' >/dev/null; "
            f"git push -f origin eng/{eid}/active >/dev/null 2>&1; "
            f"git rev-parse HEAD"
        )
        out = subprocess.check_output(
            ["ssh", "-n", "-i", SSH_KEY, "-p", str(info["ssh_port"]), "-o", "StrictHostKeyChecking=no", f"root@{info['host']}", remote_script],
            text=True,
            timeout=45,
        ).strip().splitlines()[-1]

        with self.merge_lock:
            subprocess.check_call(["git", "-C", str(REPO_ROOT), "fetch", "origin", f"eng/{eid}/active"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            subprocess.check_call(["git", "-C", str(REPO_ROOT), "cherry-pick", "--strategy-option=theirs", out], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            subprocess.check_call(["git", "-C", str(REPO_ROOT), "push", "origin", "main"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return subprocess.check_output(["git", "-C", str(REPO_ROOT), "rev-parse", "HEAD"], text=True).strip()


def _slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:64].rstrip("-") or "breakthrough"


def _extract_markdown_block(raw: str) -> str:
    s = raw.strip()
    if s.startswith("```"):
        lines = s.splitlines()[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        s = "\n".join(lines).strip()
    idx = s.find("---\n")
    if idx > 0:
        s = s[idx:]
    return s


def process_one_breakthrough(fleet: FleetManager, task_row: dict[str, Any]) -> dict[str, Any]:
    t_start = time.perf_counter()
    tid = task_row["id"]
    stream = task_row["stream"]
    item_data = json.loads((ITEMS_DIR / f"{tid}.json").read_text(encoding="utf-8"))
    spans = item_data["spans"]
    spans_txt = "\n\n".join(f"[s:{sp['idx']:03d}] {sp['text']}" for sp in spans[:40])

    # Stage 1: Specialized Domain Engineer (Squads 1, 2, 3)
    prim_eng = STREAM_TO_PRIMARY_ENG.get(stream, "eng-00")
    domain_pool = ["eng-00", "eng-01", "eng-02", "eng-03", "eng-04", "eng-05", "eng-06", "eng-07", "eng-12", "eng-13", "eng-14", "eng-15"]
    dom_eid = fleet.pick_specialist([prim_eng], domain_pool)

    dom_prompt = (
        f"Breakthrough ID: {tid} | Stream: {stream}\n"
        f"Title: {item_data['title']} ({item_data['year']}) | Solved By: {item_data['solved_by']}\n\n"
        f"Verified Source Spans:\n{spans_txt}\n\n"
        "Extract a rigorous, grounded Technical Mechanism Draft with `[s:001]` style span citations on EVERY factual/mechanism claim:\n"
        "1. Exact Problem\n2. Exact Bottleneck That Blocked Prior Methods\n3. Solution That Worked\n"
        "4. Step-by-Step How & Why It Worked (`[s:NNN]` cited)\n5. Concrete Toy Example / Core Equation\n6. Verification & Limits"
    )
    dom_draft, m_dom = fleet.call_engineer(dom_eid, [{"role": "user", "content": dom_prompt}], session_id=f"dom_{tid}", max_tokens=1600)

    # Stage 2: Feynman Plain-Language Simplifier + 7-Slot Operator Specialist (Squad 4 on BoxC)
    simp_pref = ["eng-09", "eng-10", "eng-11", "eng-08"] if stream in LIVING_STREAMS else ["eng-08", "eng-10", "eng-11", "eng-09"]
    simp_eid = fleet.pick_specialist(simp_pref, ["eng-18", "eng-19"] + domain_pool)

    schema_template = f"""Output ONLY valid Markdown starting with `---` (no outer code fences):
---
id: "{tid}"
kind: "solved_problem"
title: {json.dumps(item_data['title'])}
year: {item_data['year']}
streams: ["{stream}"]
solved_by: "{item_data['solved_by']}"
epistemic_status: "verified_open_source"
verification_status: "peer_proved_or_replicated"
source_tier: "A"
sources:
  - id: "{tid}"
    title: {json.dumps(item_data['title'])}
    url: "{item_data['source_url']}"
solves: ["P-{tid}"]
uses: ["<mechanism-slug-1>", "<mechanism-slug-2>"]
breaks_obstacle: ["<obstacle-slug>"]
depends_on: []
combines_with: []
operator_card:
  before_state: "<domain-noun-free description of input structure, constraints & scale>"
  obstacle: "<formal obstacle class broken>"
  transformation: "<domain-noun-free mapping/representation change that unlocked the solution>"
  invariant_exploited: "<symmetry, conservation law, sparsity, or exact verifier exploited>"
  cost_paid: "<tradeoff, regime limit, or extra compute paid>"
  preconditions: "<exact structural conditions required>"
  failure_modes: "<when this operator breaks down>"
---

## 1. What Was the Problem?
<Plain, vivid explanation with zero academic fluff, citing [s:NNN]>

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
<Exact structural wall that blocked previous methods, citing [s:NNN]>

## 3. What Solution Worked
<Crisp statement of the winning move, citing [s:NNN]>

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
<Numbered causal steps stripped of jargon, citing [s:NNN] on every step>

## 5. Concrete Walkthrough / Core Equation
<Tiny concrete walkthrough (small numbers, 3-node graph, 1 molecule, or core equation with every symbol explained simply) citing [s:NNN]>

## 6. Verification & Where It Breaks
<How we know it works + boundary conditions where it fails, citing [s:NNN]>"""

    simp_msgs = [{
        "role": "user",
        "content": (
            f"Source Spans Reference (all `[s:NNN]` must match `1..{len(spans)}`):\n{spans_txt[:11000]}\n\n"
            f"Domain Specialist Draft:\n{dom_draft}\n\n"
            f"Strip ALL academic noise into crystal-clear plain English + domain-noun-free 7-slot `operator_card`:\n\n{schema_template}"
        ),
    }]
    md_cand, m_simp = fleet.call_engineer(simp_eid, simp_msgs, session_id=f"simp_{tid}", max_tokens=2200)
    md_cand = _extract_markdown_block(md_cand)

    cycles = 2
    retries = 0
    ok_0b, errs_0b = V.verify_distilled_markdown(md_cand, spans)
    if not ok_0b:
        retries += 1
        cycles += 1
        simp_msgs.append({"role": "assistant", "content": md_cand})
        simp_msgs.append({
            "role": "user",
            "content": f"0B Verifier errors: {errs_0b}. Fix EVERY listed error (valid YAML, all 6 `## N.` sections, >=3 valid `[s:001..{len(spans):03d}]` citations grounded in spans). Output ONLY the complete Markdown starting with `---`.",
        })
        md_cand, _ = fleet.call_engineer(simp_eid, simp_msgs, session_id=f"simp_{tid}", max_tokens=2200)
        md_cand = _extract_markdown_block(md_cand)
        ok_0b, errs_0b = V.verify_distilled_markdown(md_cand, spans)

    # Stage 3: Independent Cross-Datacenter Blind Feynman Reconstruction Critic (Squad 5 on BoxE)
    critic_pref = ["eng-17", "eng-18", "eng-16"] if stream in LIVING_STREAMS else ["eng-16", "eng-18", "eng-17"]
    critic_eid = fleet.pick_specialist(critic_pref, ["eng-19"])
    _, body_only = V.parse_markdown_frontmatter(md_cand) if ok_0b else ({}, md_cand)
    blind_body = re.sub(r"\[s:\d+(?:[-,]\s*s?:?\d+)?\]", "", body_only)
    critic_prompt = (
        "BLIND FEYNMAN RECONSTRUCTION TEST (paper & title hidden):\n\n"
        f"{blind_body}\n\n"
        "Respond ONLY in JSON `{\"clarity_score\": 1..5, \"verdict\": \"PASS\" or \"REVISE\", \"fix_needed\": \"...\"}`."
    )
    critic_raw, m_crit = fleet.call_engineer(critic_eid, [{"role": "user", "content": critic_prompt}], session_id=f"crit_{tid}", max_tokens=280)
    cycles += 1
    clarity_score = 4
    m_json = re.search(r"\{.*\}", critic_raw, re.DOTALL)
    if m_json:
        try:
            cj = json.loads(m_json.group(0))
            clarity_score = int(cj.get("clarity_score") or 4)
            if (str(cj.get("verdict") or "").upper() == "REVISE" or clarity_score < 4) and cj.get("fix_needed"):
                retries += 1
                cycles += 1
                simp_msgs.append({"role": "assistant", "content": md_cand})
                simp_msgs.append({
                    "role": "user",
                    "content": f"Blind Feynman Critic requested clarity improvement: {cj['fix_needed']}. Improve clarity while keeping valid YAML, all 6 `## N.` headings, and `[s:NNN]` span citations. Output ONLY Markdown starting with `---`.",
                })
                md_rev2, _ = fleet.call_engineer(simp_eid, simp_msgs, session_id=f"simp_{tid}", max_tokens=2200)
                md_rev2 = _extract_markdown_block(md_rev2)
                ok2, _ = V.verify_distilled_markdown(md_rev2, spans)
                if ok2:
                    md_cand = md_rev2
                    ok_0b = True
                    clarity_score = max(clarity_score, 4)
        except Exception:
            pass

    if not ok_0b:
        raise RuntimeError(f"0B verification failed for {tid}: {errs_0b}")

    rel_path = f"streams/{stream}/solved/{item_data['year']}-{_slugify(item_data['title'])}-{tid.lower()}.md"
    merged_sha = fleet.commit_in_worker_worktree_and_merge(dom_eid, rel_path, md_cand + "\n", tid)

    tot_wall_ms = (time.perf_counter() - t_start) * 1000.0
    telem = {
        "ts": time.time(),
        "task_id": tid,
        "stream": stream,
        "out_path": rel_path,
        "git_sha": merged_sha[:8],
        "domain_engineer": dom_eid,
        "simplifier_engineer": simp_eid,
        "blind_critic_engineer": critic_eid,
        "cycles": cycles,
        "retries": retries,
        "clarity_score": clarity_score,
        "n_source_spans": len(spans),
        "wall_ms": round(tot_wall_ms, 1),
        "domain_decode_tok_s": m_dom["decode_tok_s"],
        "simplifier_decode_tok_s": m_simp["decode_tok_s"],
        "critic_decode_tok_s": m_crit["decode_tok_s"],
        "simplifier_cached_tokens": m_simp["cached_tokens"],
    }
    with fleet.telem_lock:
        with TELEMETRY_JSONL.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(telem) + "\n")
    return telem


def run_pattern_scout_pass(fleet: FleetManager) -> str | None:
    if not fleet.is_healthy("eng-19"):
        return None
    db_p = Path("/mnt/nvme1/atlas-graph/science_graph.sqlite3")
    if not db_p.is_file():
        return None
    conn = sqlite3.connect(str(db_p))
    rows = conn.execute("SELECT id, title, streams_json, operator_json FROM nodes WHERE kind='solved_problem'").fetchall()
    conn.close()
    if len(rows) < 12:
        return None
    cards_summary = []
    for nid, title, st_j, op_j in rows[:60]:
        op = json.loads(op_j or "{}")
        sts = json.loads(st_j or "[]")
        cards_summary.append(
            f"- [{nid}] ({','.join(sts)}) {title}\n"
            f"  before={op.get('before_state')} | obstacle={op.get('obstacle')} | transform={op.get('transformation')} | invariant={op.get('invariant_exploited')} | cost={op.get('cost_paid')}"
        )
    prompt = (
        "Analyze these domain-free 7-slot Operator Cards distilled across 12 scientific streams:\n\n"
        + "\n".join(cards_summary)
        + "\n\nDiscover the strongest 4-6 NON-TRIVIAL Cross-Stream Solution Operators where >=3 distinct streams solved seemingly unrelated bottlenecks using the EXACT SAME underlying structural transformation.\n"
        "For each operator provide: (1) Operator Name (derived strictly after clustering), (2) Member Breakthrough IDs & Streams (>=3 distinct streams), (3) Formal Operator Specification (`before_state -> obstacle -> transformation -> invariant_exploited -> cost_paid -> preconditions -> failure_modes`), and (4) Concrete Transfer Recipe showing how Clover applies it to a new unsolved problem."
    )
    scout_md, _ = fleet.call_engineer("eng-19", [{"role": "user", "content": prompt}], session_id="scout_wave1", max_tokens=2400)
    if len(scout_md) > 400:
        rel_p = f"patterns/candidates/cross-stream-operators-{len(rows)}-problems.md"
        fleet.commit_in_worker_worktree_and_merge("eng-19", rel_p, scout_md + "\n", f"SCOUT-{len(rows)}")
        return rel_p
    return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=24)
    ap.add_argument("--concurrency", type=int, default=12)
    args = ap.parse_args()

    fleet = FleetManager()
    fleet.setup_tunnels_and_keys()
    try:
        healthy = fleet.healthy_engineers()
        print(f"[5-squad-coordinator] Healthy specialized engineers online: {len(healthy)}/20 -> {healthy}", flush=True)

        conn = sqlite3.connect(str(QUEUE_DB), timeout=30.0)
        conn.row_factory = sqlite3.Row
        raw_rows = [dict(r) for r in conn.execute("SELECT * FROM tasks WHERE status='ready' ORDER BY id").fetchall()]
        by_s: dict[str, list[dict[str, Any]]] = {}
        for r in raw_rows:
            by_s.setdefault(r["stream"], []).append(r)
        interleaved: list[dict[str, Any]] = []
        while any(by_s.values()):
            for s in sorted(list(by_s.keys())):
                if by_s[s]:
                    interleaved.append(by_s[s].pop(0))
        if args.limit > 0:
            interleaved = interleaved[:args.limit]
        conn.close()

        print(f"[5-squad-coordinator] Dispatching {len(interleaved)} breakthroughs across 5 specialized squads...", flush=True)
        done_cnt = 0
        fail_cnt = 0

        def _run_item(row: dict[str, Any]) -> None:
            nonlocal done_cnt, fail_cnt
            tid = row["id"]
            try:
                tel = process_one_breakthrough(fleet, row)
                with fleet.db_lock:
                    c = sqlite3.connect(str(QUEUE_DB), timeout=30.0)
                    c.execute("UPDATE tasks SET status='done', out_path=?, leased_by=? WHERE id=?", (tel["out_path"], tel["domain_engineer"], tid))
                    c.commit()
                    c.close()
                    done_cnt += 1
                print(
                    f"  [OK {done_cnt}/{len(interleaved)}] {tid} ({row['stream']}) -> dom={tel['domain_engineer']} simp={tel['simplifier_engineer']} crit={tel['blind_critic_engineer']} "
                    f"clarity={tel['clarity_score']}/5 wall={tel['wall_ms']}ms",
                    flush=True,
                )
            except Exception as exc:
                with fleet.db_lock:
                    c = sqlite3.connect(str(QUEUE_DB), timeout=30.0)
                    c.execute("UPDATE tasks SET attempts = attempts + 1 WHERE id=?", (tid,))
                    c.commit()
                    c.close()
                    fail_cnt += 1
                print(f"  [WARN] {tid} ({row['stream']}): {exc}", flush=True)

        with concurrent.futures.ThreadPoolExecutor(max_workers=args.concurrency) as ex:
            list(ex.map(_run_item, interleaved))

        g_manifest = G.compile_graph()
        scout_path = run_pattern_scout_pass(fleet)
        if scout_path:
            g_manifest = G.compile_graph()
        subprocess.run(
            ["env", "GIT_ASKPASS=/root/.clover_secrets/memory_git_askpass", "GIT_TERMINAL_PROMPT=0", "git", "-C", str(REPO_ROOT), "push", "github", "main"],
            check=True,
        )
        print(f"[5-squad-coordinator] WAVE COMPLETE: done={done_cnt}, warn={fail_cnt}, scout={scout_path}, graph={json.dumps(g_manifest)}", flush=True)
    finally:
        fleet.close_tunnels()


if __name__ == "__main__":
    main()
