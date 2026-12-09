# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 13:05:13 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `8 / 10` | **Total Solver Cycles Run:** `1441` (mean decode `85.2 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `179`
- **Solver Tools Used Across Attempts:** `numpy` (443), `g++_native+numpy` (374), `lean4_kernel` (347), `ortools_cpsat+numpy` (65), `scipy+numpy` (46), `g++_native` (38), `sympy+numpy` (36), `ortools_cpsat+g++_native+numpy` (19), `python_stdlib` (16), `z3+numpy` (9)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **8** | 90 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 54 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 55 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **8** | 53 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 50 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 51 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 0 | `active` |
| `OPEN-ERDOS-10-GS-ODD-K3` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 0 | `active` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 238 | `retired_solved_calibration` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 132 | `retired_solved_calibration` |
| `OPEN-CAPSET-F3-8` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `512` | `513` | **—** | 0 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 129 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 120 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 109 | `retired_solved_calibration` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 110 | `retired_solved_calibration` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 56 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 63 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `CAL-FMM-2x2x3-Z` | `eng-12` (BoxD) | 86.5 | `numpy` | `False` | 4 | Rank-4 attempt violated 14/144 exact Brent equations over Q/Z: C[0,0] coeff of A[0,1]B[1,0]=0 (expected 1); C[0,0] coeff of A[1,1]B[1,0 |
| `OPEN-FMM-3x3x4-Q` | `eng-06` (BoxB) | 86.6 | `ortools_cpsat+numpy` | `False` | — | Script runtime error: FileNotFoundError: [Errno 2] No such file or directory: 'target.json' (^^^^^^^^^^^^^^^^^^^) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-07` (BoxB) | 78.9 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_galsceo1/Check.lean:3:29: error: unknown tactic / /tmp/clover_lean4_galsceo1/Check.lean:3:25: |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-17` (BoxE) | 85.6 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_qq5j1y0w/Check.lean:41:117: error: unknown tactic / /tmp/clover_lean4_qq5j1y0w/Check.lean:9:1 |
| `OPEN-CAPSET-F3-6` | `eng-16` (BoxE) | 88.1 | `g++_native` | `False` | — | Script runtime error: AssertionError: Base set is not a cap set! (^^^^^^^^^^^^^^^^^^^^^^^^^) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-19` (BoxE) | 75.5 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_ww3easp0/Check.lean:1:0: error: unexpected identifier; expected command / /tmp/clover_lean4_w |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-05` (BoxB) | 83.2 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_wakld06v/Check.lean:19:5: error: unknown tactic / /tmp/clover_lean4_wakld06v/Check.lean:16:50 |
| `OPEN-BKLC-GF2-33-14` | `eng-04` (BoxB) | 87.8 | `g++_native+numpy` | `True` | 7 | Exact d_min=7 across all 16383 nonzero codewords (7 words stuck at weight 7: wt=7 from XOR(rows [0, 1, 2, 3, 6]) supported on cols [8,  |
| `OPEN-BKLC-GF2-32-14` | `eng-09` (BoxC) | 84.4 | `g++_native+numpy` | `True` | 7 | [DUPLICATE_WITNESS sha=bfd60462] Exact d_min=7 across all 16383 nonzero codewords (14 words stuck at weight 7: wt=7 from XOR(rows [0, 1 |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-06` (BoxB) | 76.8 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_t8kib039/Check.lean:1:0: error: unexpected identifier; expected command / /tmp/clover_lean4_t |
| `OPEN-FMM-3x3x4-Q` | `eng-16` (BoxE) | 86.3 | `scipy+numpy` | `False` | 9999 | factors must be a non-empty list of {'U','V','W'} rank-1 terms |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-17` (BoxE) | 87.1 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_h1t1l7ry/Check.lean:10:50: error: unknown tactic / /tmp/clover_lean4_h1t1l7ry/Check.lean:10:4 |
| `OPEN-BKLC-GF2-36-11` | `eng-08` (BoxC) | 83.8 | `g++_native+numpy` | `True` | 10 | [DUPLICATE_WITNESS sha=30ff0ae6] Exact d_min=10 across all 2047 nonzero codewords (7 words stuck at weight 10: wt=10 from XOR(rows [0,  |
| `CAL-FMM-2x2x3-Z` | `eng-13` (BoxD) | 85.7 | `ortools_cpsat+g++_native+numpy` | `False` | — | Script runtime error: IndexError: index 2 is out of bounds for axis 1 with size 2 (~^^^^^) |
