# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:42:10 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `1122` (mean decode `85.4 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `136`
- **Solver Tools Used Across Attempts:** `numpy` (350), `lean4_kernel` (278), `g++_native+numpy` (276), `ortools_cpsat+numpy` (56), `sympy+numpy` (32), `scipy+numpy` (30), `g++_native` (28), `ortools_cpsat+g++_native+numpy` (15), `python_stdlib` (9), `z3+numpy` (7)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 81 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 36 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 37 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 37 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 36 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 33 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 169 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 106 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 107 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 87 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 84 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 89 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 44 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 45 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `CAL-FMM-2x2x3-Z` | `eng-12` (BoxD) | 87.9 | `numpy` | `False` | — | [FRESH_RESTART] Script runtime error: ValueError: setting an array element with a sequence. (~~~~^^^^^^^) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-15` (BoxD) | 77.4 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_gh38czrj/Check.lean:24:53: error: unknown tactic / /tmp/clover_lean4_gh38czrj/Check.lean:21:1 |
| `CAL-BKLC-GF2-24-12` | `eng-05` (BoxB) | 88.2 | `g++_native+numpy` | `False` | 0 | Rank-deficient over GF(2): rank=11 < k=12 (linearly dependent generator rows) |
| `OPEN-BKLC-GF2-33-14` | `eng-04` (BoxB) | 86.0 | `numpy` | `True` | 7 | [DUPLICATE_WITNESS sha=f90ed5f3] Exact d_min=7 across all 16383 nonzero codewords (6 words stuck at weight 7: wt=7 from XOR(rows [9]) s |
| `OPEN-CAPSET-F3-6` | `eng-14` (BoxD) | 89.3 | `g++_native+numpy` | `False` | 0 | vectors must be a non-empty list of points in {0,1,2}^d |
| `CAL-BKLC-GF2-24-12` | `eng-05` (BoxB) | 79.8 | `g++_native+numpy` | `False` | 0 | Generator matrix must have shape (12, 24) with k<=20; got len=non-list |
| `OPEN-BKLC-GF2-36-11` | `eng-04` (BoxB) | 89.7 | `g++_native+numpy` | `False` | — | Script runtime error: compilation terminated. (RuntimeError: g++ failed: cc1plus: fatal error: verify.cpp: No such file or directory) |
| `CAL-FMM-2x2x2-Z` | `eng-12` (BoxD) | 85.3 | `sympy+scipy+numpy` | `False` | 8 | Rank-8 attempt violated 8/64 exact Brent equations over Q/Z: C[0,0] coeff of A[0,1]B[0,1]=1 (expected 0); C[0,0] coeff of A[0,1]B[1,0]= |
| `OPEN-BKLC-GF2-32-14` | `eng-15` (BoxD) | 88.2 | `g++_native+numpy` | `False` | — | [FRESH_RESTART] CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes clea |
| `OPEN-BKLC-GF2-32-14` | `eng-16` (BoxE) | 88.2 | `g++_native+numpy` | `True` | 7 | [DUPLICATE_WITNESS sha=b253ea6f] Exact d_min=7 across all 16383 nonzero codewords (11 words stuck at weight 7: wt=7 from XOR(rows [0, 5 |
| `OPEN-RAMSEY-R3-10-N40` | `eng-14` (BoxD) | 88.0 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=40 vertices (got bad) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-06` (BoxB) | 76.6 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_xqiyirqb/Check.lean:1:0: error: unexpected identifier; expected command / /tmp/clover_lean4_x |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-07` (BoxB) | 75.0 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_tjqe1fdk/Check.lean:1:0: error: unexpected identifier; expected command / /tmp/clover_lean4_t |
| `CAL-FMM-2x2x2-Z` | `eng-18` (BoxE) | 80.9 | `numpy` | `False` | — | Script runtime error: [ 3.  1.]]] ([[ 2. -3.]) |
