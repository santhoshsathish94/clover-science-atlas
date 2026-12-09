# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 13:36:34 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `8 / 10` | **Total Solver Cycles Run:** `1887` (mean decode `85.5 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `251`
- **Solver Tools Used Across Attempts:** `numpy` (536), `g++_native+numpy` (518), `lean4_kernel` (348), `g++_native` (152), `ortools_cpsat+numpy` (77), `scipy+numpy` (67), `python_stdlib` (53), `sympy+numpy` (42), `ortools_cpsat+g++_native+numpy` (22), `z3+numpy` (9)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **8** | 90 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 75 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **8** | 81 | `active (ties_known_best=8)` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **8** | 72 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 69 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 71 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 63 | `active` |
| `OPEN-ERDOS-10-GS-ODD-K3` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 64 | `active` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 239 | `retired_solved_calibration` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 132 | `retired_solved_calibration` |
| `OPEN-CAPSET-F3-8` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `512` | `513` | **275** | 53 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 157 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 156 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 109 | `retired_solved_calibration` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 110 | `retired_solved_calibration` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 107 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 108 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-BKLC-GF2-35-10` | `eng-13` (BoxD) | 85.5 | `g++_native+numpy` | `True` | 10 | Exact d_min=10 across all 1023 nonzero codewords (9 words stuck at weight 10: wt=10 from XOR(rows [0, 1, 3, 5]) supported on cols [2, 5 |
| `OPEN-RAMSEY-R4-6-N36` | `eng-17` (BoxE) | 85.6 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `OPEN-BKLC-GF2-32-14` | `eng-16` (BoxE) | 82.3 | `g++_native+numpy` | `True` | 7 | [DUPLICATE_WITNESS sha=bfd60462] Exact d_min=7 across all 16383 nonzero codewords (14 words stuck at weight 7: wt=7 from XOR(rows [0, 1 |
| `OPEN-FMM-3x3x3-Z` | `eng-11` (BoxC) | 70.8 | `g++_native+numpy` | `False` | — | [FRESH_RESTART] Script runtime error: subprocess.CalledProcessError: Command '['g++', '-O3', '-o', 'solver', 'solver.cpp']' returned no |
| `OPEN-ERDOS-10-GS-ODD-K3` | `eng-19` (BoxE) | 82.5 | `python_stdlib` | `False` | — | Script runtime error: SyntaxError: invalid character '≤' (U+2264) (^) |
| `OPEN-RAMSEY-R4-6-N36` | `eng-15` (BoxD) | 88.3 | `g++_native+numpy` | `False` | 0 | [FRESH_RESTART] Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `OPEN-CAPSET-F3-8` | `eng-14` (BoxD) | 88.5 | `g++_native` | `False` | 0 | vectors must be a non-empty list of points in {0,1,2}^d |
| `OPEN-ERDOS-10-GS-ODD-K3` | `eng-05` (BoxB) | 85.5 | `python_stdlib` | `False` | -250 | [FRESH_RESTART] [min_viol=250] n=999999999999999989 has 250+ prime representations (e.g. 999999999999999989 = 999999999999999989(prime) |
| `OPEN-BKLC-GF2-35-10` | `eng-17` (BoxE) | 87.7 | `g++_native+numpy` | `True` | 5 | Exact d_min=5 across all 1023 nonzero codewords (1 words stuck at weight 5: wt=5 from XOR(rows [0, 1, 7]) supported on cols [0, 2, 5, 6 |
| `OPEN-RAMSEY-R3-10-N40` | `eng-15` (BoxD) | 83.4 | `ortools_cpsat` | `False` | — | [FRESH_RESTART] Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail:  |
| `OPEN-CAPSET-F3-8` | `eng-14` (BoxD) | 84.1 | `g++_native` | `True` | 268 | [FRESH_RESTART] Valid cap-set in F_3^8 of size 268 (0 collinear triples) |
| `OPEN-RAMSEY-R3-10-N40` | `eng-13` (BoxD) | 84.6 | `ortools_cpsat+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=40 vertices (got bad) |
| `OPEN-ERDOS-10-GS-ODD-K3` | `eng-07` (BoxB) | 87.3 | `python_stdlib` | `False` | — | Script runtime error: SyntaxError: unterminated triple-quoted string literal (detected at line 40) (^) |
| `OPEN-CAPSET-F3-8` | `eng-16` (BoxE) | 87.5 | `g++_native` | `True` | 275 | [DUPLICATE_WITNESS sha=c7ab65db] Valid cap-set in F_3^8 of size 275 (0 collinear triples) |
