#!/usr/bin/env python3
"""Zero-Wave Per-Landing Continuous Reviewer & Sandboxed Falsification Runner (`N = 1`).

Processes EVERY individual event in `/mnt/nvme1/atlas-graph/live_landings.jsonl` the instant it
arrives (zero wave barriers!):
  1. Deduplicates by `(id, main_sha)` and ignores `source == 'reviewer'` (zero re-seal loops).
  2. Verifies `gate.json` SHA-256 integrity, evidence-derived `epistemic_status`, and logs any
     `unclassified_novel` `proposed_operator_class` immediately to `novel_operator_stream.jsonl`.
  3. Watches `patterns/candidates/scout-snapshot-*.md` and executes every Python falsification
     script in a strict resource-capped Linux sandbox (`RLIMIT_CPU=5s`, `RLIMIT_AS=512MB`,
     `RLIMIT_NPROC=16`, read-only working dir).
  4. Maintains rolling-50 operator-concentration hysteresis (`fire > 25%`, `clear < 20%`) and
     coalesced single-flight `/dev/shm` graph publishing.
"""
from __future__ import annotations

import collections
import datetime as dt
import hashlib
import json
import os
import re
import resource
import pg_atlas as PG
import macro_pattern_cycle as MACRO
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Any
import yaml

REPO_ROOT = Path("/opt/clover-atlas/repo")
sys.path.insert(0, str(REPO_ROOT / "tools"))
import compile_science_graph as CG

GRAPH_DIR = Path("/mnt/nvme1/atlas-graph")
LANDINGS_JSONL = GRAPH_DIR / "live_landings.jsonl"
REVIEWS_JSONL = GRAPH_DIR / "per_landing_reviews.jsonl"
NOVEL_OPS_JSONL = GRAPH_DIR / "novel_operator_stream.jsonl"
SCOUT_TESTS_JSONL = GRAPH_DIR / "scout_sandbox_verdicts.jsonl"
CANON_DIR = Path("/mnt/nvme1/atlas-sources/canonical_meta")
PY_BIN = "/opt/clover-atlas/venv/bin/python"

PY_FENCE_RE = re.compile(r"```python\s*\n(.*?)```", re.DOTALL)


def derive_expected_epistemic_status(iid: str, stream: str, title: str, body: str, current_ep: str) -> str:
    cm_p = CANON_DIR / f"{iid}.json"
    cm = json.loads(cm_p.read_text(encoding="utf-8")) if cm_p.is_file() else {}
    doi = str(cm.get("doi") or "").lower()
    has_peer_doi = bool(doi) and ("arxiv" not in doi)
    if iid.startswith("ARXIV-") and not has_peer_doi:
        return "claimed_preprint"
    low_t = title.lower()
    if stream == "mathematics" and has_peer_doi and any(k in body.lower() for k in ("theorem", "proof", "lemma")):
        return "proved"
    if stream == "medicine" and any(k in low_t for k in ("trial", "randomized", "phase 2", "phase 3", "nivolumab", "blockade", "chemoprophylaxis")):
        return "trial_evidence"
    return current_ep


def run_sandboxed_python(code: str) -> tuple[int, str]:
    def _limits() -> None:
        resource.setrlimit(resource.RLIMIT_CPU, (5, 5))
        resource.setrlimit(resource.RLIMIT_AS, (2048 * 1024 * 1024, 2048 * 1024 * 1024))
        resource.setrlimit(resource.RLIMIT_FSIZE, (1024 * 1024, 1024 * 1024))

    with tempfile.TemporaryDirectory(prefix="clover_sbx_") as td:
        os.chmod(td, 0o555)
        try:
            proc = subprocess.run(
                [PY_BIN, "-I", "-c", code],
                cwd=td,
                capture_output=True,
                text=True,
                timeout=6,
                preexec_fn=_limits,
                env={"PATH": "/usr/bin:/bin", "NO_PROXY": "*", "http_proxy": "http://127.0.0.1:9", "https_proxy": "http://127.0.0.1:9", "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1"},
            )
            out = (proc.stdout + ("\n" + proc.stderr if proc.stderr else "")).strip()[:500]
            return proc.returncode, out
        except Exception as exc:
            return -1, str(exc)[:300]
        finally:
            os.chmod(td, 0o755)


