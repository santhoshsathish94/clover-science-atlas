# Clover Open-Standing-Problems Discovery Ledger (Live 12-GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 11:53:45 UTC`
- **Fleet Partition:** `12 GPUs` Loop 1 (Research-Paper Atlas `eng-00..11`) + `12 GPUs` Loop 2 (Open-Problem Discovery `eng-12..23` + `k3` 32 CPU threads)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `692` (mean decode `86.0 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `82`
- **Solver Tools Used Across Attempts:** `numpy` (216), `lean4_kernel` (185), `g++_native+numpy` (153), `ortools_cpsat+numpy` (36), `sympy+numpy` (26), `scipy+numpy` (13), `g++_native` (12), `ortools_cpsat+g++_native+numpy` (10), `python_stdlib` (6), `ortools_cpsat` (4)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 50 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **—** | 0 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 25 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 25 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 25 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 25 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 77 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 103 | `active` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 60 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 62 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 54 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 51 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 52 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 28 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 28 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `eng-19` (BoxE) | 87.1 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_r0d9x60l/Check.lean:9:40: error: tactic 'rewrite' failed, did not find instance of the patter |
| `CAL-FMM-2x2x2-Z` | `eng-17` (BoxE) | 81.7 | `numpy` | `False` | 9999 | factors must be a non-empty list of {'U','V','W'} rank-1 terms |
| `OPEN-FMM-3x3x4-Q` | `eng-15` (BoxD) | 83.9 | `numpy` | `False` | — | [FRESH_RESTART] Script runtime error: ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `eng-13` (BoxD) | 88.1 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_e4x665wy/Check.lean:9:52: error: tactic 'rewrite' failed, did not find instance of the patter |
| `OPEN-RAMSEY-R3-10-N40` | `eng-19` (BoxE) | 85.4 | `numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=40 vertices (got bad) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-12` (BoxD) | 87.6 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_9nouoad0/Check.lean:6:4: error: omega could not prove the goal: / /tmp/clover_lean4_9nouoad0/ |
| `OPEN-RAMSEY-R3-10-N40` | `eng-18` (BoxE) | 86.2 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=40 vertices (got bad) |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `eng-13` (BoxD) | 87.8 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_3a438u4p/Check.lean:7:5: error: unknown tactic / /tmp/clover_lean4_3a438u4p/Check.lean:5:10:  |
| `OPEN-BKLC-GF2-32-14` | `eng-12` (BoxD) | 88.1 | `g++_native+numpy` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `eng-13` (BoxD) | 87.5 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_wtij5o5m/Check.lean:6:16: error: unsolved goals / /tmp/clover_lean4_wtij5o5m/Check.lean:1:175 |
| `OPEN-BKLC-GF2-35-10` | `eng-14` (BoxD) | 84.2 | `g++_native+numpy` | `True` | 11 | [DUPLICATE_WITNESS sha=995c6f66] Exact d_min=11 across all 1023 nonzero codewords (13 words stuck at weight 11: wt=11 from XOR(rows [0, |
| `CAL-BKLC-GF2-24-12` | `eng-16` (BoxE) | 81.4 | `numpy` | `False` | — | Script runtime error: AssertionError: Factorization check failed: [1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, |
| `OPEN-CAPSET-F3-6` | `eng-18` (BoxE) | 86.8 | `g++_native+numpy` | `False` | — | Script runtime error: Fallback witness written (/                        ~~~~~~~~~~^) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-19` (BoxE) | 85.6 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_ce2bks7w/Check.lean:15:9: error: unknown tactic |
