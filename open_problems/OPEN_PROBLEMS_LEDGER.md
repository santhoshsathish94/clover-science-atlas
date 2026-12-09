# Clover Open-Standing-Problems Discovery Ledger (Live 12-GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:16:09 UTC`
- **Fleet Partition:** `12 GPUs` Loop 1 (Research-Paper Atlas `eng-00..11`) + `12 GPUs` Loop 2 (Open-Problem Discovery `eng-12..23` + `k3` 32 CPU threads)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `880` (mean decode `85.7 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `103`
- **Solver Tools Used Across Attempts:** `numpy` (271), `lean4_kernel` (226), `g++_native+numpy` (209), `ortools_cpsat+numpy` (45), `sympy+numpy` (28), `scipy+numpy` (21), `g++_native` (20), `ortools_cpsat+g++_native+numpy` (12), `python_stdlib` (8), `z3+numpy` (6)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 63 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **—** | 12 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 29 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 29 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 29 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 28 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 117 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 82 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 83 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 69 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 66 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 70 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 36 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 36 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `CAL-FMM-2x2x3-Z` | `eng-19` (BoxE) | 83.5 | `numpy` | `False` | — | Script runtime error: ValueError: not enough values to unpack (expected 4, got 3) (^^^^^^^^^^^^^^^^^^^^^^^^^^) |
| `OPEN-RAMSEY-R4-6-N36` | `eng-18` (BoxE) | 83.0 | `g++_native+numpy` | `False` | -150 | [min_viol=150] Graph on n=36 has 150+ I_6 indep-sets (e.g. [[0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 6]]) |
| `OPEN-RAMSEY-R3-10-N40` | `eng-16` (BoxE) | 89.5 | `g++_native+numpy` | `False` | — | [FRESH_RESTART] Script runtime error: FileNotFoundError: [Errno 2] No such file or directory: './solver' (raise child_exception_type(er |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-14` (BoxD) | 73.6 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_i6nodh0j/Check.lean:23:11: error: unknown tactic / /tmp/clover_lean4_i6nodh0j/Check.lean:18:4 |
| `CAL-BKLC-GF2-24-12` | `eng-17` (BoxE) | 88.0 | `g++_native+numpy` | `True` | 6 | [DUPLICATE_WITNESS sha=7a6a55e5] Exact d_min=6 across all 4095 nonzero codewords (71 words stuck at weight 6: wt=6 from XOR(rows [0, 3] |
| `OPEN-CAPSET-F3-6` | `eng-18` (BoxE) | 83.8 | `g++_native` | `False` | — | Script runtime error: IndentationError: expected an indented block after 'if' statement on line 350 (# Add (0,0,0,1,0,0):) |
| `OPEN-FMM-3x3x4-Q` | `eng-15` (BoxD) | 88.2 | `numpy` | `False` | — | [FRESH_RESTART] Script runtime error: TypeError: 'Fraction' object is not iterable (^^^^^^^^^^^^^^^^^^^^^^^^^^^^^) |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `eng-12` (BoxD) | 87.0 | `g++_native+numpy` | `False` | 9999 | Pooling matrix must have 4..64 test rows (got bad) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-17` (BoxE) | 82.6 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_vi1vjesz/Check.lean:4:69: error: unknown tactic / /tmp/clover_lean4_vi1vjesz/Check.lean:4:65: |
| `CAL-FMM-2x2x3-Z` | `eng-19` (BoxE) | 87.3 | `scipy+numpy` | `False` | 9999 | factors must be a non-empty list of {'U','V','W'} rank-1 terms |
| `OPEN-RAMSEY-R3-10-N40` | `eng-16` (BoxE) | 85.4 | `g++_native+numpy` | `False` | -150 | [FRESH_RESTART] [min_viol=150] Graph on n=40 has 150+ I_10 indep-sets (e.g. [[0, 1, 2, 6, 9, 10, 13, 18, 23, 26], [0, 1, 2, 6, 9, 10, 1 |
| `CAL-BKLC-GF2-24-12` | `eng-17` (BoxE) | 86.2 | `g++_native` | `False` | — | Script runtime error: IndexError: list assignment index out of range (~~~^^^) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-13` (BoxD) | 75.1 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_qeu8be58/Check.lean:1:0: error: unexpected identifier; expected command / /tmp/clover_lean4_q |
| `OPEN-BKLC-GF2-35-10` | `eng-12` (BoxD) | 89.0 | `g++_native+numpy` | `False` | — | Script runtime error: ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all() (^^^^^^^^ |
