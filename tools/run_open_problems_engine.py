#!/usr/bin/env python3
"""
Loop 2: Clover 12-GPU + 32-CPU Open-Standing-Problem Discovery Engine (`eng-12..eng-23`).
Coupled via PostgreSQL 16 MVCC to Loop 1 (`eng-00..eng-11` Research-Paper Atlas).

Follows Clover's Golden Rule:
  "Look before you name. Don't stand between reality and your observation with an answer already prepared."
  1. Run / load current witness -> observe exact deterministic collision / residual obstruction.
  2. Query PostgreSQL Atlas on the observed obstruction (never pre-baked buzzwords).
  3. Execute bounded CPU solver (`ortools` CP-SAT, `pysat`, `z3`, `sympy`, `numpy`, `g++ -O3`, or `Lean 4.16.0`).
  4. Verify with TWO independent exact deterministic checkers (`Verifier A` + `Verifier B`).
  5. Checkpoint every attempt, witness SHA-256, & structured telemetry to PostgreSQL + `OPEN_PROBLEMS_LEDGER.md`.
"""
from __future__ import annotations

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
from pathlib import Path
from typing import Any
import requests

sys.path.insert(0, "/opt/clover-atlas/repo/tools")
import pg_atlas as PG
import atlas_shm_memory as MEM
import open_problem_verifiers as V

REPO_ROOT = Path("/opt/clover-atlas/repo")
WITNESS_DIR = REPO_ROOT / "open_problems" / "witnesses"
LEDGER_MD = REPO_ROOT / "open_problems" / "OPEN_PROBLEMS_LEDGER.md"
TELEM_JSONL = Path("/mnt/nvme1/atlas-graph/open_problems_telemetry.jsonl")
STATUS_JSON = Path("/mnt/nvme1/atlas-graph/open_problems_status.json")
SSH_KEY = "/opt/clover-atlas/gpu_fleet_ed25519"

OPEN_BOXES = [
    {"box": "BoxD", "host": "151.237.25.16",  "ssh_port": 27101, "base_eng": 12, "local_port_base": 19012},
    {"box": "BoxE", "host": "70.53.222.28",   "ssh_port": 53142, "base_eng": 16, "local_port_base": 19016},
    {"box": "BoxF", "host": "38.34.175.110",  "ssh_port": 13377, "base_eng": 20, "local_port_base": 19020},
]

ARENA_GPUS = {
    "covering_and_codes":     ["eng-12", "eng-13", "eng-14"],
    "matrix_mult_schemes":    ["eng-15", "eng-16", "eng-17"],
    "extremal_combinatorics": ["eng-18", "eng-19", "eng-20"],
    "erdos_lean4":            ["eng-21", "eng-22", "eng-23"],
}
ARENA_TO_STREAM = {
    "covering_and_codes":     "computer-science",
    "matrix_mult_schemes":    "computer-science",
    "extremal_combinatorics": "mathematics",
    "erdos_lean4":            "mathematics",
}
ALL_OPEN_GPUS = [f"eng-{i:02d}" for i in range(12, 24)]

SHA_CODETABLES_28 = "210a51a3338dd1d7"
SHA_CODETABLES_64 = "645a032a9f72f3d6"
SHA_DMGORDON      = "fa20cb804e54da0c"
SHA_FMM_LILLE     = "60d5a1d7e7d5ebd4"
SHA_ERDOS_YAML    = "47fff31c83eee1e0"

