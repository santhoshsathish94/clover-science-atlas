# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:46:42 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `1168` (mean decode `85.4 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `142`
- **Solver Tools Used Across Attempts:** `numpy` (362), `g++_native+numpy` (294), `lean4_kernel` (285), `ortools_cpsat+numpy` (58), `scipy+numpy` (34), `sympy+numpy` (32), `g++_native` (28), `ortools_cpsat+g++_native+numpy` (16), `python_stdlib` (10), `z3+numpy` (7)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 83 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 38 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 38 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 38 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 37 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 36 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 176 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 110 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 111 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 93 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 88 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 93 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 46 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 50 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-RAMSEY-R3-10-N40` | `eng-17` (BoxE) | 88.7 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=40 vertices (got bad) |
| `OPEN-CAPSET-F3-6` | `eng-14` (BoxD) | 88.2 | `g++_native+numpy` | `True` | 79 | [DUPLICATE_WITNESS sha=a6ca0bbf] Valid cap-set in F_3^6 of size 79 (0 collinear triples) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-04` (BoxB) | 83.6 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_2yho9p60/Check.lean:5:41: error: unknown tactic / /tmp/clover_lean4_2yho9p60/Check.lean:5:28: |
| `OPEN-FMM-3x3x4-Q` | `eng-13` (BoxD) | 82.8 | `numpy` | `False` | 28 | Rank-28 attempt violated 1296/1296 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=903664003056090500525168408857452694330 |
| `CAL-FMM-2x2x3-Z` | `eng-12` (BoxD) | 81.0 | `numpy` | `False` | — | Script runtime error: ValueError: operands could not be broadcast together with remapped shapes [original->remapped]: (1,3)->(1,newaxis |
| `OPEN-FMM-3x3x3-Z` | `eng-11` (BoxC) | 73.4 | `python_stdlib` | `False` | — | Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail:  |
| `OPEN-RAMSEY-R4-6-N36` | `eng-15` (BoxD) | 87.3 | `ortools_cpsat+numpy` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `eng-05` (BoxB) | 84.0 | `ortools_cpsat+g++_native+numpy` | `False` | — | Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail:  |
| `OPEN-BKLC-GF2-32-14` | `eng-04` (BoxB) | 87.2 | `numpy` | `True` | 7 | Exact d_min=7 across all 16383 nonzero codewords (10 words stuck at weight 7: wt=7 from XOR(rows [1, 7, 8, 9, 10]) supported on cols [0 |
| `CAL-FMM-2x2x2-Z` | `eng-10` (BoxC) | 82.2 | `scipy+numpy` | `False` | 8 | Rank-8 attempt violated 8/64 exact Brent equations over Q/Z: C[0,0] coeff of A[0,1]B[1,0]=0 (expected 1); C[0,0] coeff of A[1,0]B[1,0]= |
| `OPEN-CAPSET-F3-6` | `eng-14` (BoxD) | 88.7 | `g++_native+numpy` | `True` | 80 | [DUPLICATE_WITNESS sha=8d9addeb] Valid cap-set in F_3^6 of size 80 (0 collinear triples) |
| `CAL-FMM-2x2x2-Z` | `eng-18` (BoxE) | 82.0 | `numpy` | `False` | — | Script runtime error: ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)-> |
| `OPEN-FMM-3x3x4-Q` | `eng-13` (BoxD) | 82.7 | `numpy` | `False` | 28 | Rank-28 attempt violated 1296/1296 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=903664003056090500525168408857452694330 |
| `OPEN-BKLC-GF2-36-11` | `eng-08` (BoxC) | 84.7 | `g++_native+numpy` | `True` | 10 | Exact d_min=10 across all 2047 nonzero codewords (8 words stuck at weight 10: wt=10 from XOR(rows [2, 5, 6, 9]) supported on cols [2, 1 |
