# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:55:51 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `1307` (mean decode `85.3 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `160`
- **Solver Tools Used Across Attempts:** `numpy` (408), `g++_native+numpy` (333), `lean4_kernel` (314), `ortools_cpsat+numpy` (60), `scipy+numpy` (42), `sympy+numpy` (35), `g++_native` (35), `ortools_cpsat+g++_native+numpy` (16), `python_stdlib` (10), `z3+numpy` (7)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 88 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 47 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 47 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 44 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 41 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 43 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 205 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 124 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 121 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 109 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 100 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 101 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 50 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 56 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-RAMSEY-R3-10-N40` | `eng-14` (BoxD) | 84.3 | `numpy` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `CAL-BKLC-GF2-24-12` | `eng-04` (BoxB) | 84.6 | `g++_native` | `False` | — | Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail:  |
| `OPEN-CAPSET-F3-6` | `eng-14` (BoxD) | 89.5 | `numpy` | `False` | 0 | vectors must be a non-empty list of points in {0,1,2}^d |
| `OPEN-RAMSEY-R3-10-N40` | `eng-18` (BoxE) | 86.9 | `numpy` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-19` (BoxE) | 82.7 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_k69hzo2a/Check.lean:11:12: error: unknown constant 'Int.pow_add' / /tmp/clover_lean4_k69hzo2a |
| `OPEN-RAMSEY-R4-6-N36` | `eng-09` (BoxC) | 84.0 | `numpy` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `OPEN-BKLC-GF2-36-11` | `eng-11` (BoxC) | 82.2 | `g++_native+numpy` | `True` | 10 | [FRESH_RESTART] Exact d_min=10 across all 2047 nonzero codewords (20 words stuck at weight 10: wt=10 from XOR(rows [1, 2, 3, 4, 7]) sup |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `eng-16` (BoxE) | 87.9 | `numpy` | `False` | 32 | [FRESH_RESTART] [min_viol=5+] 32x64 pooling matrix is NOT 2-disjunct: patient 0 masked by positive pair (1,2); patient 0 masked by posi |
| `CAL-FMM-2x2x2-Z` | `eng-13` (BoxD) | 80.8 | `sympy+numpy` | `False` | — | Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail: Found: current_best_witness.json (568 |
| `CAL-FMM-2x2x3-Z` | `eng-07` (BoxB) | 86.2 | `numpy` | `False` | — | Script runtime error: T=[[[2, 1, 1], [0, 1, 0]], [[1, 0, 0], [1, 2, 1]]] (R=[[[1, 0, 0], [0, 0, 0]], [[0, 0, 0], [0, 0, 0]]]) |
| `OPEN-FMM-3x3x4-Q` | `eng-17` (BoxE) | 80.4 | `scipy+numpy` | `False` | — | Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail:  |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-19` (BoxE) | 78.2 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_gh_i4myj/Check.lean:23:37: error: unknown identifier 'pow_add' / /tmp/clover_lean4_gh_i4myj/C |
| `OPEN-BKLC-GF2-32-14` | `eng-16` (BoxE) | 87.1 | `g++_native+numpy` | `True` | 6 | [DUPLICATE_WITNESS sha=1fe4e357] Exact d_min=6 across all 16383 nonzero codewords (3 words stuck at weight 6: wt=6 from XOR(rows [0]) s |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-15` (BoxD) | 83.3 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_3kgwo79e/Check.lean:9:19: error: unknown tactic / /tmp/clover_lean4_3kgwo79e/Check.lean:9:15: |