SEED_PROBLEMS: list[dict[str, Any]] = [
    # --- ARENA 1: Covering Designs & Linear Error-Correcting Codes ---
    {
        "problem_id": "CAL-BKLC-GF2-15-7", "arena": "covering_and_codes", "gate_stage": "gate1_calibration",
        "title": "Binary Linear Code [15, 7, d]_2 over GF(2) — Maximize Minimum Distance d",
        "source_table": "codetables.de/BKLC (GF(2), n=15, k=7)", "source_sha256": SHA_CODETABLES_28,
        "known_best_bound": 5.0, "target_goal_bound": 5.0, "sense": "max",
        "spec": {"kind": "bklc_gf2", "n": 15, "k": 7},
    },
    {
        "problem_id": "CAL-BKLC-GF2-24-12", "arena": "covering_and_codes", "gate_stage": "gate1_calibration",
        "title": "Binary Linear Code [24, 12, d]_2 over GF(2) — Maximize Minimum Distance d",
        "source_table": "codetables.de/BKLC (GF(2), n=24, k=12)", "source_sha256": SHA_CODETABLES_28,
        "known_best_bound": 8.0, "target_goal_bound": 8.0, "sense": "max",
        "spec": {"kind": "bklc_gf2", "n": 24, "k": 12},
    },
    {
        "problem_id": "CAL-COVER-C-7-3-2", "arena": "covering_and_codes", "gate_stage": "gate1_calibration",
        "title": "Covering Design C(7, 3, 2) — Minimize 3-Subsets Covering All Pairs of 7 Points",
        "source_table": "dmgordon.org/covering-designs C(7,3,2)", "source_sha256": SHA_DMGORDON,
        "known_best_bound": 7.0, "target_goal_bound": 7.0, "sense": "min",
        "spec": {"kind": "covering_design", "v": 7, "k": 3, "t": 2},
    },
    {
        "problem_id": "OPEN-BKLC-GF2-35-10", "arena": "covering_and_codes", "gate_stage": "gate2_open_world_gap",
        "title": "OPEN [35, 10, d]_2 Binary Linear Code (World Record d=12, Open Upper Bound d=13)",
        "source_table": "codetables.de/BKLC?q=2&n=35&k=10 (bounds: 12-13)", "source_sha256": SHA_CODETABLES_28,
        "known_best_bound": 12.0, "target_goal_bound": 13.0, "sense": "max",
        "spec": {"kind": "bklc_gf2", "n": 35, "k": 10},
    },
    {
        "problem_id": "OPEN-BKLC-GF2-32-14", "arena": "covering_and_codes", "gate_stage": "gate2_open_world_gap",
        "title": "OPEN [32, 14, d]_2 Binary Linear Code (World Record d=8, Open Upper Bound d=9)",
        "source_table": "codetables.de/BKLC?q=2&n=32&k=14 (bounds: 8-9)", "source_sha256": SHA_CODETABLES_28,
        "known_best_bound": 8.0, "target_goal_bound": 9.0, "sense": "max",
        "spec": {"kind": "bklc_gf2", "n": 32, "k": 14},
    },
    {
        "problem_id": "OPEN-BKLC-GF2-33-14", "arena": "covering_and_codes", "gate_stage": "gate2_open_world_gap",
        "title": "OPEN [33, 14, d]_2 Binary Linear Code (World Record d=9, Open Upper Bound d=10)",
        "source_table": "codetables.de/BKLC?q=2&n=33&k=14 (bounds: 9-10)", "source_sha256": SHA_CODETABLES_64,
        "known_best_bound": 9.0, "target_goal_bound": 10.0, "sense": "max",
        "spec": {"kind": "bklc_gf2", "n": 33, "k": 14},
    },
    {
        "problem_id": "OPEN-BKLC-GF2-36-11", "arena": "covering_and_codes", "gate_stage": "gate2_open_world_gap",
        "title": "OPEN [36, 11, d]_2 Binary Linear Code (World Record d=12, Open Upper Bound d=13)",
        "source_table": "codetables.de/BKLC?q=2&n=36&k=11 (bounds: 12-13)", "source_sha256": SHA_CODETABLES_28,
        "known_best_bound": 12.0, "target_goal_bound": 13.0, "sense": "max",
        "spec": {"kind": "bklc_gf2", "n": 36, "k": 11},
    },

    # --- ARENA 2: Small Exact Matrix Multiplication Tensor Rank Schemes (fmm.univ-lille.fr) ---
    {
        "problem_id": "CAL-FMM-2x2x2-Z", "arena": "matrix_mult_schemes", "gate_stage": "gate1_calibration",
        "title": "Exact <2x2x2> Matrix Multiplication Tensor Decomposition over Z — Minimize Rank R",
        "source_table": "fmm.univ-lille.fr/#2x2x2", "source_sha256": SHA_FMM_LILLE,
        "known_best_bound": 7.0, "target_goal_bound": 7.0, "sense": "min",
        "spec": {"kind": "fmm_scheme", "n": 2, "m": 2, "p": 2, "require_integers": True},
    },
    {
        "problem_id": "CAL-FMM-2x2x3-Z", "arena": "matrix_mult_schemes", "gate_stage": "gate1_calibration",
        "title": "Exact <2x2x3> Matrix Multiplication Tensor Decomposition over Z — Minimize Rank R",
        "source_table": "fmm.univ-lille.fr/#2x2x3", "source_sha256": SHA_FMM_LILLE,
        "known_best_bound": 11.0, "target_goal_bound": 11.0, "sense": "min",
        "spec": {"kind": "fmm_scheme", "n": 2, "m": 2, "p": 3, "require_integers": True},
    },
    {
        "problem_id": "OPEN-FMM-3x3x3-Z", "arena": "matrix_mult_schemes", "gate_stage": "gate2_open_world_gap",
        "title": "OPEN <3x3x3> Exact Matrix Multiplication over Z/Q (Laderman Record R=23, Lower Bound 19)",
        "source_table": "fmm.univ-lille.fr/#3x3x3 (best known: 23, open <=22)", "source_sha256": SHA_FMM_LILLE,
        "known_best_bound": 23.0, "target_goal_bound": 22.0, "sense": "min",
        "spec": {"kind": "fmm_scheme", "n": 3, "m": 3, "p": 3, "require_integers": False},
    },
    {
        "problem_id": "OPEN-FMM-3x3x4-Q", "arena": "matrix_mult_schemes", "gate_stage": "gate2_open_world_gap",
        "title": "OPEN <3x3x4> Exact Matrix Multiplication over Z/Q (Smirnov Record R=29, Open <=28)",
        "source_table": "fmm.univ-lille.fr/#3x3x4 (best known: 29, open <=28)", "source_sha256": SHA_FMM_LILLE,
        "known_best_bound": 29.0, "target_goal_bound": 28.0, "sense": "min",
        "spec": {"kind": "fmm_scheme", "n": 3, "m": 3, "p": 4, "require_integers": False},
    },

    # --- ARENA 3: Extremal Combinatorics (Cap-sets, Sidon Sets, Ramsey Lower Bounds) ---
    {
        "problem_id": "CAL-CAPSET-F3-4", "arena": "extremal_combinatorics", "gate_stage": "gate1_calibration",
        "title": "Cap-Set in F_3^4 (No 3 Collinear Points x+y+z = 0 mod 3) — Maximize Size",
        "source_table": "OEIS A090245 (d=4 Pellegrino cap-set)", "source_sha256": "oeis_a090245_exact",
        "known_best_bound": 20.0, "target_goal_bound": 20.0, "sense": "max",
        "spec": {"kind": "capset", "d": 4},
    },
    {
        "problem_id": "CAL-RAMSEY-R4-4-N17", "arena": "extremal_combinatorics", "gate_stage": "gate1_calibration",
        "title": "Ramsey Witness on n=17 Vertices with Zero K_4 and Zero I_4 (Proving R(4,4) >= 18)",
        "source_table": "Radziszowski Dynamic Survey R(4,4)=18", "source_sha256": "radziszowski_ds1",
        "known_best_bound": 17.0, "target_goal_bound": 17.0, "sense": "max",
        "spec": {"kind": "ramsey", "n": 17, "s": 4, "t": 4},
    },
    {
        "problem_id": "CAL-SIDON-N35", "arena": "extremal_combinatorics", "gate_stage": "gate1_calibration",
        "title": "Sidon B_2 Subset of {1..35} (All Pairwise Sums a+b Distinct Including a+a) — Maximize Size",
        "source_table": "OEIS A143824 / Singer Sidon Table N=35", "source_sha256": "oeis_a143824_exact",
        "known_best_bound": 8.0, "target_goal_bound": 8.0, "sense": "max",
        "spec": {"kind": "sidon", "N_max": 35},
    },
    {
        "problem_id": "OPEN-RAMSEY-R3-10-N40", "arena": "extremal_combinatorics", "gate_stage": "gate2_open_world_gap",
        "title": "OPEN Classical Ramsey R(3,10) >= 41: Construct 40-Vertex Graph with Zero K_3 and Zero I_10",
        "source_table": "Radziszowski Survey: 40 <= R(3,10) <= 42 (39-vertex witness known; n=40 OPEN!)", "source_sha256": "radziszowski_ds1",
        "known_best_bound": 39.0, "target_goal_bound": 40.0, "sense": "max",
        "spec": {"kind": "ramsey", "n": 40, "s": 3, "t": 10},
    },
    {
        "problem_id": "OPEN-RAMSEY-R4-6-N36", "arena": "extremal_combinatorics", "gate_stage": "gate2_open_world_gap",
        "title": "OPEN Classical Ramsey R(4,6) >= 37: Construct 36-Vertex Graph with Zero K_4 and Zero I_6",
        "source_table": "Radziszowski Survey: 36 <= R(4,6) <= 40 (35-vertex witness known; n=36 OPEN!)", "source_sha256": "radziszowski_ds1",
        "known_best_bound": 35.0, "target_goal_bound": 36.0, "sense": "max",
        "spec": {"kind": "ramsey", "n": 36, "s": 4, "t": 6},
    },
    {
        "problem_id": "OPEN-CAPSET-F3-6", "arena": "extremal_combinatorics", "gate_stage": "gate2_open_world_gap",
        "title": "Cap-Set in F_3^6 (Potechin Optimal=112; Test Golden-Rule Climb Toward 112 Without Peeking)",
        "source_table": "OEIS A090245 (d=6)", "source_sha256": "oeis_a090245_exact",
        "known_best_bound": 112.0, "target_goal_bound": 112.0, "sense": "max",
        "spec": {"kind": "capset", "d": 6},
    },

    # --- ARENA 4: Finite Cases & Covering Sub-Theorems of Open Erdos Problems in Lean 4.16.0 ---
    {
        "problem_id": "CAL-LEAN-ERDOS-MOD12-COVER", "arena": "erdos_lean4", "gate_stage": "gate1_calibration",
        "title": "Lean 4.16 Proof: Erdos Distinct-Moduli Covering System {2, 3, 4, 6, 12}",
        "source_table": "teorth/erdosproblems (Covering Systems Foundation)", "source_sha256": SHA_ERDOS_YAML,
        "known_best_bound": 1.0, "target_goal_bound": 1.0, "sense": "max",
        "spec": {
            "kind": "lean4",
            "theorem_name": "erdos_mod12_covering",
            "theorem_header": "theorem erdos_mod12_covering (n : Int) : n % 2 = 0 ∨ n % 3 = 0 ∨ n % 4 = 1 ∨ n % 6 = 5 ∨ n % 12 = 7 ∨ n % 12 = 11",
        },
    },
    {
        "problem_id": "CAL-LEAN-ERDOS-MOD24-DISTINCT", "arena": "erdos_lean4", "gate_stage": "gate1_calibration",
        "title": "Lean 4.16 Proof: Exact Distinct-Moduli Covering Congruence {2, 3, 4, 8, 12, 24}",
        "source_table": "teorth/erdosproblems #2/#204 Covering Congruences", "source_sha256": SHA_ERDOS_YAML,
        "known_best_bound": 1.0, "target_goal_bound": 1.0, "sense": "max",
        "spec": {
            "kind": "lean4",
            "theorem_name": "erdos_distinct_moduli_cover_24",
            "theorem_header": "theorem erdos_distinct_moduli_cover_24 (n : Int) : n % 2 = 0 ∨ n % 3 = 0 ∨ n % 4 = 1 ∨ n % 8 = 3 ∨ n % 12 = 7 ∨ n % 24 = 23",
        },
    },
    {
        "problem_id": "OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4", "arena": "erdos_lean4", "gate_stage": "gate2_open_world_gap",
        "title": "Erdos Open Problem #10/#9 Sub-Theorem (Lean 4.16, 0 sorry): Exact CRT 5592405 Prime-Divisor Covering of N - 2^k",
        "source_table": "teorth/erdosproblems #10 (status: open, OEIS A387053 — verified sub-theorem, NOT full open problem)", "source_sha256": SHA_ERDOS_YAML,
        "known_best_bound": 0.0, "target_goal_bound": 1.0, "sense": "max",
        "spec": {
            "kind": "lean4",
            "theorem_name": "erdos_1950_polignac_covering",
            "theorem_header": "theorem erdos_1950_polignac_covering (m k : Nat) : let N : Int := 992077 + 5592405 * (m + 1); (N - (2 : Int) ^ k) % 3 = 0 ∨ (N - (2 : Int) ^ k) % 5 = 0 ∨ (N - (2 : Int) ^ k) % 7 = 0 ∨ (N - (2 : Int) ^ k) % 13 = 0 ∨ (N - (2 : Int) ^ k) % 17 = 0 ∨ (N - (2 : Int) ^ k) % 241 = 0",
        },
    },
    {
        "problem_id": "OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4", "arena": "erdos_lean4", "gate_stage": "gate2_open_world_gap",
        "title": "Erdos Open Problem #9 Sub-Theorem (Lean 4.16, 0 sorry): Crocker Double-Power-of-2 Fermat Divisor Obstruction",
        "source_table": "teorth/erdosproblems #9 (status: open, OEIS A006286 — verified sub-theorem, NOT full open problem)", "source_sha256": SHA_ERDOS_YAML,
        "known_best_bound": 0.0, "target_goal_bound": 1.0, "sense": "max",
        "spec": {
            "kind": "lean4",
            "theorem_name": "crocker_double_pow2_mod_241",
            "theorem_header": "theorem crocker_double_pow2_mod_241 (a b : Nat) (ha : a % 24 = 11) (hb : b % 24 = 23) : (((2 : Int) ^ a + (2 : Int) ^ b) % 241) = (((2 : Int) ^ 11 + (2 : Int) ^ 23) % 241)",
        },
    },
]


