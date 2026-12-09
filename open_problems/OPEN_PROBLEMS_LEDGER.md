# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 13:08:05 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `8 / 10` | **Total Solver Cycles Run:** `1466` (mean decode `85.2 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `181`
- **Solver Tools Used Across Attempts:** `numpy` (445), `g++_native+numpy` (384), `lean4_kernel` (348), `ortools_cpsat+numpy` (66), `scipy+numpy` (49), `g++_native` (46), `sympy+numpy` (36), `ortools_cpsat+g++_native+numpy` (19), `python_stdlib` (16), `z3+numpy` (9)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **8** | 90 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 54 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 59 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **8** | 54 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 52 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 52 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 3 | `active` |
| `OPEN-ERDOS-10-GS-ODD-K3` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 3 | `active` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 239 | `retired_solved_calibration` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 132 | `retired_solved_calibration` |
| `OPEN-CAPSET-F3-8` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `512` | `513` | **—** | 3 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 130 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 121 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 109 | `retired_solved_calibration` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 110 | `retired_solved_calibration` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 60 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 64 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-ERDOS-10-GS-ODD-K3` | `eng-17` (BoxE) | 92.3 | `g++_native` | `False` | — | Script runtime error: subprocess.CalledProcessError: Command '['g++', '-O3', '-o', 'solver', 'solver.cpp']' returned non-zero exit stat |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `eng-12` (BoxD) | 89.3 | `g++_native` | `False` | -4 | [min_viol=4+] n=14958 IS representable (not a counterexample): 14958 = 14957(prime) + 2^0; 14958 = 13933(prime) + 2^0 + 2^10; 14958 = 1 |
| `OPEN-BKLC-GF2-32-14` | `eng-07` (BoxB) | 86.5 | `g++_native+numpy` | `True` | 7 | [FRESH_RESTART] Exact d_min=7 across all 16383 nonzero codewords (15 words stuck at weight 7: wt=7 from XOR(rows [1, 3, 4, 6, 8, 9]) su |
| `OPEN-CAPSET-F3-8` | `eng-16` (BoxE) | 87.1 | `numpy` | `False` | 0 | vectors must be a non-empty list of points in {0,1,2}^d |
| `OPEN-BKLC-GF2-36-11` | `eng-15` (BoxD) | 87.5 | `g++_native+numpy` | `False` | — | [FRESH_RESTART] Script runtime error: NameError: name 'K' is not defined (^) |
| `OPEN-FMM-3x3x4-Q` | `eng-13` (BoxD) | 81.0 | `ortools_cpsat+numpy` | `False` | — | [FRESH_RESTART] Script runtime error: IndentationError: expected an indented block after 'else' statement on line 70 (# The matrix mult |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `eng-12` (BoxD) | 88.3 | `g++_native` | `False` | -4 | [min_viol=4+] n=14 IS representable (not a counterexample): 14 = 13(prime) + 2^0; 14 = 11(prime) + 2^0 + 2^1; 14 = 5(prime) + 2^0 + 2^3 |
| `OPEN-FMM-3x3x3-Z` | `eng-05` (BoxB) | 83.9 | `numpy` | `False` | 22 | Rank-22 attempt violated 205/729 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,1]=-1 (expected 0); C[0,0] coeff of A[0,0]B[ |
| `OPEN-BKLC-GF2-32-14` | `eng-07` (BoxB) | 88.0 | `g++_native+numpy` | `True` | 7 | [DUPLICATE_WITNESS sha=b253ea6f] Exact d_min=7 across all 16383 nonzero codewords (11 words stuck at weight 7: wt=7 from XOR(rows [0, 5 |
| `OPEN-CAPSET-F3-8` | `eng-16` (BoxE) | 87.7 | `g++_native` | `False` | 1641 | Invalid cap-set (1641 unique pts in F_3^8): 3-term line x+y+z=0 mod 3 found at [((0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 1, 1), (0 |
| `OPEN-ERDOS-10-GS-ODD-K3` | `eng-06` (BoxB) | 92.0 | `g++_native` | `False` | 0 | Candidate n=1000000000000000001 must satisfy 3 < n <= 10^18 for fast exhaustive verification |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `eng-12` (BoxD) | 90.5 | `g++_native` | `False` | -4 | [min_viol=4+] n=14958 IS representable (not a counterexample): 14958 = 14957(prime) + 2^0; 14958 = 13933(prime) + 2^0 + 2^10; 14958 = 1 |
| `OPEN-BKLC-GF2-33-14` | `eng-04` (BoxB) | 86.9 | `g++_native+numpy` | `True` | 8 | [DUPLICATE_WITNESS sha=12fc2fb0] Exact d_min=8 across all 16383 nonzero codewords (32 words stuck at weight 8: wt=8 from XOR(rows [1, 2 |
| `OPEN-FMM-3x3x3-Z` | `eng-12` (BoxD) | 88.0 | `scipy+numpy` | `False` | 23 | Rank-23 attempt violated 729/729 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=33586285001796550132049072009108283169478 |
