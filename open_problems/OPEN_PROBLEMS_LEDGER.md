# Clover Open-Standing-Problems Discovery Ledger (Live 12-GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 11:39:47 UTC`
- **Fleet Partition:** `12 GPUs` Loop 1 (Research-Paper Atlas `eng-00..11`) + `12 GPUs` Loop 2 (Open-Problem Discovery `eng-12..23` + `k3` 32 CPU threads)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `563` (mean decode `86.3 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `64`
- **Solver Tools Used Across Attempts:** `numpy` (173), `lean4_kernel` (148), `g++_native+numpy` (122), `ortools_cpsat+numpy` (33), `sympy+numpy` (26), `ortools_cpsat+g++_native+numpy` (10), `scipy+numpy` (9), `g++_native` (6), `ortools_cpsat` (4), `ortools_cpsat+sympy+numpy` (4)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 42 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 20 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 21 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 20 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 20 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 62 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 81 | `active` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 47 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 50 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 43 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **—** | 41 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 42 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **—** | 24 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 23 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `CAL-BKLC-GF2-24-12` | `eng-12` (BoxD) | 19.6 | `numpy` | `False` | 0 | Row 0 is not a binary 0/1 list of length 24 |
| `CAL-FMM-2x2x2-Z` | `eng-16` (BoxE) | 90.5 | `numpy` | `False` | 7 | Rank-7 attempt violated 23/64 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=2 (expected 1); C[0,0] coeff of A[0,0]B[1,1] |
| `OPEN-FMM-3x3x3-Z` | `eng-15` (BoxD) | 88.7 | `scipy+numpy` | `False` | — | [FRESH_RESTART] Script runtime error: ValueError: could not broadcast input array from shape (9,81) into shape (9,9,9) (~^^^^^^^^^^^^^^ |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `eng-13` (BoxD) | 85.9 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_ea2afat2/Check.lean:9:9: error: unknown tactic / /tmp/clover_lean4_ea2afat2/Check.lean:6:22:  |
| `OPEN-BKLC-GF2-35-10` | `eng-12` (BoxD) | 88.5 | `g++_native+numpy` | `True` | 11 | [DUPLICATE_WITNESS sha=995c6f66] Exact d_min=11 across all 1023 nonzero codewords (13 words stuck at weight 11: wt=11 from XOR(rows [0, |
| `OPEN-RAMSEY-R3-10-N40` | `eng-18` (BoxE) | 87.0 | `numpy` | `False` | — | Script runtime error: UnboundLocalError: cannot access local variable 'tri' where it is not associated with a value (^^^) |
| `OPEN-FMM-3x3x4-Q` | `eng-15` (BoxD) | 87.1 | `numpy` | `False` | — | [FRESH_RESTART] Script runtime error: ValueError: operands could not be broadcast together with shapes (3,3,4) (9,144) (3,3,4) (T += np |
| `CAL-FMM-2x2x3-Z` | `eng-19` (BoxE) | 83.5 | `numpy` | `False` | — | Script runtime error: IndexError: index 2 is out of bounds for axis 0 with size 2 (~^^^^^) |
| `CAL-FMM-2x2x2-Z` | `eng-16` (BoxE) | 89.0 | `numpy` | `False` | — | Script runtime error: SyntaxError: unmatched ']' (^) |
| `OPEN-RAMSEY-R4-6-N36` | `eng-17` (BoxE) | 84.4 | `g++_native+numpy` | `False` | -150 | [min_viol=150] Graph on n=36 has 150+ K_4 cliques (e.g. [[0, 1, 2, 3], [0, 1, 2, 4]]) |
| `OPEN-FMM-3x3x3-Z` | `eng-15` (BoxD) | 87.5 | `scipy+numpy` | `False` | — | Script runtime error: ValueError: cannot reshape array of size 27 into shape (3,3) (^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^) |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `eng-13` (BoxD) | 82.2 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4__srdvmrp/Check.lean:8:10: error: unknown constant 'Int.pow_add' / /tmp/clover_lean4__srdvmrp/ |
| `OPEN-BKLC-GF2-36-11` | `eng-12` (BoxD) | 86.1 | `g++_native+numpy` | `False` | — | Script runtime error: TypeError: only 0-dimensional arrays can be converted to Python scalars (^^^^^^^^^) |
| `OPEN-CAPSET-F3-6` | `eng-18` (BoxE) | 88.2 | `g++_native+numpy` | `False` | — | Script runtime error: subprocess.CalledProcessError: Command '['g++', '-O3', '-o', 'solver', 'solver.cpp']' returned non-zero exit stat |
