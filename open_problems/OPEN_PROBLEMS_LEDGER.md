# Clover Open-Standing-Problems Discovery Ledger (Live 12-GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 11:55:52 UTC`
- **Fleet Partition:** `12 GPUs` Loop 1 (Research-Paper Atlas `eng-00..11`) + `12 GPUs` Loop 2 (Open-Problem Discovery `eng-12..23` + `k3` 32 CPU threads)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `703` (mean decode `86.0 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `83`
- **Solver Tools Used Across Attempts:** `numpy` (220), `lean4_kernel` (188), `g++_native+numpy` (157), `ortools_cpsat+numpy` (36), `sympy+numpy` (26), `scipy+numpy` (13), `g++_native` (12), `ortools_cpsat+g++_native+numpy` (10), `python_stdlib` (6), `ortools_cpsat` (4)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 51 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **—** | 2 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 26 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 26 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 25 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 25 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 79 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 62 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 62 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 54 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 51 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 53 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 28 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 28 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `CAL-FMM-2x2x3-Z` | `eng-15` (BoxD) | 79.4 | `numpy` | `False` | — | Script runtime error: ValueError: einstein sum subscripts string contains too many subscripts for operand 0 (^^^^^^^^^^^^^^^^^^^^^^^^^^ |
| `OPEN-CAPSET-F3-6` | `eng-19` (BoxE) | 82.3 | `numpy` | `False` | 234 | Invalid cap-set (234 unique pts in F_3^6): 3-term line x+y+z=0 mod 3 found at [((0, 0, 0, 0, 1, 1), (0, 0, 0, 1, 1, 1), (0, 0, 0, 2, 1, |
| `OPEN-CAPSET-F3-6` | `eng-18` (BoxE) | 88.8 | `g++_native+numpy` | `True` | 76 | [DUPLICATE_WITNESS sha=b56fdee4] Valid cap-set in F_3^6 of size 76 (0 collinear triples) |
| `OPEN-BKLC-GF2-33-14` | `eng-19` (BoxE) | 88.5 | `g++_native+numpy` | `False` | 0 | Generator matrix must have shape (14, 33) with k<=20; got len=1 |
| `CAL-BKLC-GF2-24-12` | `eng-12` (BoxD) | 85.8 | `numpy` | `True` | 5 | [FRESH_RESTART] Exact d_min=5 across all 4095 nonzero codewords (3 words stuck at weight 5: wt=5 from XOR(rows [0, 1]) supported on col |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-13` (BoxD) | 82.8 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_sj2akgz4/Check.lean:1:0: error: unknown module prefix 'Mathlib' |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `eng-14` (BoxD) | 86.5 | `numpy` | `False` | 21 | [min_viol=5+] 21x64 pooling matrix is NOT 2-disjunct: patient 0 masked by positive pair (2,24); patient 0 masked by positive pair (5,35 |
| `OPEN-BKLC-GF2-32-14` | `eng-19` (BoxE) | 86.5 | `g++_native+numpy` | `False` | — | Script runtime error: TypeError: 'int' object is not subscriptable (~~~^^^) |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `eng-14` (BoxD) | 86.3 | `g++_native+numpy` | `False` | 18 | [FRESH_RESTART] [min_viol=5+] 18x64 pooling matrix is NOT 2-disjunct: patient 0 is in 0 pools; patient 1 is in 0 pools; patient 2 is in |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-17` (BoxE) | 84.2 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_ozi9nsd7/Check.lean:4:37: error: expected type must not contain free variables / /tmp/clover_ |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `eng-16` (BoxE) | 85.4 | `lean4_kernel` | `True` | 1 | Machine-checked by Lean 4.16.0 kernel (0 sorry, axioms=['Quot.sound', 'propext']) |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `eng-19` (BoxE) | 87.1 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_r0d9x60l/Check.lean:9:40: error: tactic 'rewrite' failed, did not find instance of the patter |
| `CAL-FMM-2x2x2-Z` | `eng-17` (BoxE) | 81.7 | `numpy` | `False` | 9999 | factors must be a non-empty list of {'U','V','W'} rank-1 terms |
| `OPEN-FMM-3x3x4-Q` | `eng-15` (BoxD) | 83.9 | `numpy` | `False` | — | [FRESH_RESTART] Script runtime error: ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature |
