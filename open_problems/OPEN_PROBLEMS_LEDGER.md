# Clover Open-Standing-Problems Discovery Ledger (Live 12-GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:22:33 UTC`
- **Fleet Partition:** `12 GPUs` Loop 1 (Research-Paper Atlas `eng-00..11`) + `12 GPUs` Loop 2 (Open-Problem Discovery `eng-12..23` + `k3` 32 CPU threads)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `933` (mean decode `85.6 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `111`
- **Solver Tools Used Across Attempts:** `numpy` (284), `lean4_kernel` (239), `g++_native+numpy` (225), `ortools_cpsat+numpy` (48), `sympy+numpy` (28), `scipy+numpy` (24), `g++_native` (22), `ortools_cpsat+g++_native+numpy` (12), `python_stdlib` (8), `z3+numpy` (7)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 65 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 16 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 30 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 30 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 30 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 29 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 130 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 87 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 89 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 73 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 70 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 76 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 39 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 38 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-CAPSET-F3-6` | `eng-18` (BoxE) | 85.6 | `numpy` | `True` | 1 | Valid cap-set in F_3^6 of size 1 (0 collinear triples) |
| `OPEN-BKLC-GF2-35-10` | `eng-12` (BoxD) | 88.5 | `g++_native+numpy` | `True` | 9 | Exact d_min=9 across all 1023 nonzero codewords (2 words stuck at weight 9: wt=9 from XOR(rows [1, 2, 3, 6, 8]) supported on cols [6, 1 |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-13` (BoxD) | 82.5 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_283efbko/Check.lean:30:15: error: unknown tactic / /tmp/clover_lean4_283efbko/Check.lean:9:6: |
| `OPEN-RAMSEY-R3-10-N40` | `eng-19` (BoxE) | 88.2 | `g++_native+numpy` | `False` | -150 | [FRESH_RESTART] [min_viol=150] Graph on n=40 has 150+ I_10 indep-sets (e.g. [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [0, 1, 2, 3, 4, 5, 6, 7, 8 |
| `OPEN-RAMSEY-R4-6-N36` | `eng-18` (BoxE) | 86.0 | `g++_native+numpy` | `False` | 0 | [FRESH_RESTART] Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-16` (BoxE) | 55.9 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_kk9se8wb/Check.lean:16:30: error: unknown tactic / /tmp/clover_lean4_kk9se8wb/Check.lean:6:22 |
| `CAL-FMM-2x2x2-Z` | `eng-17` (BoxE) | 83.6 | `scipy+g++_native+numpy` | `False` | 9999 | factors must be a non-empty list of {'U','V','W'} rank-1 terms |
| `OPEN-RAMSEY-R3-10-N40` | `eng-19` (BoxE) | 87.4 | `g++_native+numpy` | `False` | — | [FRESH_RESTART] Script runtime error: TypeError: Object of type int64 is not JSON serializable (raise TypeError(f'Object of type {o.__c |
| `CAL-FMM-2x2x3-Z` | `eng-14` (BoxD) | 85.6 | `numpy` | `False` | 6 | Rank-6 attempt violated 14/144 exact Brent equations over Q/Z: C[0,0] coeff of A[0,1]B[1,0]=0 (expected 1); C[0,1] coeff of A[0,0]B[0,1 |
| `OPEN-CAPSET-F3-6` | `eng-18` (BoxE) | 88.1 | `numpy` | `False` | — | [FRESH_RESTART] CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes clea |
| `OPEN-FMM-3x3x3-Z` | `eng-15` (BoxD) | 85.8 | `z3+numpy` | `False` | — | [FRESH_RESTART] Script runtime error: TypeError: 'ArithRef' object is not subscriptable (~~~~~~~~~~^^^) |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `eng-12` (BoxD) | 86.2 | `ortools_cpsat+numpy` | `True` | 64 | [DUPLICATE_WITNESS sha=45a56283] Exact 2-disjunct clinical pooling matrix: 64 assays screen 64 patients in 1 round (0.0% reagent reduct |
| `CAL-FMM-2x2x3-Z` | `eng-19` (BoxE) | 86.8 | `numpy` | `False` | 9999 | Term 0 parse/shape error: list index out of range |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-13` (BoxD) | 73.0 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_n4nc21pt/Check.lean:8:13: error: unsolved goals / /tmp/clover_lean4_n4nc21pt/Check.lean:10:79 |