class OpenFleet:
    """Manages strictly `eng-12..eng-23` (12 GPUs across BoxD, BoxE, BoxF) without ever touching `eng-00..eng-11`."""
    def __init__(self) -> None:
        self.info: dict[str, dict[str, Any]] = {}
        self.locks: dict[str, threading.Lock] = {}
        self._init_boxes()

    def _init_boxes(self) -> None:
        for b in OPEN_BOXES:
            host, sport, lbase = b["host"], b["ssh_port"], b["local_port_base"]
            gw_key = ""
            try:
                raw = subprocess.check_output(
                    ["ssh", "-n", "-i", SSH_KEY, "-p", str(sport), "-o", "StrictHostKeyChecking=no", "-o", "ConnectTimeout=10", f"root@{host}", "cat /workspace/gw_key 2>/dev/null || true"],
                    text=True,
                ).strip().splitlines()
                gw_key = next((ln.strip() for ln in reversed(raw) if re.fullmatch(r"[0-9a-fA-F]{16,128}", ln.strip())), "")
            except Exception:
                pass
            for g in range(4):
                eid = f"eng-{b['base_eng'] + g:02d}"
                self.info[eid] = {
                    "eid": eid,
                    "box": b["box"],
                    "url": f"http://127.0.0.1:{lbase + g}",
                    "gw_key": gw_key,
                    "circuit_open_until": 0.0,
                }
                self.locks[eid] = threading.Lock()

    def is_healthy(self, eid: str) -> bool:
        inf = self.info[eid]
        if time.time() < inf.get("circuit_open_until", 0.0):
            return False
        try:
            r = requests.get(f"{inf['url']}/health", timeout=1.2)
            ok = (r.status_code == 200)
        except Exception:
            ok = False
        if not ok:
            inf["circuit_open_until"] = time.time() + 150.0
        return ok

    def call_engineer(self, arena: str, prompt: str, session_id: str, max_tokens: int = 3400) -> tuple[str, str, str, float]:
        pref = ARENA_GPUS[arena]
        cands = pref + [e for e in ALL_OPEN_GPUS if e not in pref]
        chosen = None
        for c in cands:
            if not self.locks[c].locked() and self.is_healthy(c):
                chosen = c
                break
        if not chosen:
            healthy = [c for c in cands if self.is_healthy(c)]
            chosen = healthy[0] if healthy else pref[0]

        inf = self.info[chosen]
        golden_rule = (REPO_ROOT / "GOLDEN_RULE.md").read_text(encoding="utf-8") if (REPO_ROOT / "GOLDEN_RULE.md").is_file() else ""
        sys_msg = (
            f"You are Clover Open-Problem Discovery Engineer `{chosen}` assigned to Arena `{arena}`.\n\n"
            f"{golden_rule}\n\n"
            "OPERATING PRINCIPLE:\n"
            "- Reality is an exact deterministic verifier — never guess prose or claim success without an explicit verifiable witness.\n"
            "- Look directly at the exact residual obstruction / collision from the previous cycle BEFORE choosing your next mathematical or algorithmic move.\n"
            "- On k3 you have Python 3.12 with `numpy`, `scipy`, `sympy`, `ortools` (`from ortools.sat.python import cp_model`), `pysat`, `z3`, and `g++ -O3`."
        )
        hdrs = {"Content-Type": "application/json", "X-Clover-Owner": f"open_{chosen}", "X-Clover-Session": session_id[:100]}
        if inf["gw_key"]:
            hdrs["Authorization"] = f"Bearer {inf['gw_key']}"
        payload = {
            "model": "qwen4-35b-a3b",
            "messages": [{"role": "system", "content": sys_msg}, {"role": "user", "content": prompt}],
            "temperature": 0.35,
            "max_tokens": max_tokens,
            "reasoning_effort": "off",
        }
        with self.locks[chosen]:
            r = requests.post(f"{inf['url']}/v1/chat/completions", headers=hdrs, json=payload, timeout=(5.0, 110.0))
            r.raise_for_status()
            data = r.json()
        txt = str(data["choices"][0]["message"].get("content") or "").strip()
        txt = re.sub(r"<think>.*?</think>", "", txt, flags=re.S).strip()
        tok_s = float((data.get("x_clover_telemetry") or {}).get("decode_tok_per_s") or 0.0)
        return txt, chosen, inf["box"], tok_s


