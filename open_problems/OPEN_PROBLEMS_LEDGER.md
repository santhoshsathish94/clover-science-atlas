# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 13:11:09 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `8 / 10` | **Total Solver Cycles Run:** `1517` (mean decode `85.3 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `191`
- **Solver Tools Used Across Attempts:** `numpy` (459), `g++_native+numpy` (395), `lean4_kernel` (348), `ortools_cpsat+numpy` (70), `g++_native` (53), `scipy+numpy` (52), `sympy+numpy` (36), `python_stdlib` (24), `ortools_cpsat+g++_native+numpy` (19), `z3+numpy` (9)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **8** | 90 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 58 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 62 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **8** | 55 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 54 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 54 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 12 | `active` |
| `OPEN-ERDOS-10-GS-ODD-K3` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 11 | `active` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 239 | `retired_solved_calibration` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 132 | `retired_solved_calibration` |
| `OPEN-CAPSET-F3-8` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `512` | `513` | **256** | 7 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 132 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 125 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 109 | `retired_solved_calibration` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 110 | `retired_solved_calibration` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 68 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 68 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-FMM-3x3x3-Z` | `eng-08` (BoxC) | 84.1 | `g++_native+numpy` | `False` | — | Script runtime error: IndexError: index 3 is out of bounds for axis 1 with size 3 (~^^^^^^^^^^) |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `eng-13` (BoxD) | 87.7 | `python_stdlib` | `False` | — | Script runtime error: SyntaxError: unterminated string literal (detected at line 41) (^) |
| `OPEN-FMM-3x3x3-Z` | `eng-18` (BoxE) | 82.1 | `python_stdlib` | `False` | 27 | Rank-27 attempt violated 36/729 exact Brent equations over Q/Z: C[0,1] coeff of A[0,0]B[0,1]=0 (expected 1); C[0,1] coeff of A[0,1]B[1, |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `eng-06` (BoxB) | 85.0 | `sympy+g++_native` | `False` | -4 | [min_viol=4+] n=999999999999999998 IS representable (not a counterexample): 999999999999999998 = 999999999999999989(prime) + 2^0 + 2^3; |
| `OPEN-RAMSEY-R4-6-N36` | `eng-14` (BoxD) | 89.6 | `numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `eng-19` (BoxE) | 85.3 | `g++_native` | `False` | -4 | [min_viol=4+] n=1117175146 IS representable (not a counterexample): 1117175146 = 1117175107(prime) + 2^0 + 2^1 + 2^2 + 2^5; 1117175146  |
| `OPEN-ERDOS-10-GS-ODD-K3` | `eng-07` (BoxB) | 93.0 | `g++_native` | `False` | — | Script runtime error: subprocess.CalledProcessError: Command '['g++', '-O3', '-o', 'solver', 'solver.cpp']' returned non-zero exit stat |
| `OPEN-BKLC-GF2-35-10` | `eng-04` (BoxB) | 87.4 | `g++_native+numpy` | `True` | 9 | [FRESH_RESTART] Exact d_min=9 across all 1023 nonzero codewords (2 words stuck at weight 9: wt=9 from XOR(rows [0, 2, 3, 4, 8, 9]) supp |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `eng-06` (BoxB) | 89.0 | `python_stdlib` | `False` | — | Script runtime error: SyntaxError: unterminated string literal (detected at line 30) (^) |
| `OPEN-RAMSEY-R4-6-N36` | `eng-14` (BoxD) | 86.7 | `g++_native+numpy` | `False` | — | Script runtime error: TypeError: not enough arguments for format string (^^^^) |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `eng-13` (BoxD) | 86.5 | `python_stdlib` | `False` | — | Script runtime error: SyntaxError: invalid character '≤' (U+2264) (^) |
| `OPEN-FMM-3x3x4-Q` | `eng-17` (BoxE) | 86.6 | `g++_native+numpy` | `False` | — | [FRESH_RESTART] Script runtime error: ValueError: operand has more dimensions than subscripts given in einstein sum, but no '...' ellip |
| `OPEN-CAPSET-F3-8` | `eng-15` (BoxD) | 89.5 | `numpy` | `False` | 0 | vectors must be a non-empty list of points in {0,1,2}^d |
| `OPEN-ERDOS-10-GS-ODD-K3` | `eng-16` (BoxE) | 85.5 | `g++_native` | `False` | -4 | [min_viol=4+] n=1000000027 IS representable (not a counterexample): 1000000027 = 1000000021(prime) + 2^1 + 2^2; 1000000027 = 1000000009 |
