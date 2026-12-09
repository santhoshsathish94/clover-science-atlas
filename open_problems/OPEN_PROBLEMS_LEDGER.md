# Clover Open-Standing-Problems Discovery Ledger (Live 12-GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 11:24:35 UTC`
- **Fleet Partition:** `12 GPUs` Loop 1 (Research-Paper Atlas `eng-00..11`) + `12 GPUs` Loop 2 (Open-Problem Discovery `eng-12..23` + `k3` 32 CPU threads)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `328` (mean decode `86.5 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `34`
- **Solver Tools Used Across Attempts:** `numpy` (96), `lean4_kernel` (86), `g++_native+numpy` (52), `ortools_cpsat+numpy` (27), `sympy+numpy` (23), `ortools_cpsat+g++_native+numpy` (7), `ortools_cpsat` (4), `python_stdlib` (4), `g++_native` (3), `scipy+numpy` (3)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **6** | 26 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **6** | 14 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 12 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 13 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 13 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 38 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 43 | `active` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 25 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 27 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 21 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **—** | 21 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 26 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **—** | 11 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 11 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-RAMSEY-R4-6-N36` | `eng-18` (BoxE) | 41.8 | `numpy` | `False` | -150 | [FRESH_RESTART] [min_viol=150] Graph on n=36 has 150+ I_6 indep-sets (e.g. [[0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 9]]) |
| `CAL-BKLC-GF2-24-12` | `eng-12` (BoxD) | 87.2 | `numpy` | `True` | 4 | Exact d_min=4 across all 4095 nonzero codewords (6 words stuck at weight 4: wt=4 from XOR(rows [0, 1, 3, 4, 5]) supported on cols [0, 6 |
| `OPEN-BKLC-GF2-32-14` | `eng-12` (BoxD) | 87.3 | `numpy` | `True` | 6 | [DUPLICATE_WITNESS sha=6fdbf46e] Exact d_min=6 across all 16383 nonzero codewords (2 words stuck at weight 6: wt=6 from XOR(rows [1, 3, |
| `OPEN-RAMSEY-R3-10-N40` | `eng-18` (BoxE) | 89.7 | `numpy` | `False` | 0 | Contains forbidden independent set I_10 on vertices [0, 1, 4, 5, 8, 14, 15, 16, 34, 35] |
| `OPEN-BKLC-GF2-36-11` | `eng-12` (BoxD) | 86.4 | `ortools_cpsat+g++_native+numpy` | `False` | — | CPU solver timed out (>14.0s budget); tighten search loop or CP-SAT max_time_in_seconds=10.0 |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `eng-12` (BoxD) | 79.7 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_9105h_eh/Check.lean:12:11: error: unknown tactic / /tmp/clover_lean4_9105h_eh/Check.lean:8:22 |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `eng-14` (BoxD) | 88.1 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_a4s2c04m/Check.lean:10:9: error: unknown tactic / /tmp/clover_lean4_a4s2c04m/Check.lean:9:53: |
| `OPEN-RAMSEY-R4-6-N36` | `eng-18` (BoxE) | 88.8 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `OPEN-FMM-3x3x4-Q` | `eng-16` (BoxE) | 85.5 | `numpy` | `False` | — | Script runtime error: IndexError: index 3 is out of bounds for axis 0 with size 3 (~~~~~~~~~^^^^^) |
| `CAL-FMM-2x2x2-Z` | `eng-13` (BoxD) | 89.8 | `numpy` | `False` | — | Script runtime error: TypeError: cannot unpack non-iterable int object (^^^^^^^) |
| `OPEN-CAPSET-F3-6` | `eng-15` (BoxD) | 88.6 | `z3+g++_native+numpy` | `True` | 84 | [DUPLICATE_WITNESS sha=58245636] Valid cap-set in F_3^6 of size 84 (0 collinear triples) |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `eng-14` (BoxD) | 85.3 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_tjs4iix5/Check.lean:3:77: error: unsolved goals / /tmp/clover_lean4_tjs4iix5/Check.lean:8:22: |
| `CAL-FMM-2x2x2-Z` | `eng-13` (BoxD) | 86.6 | `z3+sympy+numpy` | `False` | — | Script runtime error: SyntaxError: invalid syntax. Perhaps you forgot a comma? (^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ |
| `CAL-BKLC-GF2-24-12` | `eng-17` (BoxE) | 85.4 | `ortools_cpsat+numpy` | `False` | — | Script runtime error: SyntaxError: '[' was never closed (^) |
