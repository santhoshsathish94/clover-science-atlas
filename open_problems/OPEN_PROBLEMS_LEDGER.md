# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 13:16:26 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `8 / 10` | **Total Solver Cycles Run:** `1598` (mean decode `85.3 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `204`
- **Solver Tools Used Across Attempts:** `numpy` (476), `g++_native+numpy` (424), `lean4_kernel` (348), `g++_native` (75), `ortools_cpsat+numpy` (72), `scipy+numpy` (53), `sympy+numpy` (36), `python_stdlib` (29), `ortools_cpsat+g++_native+numpy` (22), `z3+numpy` (9)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **8** | 90 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 62 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 66 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **8** | 61 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 56 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 57 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 24 | `active` |
| `OPEN-ERDOS-10-GS-ODD-K3` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 24 | `active` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 239 | `retired_solved_calibration` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 132 | `retired_solved_calibration` |
| `OPEN-CAPSET-F3-8` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `512` | `513` | **265** | 16 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 136 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 134 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 109 | `retired_solved_calibration` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 110 | `retired_solved_calibration` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 75 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 76 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-RAMSEY-R4-6-N36` | `eng-18` (BoxE) | 88.4 | `g++_native+numpy` | `False` | -150 | [min_viol=150] Graph on n=36 has 150+ I_6 indep-sets (e.g. [[0, 2, 4, 6, 8, 10], [0, 2, 4, 6, 8, 11]]) |
| `OPEN-RAMSEY-R4-6-N36` | `eng-14` (BoxD) | 89.3 | `g++_native+numpy` | `False` | -161 | [min_viol=161] Graph on n=36 has 150+ K_4 cliques (e.g. [[0, 3, 11, 14], [0, 3, 15, 17]]) and 11 I_6 indep-sets (e.g. [[0, 1, 6, 10, 13 |
| `OPEN-ERDOS-10-GS-ODD-K3` | `eng-05` (BoxB) | 89.0 | `g++_native` | `False` | 0 | Candidate n=3 must satisfy 3 < n <= 10^18 for fast exhaustive verification |
| `OPEN-BKLC-GF2-36-11` | `eng-05` (BoxB) | 85.2 | `g++_native+numpy` | `False` | 0 | [FRESH_RESTART] Generator matrix must have shape (11, 36) with k<=20; got len=12 |
| `OPEN-BKLC-GF2-32-14` | `eng-15` (BoxD) | 86.1 | `g++_native+numpy` | `True` | 2 | Exact d_min=2 across all 16383 nonzero codewords (42 words stuck at weight 2: wt=2 from XOR(rows [0, 2]) supported on cols [0, 2]; wt=2 |
| `OPEN-FMM-3x3x3-Z` | `eng-06` (BoxB) | 86.0 | `numpy` | `False` | 22 | Rank-22 attempt violated 692/729 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=-12 (expected 1); C[0,0] coeff of A[0,0]B |
| `OPEN-CAPSET-F3-8` | `eng-14` (BoxD) | 88.8 | `ortools_cpsat+g++_native+numpy` | `True` | 256 | [DUPLICATE_WITNESS sha=09f51cf6] Valid cap-set in F_3^8 of size 256 (0 collinear triples) |
| `OPEN-BKLC-GF2-35-10` | `eng-04` (BoxB) | 88.2 | `g++_native+numpy` | `False` | — | Script runtime error: TypeError: only integer scalar arrays can be converted to a scalar index (^^^^^^^^^) |
| `OPEN-BKLC-GF2-33-14` | `eng-07` (BoxB) | 85.3 | `g++_native+numpy` | `False` | — | Script runtime error: json.decoder.JSONDecodeError: Extra data: line 1 column 954 (char 953) (raise JSONDecodeError("Extra data", s, en |
| `OPEN-RAMSEY-R3-10-N40` | `eng-14` (BoxD) | 87.7 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=40 vertices (got bad) |
| `OPEN-RAMSEY-R4-6-N36` | `eng-18` (BoxE) | 87.5 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `OPEN-ERDOS-10-GS-ODD-K3` | `eng-05` (BoxB) | 92.9 | `g++_native` | `False` | — | [FRESH_RESTART] Script runtime error: subprocess.TimeoutExpired: Command '['./solver']' timed out after 9 seconds (raise TimeoutExpired |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `eng-13` (BoxD) | 80.7 | `python_stdlib` | `False` | — | Script runtime error: Greedy failed: (1, 0, 2) (Attempt 900, 21 failures) |
| `OPEN-FMM-3x3x4-Q` | `eng-16` (BoxE) | 81.9 | `numpy` | `False` | — | Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail:  |
