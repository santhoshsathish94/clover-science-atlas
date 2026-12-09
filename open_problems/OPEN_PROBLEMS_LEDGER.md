# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:49:13 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `1205` (mean decode `85.4 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `145`
- **Solver Tools Used Across Attempts:** `numpy` (374), `g++_native+numpy` (310), `lean4_kernel` (292), `ortools_cpsat+numpy` (58), `scipy+numpy` (34), `sympy+numpy` (33), `g++_native` (28), `ortools_cpsat+g++_native+numpy` (16), `python_stdlib` (10), `z3+numpy` (7)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 85 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 41 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 41 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 40 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 39 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 39 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 183 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 114 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 113 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 97 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 92 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 93 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 46 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 51 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-BKLC-GF2-35-10` | `eng-07` (BoxB) | 83.8 | `numpy` | `True` | 8 | Exact d_min=8 across all 1023 nonzero codewords (1 words stuck at weight 8: wt=8 from XOR(rows [0, 1, 3, 5, 6, 7]) supported on cols [1 |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `eng-04` (BoxB) | 88.2 | `numpy` | `False` | 9999 | Pooling matrix must have 4..64 test rows (got 12326) |
| `OPEN-RAMSEY-R4-6-N36` | `eng-14` (BoxD) | 87.9 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-19` (BoxE) | 78.7 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_qqusnr5c/Check.lean:20:16: error: tactic 'rewrite' failed, did not find instance of the patte |
| `OPEN-RAMSEY-R3-10-N40` | `eng-06` (BoxB) | 86.5 | `g++_native+numpy` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `CAL-BKLC-GF2-24-12` | `eng-04` (BoxB) | 88.8 | `g++_native+numpy` | `False` | — | Script runtime error: Compilation failed! (/                                                   bestD) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-18` (BoxE) | 85.3 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_occsqu10/Check.lean:11:5: error: unknown tactic / /tmp/clover_lean4_occsqu10/Check.lean:3:31: |
| `OPEN-BKLC-GF2-36-11` | `eng-17` (BoxE) | 84.3 | `sympy+numpy` | `True` | 10 | [DUPLICATE_WITNESS sha=28f0fa9e] Exact d_min=10 across all 2047 nonzero codewords (7 words stuck at weight 10: wt=10 from XOR(rows [1,  |
| `OPEN-CAPSET-F3-6` | `eng-15` (BoxD) | 86.9 | `numpy` | `True` | 75 | Valid cap-set in F_3^6 of size 75 (0 collinear triples) |
| `CAL-FMM-2x2x2-Z` | `eng-12` (BoxD) | 86.2 | `numpy` | `False` | 1 | Rank-1 attempt violated 12/64 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[1,1]=1 (expected 0); C[0,0] coeff of A[0,1]B[1,0] |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-16` (BoxE) | 86.9 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_wwsdvjk8/Check.lean:6:11: error: unsolved goals / /tmp/clover_lean4_wwsdvjk8/Check.lean:12:79 |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `eng-11` (BoxC) | 79.2 | `numpy` | `False` | 32 | [min_viol=5+] 32x64 pooling matrix is NOT 2-disjunct: patient 0 masked by positive pair (1,16); patient 0 masked by positive pair (2,16 |
| `CAL-FMM-2x2x2-Z` | `eng-12` (BoxD) | 84.0 | `numpy` | `False` | — | [FRESH_RESTART] Script runtime error: AssertionError: FAIL: i=0,j=0,a=0,b=0,c=0,d=0: lhs=2, rhs=1 (^^^^^^^^^^) |
| `OPEN-BKLC-GF2-32-14` | `eng-04` (BoxB) | 89.1 | `g++_native+numpy` | `False` | — | [FRESH_RESTART] Script runtime error: TypeError: int() argument must be a string, a bytes-like object or a real number, not 'NoneType'  |