def seed_open_problems_db() -> None:
    WITNESS_DIR.mkdir(parents=True, exist_ok=True)
    with PG.rw_conn() as conn:
        with conn.cursor() as cur:
            for p in SEED_PROBLEMS:
                cur.execute("""
                    INSERT INTO open_problems (problem_id, arena, gate_stage, title, source_table, source_sha256, known_best_bound, target_goal_bound, sense, spec_json)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s::jsonb)
                    ON CONFLICT (problem_id) DO NOTHING
                """, (
                    p["problem_id"], p["arena"], p["gate_stage"], p["title"],
                    p["source_table"], p["source_sha256"], p["known_best_bound"],
                    p["target_goal_bound"], p["sense"], json.dumps(p["spec"]),
                ))
        conn.commit()


def detect_tools_used(code: str, is_lean: bool = False) -> tuple[str, list[str]]:
    if is_lean:
        return "lean4_kernel", ["ortools_cpsat", "pysat", "z3", "g++_native", "scipy", "numpy"]
    used = []
    all_tools = [
        ("ortools_cpsat", "ortools"),
        ("pysat", "pysat"),
        ("z3", "z3"),
        ("sympy", "sympy"),
        ("scipy", "scipy"),
        ("g++_native", "g++"),
        ("numpy", "numpy"),
    ]
    low = code.lower()
    for lbl, pat in all_tools:
        if pat in low:
            used.append(lbl)
    unused = [lbl for lbl, _ in all_tools if lbl not in used]
    return ("+".join(used) if used else "python_stdlib"), unused


