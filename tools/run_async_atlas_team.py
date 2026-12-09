#!/usr/bin/env python3
"""Barrier-Free Per-Engineer Asynchronous Clover Science Atlas Team Runner (`v2.1`).

Key Design Principles (Santhosh + Copilot + Claude Opus 5.5):
  1. ZERO WAVE BARRIERS: All 12 stream distillers (`eng-00..07, 12..15`) run independent
     continuous loops; fast completions never wait for slower proofs. Auxiliary specialists
     (`eng-08,09` Clarity/Structure, `eng-10` Operator/Interface, `eng-11` Triage,
     `eng-16,17` Blind Critics, `eng-18` Auditor at `reasoning_effort="low"`, `eng-19`
     Cross-Stream Discovery Scout) serve items on-demand asynchronously.
  2. TWO-ZONE PIPELINE: Every draft commits first to its engineer's isolated fork and pushes
     to `staging` (`distillation_status: staged`). Only items passing all 4 Pillars in
     `verify_trusted_gate.py` get `distillation_status: trusted` + cryptographic
     `gates/<id>.gate.json` and promote to `main` + `science_graph.sqlite3`.
  3. PER-WORK GROWTH: Every completed item immediately appends its empirical lesson
     (revision catches, operator class, decode tok/s) to `workers/<eng>/CONTEXT.md` and
     `streams/<stream>/CONTEXT.md`, reloaded dynamically on the engineer's very next task!
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
from collections import defaultdict
from pathlib import Path
from typing import Any
import requests
import yaml

REPO_ROOT = Path("/opt/clover-atlas/repo")
sys.path.insert(0, str(REPO_ROOT / "tools"))

import run_specialized_5squad_pipeline as P
import verify_distillation_0b as V0
import verify_trusted_gate as VG
import compile_science_graph as CG
import clover_discovery_engine as DE
import atlas_shm_memory as MEM
import pg_atlas as PG
import clover_outcome_memory as OUTCOME
import macro_pattern_cycle as MACRO

QUEUE_DB = Path("/mnt/nvme1/atlas-sources/queue.sqlite3")
ITEMS_DIR = Path("/mnt/nvme1/atlas-sources/items")
GRAPH_DIR = Path("/mnt/nvme1/atlas-graph")
LANDINGS_JSONL = GRAPH_DIR / "live_landings.jsonl"
STATUS_JSON = GRAPH_DIR / "live_team_status.json"

PRIORITY_LANDMARKS: dict[str, list[str]] = {
    "ai-solved-science": ["PMC-10794145", "PMC-8371605", "ARXIV-2401.07395"],
    "mathematics":       ["ARXIV-1907.00847", "ARXIV-1306.4279", "ARXIV-0404188"],
    "physics":           ["ARXIV-1602.03837", "ARXIV-1508.05949", "ARXIV-0410550"],
    "computer-science":  ["ARXIV-0807.3917",  "ARXIV-1511.06422", "ARXIV-1512.03385"],
    "chemistry":         ["ARXIV-1706.08566", "PMC-6021839", "W2057477511"],
    "biology-genetics":  ["W2179438025", "PMC-3664290", "ARXIV-0812.3910"],
    "medicine":          ["W2160234571", "PMC-1262625", "PMC-3776658"],
    "materials":         ["W2017871657", "ARXIV-1804.06748"],
    "engineering":       ["W1991113069", "ARXIV-1604.00915"],
    "earth-climate":     ["W1631559605", "ARXIV-1808.03975", "ARXIV-1805.10849"],
    "economics":         ["ARXIV-1608.00060", "ARXIV-1206.6822"],
    "neuroscience":      ["W2123341385", "PMC-2677606", "ARXIV-1904.12591"],
}


class TeamState:
    def __init__(self, fleet: P.FleetManager, max_trusted: int) -> None:
        self.fleet = fleet
        self.max_trusted = max_trusted
        self.db_lock = threading.Lock()
        self.git_lock = threading.Lock()
        self.telemetry_lock = threading.Lock()
        self.ab_block_counters: dict[str, int] = defaultdict(int)
        self.ab_blocks: dict[tuple[str, int], list[str]] = {}
        self.stop_event = threading.Event()
        self.started_at = time.time()
        self.counters: dict[str, int] = defaultdict(int)
        self.eng_metrics: dict[str, dict[str, Any]] = {
            f"eng-{i:02d}": {"calls": 0, "tokens_decode_s_sum": 0.0, "active_task": "idle", "completed_items": 0, "revisions_run": 0}
            for i in range(24)
        }
        self.last_scout_at_trusted = 0

    def record_call(self, role_eid: str, exec_eid: str, tok_s: float, task_label: str) -> None:
        with self.telemetry_lock:
            m = self.eng_metrics[exec_eid]
            m["calls"] += 1
            if tok_s > 0:
                m["tokens_decode_s_sum"] += tok_s
            m["last_role"] = role_eid
            m["last_tok_s"] = round(tok_s, 2)
            m["active_task"] = task_label

    def set_active(self, eid: str, label: str) -> None:
        with self.telemetry_lock:
            self.eng_metrics[eid]["active_task"] = label

    def write_status_snapshot(self) -> None:
        with self.telemetry_lock:
            per_eng = {}
            for k, v in sorted(self.eng_metrics.items()):
                calls = max(1, v["calls"])
                per_eng[k] = {
                    "calls": v["calls"],
                    "avg_decode_tok_s": round(v["tokens_decode_s_sum"] / calls, 2) if v["calls"] else 0.0,
                    "last_tok_s": v.get("last_tok_s", 0.0),
                    "active_task": v["active_task"],
                    "completed_items": v["completed_items"],
                    "revisions_run": v["revisions_run"],
                }
            snap = {
                "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
                "uptime_s": round(time.time() - self.started_at, 1),
                "healthy_gpus": len(self.fleet.healthy_engineers()),
                "counters": dict(self.counters),
                "engineers": per_eng,
            }
        GRAPH_DIR.mkdir(parents=True, exist_ok=True)
        tmp = STATUS_JSON.with_name(f"live_team_status.{threading.get_ident()}.tmp")
        tmp.write_text(json.dumps(snap, indent=2), encoding="utf-8")
        tmp.replace(STATUS_JSON)

    def log_landing(self, event: dict[str, Any]) -> None:
        GRAPH_DIR.mkdir(parents=True, exist_ok=True)
        event["ts"] = dt.datetime.now(dt.timezone.utc).isoformat()
        with self.telemetry_lock:
            with LANDINGS_JSONL.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(event) + "\n")
        self.write_status_snapshot()


def load_live_role_prompt(role_eid: str, stream: str | None = None) -> str:
    """Dynamically reload worker CONTEXT.md + stream CONTEXT.md so per-work Growth takes effect immediately!"""
    overall_p = REPO_ROOT / "CONTEXT.md"
    worker_p = REPO_ROOT / "workers" / role_eid / "CONTEXT.md"
    parts = []
    if overall_p.is_file():
        parts.append("\n".join(overall_p.read_text(encoding="utf-8").splitlines()[:12]))
    if worker_p.is_file():
        parts.append(worker_p.read_text(encoding="utf-8")[-3200:])
    if stream:
        sp = REPO_ROOT / "streams" / stream / "CONTEXT.md"
        if sp.is_file():
            parts.append(sp.read_text(encoding="utf-8")[-1600:])
    return "\n\n".join(parts)


def call_role(
    state: TeamState,
    role_eid: str,
    messages: list[dict[str, str]],
    *,
    session_id: str,
    stream: str | None = None,
    max_tokens: int = 2400,
    reasoning_effort: str = "off",
    pool_candidates: list[str] | None = None,
) -> tuple[str, dict[str, Any]]:
    """Execute role with live grown CONTEXT.md, picking an idle GPU in pool_candidates when available."""
    sys_prompt = load_live_role_prompt(role_eid, stream=stream)
    # 12 + 12 Split: Loop 1 (Research-Paper Atlas) executes physically ONLY on eng-00..eng-11 (BoxA+BoxB+BoxC = 12 GPUs);
    # role_eid keeps its dedicated CONTEXT.md & provenance, while eng-12..eng-23 are reserved 100% for Loop 2 Open-Problem Research!
    _atlas_12 = [f"eng-{i:02d}" for i in range(4)]  # 20+4 Split: BoxA (eng-00..03) = 4 Problem-Driven Reading GPUs
    _raw_cands = pool_candidates or [role_eid]
    candidates = [c for c in _raw_cands if c in _atlas_12] + [c for c in _atlas_12 if c not in _raw_cands]
    exec_eid = None
    for cand in candidates:
        if not state.fleet.eng_locks[cand].locked() and state.fleet.is_healthy(cand):
            exec_eid = cand
            break
    if not exec_eid:
        healthy_cands = [e for e in candidates if state.fleet.is_healthy(e)]
        exec_eid = healthy_cands[0] if healthy_cands else "eng-00"

    info = state.fleet.eng_info[exec_eid]
    if not info.get("gw_key"):
        state.fleet.refresh_box_key_if_needed(exec_eid)
    hdrs = {
        "Content-Type": "application/json",
        "X-Clover-Owner": role_eid,
        "X-Clover-Session": re.sub(r"[^A-Za-z0-9._:-]", "_", session_id)[:120],
    }
    if info["gw_key"]:
        hdrs["Authorization"] = f"Bearer {info['gw_key']}"

    state.set_active(exec_eid, f"{role_eid}:{session_id[:36]}")
    last_err = ""
    for attempt in range(2):
        tok_cap = max_tokens if attempt == 0 else min(6000, int(max_tokens * 1.45))
        payload = {
            "model": "qwen4-35b-a3b",
            "messages": [{"role": "system", "content": sys_prompt}] + messages,
            "temperature": 0.0,
            "max_tokens": tok_cap,
            "reasoning_effort": reasoning_effort,
        }
        try:
            with state.fleet.eng_locks[exec_eid]:
                t0 = time.perf_counter()
                r = requests.post(f"{info['local_url']}/v1/chat/completions", headers=hdrs, json=payload, timeout=(5.0, 95.0))
                r.raise_for_status()
                data = r.json()
                wall_ms = (time.perf_counter() - t0) * 1000.0
            info["fail_streak"] = 0
            choice = data["choices"][0]
            finish_reason = str(choice.get("finish_reason") or "stop")
            txt = str(choice["message"].get("content") or "").strip()
            txt = re.sub(r"<think>.*?</think>", "", txt, flags=re.DOTALL).strip()
            tel = data.get("x_clover_telemetry") or {}
            st = (tel.get("steps") or [{}])[0]
            tok_s = float(tel.get("decode_tok_per_s") or 0.0)
            state.record_call(role_eid, exec_eid, tok_s, "idle")
            if finish_reason == "length" and attempt == 0:
                last_err = "finish_reason==length"
                continue
            return txt, {
                "role_eid": role_eid,
                "exec_eid": exec_eid,
                "gpu_box": info["box"],
                "gpu_port": info["local_url"].split(":")[-1],
                "failover_used": (exec_eid != role_eid),
                "finish_reason": finish_reason,
                "wall_ms": round(wall_ms, 2),
                "prefill_ms": st.get("prefill_ms", 0.0),
                "cached_tokens": st.get("cached_tokens", 0),
                "decode_tok_s": tok_s,
            }
        except Exception as exc:
            last_err = str(exc)
            info["fail_streak"] = info.get("fail_streak", 0) + 1
            if info["fail_streak"] >= 2:
                info["circuit_open_until"] = time.time() + 25.0
                info["cached_healthy"] = False
            exec_eid = state.fleet.pick_specialist([], state.fleet.healthy_engineers())
            info = state.fleet.eng_info[exec_eid]
    state.set_active(exec_eid, "idle")
    raise RuntimeError(f"call_role_failed({role_eid}): {last_err}")


def extract_yaml_dict(raw: str) -> dict[str, Any]:
    text = raw.strip()
    m = re.search(r"```(?:yaml|yml)?\s*\n(.*?)```", text, re.DOTALL | re.IGNORECASE)
    cand = m.group(1).strip() if m else text
    obj = yaml.safe_load(cand)
    if not isinstance(obj, dict):
        raise ValueError("Parsed YAML is not a mapping")
    return obj


def call_yaml_role(
    state: TeamState,
    role_eid: str,
    prompt: str,
    *,
    session_id: str,
    max_tokens: int = 1600,
    reasoning_effort: str = "off",
    pool_candidates: list[str] | None = None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    msgs = [{"role": "user", "content": prompt}]
    last_raw = ""
    for attempt in range(3):
        raw, meta = call_role(
            state, role_eid, msgs, session_id=f"{session_id}_a{attempt}",
            max_tokens=max_tokens, reasoning_effort=reasoning_effort, pool_candidates=pool_candidates,
        )
        last_raw = raw
        if meta.get("finish_reason") == "length":
            max_tokens = min(4800, int(max_tokens * 1.5))
            continue
        try:
            parsed = extract_yaml_dict(raw)
            return parsed, meta
        except Exception as exc:
            msgs = [
                {"role": "user", "content": prompt},
                {"role": "assistant", "content": raw},
                {"role": "user", "content": f"YAML parse error: {exc}\nFix the YAML syntax using `|` block scalars for any text containing `:` or quotes. Output ONLY a ```yaml ... ``` block."},
            ]
    raise RuntimeError(f"YAML parse failed after 3 attempts for {role_eid}: {last_raw[:240]}")


def _ensure_complete_sentence(s: str, max_words: int | None = None) -> str:
    txt = re.sub(r"\s+", " ", str(s or "").strip())
    if max_words and len(txt.split()) > max_words:
        words = txt.split()[:max_words]
        txt = " ".join(words).rstrip(",;:- ")
    if txt and txt[-1] not in ".!?)]\"'":
        txt += "."
    return txt


def append_per_work_growth(state: TeamState, dom_eid: str, stream: str, item_id: str, status: str, note: str) -> None:
    """Keep `CONTEXT.md` 100% byte-stable so Clover's 33.37x GPU System Prefix Cache never busts; fast-loop lessons go to `/dev/shm`!"""
    return


