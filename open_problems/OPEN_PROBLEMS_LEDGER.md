# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:45:13 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `1146` (mean decode `85.4 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `139`
- **Solver Tools Used Across Attempts:** `numpy` (356), `g++_native+numpy` (285), `lean4_kernel` (283), `ortools_cpsat+numpy` (57), `sympy+numpy` (32), `scipy+numpy` (32), `g++_native` (28), `ortools_cpsat+g++_native+numpy` (15), `python_stdlib` (9), `z3+numpy` (7)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 81 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 37 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 37 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 38 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 37 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 34 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 174 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 107 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 109 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 91 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 86 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 92 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 45 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 47 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-RAMSEY-R3-10-N40` | `eng-15` (BoxD) | 88.8 | `numpy` | `False` | — | [FRESH_RESTART] CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes clea |
| `OPEN-RAMSEY-R4-6-N36` | `eng-14` (BoxD) | 90.6 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `OPEN-BKLC-GF2-36-11` | `eng-04` (BoxB) | 85.4 | `g++_native+numpy` | `True` | 10 | [DUPLICATE_WITNESS sha=28f0fa9e] Exact d_min=10 across all 2047 nonzero codewords (7 words stuck at weight 10: wt=10 from XOR(rows [1,  |
| `CAL-FMM-2x2x3-Z` | `eng-12` (BoxD) | 85.0 | `numpy` | `False` | 9999 | Term 0 parse/shape error: 'int' object is not subscriptable |
| `CAL-FMM-2x2x3-Z` | `eng-12` (BoxD) | 85.0 | `numpy` | `False` | — | Script runtime error: ValueError: operands could not be broadcast together with shapes (2,2,3) (4,3) (2,2,3) (R += np.outer(np.outer(a, |
| `OPEN-BKLC-GF2-35-10` | `eng-05` (BoxB) | 88.0 | `numpy` | `False` | — | Script runtime error: TypeError: only 0-dimensional arrays can be converted to Python scalars (^^^^^^^^^) |
| `OPEN-RAMSEY-R4-6-N36` | `eng-18` (BoxE) | 88.5 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `OPEN-FMM-3x3x4-Q` | `eng-12` (BoxD) | 87.5 | `g++_native+numpy` | `False` | 28 | Rank-28 attempt violated 1268/1296 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=-12 (expected 1); C[0,0] coeff of A[0,0 |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-19` (BoxE) | 84.5 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_5mrbmu_1/Check.lean:4:41: error: unknown tactic / /tmp/clover_lean4_5mrbmu_1/Check.lean:4:26: |
| `CAL-FMM-2x2x3-Z` | `eng-06` (BoxB) | 85.1 | `g++_native+numpy` | `False` | 9999 | [FRESH_RESTART] factors must be a non-empty list of {'U','V','W'} rank-1 terms |
| `OPEN-RAMSEY-R3-10-N40` | `eng-16` (BoxE) | 87.3 | `g++_native+numpy` | `False` | — | Script runtime error: IndexError: list index out of range (~~~~~~~~~~^^^^^) |
| `CAL-FMM-2x2x2-Z` | `eng-17` (BoxE) | 80.9 | `ortools_cpsat+z3+sympy+numpy` | `False` | — | Script runtime error: SyntaxError: import * only allowed at module level (^) |
| `OPEN-BKLC-GF2-33-14` | `eng-04` (BoxB) | 87.8 | `g++_native+numpy` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-07` (BoxB) | 78.6 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_sw5cz5a9/Check.lean:12:36: error: expected type must not contain free variables / /tmp/clover |