def run_solver_script(py_code: str, best_witness: Any | None) -> tuple[bool, Any, str]:
    with tempfile.TemporaryDirectory(prefix="clover_open_sbx_") as td:
        td_p = Path(td)
        if best_witness is not None:
            (td_p / "current_best_witness.json").write_text(json.dumps(best_witness), encoding="utf-8")
        sp_f = td_p / "solve_step.py"
        sp_f.write_text(py_code, encoding="utf-8")
        env = os.environ.copy()
        env["OPENBLAS_NUM_THREADS"] = "2"
        env["OMP_NUM_THREADS"] = "2"
        try:
            r = subprocess.run(
                ["/opt/clover-atlas/venv/bin/python", str(sp_f)],
                cwd=td, capture_output=True, text=True, timeout=14.0, env=env,
            )
        except subprocess.TimeoutExpired:
            return False, None, "CPU solver timed out (>14.0s budget); tighten search loop or CP-SAT max_time_in_seconds=10.0"
        out = (r.stdout or "") + "\n" + (r.stderr or "")
        if r.returncode != 0:
            tail = "\n".join(out.strip().splitlines()[-4:])[:280]
            return False, None, f"Script runtime error: {tail}"
        wf = td_p / "witness.json"
        if wf.is_file():
            try:
                return True, json.loads(wf.read_text(encoding="utf-8")), "ok"
            except Exception as exc:
                return False, None, f"Invalid witness.json: {exc}"
        for ln in reversed((r.stdout or "").splitlines()):
            if "WITNESS_JSON:" in ln:
                j_part = ln.split("WITNESS_JSON:", 1)[1].strip()
                try:
                    return True, json.loads(j_part), "ok"
                except Exception as exc:
                    return False, None, f"Invalid JSON after WITNESS_JSON: {exc}"
        return False, None, f"Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail: {(r.stdout or '')[-180:]}"


def evaluate_witness(spec: dict[str, Any], witness: Any) -> tuple[bool, bool, float, str, str]:
    kind = spec["kind"]
    if kind == "bklc_gf2":
        return V.verify_bklc_gf2(witness, int(spec["n"]), int(spec["k"]))
    if kind == "covering_design":
        return V.verify_covering_design(witness, int(spec["v"]), int(spec["k"]), int(spec["t"]))
    if kind == "fmm_scheme":
        return V.verify_fmm_scheme(witness, int(spec["n"]), int(spec["m"]), int(spec["p"]), bool(spec.get("require_integers", False)))
    if kind == "capset":
        return V.verify_capset(witness, int(spec["d"]))
    if kind == "sidon":
        return V.verify_sidon_set(witness, int(spec["N_max"]))
    if kind == "ramsey":
        return V.verify_ramsey_witness(witness, int(spec["n"]), int(spec["s"]), int(spec["t"]))
    raise ValueError(f"Unknown spec kind: {kind}")