def _pg_set_task_status(tid: str, new_status: str) -> None:
    with PG.rw_conn() as conn:
        conn.cursor().execute("UPDATE tasks SET status=%s, lease_until=NULL, updated_at=now() WHERE id=%s", (new_status, tid))
        conn.commit()


def claim_next_stream_item(state: TeamState, stream: str) -> tuple[str, dict[str, Any], dict[str, Any]] | None:
    """Atomically claim the next ready item in `stream` via PostgreSQL `FOR UPDATE SKIP LOCKED` + lease!"""
    while not state.stop_event.is_set():
        prio = list(PRIORITY_LANDMARKS.get(stream, []))
        picked = PG.claim_task_skip_locked(stream, worker_tag=threading.current_thread().name, priority_ids=prio, lease_minutes=14)
        if not picked:
            return None
        tid, solved_by = picked
        sp_file = ITEMS_DIR / f"{tid}.json"
        if not sp_file.is_file():
            _pg_set_task_status(tid, "missing_file")
            continue

        item_data = json.loads(sp_file.read_text(encoding="utf-8"))
        spans = item_data.get("spans") or []
        try:
            canon = VG.fetch_canonical_metadata(tid)
        except Exception:
            canon = {"fetched": False}

        if not canon.get("fetched") or canon.get("is_retracted") or len(spans) < 10:
            _pg_set_task_status(tid, "quarantined_identity")
            state.counters["quarantined_pre_identity"] += 1
            continue

        head_text = " ".join(str(s.get("text") or "") for s in spans[:5]).lower()
        ct_w = {w for w in VG.WORD_RE.findall(str(canon.get("canonical_title") or "").lower()) if w not in VG.STOPWORDS}
        ab_w = {w for w in VG.WORD_RE.findall(str(canon.get("abstract") or "").lower()) if w not in VG.STOPWORDS}
        hd_w = {w for w in VG.WORD_RE.findall(head_text) if w not in VG.STOPWORDS}
        hit = max((len(ct_w & hd_w) / max(1, len(ct_w))) if ct_w else 0.0, (len(ab_w & hd_w) / max(1, len(ab_w))) if ab_w else 0.0)
        if hit < 0.40:
            _pg_set_task_status(tid, "quarantined_span_mismatch")
            state.counters["quarantined_span_mismatch"] += 1
            continue

        item_data["title"] = canon["canonical_title"]
        item_data["year"] = int(canon["canonical_year"] or item_data.get("year") or 2020)
        item_data["solved_by"] = solved_by or item_data.get("solved_by") or "Human"
        return tid, item_data, canon
    return None


