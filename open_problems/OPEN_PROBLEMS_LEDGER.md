# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:51:13 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `1240` (mean decode `85.4 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `152`
- **Solver Tools Used Across Attempts:** `numpy` (386), `g++_native+numpy` (319), `lean4_kernel` (298), `ortools_cpsat+numpy` (59), `scipy+numpy` (37), `sympy+numpy` (33), `g++_native` (31), `ortools_cpsat+g++_native+numpy` (16), `python_stdlib` (10), `z3+numpy` (7)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 86 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 42 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 42 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 44 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 40 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 40 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 189 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 118 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 116 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 102 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 95 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 95 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 48 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 52 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-FMM-3x3x3-Z` | `eng-12` (BoxD) | 89.0 | `scipy+numpy` | `False` | 16 | Rank-16 attempt violated 216/729 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=29/27 (expected 1); C[0,0] coeff of A[0,0 |
| `OPEN-RAMSEY-R3-10-N40` | `eng-14` (BoxD) | 91.0 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=40 vertices (got bad) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-05` (BoxB) | 83.0 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_izvsqpr8/Check.lean:65:5: error: unknown tactic / /tmp/clover_lean4_izvsqpr8/Check.lean:29:56 |
| `CAL-FMM-2x2x2-Z` | `eng-13` (BoxD) | 83.5 | `scipy+numpy` | `False` | — | Script runtime error: IndexError: too many indices for array: array is 1-dimensional, but 2 were indexed (~~~~~~^^^^^^) |
| `OPEN-BKLC-GF2-33-14` | `eng-16` (BoxE) | 86.3 | `g++_native+numpy` | `True` | 7 | [DUPLICATE_WITNESS sha=19e933e9] Exact d_min=7 across all 16383 nonzero codewords (8 words stuck at weight 7: wt=7 from XOR(rows [4, 6] |
| `OPEN-RAMSEY-R4-6-N36` | `eng-06` (BoxB) | 88.0 | `g++_native+numpy` | `False` | 0 | [FRESH_RESTART] Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `eng-04` (BoxB) | 85.2 | `numpy` | `True` | 64 | [DUPLICATE_WITNESS sha=45a56283] Exact 2-disjunct clinical pooling matrix: 64 assays screen 64 patients in 1 round (0.0% reagent reduct |
| `OPEN-CAPSET-F3-6` | `eng-14` (BoxD) | 86.4 | `numpy` | `True` | 77 | [DUPLICATE_WITNESS sha=eee1f22f] Valid cap-set in F_3^6 of size 77 (0 collinear triples) |
| `OPEN-BKLC-GF2-33-14` | `eng-15` (BoxD) | 87.1 | `g++_native` | `False` | — | Script runtime error: subprocess.CalledProcessError: Command '['g++', '-O3', '-o', './solver', 'solver.cpp']' returned non-zero exit st |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-08` (BoxC) | 65.1 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_7xy1f6c4/Check.lean:5:8: error: tactic 'rewrite' failed, did not find instance of the pattern |
| `OPEN-BKLC-GF2-33-14` | `eng-04` (BoxB) | 90.4 | `g++_native+numpy` | `False` | 0 | Generator matrix must have shape (14, 33) with k<=20; got len=non-list |
| `OPEN-CAPSET-F3-6` | `eng-05` (BoxB) | 86.9 | `g++_native` | `False` | 0 | [FRESH_RESTART] Point 0 is not in {0,1,2}^6 |
| `CAL-FMM-2x2x3-Z` | `eng-16` (BoxE) | 86.6 | `scipy+numpy` | `False` | — | [FRESH_RESTART] Script runtime error: AttributeError: 'tuple' object has no attribute 'ravel' (^^^^^^^) |
| `OPEN-CAPSET-F3-6` | `eng-15` (BoxD) | 88.5 | `g++_native` | `False` | 0 | vectors must be a non-empty list of points in {0,1,2}^d |