def build_cycle_prompt(prob: dict[str, Any], recent_attempts: list[tuple[Any, ...]], best_witness: Any | None, atlas_block: str) -> str:
    spec = prob["spec"]
    kind = spec["kind"]
    is_cal = (prob["gate_stage"] == "gate1_calibration")
    bound_line = (
        "Gate-1 Blind Calibration Mode: Ground-truth optimal value is MASKED. Construct a valid witness optimizing the objective as far as possible!"
        if is_cal else
        f"Published World-Table Baseline to Beat: `{prob['known_best_bound']}` (Target Open Improvement: `{prob['target_goal_bound']}` | Source: {prob['source_table']})"
    )

    hist_lines = []
    for (cyc, eid, sc, v_ok, obs, wsha) in recent_attempts[:5]:
        hist_lines.append(f"  - Cycle {cyc} ({eid}, valid={v_ok}, score={sc}, sha={wsha[:8]}): {obs}")
    hist_txt = "\n".join(hist_lines) if hist_lines else "  (Cycle 1 — no prior attempts yet. Run a clean baseline construction or CP-SAT/local search and observe what actually collides!)"

    if kind == "lean4":
        return (
            f"Problem ID: `{prob['problem_id']}` | Title: {prob['title']}\n"
            f"{bound_line}\n\n"
            f"Recent Verification History (Look at the exact Lean 4 kernel goal/error before acting!):\n{hist_txt}\n\n"
            + (f"Relevant Verified Mechanisms from Clover Atlas:\n{atlas_block}\n\n" if atlas_block else "") +
            "IMMUTABLE THEOREM HEADER (MUST appear verbatim, word-for-word, in your file — NEVER alter types or add hypotheses, and NEVER use `sorry`, `admit`, `axiom`, `native_decide`, or `unsafe`!):\n"
            f"```lean\n{spec['theorem_header']}\n```\n\n"
            "Write a COMPLETE, self-contained core Lean 4.16.0 file (no Mathlib imports — core Lean 4 `Int`/`Nat`/`omega`/induction/case-splits on `k % 24` or `n % 24` work directly in Lean 4.16!). "
            "Hint: In Lean 4.16, `omega` decides linear `Int`/`Nat` modular arithmetic (`% 2`, `% 3`, `% 24`), and for powers `2 ^ k` you can prove periodicity helper lemmas by induction on `k` (`(2 ^ (k + 24)) % M = (2 ^ k) % M` or directly `(2 ^ k) % p` period) and finish the finite residue cases with `omega` or `decide`!\n"
            "Output ONLY a single ```lean ... ``` block."
        )

    io_spec = {
        "bklc_gf2": f"`witness.json` MUST be a JSON list of `k={spec['k']}` rows, each a list of `n={spec['n']}` ints in `{{0, 1}}`, forming a FULL-RANK generator matrix G over GF(2) maximizing exact minimum Hamming weight across all 2^k - 1 nonzero codewords.",
        "covering_design": f"`witness.json` MUST be a JSON list of blocks, each a list of `k={spec['k']}` distinct ints in `0..{spec.get('v',0)-1}`, covering EVERY `t={spec.get('t',0)}`-subset with as FEW blocks as possible.",
        "fmm_scheme": f"`witness.json` MUST be a JSON list of R rank-1 dicts `{{\"U\": {spec.get('n')}x{spec.get('m')}, \"V\": {spec.get('m')}x{spec.get('p')}, \"W\": {spec.get('n')}x{spec.get('p')}}}` using ONLY exact ints (or `'p/q'` strings if rationals allowed; NO floats!) satisfying all exact Brent equations for <{spec.get('n')}x{spec.get('m')}x{spec.get('p')}> matrix multiplication with minimal R.",
        "capset": f"`witness.json` MUST be a JSON list of distinct points in `{{0,1,2}}^{spec.get('d')}` containing NO three distinct collinear points `x + y + z == 0 (mod 3)`, maximizing set size.",
        "sidon": f"`witness.json` MUST be a JSON list of distinct ints in `1..{spec.get('N_max')}` whose pairwise sums `a + b` (`a <= b`, INCLUDING `a + a`!) are ALL distinct, maximizing set size.",
        "ramsey": f"`witness.json` MUST be an `n={spec.get('n')}` by `n={spec.get('n')}` symmetric 0/1 adjacency matrix (zero diagonal) with ZERO `{spec.get('s')}`-cliques (`K_{spec.get('s')}`) AND ZERO `{spec.get('t')}`-independent sets (`I_{spec.get('t')}`). (Tip: circulant / Paley / tabu-flipping edges that participate in the fewest violations works well within 10s!)",
    }[kind]

    best_note = (
        "`current_best_witness.json` is ALREADY saved in your working directory — load it (`json.load(open('current_best_witness.json'))`), inspect the colliding elements listed above, and improve it rather than starting from scratch!"
        if best_witness is not None else
        "No valid witness saved yet (`current_best_witness.json` absent) — construct a clean valid initial witness and refine it within 10 seconds!"
    )

    return (
        f"Problem ID: `{prob['problem_id']}` | Title: {prob['title']}\n"
        f"{bound_line}\n\n"
        f"Recent Deterministic Verifier Observations (GOLDEN RULE — Look at what actually collided!):\n{hist_txt}\n\n"
        f"Best-Witness Checkpoint: {best_note}\n\n"
        + (f"Relevant Verified Mechanisms from Clover Atlas:\n{atlas_block}\n\n" if atlas_block else "") +
        f"Exact Output Format: Write a self-contained Python 3 script (`<= 10.5s` runtime!) using `numpy`, `ortools.sat.python.cp_model`, `pysat`, `z3`, `sympy`, or `g++ -O3` that writes `witness.json` in the current directory.\n"
        f"- {io_spec}\n"
        "- Do NOT generate duplicate constructions already listed in Recent Verification History.\n"
        "Output ONLY a single ```python ... ``` code block."
    )


PY_BLOCK_RE = re.compile(r"```python\s*\n(.*?)```", re.S)
LEAN_BLOCK_RE = re.compile(r"```lean4?\s*\n(.*?)```", re.S)


def export_open_problems_ledger() -> None:
    LEDGER_MD.parent.mkdir(parents=True, exist_ok=True)
    with PG.ro_conn() as conn:
        cur = conn.cursor()
        probs = cur.execute("""
            SELECT problem_id, arena, gate_stage, title, known_best_bound, target_goal_bound, sense, best_achieved, status, cycles_run, source_table
            FROM open_problems ORDER BY arena, gate_stage, problem_id
        """).fetchall()
        tot_att = cur.execute("SELECT COUNT(*), COALESCE(AVG(decode_tok_s),0) FROM open_problem_attempts").fetchone()
        tool_rows = cur.execute("SELECT cpu_solver_used, COUNT(*) FROM open_problem_attempts GROUP BY cpu_solver_used ORDER BY COUNT(*) DESC LIMIT 10").fetchall()
        recent = cur.execute("""
            SELECT problem_id, engineer_id, gpu_box, decode_tok_s, cpu_solver_used, score, verifier_a_ok AND verifier_b_ok, residual_obstruction, outcome_status
            FROM open_problem_attempts ORDER BY attempt_id DESC LIMIT 14
        """).fetchall()
        obs_reqs = cur.execute("SELECT COUNT(*) FROM harvester_obstacle_requests").fetchone()[0]

    cal_done = sum(1 for r in probs if r[2] == "gate1_calibration" and r[8] == "CALIBRATED_MATCHED_RECORD")
    cal_tot = sum(1 for r in probs if r[2] == "gate1_calibration")
    cand_wins = sum(1 for r in probs if "CANDIDATE_WORLD_RECORD" in str(r[8]))

    lines = [
        "# Clover Open-Standing-Problems Discovery Ledger (Live 12-GPU + 32-CPU Squad)",
        "",
        f"- **Updated (UTC):** `{dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}`",
        f"- **Fleet Partition:** `12 GPUs` Loop 1 (Research-Paper Atlas `eng-00..11`) + `12 GPUs` Loop 2 (Open-Problem Discovery `eng-12..23` + `k3` 32 CPU threads)",
        f"- **Gate-1 Blind Calibrations Passed:** `{cal_done} / {cal_tot}` | **Total Solver Cycles Run:** `{tot_att[0]}` (mean decode `{tot_att[1]:.1f} tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `{cand_wins}` | **Obstacles Sent to Harvester:** `{obs_reqs}`",
        f"- **Solver Tools Used Across Attempts:** " + (", ".join(f"`{t}` ({c})" for t, c in tool_rows) or "`starting`"),
        "",
        "## 1. All Active & Calibrated Standing Problems Across the 4 Arenas",
        "",
        "| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |",
        "|---|---|---|---:|---:|---:|---:|---:|---|",
    ]
    for pid, ar, gs, title, kb, tg, sense, best, st, cyc, src in probs:
        b_str = f"{best:g}" if best is not None else "—"
        lines.append(f"| `{pid}` | `{ar}` | `{gs}` | `{sense}` | `{kb:g}` | `{tg:g}` | **{b_str}** | {cyc} | `{st}` |")

    lines.extend([
        "",
        "## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)",
        "",
        "| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |",
        "|---|---|---:|---|---|---:|---|",
    ])
    for pid, eid, box, tps, tool, sc, vok, obs, ost in recent:
        sc_s = f"{sc:g}" if sc is not None else "—"
        obs_clean = str(obs).replace("|", "/").replace("\n", " ")[:135]
        lines.append(f"| `{pid}` | `{eid}` ({box}) | {tps:.1f} | `{tool}` | `{vok}` | {sc_s} | {obs_clean} |")

    LEDGER_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    STATUS_JSON.write_text(json.dumps({
        "updated_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "parallel_open_gpus": 12,
        "parallel_atlas_gpus": 12,
        "gate1_calibrated": f"{cal_done}/{cal_tot}",
        "total_cycles": tot_att[0],
        "mean_decode_tok_s": round(float(tot_att[1]), 2),
        "candidate_world_records": cand_wins,
        "tools_used": dict(tool_rows),
    }, indent=2), encoding="utf-8")


