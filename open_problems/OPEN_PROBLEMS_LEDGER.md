# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:46:13 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `1158` (mean decode `85.4 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `142`
- **Solver Tools Used Across Attempts:** `numpy` (359), `g++_native+numpy` (292), `lean4_kernel` (284), `ortools_cpsat+numpy` (57), `scipy+numpy` (33), `sympy+numpy` (32), `g++_native` (28), `ortools_cpsat+g++_native+numpy` (15), `python_stdlib` (9), `z3+numpy` (7)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 83 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 37 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 37 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 38 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 37 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 36 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 175 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 109 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 110 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 92 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 87 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 92 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 45 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 49 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-CAPSET-F3-6` | `eng-14` (BoxD) | 88.7 | `g++_native+numpy` | `True` | 80 | [DUPLICATE_WITNESS sha=8d9addeb] Valid cap-set in F_3^6 of size 80 (0 collinear triples) |
| `CAL-FMM-2x2x2-Z` | `eng-18` (BoxE) | 82.0 | `numpy` | `False` | — | Script runtime error: ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)-> |
| `OPEN-FMM-3x3x4-Q` | `eng-13` (BoxD) | 82.7 | `numpy` | `False` | 28 | Rank-28 attempt violated 1296/1296 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=903664003056090500525168408857452694330 |
| `OPEN-BKLC-GF2-36-11` | `eng-08` (BoxC) | 84.7 | `g++_native+numpy` | `True` | 10 | Exact d_min=10 across all 2047 nonzero codewords (8 words stuck at weight 10: wt=10 from XOR(rows [2, 5, 6, 9]) supported on cols [2, 1 |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-07` (BoxB) | 79.8 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_b9hr2pur/Check.lean:48:12: error: unknown constant 'Int.pow_add' / /tmp/clover_lean4_b9hr2pur |
| `CAL-BKLC-GF2-24-12` | `eng-06` (BoxB) | 90.9 | `g++_native+numpy` | `True` | 1 | Exact d_min=1 across all 4095 nonzero codewords (8 words stuck at weight 1: wt=1 from XOR(rows [0]) supported on cols [12]; wt=1 from X |
| `OPEN-CAPSET-F3-6` | `eng-14` (BoxD) | 89.6 | `g++_native+numpy` | `True` | 79 | [DUPLICATE_WITNESS sha=a6ca0bbf] Valid cap-set in F_3^6 of size 79 (0 collinear triples) |
| `OPEN-FMM-3x3x4-Q` | `eng-13` (BoxD) | 82.3 | `scipy+numpy` | `False` | — | Script runtime error: ValueError: operands could not be broadcast together with shapes (3,3) (1,3,4) (~~~~^~~~~~~~~~~~~~~~~~~~~~~~~~~~~ |
| `OPEN-BKLC-GF2-36-11` | `eng-06` (BoxB) | 85.1 | `numpy` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `OPEN-RAMSEY-R3-10-N40` | `eng-16` (BoxE) | 90.1 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=40 vertices (got bad) |
| `OPEN-RAMSEY-R4-6-N36` | `eng-14` (BoxD) | 91.2 | `g++_native+numpy` | `False` | -150 | [FRESH_RESTART] [min_viol=150] Graph on n=36 has 150+ I_6 indep-sets (e.g. [[0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 6]]) |
| `CAL-BKLC-GF2-24-12` | `eng-04` (BoxB) | 90.9 | `g++_native+numpy` | `True` | 4 | [DUPLICATE_WITNESS sha=53a52cdc] Exact d_min=4 across all 4095 nonzero codewords (3 words stuck at weight 4: wt=4 from XOR(rows [0]) su |
| `OPEN-RAMSEY-R3-10-N40` | `eng-15` (BoxD) | 88.8 | `numpy` | `False` | — | [FRESH_RESTART] CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes clea |
| `OPEN-RAMSEY-R4-6-N36` | `eng-14` (BoxD) | 90.6 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
