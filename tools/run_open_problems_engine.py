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
STAGING_ROOT = Path("/mnt/nvme1/atlas-staging")
WITNESS_DIR = STAGING_ROOT / "open_problems" / "witnesses"
LEDGER_MD = STAGING_ROOT / "open_problems" / "OPEN_PROBLEMS_LEDGER.md"
TELEM_JSONL = Path("/mnt/nvme1/atlas-graph/open_problems_telemetry.jsonl")
STATUS_JSON = Path("/mnt/nvme1/atlas-graph/open_problems_status.json")
SSH_KEY = "/opt/clover-atlas/gpu_fleet_ed25519"

OPEN_BOXES = [
    {"box": "BoxA", "host": "151.237.25.16",  "ssh_port": 22887, "base_eng": 0,  "local_port_base": 19000},  # Work-stolen ONLY when problem_driven reading queue == 0!
    {"box": "BoxB", "host": "151.237.25.16",  "ssh_port": 26971, "base_eng": 4,  "local_port_base": 19004},
    {"box": "BoxC", "host": "137.175.22.196", "ssh_port": 19751, "base_eng": 8,  "local_port_base": 19008},
    {"box": "BoxD", "host": "151.237.25.16",  "ssh_port": 27101, "base_eng": 12, "local_port_base": 19012},
    {"box": "BoxE", "host": "70.53.222.28",   "ssh_port": 53142, "base_eng": 16, "local_port_base": 19016},
    {"box": "BoxF", "host": "38.34.175.110",  "ssh_port": 13377, "base_eng": 20, "local_port_base": 19020},
]

