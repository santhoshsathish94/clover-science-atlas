# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:58:54 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `8 / 10` | **Total Solver Cycles Run:** `1354` (mean decode `85.3 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `166`
- **Solver Tools Used Across Attempts:** `numpy` (423), `g++_native+numpy` (347), `lean4_kernel` (327), `ortools_cpsat+numpy` (61), `scipy+numpy` (42), `sympy+numpy` (35), `g++_native` (35), `ortools_cpsat+g++_native+numpy` (17), `python_stdlib` (13), `z3+numpy` (7)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **8** | 90 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 49 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 49 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **8** | 49 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 44 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 46 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 218 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 125 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 124 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 112 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 104 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 104 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 52 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 57 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-BKLC-GF2-36-11` | `eng-04` (BoxB) | 85.7 | `g++_native+numpy` | `True` | 10 | [DUPLICATE_WITNESS sha=ff88895e] Exact d_min=10 across all 2047 nonzero codewords (11 words stuck at weight 10: wt=10 from XOR(rows [0, |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-16` (BoxE) | 82.0 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_5hs6aao_/Check.lean:1:0: error: unexpected identifier; expected command / /tmp/clover_lean4_5 |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-19` (BoxE) | 82.3 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_43t5yfdd/Check.lean:8:12: error: tactic 'rewrite' failed, did not find instance of the patter |
| `OPEN-BKLC-GF2-33-14` | `eng-05` (BoxB) | 83.8 | `numpy` | `True` | 7 | [DUPLICATE_WITNESS sha=f90ed5f3] Exact d_min=7 across all 16383 nonzero codewords (6 words stuck at weight 7: wt=7 from XOR(rows [9]) s |
| `OPEN-BKLC-GF2-32-14` | `eng-09` (BoxC) | 81.9 | `g++_native+numpy` | `True` | 7 | [DUPLICATE_WITNESS sha=b253ea6f] Exact d_min=7 across all 16383 nonzero codewords (11 words stuck at weight 7: wt=7 from XOR(rows [0, 5 |
| `OPEN-RAMSEY-R3-10-N40` | `eng-17` (BoxE) | 85.1 | `numpy` | `False` | 0 | [FRESH_RESTART] Adjacency matrix must have EXACTLY n=40 vertices (got bad) |
| `CAL-FMM-2x2x3-Z` | `eng-13` (BoxD) | 80.3 | `numpy` | `False` | 8 | Rank-8 attempt violated 10/144 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=2 (expected 1); C[0,0] coeff of A[0,1]B[1,0 |
| `OPEN-RAMSEY-R4-6-N36` | `eng-14` (BoxD) | 91.0 | `numpy` | `False` | -150 | [min_viol=150] Graph on n=36 has 150+ I_6 indep-sets (e.g. [[0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 9]]) |
| `CAL-FMM-2x2x2-Z` | `eng-15` (BoxD) | 89.5 | `numpy` | `False` | — | Script runtime error: SyntaxError: closing parenthesis ']' does not match opening parenthesis '(' (^) |
| `OPEN-BKLC-GF2-35-10` | `eng-04` (BoxB) | 89.5 | `g++_native+numpy` | `True` | 11 | Exact d_min=11 across all 1023 nonzero codewords (15 words stuck at weight 11: wt=11 from XOR(rows [0, 2, 3, 4]) supported on cols [3,  |
| `OPEN-BKLC-GF2-33-14` | `eng-05` (BoxB) | 86.0 | `g++_native+numpy` | `True` | 7 | [DUPLICATE_WITNESS sha=f90ed5f3] Exact d_min=7 across all 16383 nonzero codewords (6 words stuck at weight 7: wt=7 from XOR(rows [9]) s |
| `CAL-FMM-2x2x2-Z` | `eng-10` (BoxC) | 77.2 | `numpy` | `False` | — | Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail: Cyclic reconstruction with all-ones:  |
| `CAL-BKLC-GF2-24-12` | `eng-07` (BoxB) | 85.7 | `ortools_cpsat+numpy` | `True` | 8 | Exact d_min=8 across all 4095 nonzero codewords (759 words stuck at weight 8: wt=8 from XOR(rows [0]) supported on cols [0, 1, 5, 6, 7, |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-19` (BoxE) | 81.6 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_f88cwm2v/Check.lean:30:9: error: unknown tactic / /tmp/clover_lean4_f88cwm2v/Check.lean:17:10 |