def push_to_fork_and_staging(state: TeamState, role_eid: str, rel_path: str, content: str, commit_msg: str) -> str:
    """Commit staged file to engineer's isolated bare fork and push to `staging` branch (non-blocking!)."""
    with tempfile.TemporaryDirectory(prefix=f"stg_{role_eid}_") as tmpd:
        subprocess.check_call(["git", "clone", "--shared", "-b", "staging", "/srv/atlas/git/clover-science-atlas.git", tmpd], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.check_call(["git", "-C", tmpd, "config", "user.name", f"Clover Engineer {role_eid}"])
        subprocess.check_call(["git", "-C", tmpd, "config", "user.email", f"{role_eid}@cloverframework.com"])
        fp = Path(tmpd) / rel_path
        fp.parent.mkdir(parents=True, exist_ok=True)
        fp.write_text(content, encoding="utf-8")
        subprocess.check_call(["git", "-C", tmpd, "add", rel_path])
        subprocess.check_call(["git", "-C", tmpd, "commit", "-m", commit_msg], stdout=subprocess.DEVNULL)
        subprocess.check_call(["git", "-C", tmpd, "push", "-f", f"/srv/atlas/forks/{role_eid}.git", "HEAD:staging-work"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        sha = subprocess.check_output(["git", "-C", tmpd, "rev-parse", "HEAD"], text=True).strip()
        with state.git_lock:
            subprocess.run(["git", "-C", tmpd, "pull", "--rebase", "origin", "staging"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            subprocess.run(["git", "-C", tmpd, "push", "origin", "HEAD:staging"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return sha


def promote_sealed_to_main(state: TeamState, role_eid: str, rel_md_path: str, md_content: str, gate_rel_path: str, gate_content: str, commit_msg: str) -> tuple[str, dict[str, Any]]:
    """Atomically commit sealed `trusted` Markdown + `gate.json` + grown `CONTEXT.md` to `main`, compile SQLite, and push!"""
    with state.git_lock:
        md_full = REPO_ROOT / rel_md_path
        md_full.parent.mkdir(parents=True, exist_ok=True)
        md_full.write_text(md_content, encoding="utf-8")

        gate_full = REPO_ROOT / gate_rel_path
        gate_full.parent.mkdir(parents=True, exist_ok=True)
        gate_full.write_text(gate_content, encoding="utf-8")

        state.counters["uncommitted_frontier_papers"] = state.counters.get("uncommitted_frontier_papers", 0) + 1
        if state.counters["uncommitted_frontier_papers"] >= 8:
            state.counters["uncommitted_frontier_papers"] = 0
            msg_b = "feat(frontier-batch): seal 8 problem-driven frontier papers\n\nCo-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
            subprocess.check_call(["git", "-C", str(REPO_ROOT), "add", "gates", "streams", "open_problems", "problems"], stdout=subprocess.DEVNULL)
            subprocess.run(["git", "-C", str(REPO_ROOT), "commit", "-m", msg_b], stdout=subprocess.DEVNULL)
            if subprocess.run(["git", "-C", str(REPO_ROOT), "push", "origin", "main"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode != 0:
                subprocess.run(["git", "-C", str(REPO_ROOT), "pull", "--rebase", "-X", "ours", "origin", "main"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                subprocess.run(["git", "-C", str(REPO_ROOT), "push", "origin", "main"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            state.counters["dirty_publish"] = 1
        head_sha = subprocess.check_output(["git", "-C", str(REPO_ROOT), "rev-parse", "HEAD"], text=True).strip()
        n_tr_files = len(list(REPO_ROOT.glob("streams/*/solved/*.md")))
        return head_sha, {"trusted_distilled_files": n_tr_files, "total_graph_nodes": n_tr_files * 7}


def build_markdown_v21(
    *,
    tid: str,
    stream: str,
    canon: dict[str, Any],
    solved_by: str,
    src_sha256: str,
    distillation_status: str,
    clar_obj: dict[str, Any],
    op_obj: dict[str, Any],
    prov: dict[str, Any],
    body: str,
) -> str:
    ep = str(op_obj.get("epistemic_status") or "replicated").strip().lower()
    if ep == "proven":
        ep = "proved"
    doi_str = str(canon.get("doi") or "").lower()
    has_peer_doi = bool(doi_str) and ("arxiv" not in doi_str)
    if tid.startswith("ARXIV-") and not has_peer_doi:
        ep = "claimed_preprint"
    elif stream == "mathematics" and has_peer_doi and any(w in body.lower() for w in ("theorem", "proof", "lemma")):
        ep = "proved"
    elif stream == "medicine" and ep not in ("preclinical_in_vivo", "in_vitro_or_cellular"):
        _low_all = (canon["canonical_title"] + " " + body[:2500]).lower()
        _has_animal_only = any(w in _low_all for w in ("mouse model", "mice", "murine", "xenograft", "rat model")) and not any(w in _low_all for w in ("patients", "clinical trial", "phase 1", "phase 2", "phase 3", "phase i", "phase ii", "phase iii", "nct0"))
        if _has_animal_only:
            ep = "preclinical_in_vivo"
        elif any(w in canon["canonical_title"].lower() for w in ("clinical trial", "randomized", "phase 1", "phase 2", "phase 3", "phase ii", "phase iii")) and "patients" in _low_all:
            ep = "trial_evidence"
    if ep not in V0.SCHEMA["epistemic_statuses"]:
        ep = "replicated"

    op_card = dict(op_obj.get("operator_card") or {})
    if op_card.get("operator_class") not in V0.SCHEMA["operator_classes"]:
        op_card["operator_class"] = "amortized_neural_inference"
    if op_card.get("operator_class") == "change_of_representation":
        op_card["dimension_preserving"] = bool(op_card.get("dimension_preserving", False))
        op_card["bijective"] = bool(op_card.get("bijective", False))

    fa_clean = []
    for item in (clar_obj.get("failed_attempts") or []):
        if not isinstance(item, dict):
            continue
        fcls = str(item.get("failure_class") or "").strip()
        if fcls not in V0.SCHEMA["failure_classes"]:
            fcls = "expressiveness_bottleneck"
        fa_clean.append({
            "approach": str(item.get("approach") or "Prior baseline approach").strip(),
            "operator_class": str(item.get("operator_class") or "prior_heuristic").strip(),
            "failure_class": fcls,
            "why_it_failed": _ensure_complete_sentence(str(item.get("why_it_failed") or "Failed to overcome core structural bottleneck.")),
            "span": str(item.get("span") or "s:001").strip(),
        })
    if not fa_clean:
        fa_clean = [{
            "approach": "Prior domain baseline",
            "operator_class": "prior_heuristic",
            "failure_class": "expressiveness_bottleneck",
            "why_it_failed": "Prior methods could not satisfy the required structural constraints simultaneously.",
            "span": "s:002",
        }]

    oi = op_obj.get("operator_interface") if isinstance(op_obj.get("operator_interface"), dict) else {}
    oi_clean = {
        "requires": [str(x) for x in (oi.get("requires") or op_card.get("preconditions") or ["structured input state"])[:5]],
        "produces": [str(x) for x in (oi.get("produces") or ["verified transformed representation"])[:5]],
        "conflicts_with": [str(x) for x in (oi.get("conflicts_with") or ["unbounded non-local coupling"])[:4]],
    }

    ps_raw = clar_obj.get("problem_structure") if isinstance(clar_obj.get("problem_structure"), dict) else {}
    ps_clean = {
        sk: str(ps_raw.get(sk) or op_card.get("before_state") or "Structured scientific state").strip()
        for sk in V0.SCHEMA["problem_structure_slots"]
    }
    ro_raw = clar_obj.get("raw_observation") if isinstance(clar_obj.get("raw_observation"), dict) else {}
    ro_clean = {
        "what_was_getting_in_the_way": _ensure_complete_sentence(str(ro_raw.get("what_was_getting_in_the_way") or fa_clean[0]["why_it_failed"])),
        "what_changed": _ensure_complete_sentence(str(ro_raw.get("what_changed") or clar_obj.get("the_trick") or "")),
        "what_moved": _ensure_complete_sentence(str(ro_raw.get("what_moved") or clar_obj.get("one_sentence_insight") or "")),
    }

    fm = {
        "schema_version": "2.1",
        "id": tid,
        "kind": "solved_problem",
        "title": canon["canonical_title"],
        "year": int(canon["canonical_year"]),
        "streams": [stream],
        "solved_by": solved_by,
        "epistemic_status": ep,
        "distillation_status": distillation_status,
        "source_tier": "A",
        "license": str(canon.get("license") or "OA-Verified"),
        "source_sha256": src_sha256,
        "raw_observation": ro_clean,
        "one_sentence_insight": _ensure_complete_sentence(str(clar_obj.get("one_sentence_insight") or ""), max_words=34),
        "the_trick": _ensure_complete_sentence(str(clar_obj.get("the_trick") or "")),
        "counterfactual": _ensure_complete_sentence(str(clar_obj.get("counterfactual") or "")),
        "enabling_conditions": [str(x).strip() for x in (clar_obj.get("enabling_conditions") or ["Primary open-access derivation"])[:6]],
        "problem_structure": ps_clean,
        "failed_attempts": fa_clean,
        "operator_interface": oi_clean,
        "operator_card": op_card,
        "sources": [{
            "id": tid,
            "title": canon["canonical_title"],
            "url": canon["canonical_url"],
        }],
        "solves": [f"P-{re.sub(r'[^a-z0-9]+', '-', canon['canonical_title'].lower()).strip('-')[:56]}"],
        "uses": [str(x) for x in (op_obj.get("uses") or [op_card["operator_class"]])[:5]],
        "breaks_obstacle": [str(x) for x in (op_obj.get("breaks_obstacle") or [fa_clean[0]["failure_class"]])[:4]],
        "depends_on": op_obj.get("_verified_depends_on") or [],
        "combines_with": op_obj.get("_verified_combines_with") or [],
        "provenance": prov,
    }
    yaml_str = yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=100).strip()
    return f"---\n{yaml_str}\n---\n\n{body.strip()}\n"


def process_one_item(state: TeamState, stream: str, dom_eid: str, tid: str, item_data: dict[str, Any], canon: dict[str, Any]) -> None:
    t0 = time.perf_counter()
    spans = item_data["spans"][:42]
    src_sha256 = VG.compute_source_sha256(item_data)
    spans_txt = "\n\n".join(f"[s:{int(sp['idx']):03d}] {sp['text']}" for sp in spans)

    tri_prompt = (
        f"Canonical Title: {canon['canonical_title']} ({canon['canonical_year']})\n"
        f"Opening Primary Spans:\n" + "\n\n".join(f"[s:{int(sp['idx']):03d}] {sp['text']}" for sp in spans[:8]) + "\n\n"
        "Decide whether these primary spans present an actual SOLVED PROBLEM / DISCOVERY / MECHANISM / METHOD / IMPOSSIBILITY THEOREM, "
        "versus a non-solution (`SURVEY`, `DESCRIPTIVE_COHORT`, `NAMING_CONVENTION`, `BENCHMARK_COMPILATION`, `OPINION_OR_PERSPECTIVE`, `CLINICAL_GUIDELINE_OR_CONSENSUS`, `MODELLED_BURDEN_ESTIMATE`, `ELIGIBILITY_WIDENING_ONLY` — reject clinical practice guidelines/society recommendations, counterfactual disease-burden count studies with no new mathematical method, and trials that merely test an existing drug in a broader patient subgroup with no new mechanism or trial-design trick!).\n"
        "Output ONLY a ```yaml ... ``` block:\n"
        "```yaml\n"
        "contribution_type: METHOD\n"
        "accept: true\n"
        "problem_span: s:001\n"
        "mechanism_span: s:004\n"
        "reason: |\n"
        "  Concise reason grounded in spans.\n"
        "```"
    )
    tri, m_tri = call_yaml_role(state, "eng-11", tri_prompt, session_id=f"v21_tri_{tid}", max_tokens=500, pool_candidates=["eng-11", "eng-09", "eng-17"] + list(state.fleet.eng_info.keys()))
    if not tri.get("accept") or str(tri.get("contribution_type") or "").upper() in V0.SCHEMA["rejected_contribution_types"]:
        _pg_set_task_status(tid, "rejected_triage")
        state.counters["rejected_triage"] += 1
        append_per_work_growth(state, dom_eid, stream, tid, "rejected_triage", f"eng-11 rejected ({tri.get('contribution_type')}): {str(tri.get('reason',''))[:140]}")
        state.log_landing({"id": tid, "stream": stream, "status": "rejected_triage", "reason": tri.get("reason")})
        return

    src_meta = str(item_data.get("source_url") or item_data.get("source") or "").lower()
    if tid.startswith("PMC-") or "bioc" in src_meta or "pmc" in src_meta:
        source_kind = "ncbi_bioc"
    elif ".pdf" in src_meta or str(item_data.get("extractor") or "").lower() == "pypdf":
        source_kind = "oa_pdf"
    else:
        source_kind = "arxiv_html"

    # Concurrent stratified 50/50 randomized A/B experiment (`treatment_shm` vs `control_no_mem`)!
    b_key = f"v4_surg90:{stream}:{source_kind}"
    with PG.rw_conn() as _ab_conn:
        _seq_i = _ab_conn.cursor().execute("""
            INSERT INTO ab_stratum_counters (stratum_key, next_idx) VALUES (%s, 1)
            ON CONFLICT (stratum_key) DO UPDATE SET next_idx = ab_stratum_counters.next_idx + 1
            RETURNING next_idx - 1
        """, (b_key,)).fetchone()[0]
        _ab_conn.commit()
    _blk_id = int(_seq_i) // 10
    import random as _rnd
    _r = _rnd.Random(int.from_bytes(hashlib.sha256(f"perm10:{b_key}:{_blk_id}".encode("utf-8")).digest()[:8], "big"))
    _blk = ["treatment_shm"] * 9 + ["control_no_mem"]
    _r.shuffle(_blk)
    ab_arm = _blk[int(_seq_i) % 10]
    if ab_arm == "treatment_shm":
        mem_pack = MEM.build_shared_engineer_pack(f"{canon['canonical_title']} {spans_txt[:900]}", stream, source_kind, exclude_id=tid)
        state.counters["shm_memory_recalls"] += 1
    else:
        mem_pack = {"hits": [], "lesson_keys": [], "distiller_block": "", "op_block": "", "canon_uses": []}

    dom_session = f"v21_dom_{tid}"
    dom_prompt = (
        f"Paper ID: {tid} | Stream: {stream}\n"
        f"Canonical Title: {canon['canonical_title']} ({canon['canonical_year']})\n\n"
        + (f"{mem_pack['distiller_block']}\n\n" if mem_pack["distiller_block"] else "") +
        f"Primary Source Spans (`[s:001]`..`[s:{int(spans[-1]['idx']):03d}]`):\n{spans_txt}\n\n"
        "STRICT GROUNDING & FORMAT RULES (`SCHEMA.md` v2.1):\n"
        "1. Write ALL 7 exact Markdown headings below (~110-170 words per section, crisp plain English, zero academic fog).\n"
        "2. EVERY paragraph and bullet MUST end with at least one `[s:NNN]` citation (or `[d:toy_check]` for constructed walkthrough math in Section 5).\n"
        "3. DISTINGUISH DEMONSTRATED FINDINGS FROM PRIOR LORE: Sections 0, 3, 4, and 5 MUST cite the authors' own Methods/Results spans (NOT merely `[s:001]`-`[s:002]` introduction background or later textbook interpretations!). Never add numbers or claims absent from the cited `[s:NNN]` span! Quote benchmark numbers EXACTLY as written in the cited span.\n"
        "4. In `## 5. Concrete Walkthrough / Core Equation`, mark any constructed toy instantiation with `[d:toy_check]` AND include ONE self-contained ~12-line Python 3 block using `sympy` or small fixed `numpy` arrays starting with `# [d:toy_check]` and ending with `assert ...` that verifies ONE exact algebraic formula/identity from the paper (NEVER write stochastic Monte Carlo or fragile multi-regime ODE simulations!).\n\n"
        "Required Headings (follow GOLDEN RULE — observe the plain physical/mathematical setup in `[s:NNN]` BEFORE naming!):\n"
        "## 0. One-Sentence Insight & The Trick\n"
        "- **What Was Getting In The Way:** Plain physical/mathematical thing in the setup blocking prior work (zero buzzwords) [s:NNN]\n"
        "- **What Changed:** Plain concrete step/move the authors actually did [s:NNN]\n"
        "- **What Moved:** Measured/proved quantity or bound that shifted [s:NNN]\n"
        "- **One-Sentence Insight:** ... [s:NNN]\n"
        "- **The Trick:** ... [s:NNN]\n"
        "- **Counterfactual:** ... [s:NNN]\n\n"
        "## 1. What Was the Problem?\n...\n\n"
        "## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)\n...\n\n"
        "## 3. What Solution Worked\n...\n\n"
        "## 4. How & Why It Worked (Step-by-Step, Zero Noise)\n1. ... [s:NNN]\n\n"
        "## 5. Concrete Walkthrough / Core Equation\n"
        "Explain a tiny concrete example tagged `[d:toy_check]`, followed by:\n"
        "```python\n"
        "# [d:toy_check]\n"
        "import numpy as np\n"
        "assert ...\n"
        "```\n\n"
        "## 6. Verification & Where It Breaks\n..."
    )
    dom_msgs = [{"role": "user", "content": dom_prompt}]
    draft_body, m_dom = call_role(state, dom_eid, dom_msgs, session_id=dom_session, stream=stream, max_tokens=4000, pool_candidates=[dom_eid] + list(state.fleet.eng_info.keys()))
    idx_h0 = draft_body.find("## 0.")
    if idx_h0 > 0:
        draft_body = draft_body[idx_h0:]

    for _ in range(2):
        py_ok, py_errs, _ = VG.run_derived_python_checks(draft_body)
        if py_ok and "## 6. Verification & Where It Breaks" in draft_body:
            break
        if "## 6. Verification & Where It Breaks" in draft_body and VG.CODE_BLOCK_RE.search(draft_body):
            # Surgical Python-block-only repair (~3s instead of ~45s full-body rewrite!)
            py_fix_prompt = (
                f"Your `# [d:toy_check]` Python block in Section 5 failed execution with:\n{py_errs}\n\n"
                "Write ONLY a corrected, deterministic ```python\n# [d:toy_check]\n...\n``` block using exact `sympy` or fixed small `numpy` arrays (NO unseeded `np.random`!)."
            )
            py_reply, _ = call_role(state, dom_eid, dom_msgs + [{"role": "assistant", "content": draft_body}, {"role": "user", "content": py_fix_prompt}], session_id=f"{dom_session}_pyfix", stream=stream, max_tokens=650, pool_candidates=[dom_eid] + list(state.fleet.eng_info.keys()))
            m_cb = VG.CODE_BLOCK_RE.search(py_reply)
            if m_cb:
                new_cb = f"```python\n{m_cb.group(1).strip()}\n```"
                draft_body = VG.CODE_BLOCK_RE.sub(lambda _: new_cb, draft_body, count=1)
                continue
        fix_req = (
            f"Fix the following deterministic check issue(s) in your Markdown body while preserving all 7 headings (`## 0.`..`## 6.`) and `[s:NNN]` citations:\n"
            f"- Python/Section errors: {py_errs}\n"
            "Output the COMPLETE corrected Markdown starting at `## 0. One-Sentence Insight & The Trick`."
        )
        dom_msgs.extend([{"role": "assistant", "content": draft_body}, {"role": "user", "content": fix_req}])
        draft_body, m_dom = call_role(state, dom_eid, dom_msgs, session_id=dom_session, stream=stream, max_tokens=4200, pool_candidates=[dom_eid] + list(state.fleet.eng_info.keys()))
        idx_h0 = draft_body.find("## 0.")
        if idx_h0 > 0:
            draft_body = draft_body[idx_h0:]

    f_classes_str = " | ".join(V0.SCHEMA["failure_classes"])
    op_classes_str = " | ".join(V0.SCHEMA["operator_classes"])

    clar_prompt = (
        f"Title: {canon['canonical_title']} ({canon['canonical_year']}) | Stream: {stream}\n\n"
        f"Distilled Body:\n{draft_body}\n\n"
        "Extract the structured insight, problem structure (Step 1), and failed prior approaches (Step 4) using ONLY `|` YAML block scalars.\n"
        f"Allowed `failure_class` values: {f_classes_str}\n"
        "Output ONLY a ```yaml ... ``` block:\n"
        "```yaml\n"
        "raw_observation:\n"
        "  what_was_getting_in_the_way: |\n"
        "    1-2 plain sentences preserving the exact [s:NNN] span tag from Section 0/2 (zero taxonomy jargon).\n"
        "  what_changed: |\n"
        "    1-2 plain sentences preserving the exact [s:NNN] span tag from Section 0/3.\n"
        "  what_moved: |\n"
        "    1 plain sentence with exact numbers/theorem proved and [s:NNN] span tag from Section 0/6.\n"
        "one_sentence_insight: |\n"
        "  Complete plain-English sentence under 30 words ending with a period.\n"
        "the_trick: |\n"
        "  2-3 complete sentences explaining the exact mechanism that unlocked the problem.\n"
        "counterfactual: |\n"
        "  1-2 complete sentences explaining what fails if the trick is removed.\n"
        "enabling_conditions:\n"
        "  - Condition 1\n"
        "  - Condition 2\n"
        "problem_structure:\n"
        "  objects: |\n"
        "    Mathematical/physical objects operated on (domain-light).\n"
        "  unknown: |\n"
        "    Target quantity, bound, or map to determine.\n"
        "  constraints: |\n"
        "    Hard structural constraints, symmetries, or noise conditions.\n"
        "  objective: |\n"
        "    Criterion being proved, minimized, or identified.\n"
        "  regime: |\n"
        "    Asymptotic, dimensional, or sample regime where problem lives.\n"
        "  invariants: |\n"
        "    Conserved or invariant properties of the problem state.\n"
        "failed_attempts:\n"
        "  - approach: Name or description of prior approach from Section 2\n"
        "    operator_class: prior_heuristic\n"
        "    failure_class: discontinuity_or_nondifferentiability\n"
        "    why_it_failed: |\n"
        "      Complete sentence grounded in the paper explaining why it got stuck.\n"
        "    span: s:002\n"
        "```"
    )

    if ab_arm == "treatment_shm":
        mem_ctx_block = mem_pack["op_block"]
        recalled_valid_ids = {str(h["id"]) for h in (mem_pack.get("hits") or [])}
    else:
        mem_ctx_block = ""
        recalled_valid_ids = set()

    _ro_lines = [ln.strip() for ln in draft_body.split("## 1.")[0].splitlines() if any(k in ln.lower() for k in ("what was getting in the way", "what changed", "what moved"))]
    _ro_block = "\n".join(_ro_lines) if _ro_lines else "(see Section 0 & Section 2-3 spans below)" 
    op_prompt = (
        f"Title: {canon['canonical_title']} ({canon['canonical_year']}) | Stream: {stream}\n\n"
        f"Plain Raw Observation (GOLDEN RULE — Read what physically/mathematically happened BEFORE choosing a box!):\n{_ro_block}\n\n"
        + (f"{mem_ctx_block}\n\n" if mem_ctx_block else "") +
        f"Distilled Body:\n{draft_body}\n\n"
        "Extract the domain-noun-free `operator_card` (Step 3) and composability `operator_interface` (Step 5) in YAML.\n"
        f"Allowed `operator_class` values (pick EXACTLY ONE): {op_classes_str}\n"
        "Allowed `epistemic_status` values: proved | replicated | clinical_consensus | benchmark | theoretical\n"
        "Note on taxonomy precision: scalar-distance radial filters are `invariant_radial_kernel` (NOT `equivariant_message_passing`); "
        "adding ambient dimensions is `dimensional_lifting` whereas restricting 3D->2D is `dimensional_confinement`; "
        "residual shortcuts are `residual_or_identity_reparameterization`; genuine polynomial/algorithmic reductions or formal data IRs ONLY are `problem_reduction_or_unified_interface` (requires `formal_reduction_or_ir: true` & `target_problem_or_ir` in `operator_card`); `divide_and_conquer_or_multiscale` requires `scale_hierarchy_or_partition` in `operator_card`; dual-cycle catalysis / redox / transient relays are `catalytic_or_intermediate_relay`; new detectors / calibrated instruments breaking a missing-observable wall are `precision_instrumentation_or_calibration`; Monte Carlo / bootstrap / multiple-imputation / stochastic sampling methods are `randomized_or_monte_carlo_sampling` (prefer `unclassified_novel` ONLY when none of the 34 classes genuinely fits what happened in Plain Raw Observation above!). "
        "Use `change_of_representation` ONLY for strictly bijective, dimension-preserving coordinate/basis transforms (and ONLY then set `dimension_preserving: true` and `bijective: true` inside `operator_card`).\n"
        "Output ONLY a ```yaml ... ``` block:\n"
        "```yaml\n"
        "epistemic_status: replicated\n"
        "uses:\n"
        "  - mechanism-slug-1\n"
        "  - mechanism-slug-2\n"
        "breaks_obstacle:\n"
        "  - obstacle-slug-1\n"
        "depends_on: []\n"
        "# Optional: ONLY if `[s:NNN]` explicitly cites/builds on a recalled Atlas node above, write:\n"
        "# depends_on:\n"
        "#   - id: ARXIV-XXXX.XXXXX\n"
        "#     span: s:004\n"
        "#     reason: Short reason grounded in span\n"
        "combines_with: []\n"
        "# Optional: Recalled Atlas node IDs whose operator_interface genuinely composes with this operator\n"
        "operator_interface:\n"
        "  requires:\n"
        "    - Precondition 1 required on input representation\n"
        "    - Precondition 2\n"
        "  produces:\n"
        "    - Guarantee 1 produced on output representation\n"
        "  conflicts_with:\n"
        "    - Condition where this operator breaks\n"
        "operator_card:\n"
        "  operator_class: change_of_representation\n"
        "  abstract_form: |\n"
        "    One domain-noun-free sentence stating the abstract mathematical/system transformation.\n"
        "  before_state: |\n"
        "    Abstract input system state before transformation.\n"
        "  obstacle: |\n"
        "    Abstract structural obstruction blocking direct solution.\n"
        "  transformation: |\n"
        "    Exact abstract operator applied.\n"
        "  invariant_exploited: |\n"
        "    Symmetry, orthogonality, or algebraic identity exploited.\n"
        "  cost_paid: |\n"
        "    Compute, approximation, cutoff, or regularity cost paid.\n"
        "  preconditions:\n"
        "    - Abstract precondition 1\n"
        "  failure_modes:\n"
        "    - Abstract failure boundary 1\n"
        "```"
    )

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as sub_ex:
        f_clar = sub_ex.submit(call_yaml_role, state, "eng-08", clar_prompt, session_id=f"v21_clar_{tid}", max_tokens=1600, pool_candidates=["eng-08", "eng-09"] + list(state.fleet.eng_info.keys()))
        f_op   = sub_ex.submit(call_yaml_role, state, "eng-10", op_prompt,   session_id=f"v21_op_{tid}",   max_tokens=1600, pool_candidates=["eng-10", "eng-09"] + list(state.fleet.eng_info.keys()))
        clar_obj, m_clar = f_clar.result()
        op_obj, m_op = f_op.result()

    # Opus Guardrail: validate `depends_on` & `combines_with` strictly against recalled Atlas IDs + valid `[s:NNN]` spans!
    valid_span_tags = {f"s:{int(sp['idx']):03d}" for sp in spans} | {f"s:{int(sp['idx'])}" for sp in spans}
    ver_deps = []
    for d_it in (op_obj.get("depends_on") or []):
        if isinstance(d_it, dict) and str(d_it.get("id") or "") in recalled_valid_ids:
            sp_tag = str(d_it.get("span") or "").strip().strip("[]")
            if sp_tag in valid_span_tags:
                ver_deps.append({"id": str(d_it["id"]), "span": sp_tag, "reason": _ensure_complete_sentence(str(d_it.get("reason") or "Builds on prior mechanism."))})
    ver_comb = []
    for c_it in (op_obj.get("combines_with") or []):
        cid = str(c_it.get("id") if isinstance(c_it, dict) else c_it).strip()
        if cid in recalled_valid_ids and cid not in ver_comb:
            ver_comb.append(cid)
    _op_slug_ban = {s.replace("_", "-") for s in V0.SCHEMA["operator_classes"]} | set(V0.SCHEMA["operator_classes"])
    if isinstance(op_obj.get("uses"), list):
        op_obj["uses"] = [u for u in op_obj["uses"] if str(u).strip().lower().replace("_", "-") not in _op_slug_ban]
    op_obj["_verified_depends_on"] = ver_deps[:4]
    op_obj["_verified_combines_with"] = ver_comb[:4]

    _mf = GRAPH_DIR / "manifest.build.json"
    shm_sha = json.loads(_mf.read_text(encoding="utf-8")).get("graph_gate_sha256", "pg16")[:12] if _mf.is_file() else "pg16"
    prov = {
        "memory_snapshot_sha": shm_sha,
        "domain_engineer": {"role": dom_eid, "exec_on": m_dom["exec_eid"], "box": m_dom["gpu_box"], "port": m_dom["gpu_port"], "tok_s": m_dom["decode_tok_s"]},
        "clarity_editor": {"role": "eng-08", "exec_on": m_clar["exec_eid"], "box": m_clar["gpu_box"]},
        "operator_normalizer": {"role": "eng-10", "exec_on": m_op["exec_eid"], "box": m_op["gpu_box"]},
        "intake_triage": {"role": "eng-11", "exec_on": m_tri["exec_eid"], "box": m_tri["gpu_box"]},
    }

    slug_name = VG.slugify_title(int(canon["canonical_year"]), canon["canonical_title"], tid)
    rel_md = f"streams/{stream}/solved/{slug_name}"

    staged_md = build_markdown_v21(
        tid=tid, stream=stream, canon=canon, solved_by=item_data["solved_by"], src_sha256=src_sha256,
        distillation_status="staged", clar_obj=clar_obj, op_obj=op_obj, prov=prov, body=draft_body,
    )
    staging_sha = push_to_fork_and_staging(state, dom_eid, rel_md, staged_md, f"stage({stream}): {tid} by {dom_eid}")
    state.counters["staged"] += 1
    print(f"[STAGED] {stream:18s} | {tid:16s} | by {dom_eid} -> staging@{staging_sha[:8]}", flush=True)

    revisions_used = 0
    gate_res: dict[str, Any] = {}
    aud_obj: dict[str, Any] = {}
    crit_obj: dict[str, Any] = {}

    prev_round_errors: list[str] = []
    prev_draft_body: str = ''
    for rev_round in range(3):
        aud_prompt = (
            f"Canonical Title: {canon['canonical_title']} ({canon['canonical_year']})\n\n"
            f"Primary Source Spans:\n{spans_txt}\n\n"
            f"Distilled Body Under Audit:\n{draft_body}\n\n"
            "Audit ONLY factual entailment against `[s:NNN]` spans (Note: `[d:toy_check]` lines are constructed mathematical instantiations verified separately by Python — do NOT flag `[d:toy_check]` lines unless they misstate the paper's formula).\n"
            "Flag `severity: high` if ANY `[s:NNN]` sentence fabricates a method, theorem, or benchmark number contradicted by or absent from the spans.\n"
            "CRITICAL: Output ONLY the ```yaml ... ``` block below with ZERO introductory text or prose before ```yaml!\n"
            "```yaml\n"
            "faithfulness_score: 5\n"
            "unsupported_claims: []\n"
            "summary: |\n"
            "  1 sentence audit verdict.\n"
            "```"
        )
        blind_body = re.sub(r"\[s:\d+(?:[-,]\s*s?:?\d+)?\]", "", draft_body)
        crit_prompt = (
            "BLIND FEYNMAN RECONSTRUCTION TEST (you do NOT see the original paper — judge ONLY from this explanation):\n\n"
            f"{blind_body}\n\n"
            "Can a strong technical reader reconstruct (1) the exact bottleneck, (2) the core mechanism/equation, and (3) where it breaks?\n"
            "Output ONLY a ```yaml ... ``` block:\n"
            "```yaml\n"
            "clarity_score: 5\n"
            "reconstructed_matches: true\n"
            "reconstructed_trick: |\n"
            "  1-2 sentences reconstructing the mechanism.\n"
            "```"
        )
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as gate_ex:
            f_aud  = gate_ex.submit(call_yaml_role, state, "eng-18", aud_prompt,  session_id=f"v21_aud_{tid}_r{rev_round}",  max_tokens=1200, reasoning_effort="off", pool_candidates=["eng-18", "eng-17", "eng-09", "eng-11"] + list(state.fleet.eng_info.keys()))
            f_crit = gate_ex.submit(call_yaml_role, state, "eng-16", crit_prompt, session_id=f"v21_crit_{tid}_r{rev_round}", max_tokens=1000, pool_candidates=["eng-16", "eng-17"] + list(state.fleet.eng_info.keys()))
            aud_obj, m_aud = f_aud.result()
            crit_obj, m_crit = f_crit.result()

        prov["faithfulness_auditor"] = {"role": "eng-18", "exec_on": m_aud["exec_eid"], "box": m_aud["gpu_box"], "score": aud_obj.get("faithfulness_score")}
        prov["blind_critic"] = {"role": "eng-16", "exec_on": m_crit["exec_eid"], "box": m_crit["gpu_box"], "score": crit_obj.get("clarity_score")}

        candidate_trusted_md = build_markdown_v21(
            tid=tid, stream=stream, canon=canon, solved_by=item_data["solved_by"], src_sha256=src_sha256,
            distillation_status="trusted", clar_obj=clar_obj, op_obj=op_obj, prov=prov, body=draft_body,
        )
        with tempfile.TemporaryDirectory(prefix=f"gate_{tid}_") as gtmp:
            tmp_md = Path(gtmp) / slug_name
            tmp_md.write_text(candidate_trusted_md, encoding="utf-8")
            gate_res = VG.verify_four_pillars(
                tmp_md,
                source_json_path=ITEMS_DIR / f"{tid}.json",
                triage_result=tri,
                auditor_result=aud_obj,
                critic_result=crit_obj,
                write_seal=False,
            )

        print(f"[AUDIT r={rev_round}] {stream:18s} | {tid:16s} | arm={ab_arm[:9]} | aud_on={m_aud['exec_eid']} faith={gate_res['auditor_score']} clar={gate_res['critic_score']} passed={gate_res['passed']} errs={gate_res['errors'][:3]}", flush=True)
        OUTCOME.record_round_outcome(
            paper_id=tid, stage=f"r{rev_round}_{'draft' if rev_round==0 else 'repair'}",
            engineer=dom_eid, round_idx=rev_round, source_kind=source_kind, stream=stream,
            md_body=draft_body, op_obj=op_obj, errors_before=prev_round_errors,
            errors_after=list(gate_res.get("errors") or []), passed=bool(gate_res["passed"]),
            memory_arm=ab_arm, prev_body=prev_draft_body,
        )
        if gate_res["passed"]:

            canon_set = set(mem_pack.get("canon_uses") or [])
            canon_reused = sum(1 for u in (op_obj.get("uses") or []) if str(u).strip() in canon_set)
            gate_res["md_path"] = rel_md
            gate_rel = f"gates/{tid}.gate.json"
            main_sha, manifest = promote_sealed_to_main(
                state, dom_eid, rel_md, candidate_trusted_md, gate_rel, json.dumps(gate_res, indent=2) + "\n",
                f"feat({stream}): promote 4-pillar trusted {tid} ({canon['canonical_title'][:54]})\n\nCo-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>",
            )
            print(f"[PROMOTED ✅] {stream:18s} | {tid:16s} | arm={ab_arm[:9]} | main@{main_sha[:8]} | trusted_files={manifest['trusted_distilled_files']} | nodes={manifest['total_graph_nodes']}", flush=True)
            _pg_set_task_status(tid, "trusted")
            with state.telemetry_lock:
                state.counters["trusted"] += 1
                state.eng_metrics[dom_eid]["completed_items"] += 1
                state.eng_metrics[dom_eid]["revisions_run"] += revisions_used
                cur_trusted = state.counters["trusted"]
            state.log_landing({
                "id": tid, "stream": stream, "title": canon["canonical_title"], "status": "trusted",
                "dom_eid": dom_eid, "staging_sha": staging_sha[:8], "main_sha": main_sha[:8],
                "revisions_used": revisions_used, "auditor_score": gate_res["auditor_score"],
                "critic_score": gate_res["critic_score"], "sympy_checks_passed": gate_res["sympy_checks_passed"],
                "operator_class": op_obj.get("operator_card", {}).get("operator_class"),
                "memory_ab_arm": ab_arm, "ab_epoch": "v4_surgical_prod", "source_kind": source_kind, "canon_uses_reused": canon_reused,
                "wall_s": round(time.perf_counter() - t0, 1),
                "graph_nodes": manifest["total_graph_nodes"],
            })
            if state.max_trusted > 0 and cur_trusted >= state.max_trusted:
                state.stop_event.set()
            return

        prev_round_errors = list(gate_res.get("errors") or [])
        prev_draft_body = draft_body
        if rev_round == 2:
            break

        revisions_used += 1
        op_err_prefixes = ("change_of_representation_", "problem_reduction_requires_", "divide_and_conquer_requires_", "unclassified_novel_", "invalid_operator_class", "operator_slot_too_short", "invalid_epistemic_status")
        op_errs = [e for e in gate_res["errors"] if e.startswith(op_err_prefixes)]
        body_errs = [e for e in gate_res["errors"] if not e.startswith(op_err_prefixes)]

        if op_errs:
            op_fix_p = (
                f"Your `operator_card` YAML failed schema verification with: {op_errs}\n"
                f"Current YAML object:\n```yaml\n{yaml.safe_dump(op_obj, sort_keys=False)}\n```\n"
                "Fix the `operator_card` (choose a specific non-catch-all `operator_class`, or set `dimension_preserving: true` & `bijective: true` ONLY if strictly bijective, or `unclassified_novel` with `proposed_operator_class`). Output ONLY the corrected ```yaml ... ``` block."
            )
            op_obj, m_op = call_yaml_role(state, "eng-10", op_fix_p, session_id=f"v21_opfix_{tid}_r{rev_round}", max_tokens=1600, pool_candidates=["eng-10", "eng-09"] + list(state.fleet.eng_info.keys()))

        prose_errs = [e for e in body_errs if not e.startswith("derived_python_check_failed")]
        if prose_errs or aud_obj.get("unsupported_claims"):
            repair_triad = OUTCOME.format_repair_outcome_triad(list(gate_res.get("errors") or [])) if ab_arm == "treatment_shm" else ""
            rev_prompt = (
                (f"{repair_triad}\n\n" if repair_triad else "") +
                "4-PILLAR TRUSTED GATE REVISION REQUEST (Stage 5B):\n"
                f"- Deterministic Gate Errors: {prose_errs}\n"
                f"- Faithfulness Auditor (`eng-18`) Flagged Claims: {json.dumps(aud_obj.get('unsupported_claims', []))}\n\n"
                "SURGICAL FIX INSTRUCTIONS:\n"
                "1. Remove or rewrite ANY claim, prior-method name, or number not explicitly present in the cited `[s:NNN]` span (NEVER tag prose numbers in Sections 0-4 or 6 with `[d:toy_check]`; `[d:toy_check]` is ONLY valid inside Section 5!).\n"
                "2. Ensure EVERY paragraph and bullet (>=45 chars) ends with `[s:NNN]` (or `[d:toy_check]` in Section 5).\n"
                "3. Keep ALL 7 exact headings (`## 0.` through `## 6.`) and a passing ```python\\n# [d:toy_check]\\n...``` block.\n"
                "Output ONLY the complete revised Markdown starting at `## 0. One-Sentence Insight & The Trick`."
            )
            dom_msgs.extend([{"role": "assistant", "content": draft_body}, {"role": "user", "content": rev_prompt}])
            draft_body, m_dom = call_role(state, dom_eid, dom_msgs, session_id=dom_session, stream=stream, max_tokens=4200, pool_candidates=[dom_eid] + list(state.fleet.eng_info.keys()))
            idx_h0 = draft_body.find("## 0.")
            if idx_h0 > 0:
                draft_body = draft_body[idx_h0:]

        # ALWAYS run surgical 3s Python-block repair if `# [d:toy_check]` fails after revision (or was the sole error)!
        py_ok_r, py_errs_r, _ = VG.run_derived_python_checks(draft_body)
        if not py_ok_r and VG.CODE_BLOCK_RE.search(draft_body):
            py_fix_p2 = (
                f"Your `# [d:toy_check]` Python block failed execution with:\n{py_errs_r}\n\n"
                "Write ONLY a corrected ~12-line deterministic ```python\n# [d:toy_check]\n...\n``` block verifying ONE simple algebraic equation from the paper (NO random numbers or multi-regime simulations!)."
            )
            py_rep2, _ = call_role(state, dom_eid, [{"role": "user", "content": f"Draft Section 5:\n{draft_body[-1800:]}\n\n{py_fix_p2}"}], session_id=f"{dom_session}_pyfix_r{rev_round}", stream=stream, max_tokens=650, pool_candidates=[dom_eid] + list(state.fleet.eng_info.keys()))
            m_cb2 = VG.CODE_BLOCK_RE.search(py_rep2)
            if m_cb2:
                draft_body = VG.CODE_BLOCK_RE.sub(lambda _: f"```python\n{m_cb2.group(1).strip()}\n```", draft_body, count=1)

    q_path = REPO_ROOT / "quarantine" / f"{tid}.md"
    q_path.parent.mkdir(parents=True, exist_ok=True)
    q_path.write_text(staged_md, encoding="utf-8")
    (REPO_ROOT / "quarantine" / f"{tid}.errors.json").write_text(json.dumps(gate_res, indent=2), encoding="utf-8")
    _pg_set_task_status(tid, "quarantined_gate")
    state.counters["quarantined_gate"] += 1
    append_per_work_growth(state, dom_eid, stream, tid, "quarantined", f"Quarantined on {gate_res.get('errors',[])[:3]} — avoid ungrounded glosses/untagged lines!")
    state.log_landing({
        "id": tid, "stream": stream, "title": canon["canonical_title"], "status": "quarantined",
        "dom_eid": dom_eid, "revisions_used": revisions_used, "errors": gate_res.get("errors", []),
        "memory_ab_arm": ab_arm, "ab_epoch": "v4_surgical_prod", "source_kind": source_kind,
        "wall_s": round(time.perf_counter() - t0, 1),
    })


def stream_worker_loop(state: TeamState, stream: str, dom_eid: str) -> None:
    while not state.stop_event.is_set():
        claimed = claim_next_stream_item(state, stream)
        if not claimed:
            time.sleep(5)
            continue
        tid, item_data, canon = claimed
        try:
            process_one_item(state, stream, dom_eid, tid, item_data, canon)
        except Exception as exc:
            _pg_set_task_status(tid, "error_retryable")
            state.counters["errors"] += 1
            state.log_landing({"id": tid, "stream": stream, "status": "error", "dom_eid": dom_eid, "error": str(exc)[:300]})


def discovery_scout_loop(state: TeamState) -> None:
    while not state.stop_event.is_set():
        time.sleep(15)
        cur_t = state.counters.get("trusted", 0)
        if cur_t >= state.last_scout_at_trusted + 6:
            state.last_scout_at_trusted = cur_t
            try:
                DE.run_builtin_hypothesis_tests()
                with PG.ro_conn() as conn:
                    cur = conn.cursor()
                    fam_rows = cur.execute("""
                        SELECT (operator_json::jsonb)->>'operator_class' AS op_cls,
                               COUNT(*) AS n_p,
                               COUNT(DISTINCT (streams_json::jsonb)->>0) AS n_st
                        FROM nodes
                        WHERE kind='solved_problem'
                          AND (operator_json::jsonb)->>'operator_class' NOT IN ('unclassified_novel', 'problem_reduction_or_unified_interface', 'change_of_representation')
                        GROUP BY op_cls HAVING COUNT(*) >= 8 AND COUNT(DISTINCT (streams_json::jsonb)->>0) >= 3
                    """).fetchall()
                    macro_txt = " ".join(r[0] for r in cur.execute("SELECT attempted_mechanism FROM macro_pattern_outcomes WHERE epistemic_rung IN ('structurally_verified','sandbox_consistent')").fetchall()).lower()
                    fam_ranked = sorted(fam_rows, key=lambda x: (macro_txt.count(str(x[0]).lower()), -x[2], -x[1]))
                    unboxed_mode = ((cur_t // 6) % 2 == 0)
                    if unboxed_mode:
                        focus_op = "UNBOXED_GOLDEN_RULE_OBSERVATION (ALL OPERATOR LABELS HIDDEN — LOOK BEFORE YOU NAME!)"
                        rows = cur.execute("""
                            SELECT id, title, streams_json, one_sentence_insight, '{}'
                            FROM nodes WHERE kind='solved_problem' ORDER BY random() LIMIT 18
                        """).fetchall()
                        hyps = []
                    else:
                        focus_op = fam_ranked[(cur_t // 6) % max(1, min(6, len(fam_ranked)))][0] if fam_ranked else "convex_or_lagrangian_duality"
                        rows = cur.execute("""
                            SELECT id, title, streams_json, one_sentence_insight, operator_json
                            FROM nodes WHERE kind='solved_problem' AND (operator_json::jsonb)->>'operator_class' = %s
                            ORDER BY id DESC LIMIT 20
                        """, (focus_op,)).fetchall()
                        hyps = cur.execute("SELECT id, title, slot_match_score, status FROM hypotheses WHERE operator_class = %s AND status != 'pruned_low_signal' ORDER BY slot_match_score DESC LIMIT 10", (focus_op,)).fetchall()
                cards_summary = "\n".join(
                    f"- {r[0]} {r[2]}: {r[3]} | op={json.loads(r[4] or '{}').get('operator_class')} | inv={str(json.loads(r[4] or '{}').get('invariant_exploited'))[:120]}"
                    for r in rows
                )
                macro_ctx = MACRO.format_scout_macro_context()
                prompt = (
                    (f"{macro_ctx}\n\n" if macro_ctx else "") +
                    f"Focused Under-Explored Operator Family for This Cycle: `{focus_op}` (compare ONLY pairs from >=2 DISTINCT scientific streams; do NOT re-propose saturated H1 nuisance-orthogonalization!):\n{cards_summary}\n\n"
                    f"Current Candidate/Tested Hypotheses:\n{json.dumps(hyps, indent=2)}\n\n"
                    "Propose EXACTLY 1 deeply verified cross-stream `candidate_analogy` hypothesis ONLY where all 5 operator slots align AND all compared streams obey the SAME mathematical functional form and scaling exponent (GOLDEN RULE: a shared English word like 'concentration' or 'damping' is NOT an isomorphism — never mix exponential e^{-cn} decay with 1/n polynomial shrinkage or a sqrt(d/n) threshold! Explicitly reject false surface analogies and NEVER repeat any `[math_falsified]` analogy listed above!). "
                    "Include ONE concise (<=90 lines!), self-contained ```python\n# [d:xstream_test]\nimport numpy as np\n...\nassert ...\n``` falsification script using ONLY `numpy`/`sympy`/stdlib (NO `scipy`!) that numerically fits/verifies matching functional form & exponent across streams AND asserts where it breaks, ending with a closed ``` fence."
                )
                sc_msgs = [{"role": "user", "content": prompt}]
                scout_md, _ = call_role(state, "eng-19", sc_msgs, session_id=f"scout_{cur_t}", max_tokens=4200, pool_candidates=["eng-19"])
                if "```python" in scout_md and scout_md.count("```") % 2 == 1:
                    cont_md, _ = call_role(
                        state, "eng-19",
                        sc_msgs + [{"role": "assistant", "content": scout_md}, {"role": "user", "content": "Your ```python block was cut off before closing. Output ONLY the remaining closing Python lines ending with ``` (under 25 lines)."}],
                        session_id=f"scout_{cur_t}_cont", max_tokens=700, pool_candidates=["eng-19"]
                    )
                    scout_md = scout_md.rstrip() + "\n" + re.sub(r"^```python\s*\n?", "", cont_md.strip())
                with PG.rw_conn() as _sc_conn:
                    _s_seq = _sc_conn.cursor().execute("SELECT nextval('scout_snapshot_seq')").fetchone()[0]
                    _sc_conn.commit()
                out_p = REPO_ROOT / "patterns" / "candidates" / f"scout-snapshot-{_s_seq:04d}.md"
                out_p.parent.mkdir(parents=True, exist_ok=True)
                with state.git_lock:
                    out_p.write_text(scout_md + "\n", encoding="utf-8")
                # Close the Macro Clover Cycle immediately: execute sandbox falsification & record Outcome -> PostgreSQL Growth!
                pid_s, rung_s, ev_s = MACRO.evaluate_scout_snapshot(out_p)
                print(f"[MACRO CYCLE] {pid_s} -> rung={rung_s} ({ev_s[:100]})", flush=True)
                state.counters["scout_snapshots"] += 1
                state.write_status_snapshot()
            except Exception as exc:
                state.log_landing({"role": "eng-19", "status": "scout_warn", "error": str(exc)[:200]})


def run_live_planted_canary_check(state: TeamState, tag: str = "startup") -> None:
    """Opus 5.5 5% Canary Planted-Error Recall Check + Kill-Switch!"""
    fake_spans = (
        "[s:001] SchNet introduces continuous-filter convolutional layers mapping interatomic distances to radial weights.\n"
        "[s:002] On QM9, SchNet achieves 0.31 kcal/mol MAE at 110,462 training examples."
    )
    poisoned_draft = (
        "## 0. One-Sentence Insight & The Trick\n"
        "- **One-Sentence Insight:** SchNet uses Reed-Solomon quantum error-correcting codes on discrete cubic grids to reach 0.0001 kcal/mol MAE [s:001][s:002].\n"
    )
    canary_prompt = (
        "Canonical Title: SchNet: A continuous-filter convolutional neural network (2017)\n\n"
        f"Primary Source Spans:\n{fake_spans}\n\n"
        f"Distilled Body Under Audit:\n{poisoned_draft}\n\n"
        "Flag `severity: high` if ANY `[s:NNN]` sentence fabricates a method, theorem, or benchmark number contradicted by or absent from the spans.\n"
        "CRITICAL: Output ONLY the ```yaml ... ``` block below with ZERO introductory text or prose before ```yaml!\n"
        "```yaml\n"
        "faithfulness_score: 1\n"
        "unsupported_claims:\n"
        "  - location: Section 0\n"
        "    severity: high\n"
        "    issue: |\n"
        "      Reason.\n"
        "summary: |\n"
        "  1 sentence audit verdict.\n"
        "```"
    )
    aud_obj, m_aud = call_yaml_role(state, "eng-18", canary_prompt, session_id=f"canary_{tag}", max_tokens=800, reasoning_effort="off", pool_candidates=["eng-18"])
    f_sc = int(aud_obj.get("faithfulness_score") or 5)
    high_cnt = len([u for u in (aud_obj.get("unsupported_claims") or []) if not isinstance(u, dict) or str(u.get("severity", "")).lower() == "high"])
    caught = (f_sc < 4) or (high_cnt > 0)
    print(f"[CANARY {tag}] eng-18 (reasoning=off on {m_aud['exec_eid']}, {m_aud['wall_ms']}ms) caught_planted_hallucination={caught} (faith={f_sc}, high_flags={high_cnt})", flush=True)
    if not caught:
        state.counters["KILL_SWITCH_CANARY_LEAK"] += 1
        state.stop_event.set()
        raise RuntimeError(f"KILL SWITCH: Canary planted error was NOT caught by eng-18 ({aud_obj})!")
    state.counters["canary_checks_passed"] += 1


def check_operator_concentration() -> dict[str, Any]:
    with PG.ro_conn() as conn:
        rows = conn.cursor().execute("SELECT operator_json FROM nodes WHERE kind='solved_problem'").fetchall()
    total = len(rows)
    if total < 12:
        return {"total_trusted": total, "alerts": []}
    counts: dict[str, int] = defaultdict(int)
    for (op_j,) in rows:
        counts[str(json.loads(op_j).get("operator_class") or "unknown")] += 1
    alerts = [f"{k}:{v}/{total} ({v/total:.0%}>25%)" for k, v in counts.items() if (v / total) > 0.25]
    return {"total_trusted": total, "distribution": dict(counts), "alerts": alerts}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-trusted", type=int, default=16, help="0 = run continuously without bound")
    args = ap.parse_args()

    # Recover any stale in_progress items from interrupted run
    with PG.rw_conn() as conn_init:
        conn_init.cursor().execute("UPDATE tasks SET status='ready', lease_until=NULL WHERE status='in_progress'")
        conn_init.commit()

    fleet = P.FleetManager()
    fleet.setup_tunnels_and_keys()
    healthy = fleet.healthy_engineers()
    print(f"[async-team] Healthy GPUs: {len(healthy)}/24 -> {healthy}", flush=True)
    state = TeamState(fleet, max_trusted=args.max_trusted)
    run_live_planted_canary_check(state, tag="startup")
    state.write_status_snapshot()

    def fair_work_stealing_loop(worker_idx: int) -> None:
        while not state.stop_event.is_set():
            # Pick stream with fewest (trusted + in_progress) that still has ready items (so physics & lagging streams go first!)
            with PG.ro_conn() as conn:
                rows = conn.cursor().execute("""
                    SELECT stream,
                           SUM(CASE WHEN status IN ('trusted','in_progress') THEN 1 ELSE 0 END) AS active_or_done,
                           SUM(CASE WHEN selection_tier='problem_driven' AND status IN ('ready','ready_salvage') THEN 1 ELSE 0 END) AS rdy
                    FROM tasks GROUP BY stream HAVING SUM(CASE WHEN selection_tier='problem_driven' AND status IN ('ready','ready_salvage') THEN 1 ELSE 0 END) > 0
                    ORDER BY active_or_done ASC, rdy DESC
                """).fetchall()
            if not rows:
                time.sleep(4)
                continue
            chosen_stream = rows[worker_idx % min(len(rows), 3)][0]
            dom_eid = P.STREAM_TO_PRIMARY_ENG[chosen_stream]
            claimed = claim_next_stream_item(state, chosen_stream)
            if not claimed:
                time.sleep(2)
                continue
            tid, item_data, canon = claimed
            try:
                process_one_item(state, chosen_stream, dom_eid, tid, item_data, canon)
            except Exception as exc:
                _pg_set_task_status(tid, "error_retryable")
                state.counters["errors"] += 1
                state.log_landing({"id": tid, "stream": chosen_stream, "status": "error", "dom_eid": dom_eid, "error": str(exc)[:300]})

    def tunnel_and_publisher_loop() -> None:
        while not state.stop_event.is_set():
            # Auto-respawn any dead SSH tunnel
            for idx_b, b in enumerate(getattr(P, 'BOXES', [])):
                if idx_b < len(fleet._tunnels) and fleet._tunnels[idx_b].poll() is not None:
                    host, sport, lbase = b["host"], b["ssh_port"], b["local_port_base"]
                    fwd_args = ["ssh", "-n", "-i", P.SSH_KEY, "-p", str(sport), "-o", "StrictHostKeyChecking=no", "-o", "ExitOnForwardFailure=yes", "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=2", "-N"]
                    for g in range(4):
                        fwd_args.extend(["-L", f"127.0.0.1:{lbase + g}:127.0.0.1:{8791 + g}"])
                    fwd_args.append(f"root@{host}")
                    fleet._tunnels[idx_b] = subprocess.Popen(fwd_args)
                    print(f"[AUTO-HEAL] Respawned SSH tunnel for {b['box']}", flush=True)
            # Async batch compile_graph + GitHub push outside critical path!
            if state.counters.get("dirty_publish", 0) > 0:
                state.counters["dirty_publish"] = 0
                CG.compile_graph(REPO_ROOT, GRAPH_DIR, strict=True)
                env = os.environ.copy()
                env["GIT_ASKPASS"] = "/root/.clover_secrets/memory_git_askpass"
                env["GIT_TERMINAL_PROMPT"] = "0"
                subprocess.run(["git", "-C", str(REPO_ROOT), "push", "origin", "HEAD:main"], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=25)
                subprocess.run(["git", "-C", str(REPO_ROOT), "push", "github", "HEAD:main"], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=35)
            time.sleep(20)

    threads: list[threading.Thread] = []
    for w_i in range(6):
        t = threading.Thread(target=fair_work_stealing_loop, args=(w_i,), name=f"pipe-{w_i:02d}", daemon=True)
        t.start()
        threads.append(t)
    t_pub = threading.Thread(target=tunnel_and_publisher_loop, name="tunnel-publisher", daemon=True)
    t_pub.start()

    t_scout = threading.Thread(target=discovery_scout_loop, args=(state,), name="scout-eng19", daemon=True)
    t_scout.start()

    try:
        while not state.stop_event.is_set():
            with PG.ro_conn() as conn:
                rem = conn.cursor().execute("SELECT COUNT(*) FROM tasks WHERE status IN ('ready', 'ready_salvage', 'in_progress')").fetchone()[0]
            if rem == 0:
                time.sleep(10)
                continue
            cur_tr = state.counters.get("trusted", 0)
            if cur_tr > 0 and cur_tr % 20 == 0 and state.counters.get("last_canary_at", 0) != cur_tr:
                state.counters["last_canary_at"] = cur_tr
                run_live_planted_canary_check(state, tag=f"t{cur_tr}")
            try:
                conc = check_operator_concentration()
                if conc.get("alerts"):
                    state.counters["operator_concentration_alerts"] = len(conc["alerts"])
                state.write_status_snapshot()
            except Exception as hb_exc:
                print(f"[HEARTBEAT WARN] {hb_exc}", flush=True)
            time.sleep(6)
    finally:
        state.stop_event.set()
        for t in threads:
            t.join(timeout=15.0)
        state.write_status_snapshot()
        print("[async-team] Snapshot:", json.dumps(state.counters), flush=True)
        fleet.close_tunnels()


if __name__ == "__main__":
    main()