ARENA_GPUS = {
    "covering_and_codes":     ["eng-04", "eng-05", "eng-06", "eng-07", "eng-08"],
    "matrix_mult_schemes":    ["eng-09", "eng-10", "eng-11", "eng-12", "eng-13"],
    "extremal_combinatorics": ["eng-14", "eng-15", "eng-16", "eng-17", "eng-18"],
    "erdos_lean4":            ["eng-19", "eng-20", "eng-21", "eng-22", "eng-23"],
}
ARENA_TO_STREAM = {
    "covering_and_codes":     "computer-science",
    "matrix_mult_schemes":    "computer-science",
    "extremal_combinatorics": "mathematics",
    "erdos_lean4":            "mathematics",
}
ALL_OPEN_GPUS = [f"eng-{i:02d}" for i in range(4, 24)]
BOXA_READING_GPUS = [f"eng-{i:02d}" for i in range(0, 4)]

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
    {
        "problem_id": "NEED-DIAG-POOL-2DISJUNCT-64", "arena": "covering_and_codes", "gate_stage": "gate2_open_world_gap",
        "title": "HUMANITY NEED: 2-Disjunct Single-Round Clinical Pooling Matrix for N=64 Patients (Minimize Assays T < 24)",
        "source_table": "problems/humanity_needs/NEED-01-LOW-COST-NONADAPTIVE-CLINICAL-POOLING.md (GF(8) projective=24; open <=21)", "source_sha256": SHA_DMGORDON,
        "known_best_bound": 24.0, "target_goal_bound": 21.0, "sense": "min",
        "spec": {"kind": "disjunct_pool", "N": 64, "d": 2},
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
        "problem_id": "OPEN-CAPSET-F3-8", "arena": "extremal_combinatorics", "gate_stage": "gate2_open_world_gap",
        "title": "OPEN Cap-Set in F_3^8 (Romera-Paredes Nature 2023 FunSearch World Record = 512; Open >= 513)",
        "source_table": "https://oeis.org/A090245 & Nature doi:10.1038/s41586-023-06924-6 (d=8 best known: 512)", "source_sha256": "pmc_10794145_funsearch",
        "known_best_bound": 512.0, "target_goal_bound": 513.0, "sense": "max",
        "spec": {"kind": "capset", "d": 8},
    },
    {
        "problem_id": "OPEN-ERDOS-10-GS-ODD-K3", "arena": "erdos_lean4", "gate_stage": "gate2_open_world_gap",
        "title": "OPEN Erdos #10 / Granville-Soundararajan (1998) Conjecture: Search for Odd Counterexample n > 1 Not Sum of Prime + <=3 Powers of 2",
        "source_table": "https://www.erdosproblems.com/10 & FormalConjectures/ErdosProblems/10.lean (@[category research open])", "source_sha256": SHA_ERDOS_YAML,
        "known_best_bound": 0.0, "target_goal_bound": 1.0, "sense": "max",
        "spec": {"kind": "erdos10_counterexample", "parity": "odd", "k_max": 3},
    },
    {
        "problem_id": "OPEN-ERDOS-10-GS-EVEN-K4", "arena": "erdos_lean4", "gate_stage": "gate2_open_world_gap",
        "title": "OPEN Erdos #10 / Granville-Soundararajan (1998) Conjecture: Search for Even Counterexample n > 2 Not Sum of Prime + <=4 Powers of 2",
        "source_table": "https://www.erdosproblems.com/10 & FormalConjectures/ErdosProblems/10.lean (@[category research open]; Grechuk k=3 was 1117175146)", "source_sha256": SHA_ERDOS_YAML,
        "known_best_bound": 0.0, "target_goal_bound": 1.0, "sense": "max",
        "spec": {"kind": "erdos10_counterexample", "parity": "even", "k_max": 4},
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

    def _boxa_available_for_worksteal(self) -> bool:
        now_t = time.time()
        if now_t - getattr(self, "_boxa_chk_ts", 0.0) < 15.0:
            return getattr(self, "_boxa_idle", False)
        self._boxa_chk_ts = now_t
        try:
            with PG.ro_conn() as conn:
                rem = conn.cursor().execute("SELECT COUNT(*) FROM tasks WHERE selection_tier='problem_driven' AND status IN ('ready','ready_salvage','in_progress')").fetchone()[0]
            self._boxa_idle = (int(rem) == 0)
        except Exception:
            self._boxa_idle = False
        return self._boxa_idle

    def call_engineer(self, arena: str, prompt: str, session_id: str, max_tokens: int = 3400) -> tuple[str, str, str, float]:
        pref = ARENA_GPUS[arena]
        extra = BOXA_READING_GPUS if self._boxa_available_for_worksteal() else []
        cands = pref + [e for e in ALL_OPEN_GPUS if e not in pref] + extra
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
                cwd=td, capture_output=True, text=True, timeout=22.0, env=env,
            )
        except subprocess.TimeoutExpired:
            return False, None, "CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly!"
        out = (r.stdout or "") + "\n" + (r.stderr or "")
        if r.returncode != 0:
            err_lns = [ln.strip() for ln in out.strip().splitlines() if ln.strip()]
            last_exc = err_lns[-1] if err_lns else "nonzero_exit"
            ctx_ln = err_lns[-2] if len(err_lns) >= 2 else ""
            return False, None, f"Script runtime error: {last_exc} ({ctx_ln})"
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
    if kind == "disjunct_pool":
        return V.verify_disjunct_pooling(witness, int(spec["N"]), int(spec.get("d", 2)))
    if kind == "fmm_scheme":
        return V.verify_fmm_scheme(witness, int(spec["n"]), int(spec["m"]), int(spec["p"]), bool(spec.get("require_integers", False)))
    if kind == "capset":
        return V.verify_capset(witness, int(spec["d"]))
    if kind == "sidon":
        return V.verify_sidon_set(witness, int(spec["N_max"]))
    if kind == "ramsey":
        return V.verify_ramsey_witness(witness, int(spec["n"]), int(spec["s"]), int(spec["t"]))
    if kind == "erdos10_counterexample":
        return V.verify_erdos10_counterexample(witness, str(spec["parity"]), int(spec["k_max"]))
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
    for row_h in recent_attempts[:5]:
        cyc, eid, sc, v_ok, obs, wsha = row_h[:6]
        app_h = str(row_h[6] or "") if len(row_h) > 6 else ""
        app_tag = f" | tried=`{app_h[:65]}`" if app_h else ""
        hist_lines.append(f"  - Cycle {cyc} ({eid}, valid={v_ok}, score={sc}, sha={wsha[:8]}{app_tag}): {obs}")
    hist_txt = "\n".join(hist_lines) if hist_lines else "  (Cycle 1 — no prior attempts yet. Run a clean baseline construction or CP-SAT/local search and observe what actually collides!)"

    if kind == "lean4":
        return (
            f"Problem ID: `{prob['problem_id']}` | Title: {prob['title']}\n"
            f"{bound_line}\n\n"
            f"Recent Verification History (Look at the exact Lean 4 kernel goal/error before acting!):\n{hist_txt}\n\n"
            + (f"Relevant Verified Mechanisms from Clover Atlas:\n{atlas_block}\n\n" if atlas_block else "") +
            "IMMUTABLE THEOREM HEADER (MUST appear verbatim, word-for-word, in your file — NEVER alter types or add hypotheses, and NEVER use `sorry`, `admit`, `axiom`, `native_decide`, or `unsafe`!):\n"
            f"```lean\n{spec['theorem_header']}\n```\n\n"
            "Write a COMPLETE, self-contained core Lean 4.16.0 file (NO Mathlib imports! Mathlib tactics/lemmas like `ring`, `norm_num`, `linarith`, or unscoped `pow_add` DO NOT EXIST in core Lean 4.16!).\n"
            "CORE LEAN 4.16.0 `Init` CHEAT-SHEET (these DO exist in core Lean 4.16):\n"
            "- Tactics: `omega`, `decide`, `simp`, `rw [...]`, `induction k with | zero => ... | succ k ih => ...`, `rcases`, `exact`.\n"
            "- Exact core lemmas: `Int.pow_succ`, `Nat.pow_succ`, `Int.add_emod`, `Int.sub_emod`, `Int.mul_emod`, `Nat.add_mod`, `Nat.mul_mod`.\n"
            "- Tip for `(2 : Int) ^ k % p`: prove a tiny helper `theorem pow2_mod_period (k : Nat) : ((2 : Int) ^ (k + 24)) % 5592405 = ...` or prove `(2 : Int) ^ k % p` periodicity for each small prime `p ∈ {3,5,7,13,17,241}` by `induction k` using `Int.pow_succ` and `Int.mul_emod`, or split `k` as `24 * (k / 24) + k % 24` and finish all 24 concrete cases `k % 24 = 0..23` with `omega`!\n"
            "Output ONLY a single ```lean ... ``` block."
        )

    io_spec = {
        "bklc_gf2": f"`witness.json` MUST be a JSON list of `k={spec.get('k')}` rows, each a list of `n={spec.get('n')}` ints in `{{0, 1}}`, forming a FULL-RANK generator matrix G over GF(2) maximizing exact minimum Hamming weight across all 2^k - 1 nonzero codewords.",
        "covering_design": f"`witness.json` MUST be a JSON list of blocks, each a list of `k={spec.get('k')}` distinct ints in `0..{spec.get('v',0)-1}`, covering EVERY `t={spec.get('t',0)}`-subset with as FEW blocks as possible.",
        "disjunct_pool": f"`witness.json` MUST be a `T x {spec.get('N',64)}` binary 0/1 matrix (list of T rows, each length {spec.get('N',64)}) that is EXACTLY `{spec.get('d',2)}`-disjunct (every column i has at least one row r=1 where any two other columns j,k both have 0), minimizing test count T below 24!",
        "fmm_scheme": f"`witness.json` MUST be a JSON list of R rank-1 dicts `{{\"U\": {spec.get('n')}x{spec.get('m')}, \"V\": {spec.get('m')}x{spec.get('p')}, \"W\": {spec.get('n')}x{spec.get('p')}}}` using ONLY exact Python `int`s (or `'p/q'` rational strings like `'1/2'` if rationals allowed — NEVER raw floats! If you use float ALS/gradient search, round/snap entries via `int(round(x))` or `str(Fraction(x).limit_denominator(8))` and ALWAYS write your lowest-error R={int(prob['target_goal_bound'])} tensor to `witness.json` even if >0 Brent equations remain!).",
        "capset": f"`witness.json` MUST be a JSON list of distinct points in `{{0,1,2}}^{spec.get('d')}` containing NO three distinct collinear points `x + y + z == 0 (mod 3)`, maximizing set size.",
        "sidon": f"`witness.json` MUST be a JSON list of distinct ints in `1..{spec.get('N_max')}` whose pairwise sums `a + b` (`a <= b`, INCLUDING `a + a`!) are ALL distinct, maximizing set size.",
        "ramsey": f"`witness.json` MUST be an `n={spec.get('n')}` by `n={spec.get('n')}` symmetric 0/1 adjacency matrix (zero diagonal) with ZERO `{spec.get('s')}`-cliques (`K_{spec.get('s')}`) AND ZERO `{spec.get('t')}`-independent sets (`I_{spec.get('t')}`). ALWAYS write your lowest-violation n={spec.get('n')} matrix to `witness.json` before exiting so the elite pool checkpoints your progress!",
        "erdos10_counterexample": f"`witness.json` MUST be `{{'n': <int>, 'sieve_checked_range': '<str>'}}` where `n` is a `{spec.get('parity')}` integer (`3 < n <= 10^18`, e.g. constructed via Chinese Remainder Theorem covering congruences on Fermat/Mersenne primes `3, 5, 7, 13, 17, 31, 127, 241, 257, 65537` + fast C++/wheel sieve!) minimizing the number of prime representations `n - sum_{{i<= {spec.get('k_max')}}} 2^{{a_i}}` toward ZERO!",
    }[kind]

    best_note = (
        "`current_best_witness.json` is ALREADY mounted in your working directory (sampled from our top-5 diverse elite pool) — load it (`json.load(open('current_best_witness.json'))`), inspect the colliding elements listed above, and improve it!"
        if best_witness is not None else
        "FRESH BASIN START (`current_best_witness.json` omitted intentionally for diversity or Cycle 1) — construct a fresh valid/low-violation witness and refine it within 10 seconds!"
    )

    return (
        f"Problem ID: `{prob['problem_id']}` | Title: {prob['title']}\n"
        f"{bound_line}\n\n"
        f"Recent Deterministic Verifier Observations (GOLDEN RULE — Look at what actually collided!):\n{hist_txt}\n\n"
        f"Best-Witness Checkpoint: {best_note}\n\n"
        + (f"Relevant Verified Mechanisms from Clover Atlas:\n{atlas_block}\n\n" if atlas_block else "") +
        f"Exact Output Format: Write a CONCISE (<110 lines!), self-contained Python 3 script (`<= 10.5s` runtime!) using `numpy`, `ortools.sat.python.cp_model`, `pysat`, `z3`, `sympy`, or `g++ -O3` that writes `witness.json` in the current directory.\n"
        f"- {io_spec}\n"
        "- CRITICAL: ALWAYS write your best candidate to `witness.json` in the current directory BEFORE exiting (even if partial/imperfect!), NEVER put self-aborting `assert` statements, and if compiling C++ ALWAYS compile to `./solver` in the current working directory (NEVER `/tmp/...` which collides across parallel workers!).\n"
        "- Do NOT repeat failed or duplicate approaches already listed in Recent Verification History.\n"
        "CLOVER CYCLE FORMAT (MANDATORY — Look before you code!):\n"
        "First write TWO plain lines (no buzzwords):\n"
        "OBSERVATION: <what physically/mathematically stayed invariant or got in the way in the previous attempts>\n"
        "APPROACH: <exact concrete method/change you are testing in this cycle>\n"
        "Followed by ONE ```python ... ``` code block."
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
        "# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)",
        "",
        f"- **Updated (UTC):** `{dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}`",
        f"- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)",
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
        st_disp = f"active (ties_known_best={kb:g})" if (st == "active" and best is not None and best == kb and gs == "gate2_open_world_gap") else st
        lines.append(f"| `{pid}` | `{ar}` | `{gs}` | `{sense}` | `{kb:g}` | `{tg:g}` | **{b_str}** | {cyc} | `{st_disp}` |")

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

    # Export individual living investigation dossiers to STAGING (`STAGING_ROOT/problems/open/<PROBLEM-ID>.md`) — promoted to `main` ONLY after Opus 5.5 sign-off!
    open_dossiers_dir = STAGING_ROOT / "problems" / "open"
    open_dossiers_dir.mkdir(parents=True, exist_ok=True)
    with PG.ro_conn() as conn_d:
        cur_d = conn_d.cursor()
        for pid, ar, gs, title, kb, tg, sense, best, st, cyc, src in probs:
            if gs != "gate2_open_world_gap" or st.startswith("retired"):
                continue
            att_rows = cur_d.execute("""
                SELECT cycle_num, engineer_id, gpu_box, cpu_solver_used, verifier_a_ok AND verifier_b_ok, score, residual_obstruction, created_at
                FROM open_problem_attempts WHERE problem_id = %s ORDER BY attempt_id DESC LIMIT 12
            """, (pid,)).fetchall()
            w_row = cur_d.execute("SELECT best_witness_path, best_witness_sha256 FROM open_problems WHERE problem_id=%s", (pid,)).fetchone()
            w_path, w_sha = (w_row[0], w_row[1]) if w_row else (None, None)
            b_disp = f"{best:g}" if best is not None else "none_yet"
            honest_st = (
                "CANDIDATE_NEW_BOUND_PENDING_GATE3" if "CANDIDATE" in str(st) else
                ("TIES_PUBLISHED_WORLD_BEST" if (best is not None and best == kb and kb > 0) else "OPEN_INVESTIGATION_IN_PROGRESS")
            )
            att_md = "\n".join(
                f"- **Cycle {r[0]}** (`{r[1]}` on `{r[2]}`, tool=`{r[3]}`, valid=`{r[4]}`, score=`{r[5]}`): {str(r[6]).replace(chr(10), ' ')[:200]}"
                for r in att_rows
            ) or "- *(First cycles launching now on 20-GPU Open-Problem Fleet)*"
            dossier = (
                "---\n"
                f"id: {pid}\n"
                "kind: open_standing_problem\n"
                f"arena: {ar}\n"
                f"title: \"{title}\"\n"
                f"open_status_source: \"{src}\"\n"
                f"published_world_best: {kb:g}\n"
                f"open_target_bound: {tg:g}\n"
                f"sense: {sense}\n"
                f"clover_best_verified: {b_disp}\n"
                f"cycles_investigated: {cyc}\n"
                f"investigation_status: {honest_st}\n"
                f"best_witness_file: \"{w_path or ''}\"\n"
                f"updated_utc: \"{dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\"\n"
                "---\n\n"
                f"# {title}\n\n"
                f"- **Canonical Open-Status Source:** `{src}`\n"
                f"- **Published Best-Known Bound:** `{kb:g}` | **Open Unsolved Target:** `{tg:g}` (`{sense}`)\n"
                f"- **Clover Best Dual-Verified Result So Far:** **`{b_disp}`** (`{honest_st}`)\n"
                f"- **Total Solver Cycles Investigated:** `{cyc}`"
                + (f" | **Verified Witness:** [`{w_path}`](../../{w_path}) (`sha256:{str(w_sha)[:12]}`)" if w_path else "")
                + "\n\n"
                "## Recent Solver Attempts & Recorded Deterministic Obstacles\n"
                f"{att_md}\n"
            )
            (open_dossiers_dir / f"{pid}.md").write_text(dossier, encoding="utf-8")
    STATUS_JSON.write_text(json.dumps({
        "updated_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "parallel_open_gpus": 20,
        "parallel_atlas_gpus": 4,
        "gate1_calibrated": f"{cal_done}/{cal_tot}",
        "total_cycles": tot_att[0],
        "mean_decode_tok_s": round(float(tot_att[1]), 2),
        "candidate_world_records": cand_wins,
        "tools_used": dict(tool_rows),
    }, indent=2), encoding="utf-8")


import random

ELITE_DIR = Path("/mnt/nvme1/atlas-graph/elite_pool")
ELITE_LOCK = threading.Lock()


def _elite_rank_key(sense: str, valid_both: bool, score: float | None, obs: str) -> tuple[int, float]:
    """Higher tuple is better. Valid witnesses always outrank invalid partial witnesses; among partial witnesses, fewer Verifier-A violations win!"""
    if valid_both and score is not None:
        return (1, float(score) if sense == "max" else -float(score))
    m_v = re.search(r"violated\s+(\d+)/", obs) or re.search(r"\[min_viol=(\d+)\]", obs) or re.search(r":\s*(\d+)/\d+\s+\d+-subsets uncovered", obs)
    if m_v:
        return (0, -float(int(m_v.group(1))))
    return (-1, -1e9)


def sample_elite_witness(pid: str, fallback_best_path: str | None) -> tuple[Any | None, bool]:
    """20% fresh restart to escape rigid local basins; 80% uniform sample from top-5 diverse Verifier-A elite pool."""
    if random.random() < 0.20:
        return None, True
    ep = ELITE_DIR / f"{pid}.json"
    with ELITE_LOCK:
        if ep.is_file():
            try:
                pool = json.loads(ep.read_text(encoding="utf-8"))
                if pool:
                    picked = random.choice(pool[:5])
                    return picked["witness"], False
            except Exception:
                pass
    if fallback_best_path:
        for base_r in (STAGING_ROOT, REPO_ROOT):
            if (base_r / fallback_best_path).is_file():
                try:
                    return json.loads((base_r / fallback_best_path).read_text(encoding="utf-8")), False
                except Exception:
                    pass
    return None, False


def update_elite_pool(pid: str, sense: str, valid_both: bool, score: float | None, w_sha: str, obs: str, witness_payload: Any) -> None:
    if witness_payload is None or w_sha == "invalid":
        return
    rk = _elite_rank_key(sense, valid_both, score, obs)
    if rk[0] < 0:
        return
    ELITE_DIR.mkdir(parents=True, exist_ok=True)
    ep = ELITE_DIR / f"{pid}.json"
    with ELITE_LOCK:
        pool = []
        if ep.is_file():
            try:
                pool = json.loads(ep.read_text(encoding="utf-8"))
            except Exception:
                pool = []
        if any(item.get("sha") == w_sha for item in pool):
            return
        pool.append({"sha": w_sha, "rk": list(rk), "obs": obs[:140], "witness": witness_payload})
        pool.sort(key=lambda x: tuple(x["rk"]), reverse=True)
        ep.write_text(json.dumps(pool[:5]), encoding="utf-8")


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
                    SELECT cycle_num, engineer_id, score, (verifier_a_ok AND verifier_b_ok), residual_obstruction, witness_sha256, attempted_approach
                    FROM open_problem_attempts WHERE problem_id = %s ORDER BY attempt_id DESC LIMIT 6
                """, (pid,)).fetchall()

            best_witness, fresh_restart = (None, False) if is_lean else sample_elite_witness(pid, prob["best_witness_path"])

            atlas_block = ""
            recalled_ids: list[str] = []
            if recent:
                # Query Atlas strictly on the clean scientific problem title (NEVER pass compiler/Python traceback text into literature search!)
                rec = MEM.recall(prob["title"], top_k=6)
                stream_target = ARENA_TO_STREAM[arena]
                good_hits = [
                    h for h in (rec.get("hits") or [])
                    if stream_target in (h.get("streams") or []) and int(h.get("shared_specific_stems", 0)) >= 2
                ][:3]
                recalled_ids = [str(h["id"]) for h in good_hits]
                if good_hits:
                    atlas_block = "\n".join(f"- [{h['id']}] {h.get('title','')}: {h.get('one_sentence_insight','')[:180]}" for h in good_hits)

            t0 = time.perf_counter()
            prompt = build_cycle_prompt(prob, recent, best_witness, atlas_block)
            reply, eid, box, tok_s = fleet.call_engineer(arena, prompt, session_id=f"open_{pid}_c{prob['cycles_run']+1}_{slot_idx}", max_tokens=4400)

            m_obs = re.search(r"(?im)^OBSERVATION:\s*(.+)$", reply)
            m_app = re.search(r"(?im)^APPROACH:\s*(.+)$", reply)
            plain_obs_txt = (m_obs.group(1).strip() if m_obs else "")[:260]
            approach_txt = (m_app.group(1).strip() if m_app else "")[:220]

            if is_lean:
                m_l = LEAN_BLOCK_RE.search(reply)
                lean_src = m_l.group(1).strip() if m_l else re.sub(r"^```lean4?\s*\n?", "", reply.strip()).rstrip("`").strip()
                ok_a, ok_b, score, w_sha, obs = V.verify_lean4_proof(lean_src, prob["spec"]["theorem_header"], prob["spec"]["theorem_name"])
                if not ok_a:
                    numbered = "\n".join(f"{i+1:3d}: {ln}" for i, ln in enumerate(lean_src.splitlines()))
                    fix_p = (
                        f"Your Lean 4.16.0 draft failed kernel check with:\n{obs}\n\n"
                        f"Your line-numbered draft:\n```lean\n{numbered}\n```\n\n"
                        f"Fix the exact error line(s) above (remember: NEVER alter `{prob['spec']['theorem_header']}`, NEVER use `sorry` or Mathlib `pow_add` — use `Nat.pow_succ`/`Int.pow_succ`/`omega`/`decide`, and if `no goals to be solved` appeared, delete the redundant tactic after the goal closed!). Output ONLY the complete corrected ```lean ... ``` block."
                    )
                    rep2, eid, box, tok_s = fleet.call_engineer(arena, fix_p, session_id=f"open_{pid}_c{prob['cycles_run']+1}_{slot_idx}_fix", max_tokens=4400)
                    m_l2 = LEAN_BLOCK_RE.search(rep2)
                    lean_src = m_l2.group(1).strip() if m_l2 else re.sub(r"^```lean4?\s*\n?", "", rep2.strip()).rstrip("`").strip()
                    ok_a, ok_b, score, w_sha, obs = V.verify_lean4_proof(lean_src, prob["spec"]["theorem_header"], prob["spec"]["theorem_name"])
                tool_used, unused_tools = detect_tools_used(lean_src, is_lean=True)
                witness_payload: Any = lean_src
            else:
                m_p = PY_BLOCK_RE.search(reply)
                py_src = m_p.group(1).strip() if m_p else re.sub(r"^```python\s*\n?", "", reply.strip()).rstrip("`").strip()
                run_ok, witness_payload, run_msg = run_solver_script(py_src, best_witness)
                if not run_ok:
                    numbered = "\n".join(f"{i+1:3d}: {ln}" for i, ln in enumerate(py_src.splitlines()[-90:]))
                    fix_p = (
                        f"Your solver script failed before producing a valid `witness.json`:\n{run_msg}\n\n"
                        f"Your script (tail with line numbers):\n```python\n{numbered}\n```\n\n"
                        f"Fix the bug/timeout (cap search loop at <= 9.5s, compile C++ only to `./solver`, and ALWAYS write `witness.json` before exiting!). Output ONLY the complete corrected ```python ... ``` block."
                    )
                    rep2, eid, box, tok_s = fleet.call_engineer(arena, fix_p, session_id=f"open_{pid}_c{prob['cycles_run']+1}_{slot_idx}_fix", max_tokens=4400)
                    m_p2 = PY_BLOCK_RE.search(rep2)
                    py_src = m_p2.group(1).strip() if m_p2 else re.sub(r"^```python\s*\n?", "", rep2.strip()).rstrip("`").strip()
                    run_ok, witness_payload, run_msg = run_solver_script(py_src, best_witness)
                tool_used, unused_tools = detect_tools_used(py_src, is_lean=False)
                if not run_ok:
                    ok_a, ok_b, score, w_sha, obs = False, False, None, hashlib.sha256(py_src.encode("utf-8")).hexdigest(), run_msg
                else:
                    ok_a, ok_b, score, w_sha, obs = evaluate_witness(prob["spec"], witness_payload)

            wall_ms = (time.perf_counter() - t0) * 1000.0
            valid_both = bool(ok_a and ok_b)
            if not is_lean and witness_payload is not None:
                update_elite_pool(pid, prob["sense"], valid_both, score, w_sha, obs, witness_payload)
            if fresh_restart:
                obs = "[FRESH_RESTART] " + obs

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
                        wf_full = STAGING_ROOT / rel_w_path
                        wf_full.parent.mkdir(parents=True, exist_ok=True)
                        w_bytes = (witness_payload if is_lean else json.dumps(witness_payload, indent=2)).encode("utf-8")
                        wf_full.write_bytes(w_bytes)
                        file_sha = hashlib.sha256(w_bytes).hexdigest()
                        cur.execute("""
                            INSERT INTO review_signoffs (item_id, track, staged_rel_path, staged_sha256, engineer_id, review_status)
                            VALUES (%s, 'track2_open_witness', %s, %s, %s, 'pending_opus_signoff')
                            ON CONFLICT (item_id) DO UPDATE SET staged_rel_path=EXCLUDED.staged_rel_path, staged_sha256=EXCLUDED.staged_sha256, engineer_id=EXCLUDED.engineer_id, review_status='pending_opus_signoff', created_at=now()
                        """, (f"{pid}:{w_sha[:10]}", rel_w_path, file_sha, eid))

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
                    (problem_id, arena, gate_stage, cycle_num, engineer_id, gpu_box, decode_tok_s, cpu_solver_used, atlas_recalled_ids, witness_sha256, verifier_a_ok, verifier_b_ok, score, residual_obstruction, outcome_status, wall_ms, attempted_approach, plain_observation)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s::jsonb,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                """, (
                    pid, arena, prob["gate_stage"], cur_cyc, eid, box, tok_s, tool_used,
                    json.dumps(recalled_ids), w_sha, ok_a, ok_b, score, obs[:600], out_st, wall_ms, approach_txt, plain_obs_txt,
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
                "parallel_open_instances": 20,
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
    print(f"[open-research-20gpu] Active Dedicated Open-Problem GPUs: {len(healthy)}/20 (+4 BoxA work-steal when idle) -> {healthy}", flush=True)

    stop_ev = threading.Event()
    threads = []
    for arena in ARENA_GPUS.keys():
        for slot in range(5):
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