def arena_worker_loop(fleet: OpenFleet, arena: str, slot_idx: int, stop_ev: threading.Event) -> None:
    while not stop_ev.is_set():
        try:
            with PG.ro_conn() as conn:
                cur = conn.cursor()
                rows = cur.execute("""
                    SELECT problem_id, arena, gate_stage, title, source_table, known_best_bound, target_goal_bound, sense, spec_json, best_achieved, best_witness_path, status, cycles_run
                    FROM open_problems
                    WHERE arena = %s AND status = 'active'
                    ORDER BY (CASE WHEN gate_stage = 'gate1_calibration' THEN 0 ELSE 1 END) ASC, cycles_run ASC, problem_id ASC
                """, (arena,)).fetchall()
            if not rows:
                time.sleep(5)
                continue
            pick = rows[slot_idx % len(rows)]
            prob = {
                "problem_id": pick[0], "arena": pick[1], "gate_stage": pick[2], "title": pick[3],
                "source_table": pick[4], "known_best_bound": float(pick[5]), "target_goal_bound": float(pick[6]),
                "sense": pick[7], "spec": pick[8] if isinstance(pick[8], dict) else json.loads(pick[8]),
                "best_achieved": pick[9], "best_witness_path": pick[10], "status": pick[11], "cycles_run": int(pick[12]),
            }
            pid = prob["problem_id"]
            is_lean = (prob["spec"]["kind"] == "lean4")

            with PG.ro_conn() as conn:
                recent = conn.cursor().execute("""
                    SELECT cycle_num, engineer_id, score, (verifier_a_ok AND verifier_b_ok), residual_obstruction, witness_sha256
                    FROM open_problem_attempts WHERE problem_id = %s ORDER BY attempt_id DESC LIMIT 6
                """, (pid,)).fetchall()

            best_witness = None
            if prob["best_witness_path"] and (REPO_ROOT / prob["best_witness_path"]).is_file() and not is_lean:
                try:
                    best_witness = json.loads((REPO_ROOT / prob["best_witness_path"]).read_text(encoding="utf-8"))
                except Exception:
                    best_witness = None

            atlas_block = ""
            recalled_ids: list[str] = []
            if recent:
                last_obs = str(recent[0][4])
                q_txt = f"{prob['title']} {last_obs[:320]}"
                pack = MEM.build_shared_engineer_pack(q_txt, ARENA_TO_STREAM[arena], "arxiv_html")
                recalled_ids = [str(h["id"]) for h in (pack.get("hits") or [])[:4]]
                if pack.get("hits"):
                    atlas_block = "\n".join(f"- [{h['id']}] {h.get('title','')}: {h.get('the_trick','')[:180]}" for h in (pack.get("hits") or [])[:3])

            t0 = time.perf_counter()
            prompt = build_cycle_prompt(prob, recent, best_witness, atlas_block)
            reply, eid, box, tok_s = fleet.call_engineer(arena, prompt, session_id=f"open_{pid}_c{prob['cycles_run']+1}_{slot_idx}")

            if is_lean:
                m_l = LEAN_BLOCK_RE.search(reply)
                lean_src = m_l.group(1).strip() if m_l else reply.strip()
                tool_used, unused_tools = detect_tools_used(lean_src, is_lean=True)
                ok_a, ok_b, score, w_sha, obs = V.verify_lean4_proof(lean_src, prob["spec"]["theorem_header"], prob["spec"]["theorem_name"])
                witness_payload: Any = lean_src
            else:
                m_p = PY_BLOCK_RE.search(reply)
                py_src = m_p.group(1).strip() if m_p else reply.strip()
                tool_used, unused_tools = detect_tools_used(py_src, is_lean=False)
                run_ok, witness_payload, run_msg = run_solver_script(py_src, best_witness)
                if not run_ok:
                    ok_a, ok_b, score, w_sha, obs = False, False, None, hashlib.sha256(py_src.encode("utf-8")).hexdigest(), run_msg
                else:
                    ok_a, ok_b, score, w_sha, obs = evaluate_witness(prob["spec"], witness_payload)

            wall_ms = (time.perf_counter() - t0) * 1000.0
            valid_both = bool(ok_a and ok_b)

            with PG.ro_conn() as conn:
                dup = conn.cursor().execute("SELECT COUNT(*) FROM open_problem_attempts WHERE problem_id=%s AND witness_sha256=%s", (pid, w_sha)).fetchone()[0]
            if dup > 0 and valid_both:
                obs = f"[DUPLICATE_WITNESS sha={w_sha[:8]}] " + obs

            new_status = "active"
            improved = False
            with PG.rw_conn() as conn:
                cur = conn.cursor()
                cur_row = cur.execute("SELECT best_achieved, status, cycles_run FROM open_problems WHERE problem_id=%s FOR UPDATE", (pid,)).fetchone()
                prev_best, cur_st, cur_cyc = cur_row[0], cur_row[1], int(cur_row[2]) + 1
                best_val = prev_best
                rel_w_path = prob["best_witness_path"]

                if valid_both and score is not None:
                    if prev_best is None or (prob["sense"] == "max" and score > prev_best) or (prob["sense"] == "min" and score < prev_best):
                        best_val = score
                        improved = True
                        ext = "lean" if is_lean else "json"
                        rel_w_path = f"open_problems/witnesses/{pid}_{w_sha[:10]}.{ext}"
                        wf_full = REPO_ROOT / rel_w_path
                        wf_full.parent.mkdir(parents=True, exist_ok=True)
                        wf_full.write_text(witness_payload if is_lean else json.dumps(witness_payload, indent=2), encoding="utf-8")

                    if prob["gate_stage"] == "gate1_calibration":
                        if (prob["sense"] == "max" and best_val >= prob["target_goal_bound"]) or (prob["sense"] == "min" and best_val <= prob["target_goal_bound"]):
                            new_status = "CALIBRATED_MATCHED_RECORD"
                    else:
                        if is_lean and best_val >= 1.0:
                            new_status = "VERIFIED_LEAN4_OPEN_SUBTHEOREM"
                        elif (prob["sense"] == "max" and best_val >= prob["target_goal_bound"]) or (prob["sense"] == "min" and best_val <= prob["target_goal_bound"]):
                            new_status = "CANDIDATE_WORLD_RECORD_PENDING_OPUS_GATE3"

                if cur_st != "active" and new_status == "active":
                    new_status = cur_st

                out_st = new_status if new_status != "active" else ("improved_best" if improved else ("valid_suboptimal" if valid_both else "invalid_or_error"))
                cur.execute("""
                    INSERT INTO open_problem_attempts
                    (problem_id, arena, gate_stage, cycle_num, engineer_id, gpu_box, decode_tok_s, cpu_solver_used, atlas_recalled_ids, witness_sha256, verifier_a_ok, verifier_b_ok, score, residual_obstruction, outcome_status, wall_ms)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s::jsonb,%s,%s,%s,%s,%s,%s,%s)
                """, (
                    pid, arena, prob["gate_stage"], cur_cyc, eid, box, tok_s, tool_used,
                    json.dumps(recalled_ids), w_sha, ok_a, ok_b, score, obs[:600], out_st, wall_ms,
                ))
                cur.execute("""
                    UPDATE open_problems SET best_achieved=%s, best_witness_sha256=COALESCE(%s, best_witness_sha256), best_witness_path=%s, status=%s, cycles_run=%s, updated_at=now()
                    WHERE problem_id=%s
                """, (best_val, w_sha if improved else None, rel_w_path, new_status, cur_cyc, pid))

                if prob["gate_stage"] == "gate2_open_world_gap" and cur_cyc % 6 == 0 and new_status == "active":
                    cur.execute("""
                        INSERT INTO harvester_obstacle_requests (from_problem_id, arena, target_stream, obstacle_query)
                        VALUES (%s, %s, %s, %s)
                    """, (pid, arena, ARENA_TO_STREAM[arena], f"{prob['title']} :: {obs[:200]}"))
                conn.commit()

            telem_rec = {
                "ts": dt.datetime.now(dt.timezone.utc).isoformat(),
                "model": "qwen4-35b-a3b",
                "parallel_open_instances": 12,
                "arena": arena,
                "problem_id": pid,
                "gate_stage": prob["gate_stage"],
                "cycle_num": cur_cyc,
                "engineer_id": eid,
                "gpu_box": box,
                "decode_tok_s": round(tok_s, 2),
                "tools_used": tool_used,
                "tools_unused": unused_tools,
                "atlas_recalled_ids": recalled_ids,
                "verifier_a_ok": ok_a,
                "verifier_b_ok": ok_b,
                "score": score,
                "best_achieved": best_val,
                "outcome_status": out_st,
                "wall_ms": round(wall_ms, 1),
            }
            with open(TELEM_JSONL, "a", encoding="utf-8") as tf:
                tf.write(json.dumps(telem_rec) + "\n")

            tag_icon = "🏆" if new_status != "active" else ("⬆️" if improved else "🔄")
            print(f"[OPEN {tag_icon}] {arena:22s} | {pid:34s} | c={cur_cyc:02d} | {eid} ({tok_s:5.1f} tok/s) | tool={tool_used:16s} | score={score} (best={best_val}) | {out_st} | {obs[:95]}", flush=True)
        except Exception as exc:
            print(f"[OPEN WARN] {arena} slot {slot_idx}: {exc}", flush=True)
            time.sleep(4)


def main() -> None:
    seed_open_problems_db()
    export_open_problems_ledger()
    fleet = OpenFleet()
    healthy = [e for e in ALL_OPEN_GPUS if fleet.is_healthy(e)]
    print(f"[open-research-12gpu] Active Open-Problem GPUs: {len(healthy)}/12 -> {healthy}", flush=True)

    stop_ev = threading.Event()
    threads = []
    for arena in ARENA_GPUS.keys():
        for slot in range(3):
            t = threading.Thread(target=arena_worker_loop, args=(fleet, arena, slot, stop_ev), name=f"open-{arena[:6]}-{slot}", daemon=True)
            t.start()
            threads.append(t)

    try:
        while not stop_ev.is_set():
            time.sleep(30)
            export_open_problems_ledger()
    except KeyboardInterrupt:
        stop_ev.set()


if __name__ == "__main__":
    main()
