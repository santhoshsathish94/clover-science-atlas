# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 13:00:43 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `8 / 10` | **Total Solver Cycles Run:** `1376` (mean decode `85.3 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `170`
- **Solver Tools Used Across Attempts:** `numpy` (430), `g++_native+numpy` (354), `lean4_kernel` (330), `ortools_cpsat+numpy` (62), `scipy+numpy` (43), `g++_native` (36), `sympy+numpy` (35), `ortools_cpsat+g++_native+numpy` (17), `python_stdlib` (14), `z3+numpy` (8)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **8** | 90 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 50 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 52 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **8** | 49 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 46 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 48 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 221 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 126 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 126 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 113 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 106 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 106 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 54 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 58 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `CAL-FMM-2x2x2-Z` | `eng-12` (BoxD) | 86.4 | `numpy` | `False` | — | [FRESH_RESTART] Script runtime error: ValueError: einstein sum subscripts string included output subscript 'l' which never appeared in  |
| `OPEN-BKLC-GF2-32-14` | `eng-16` (BoxE) | 87.2 | `g++_native+numpy` | `True` | 7 | Exact d_min=7 across all 16383 nonzero codewords (14 words stuck at weight 7: wt=7 from XOR(rows [0, 1, 3, 8]) supported on cols [0, 2, |
| `OPEN-RAMSEY-R3-10-N40` | `eng-14` (BoxD) | 88.2 | `g++_native+numpy` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `OPEN-BKLC-GF2-35-10` | `eng-05` (BoxB) | 88.8 | `g++_native+numpy` | `True` | 8 | [FRESH_RESTART] Exact d_min=8 across all 1023 nonzero codewords (2 words stuck at weight 8: wt=8 from XOR(rows [0, 3, 6, 8]) supported  |
| `CAL-FMM-2x2x2-Z` | `eng-07` (BoxB) | 81.0 | `numpy` | `False` | — | Script runtime error: [0 1]]] ([[0 0]) |
| `OPEN-BKLC-GF2-36-11` | `eng-04` (BoxB) | 86.6 | `numpy` | `True` | 10 | Exact d_min=10 across all 2047 nonzero codewords (9 words stuck at weight 10: wt=10 from XOR(rows [2, 4]) supported on cols [3, 5, 10,  |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-19` (BoxE) | 84.9 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_y6uh4qsf/Check.lean:8:16: error: unsolved goals / /tmp/clover_lean4_y6uh4qsf/Check.lean:27:4: |
| `OPEN-BKLC-GF2-32-14` | `eng-07` (BoxB) | 87.9 | `g++_native` | `True` | 6 | [DUPLICATE_WITNESS sha=6fdbf46e] Exact d_min=6 across all 16383 nonzero codewords (2 words stuck at weight 6: wt=6 from XOR(rows [1, 3, |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-06` (BoxB) | 85.7 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_l6qlpq5y/Check.lean:17:28: error: unknown identifier 'pow_add' / /tmp/clover_lean4_l6qlpq5y/C |
| `OPEN-CAPSET-F3-6` | `eng-18` (BoxE) | 82.3 | `numpy` | `False` | — | Script runtime error: SyntaxError: closing parenthesis ']' does not match opening parenthesis '(' (^) |
| `OPEN-FMM-3x3x3-Z` | `eng-12` (BoxD) | 89.3 | `numpy` | `False` | 23 | Rank-23 attempt violated 708/729 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=3 (expected 1); C[0,0] coeff of A[0,0]B[0 |
| `OPEN-BKLC-GF2-32-14` | `eng-17` (BoxE) | 87.1 | `g++_native+numpy` | `False` | — | Script runtime error: numpy._core._exceptions._UFuncOutputCastingError: Cannot cast ufunc 'bitwise_xor' output from dtype('int64') to d |
| `CAL-FMM-2x2x3-Z` | `eng-13` (BoxD) | 86.6 | `z3+numpy` | `False` | — | Script runtime error: TypeError: 'ArithRef' object is not subscriptable (~~~~~~~^^^) |
| `OPEN-BKLC-GF2-36-11` | `eng-04` (BoxB) | 86.9 | `g++_native+numpy` | `False` | — | [FRESH_RESTART] Script runtime error: IndexError: index 25 is out of bounds for axis 1 with size 11 (~~^^^^^^^^^^^^^^) |