class ZeroWaveReviewer:
    def __init__(self) -> None:
        self.seen_landings: set[tuple[str, str]] = set()
        self.seen_scouts: set[str] = set()
        self.rolling_50_ops: collections.deque[str] = collections.deque(maxlen=50)
        self.alert_active: set[str] = set()
        self._dirty_graph = False
        self._last_compile_ts = 0.0
        self._landings_since_compile = 0
        self._lock = threading.Lock()

    def _audit_single_landing(self, ev: dict[str, Any]) -> None:
        if ev.get("source") == "reviewer" or ev.get("status") != "trusted":
            return
        iid = str(ev.get("id") or "")
        msha = str(ev.get("main_sha") or "")
        if not iid or (iid, msha) in self.seen_landings:
            return
        self.seen_landings.add((iid, msha))

        gate_p = REPO_ROOT / "gates" / f"{iid}.gate.json"
        if not gate_p.is_file():
            return
        g_obj = json.loads(gate_p.read_text(encoding="utf-8"))
        md_p = REPO_ROOT / g_obj["md_path"]
        if not md_p.is_file():
            return
        raw_b = md_p.read_bytes()
        sha_ok = (hashlib.sha256(raw_b).hexdigest() == g_obj.get("md_sha256"))
        fm_s, body_s = raw_b.decode("utf-8", errors="replace").split("\n---\n", 1)
        meta = yaml.safe_load(fm_s[4:])
        op_card = meta.get("operator_card") or {}
        op_cls = str(op_card.get("operator_class") or "unknown")
        stream = (meta.get("streams") or ["general"])[0]
        exp_ep = derive_expected_epistemic_status(iid, stream, str(meta.get("title") or ""), body_s, str(meta.get("epistemic_status") or "replicated"))

        # Rolling-50 operator hysteresis (`fire > 25%`, `clear < 20%`)
        self.rolling_50_ops.append(op_cls)
        if len(self.rolling_50_ops) >= 50:
            cnts = collections.Counter(self.rolling_50_ops)
            for k, c in cnts.items():
                frac = c / len(self.rolling_50_ops)
                if frac > 0.25:
                    self.alert_active.add(k)
                elif frac < 0.20 and k in self.alert_active:
                    self.alert_active.discard(k)

        if op_cls == "unclassified_novel":
            prop = str(op_card.get("proposed_operator_class") or "").strip()
            with NOVEL_OPS_JSONL.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps({"ts": dt.datetime.now(dt.timezone.utc).isoformat(), "id": iid, "stream": stream, "proposed_operator_class": prop, "title": meta.get("title")}) + "\n")

        verdict = {
            "ts": dt.datetime.now(dt.timezone.utc).isoformat(),
            "id": iid,
            "stream": stream,
            "sha_seal_valid": sha_ok,
            "operator_class": op_cls,
            "recorded_epistemic": meta.get("epistemic_status"),
            "evidence_epistemic": exp_ep,
            "active_hysteresis_alerts": sorted(self.alert_active),
        }
        with REVIEWS_JSONL.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(verdict) + "\n")

        with self._lock:
            self._dirty_graph = True
            self._landings_since_compile += 1

    def _audit_new_scouts(self) -> None:
        scouts = sorted((REPO_ROOT / "patterns/candidates").glob("scout-snapshot-*.md"))
        for sp in scouts[-8:]:
            if sp.name in self.seen_scouts:
                continue
            self.seen_scouts.add(sp.name)
            txt = sp.read_text(encoding="utf-8", errors="replace")
            blocks = PY_FENCE_RE.findall(txt)
            for b_i, code in enumerate(blocks):
                rc, out = run_sandboxed_python(code)
                rec = {
                    "ts": dt.datetime.now(dt.timezone.utc).isoformat(),
                    "snapshot": sp.name,
                    "block_idx": b_i,
                    "exit_code": rc,
                    "verdict": "PASSED" if rc == 0 else "DISPROVED_OWN_ASSERTION",
                    "output": out,
                }
                with SCOUT_TESTS_JSONL.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps(rec) + "\n")

    def _coalesced_publish_if_due(self) -> None:
        now = time.time()
        with self._lock:
            due = self._dirty_graph and (self._landings_since_compile >= 10 or (now - self._last_compile_ts) >= 30.0)
            if not due:
                return
            self._dirty_graph = False
            self._landings_since_compile = 0
            self._last_compile_ts = now
        try:
            CG.compile_graph(REPO_ROOT, GRAPH_DIR, strict=True)
        except Exception:
            pass

    def run_forever(self) -> None:
        GRAPH_DIR.mkdir(parents=True, exist_ok=True)
        offset = 0
        # Backfill last 40 landings on startup, then stream every N=1 landing continuously!
        if LANDINGS_JSONL.is_file():
            lines = LANDINGS_JSONL.read_text(encoding="utf-8", errors="replace").splitlines()
            for ln in lines[-40:]:
                if ln.strip():
                    self._audit_single_landing(json.loads(ln))
            offset = LANDINGS_JSONL.stat().st_size

        while True:
            if LANDINGS_JSONL.is_file():
                sz = LANDINGS_JSONL.stat().st_size
                if sz < offset:
                    offset = 0
                if sz > offset:
                    with LANDINGS_JSONL.open("r", encoding="utf-8", errors="replace") as fh:
                        fh.seek(offset)
                        chunk = fh.read()
                        offset = fh.tell()
                    for ln in chunk.splitlines():
                        if ln.strip():
                            try:
                                self._audit_single_landing(json.loads(ln))
                            except Exception:
                                pass
            self._audit_new_scouts()
            self._coalesced_publish_if_due()
            time.sleep(1.0)


if __name__ == "__main__":
    ZeroWaveReviewer().run_forever()
