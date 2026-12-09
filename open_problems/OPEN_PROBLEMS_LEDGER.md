# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 13:02:43 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `8 / 10` | **Total Solver Cycles Run:** `1405` (mean decode `85.2 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `175`
- **Solver Tools Used Across Attempts:** `numpy` (438), `g++_native+numpy` (360), `lean4_kernel` (338), `ortools_cpsat+numpy` (63), `scipy+numpy` (44), `g++_native` (37), `sympy+numpy` (35), `ortools_cpsat+g++_native+numpy` (18), `python_stdlib` (16), `z3+numpy` (9)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **8** | 90 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 53 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 53 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **8** | 50 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 48 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 49 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 229 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 130 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 126 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 117 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 107 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 107 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 55 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 60 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-07` (BoxB) | 72.5 | `lean4_kernel` | `False` | 0 | Missing or altered immutable theorem header: `theorem erdos_1950_polignac_covering (m k : Nat) : let N : Int := 992077 + 5592405 * (m + |
| `OPEN-CAPSET-F3-6` | `eng-14` (BoxD) | 87.4 | `ortools_cpsat+numpy` | `True` | 76 | [FRESH_RESTART] Valid cap-set in F_3^6 of size 76 (0 collinear triples) |
| `OPEN-FMM-3x3x4-Q` | `eng-18` (BoxE) | 84.9 | `python_stdlib` | `False` | — | Script runtime error: FileNotFoundError: [Errno 2] No such file or directory: 'problem.json' (^^^^^^^^^^^^^^^^^^^^) |
| `OPEN-BKLC-GF2-35-10` | `eng-04` (BoxB) | 85.1 | `numpy` | `True` | 11 | [DUPLICATE_WITNESS sha=3012395e] Exact d_min=11 across all 1023 nonzero codewords (15 words stuck at weight 11: wt=11 from XOR(rows [0, |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `eng-17` (BoxE) | 75.4 | `python_stdlib` | `False` | 9999 | Pooling matrix must have 4..64 test rows (got bad) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-19` (BoxE) | 82.2 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_9azyrjj4/Check.lean:1:275: error: unexpected token 'show'; expected ':=', 'where' or '/' |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-05` (BoxB) | 74.8 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_y9zl4hvn/Check.lean:1:0: error: unexpected identifier; expected command / /tmp/clover_lean4_y |
| `CAL-FMM-2x2x2-Z` | `eng-07` (BoxB) | 81.5 | `ortools_cpsat+g++_native+numpy` | `False` | — | Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail: Compiled solver.cpp Solver stdout: NO |
| `OPEN-FMM-3x3x3-Z` | `eng-11` (BoxC) | 77.3 | `scipy+numpy` | `False` | 9999 | [FRESH_RESTART] factors must be a non-empty list of {'U','V','W'} rank-1 terms |
| `OPEN-RAMSEY-R4-6-N36` | `eng-14` (BoxD) | 87.4 | `g++_native+numpy` | `False` | — | Script runtime error: FileNotFoundError: [Errno 2] No such file or directory: './solver' (raise child_exception_type(errno_num, err_msg |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-06` (BoxB) | 87.5 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_rfc9ghzo/Check.lean:24:9: error: unknown tactic / /tmp/clover_lean4_rfc9ghzo/Check.lean:17:85 |
| `OPEN-FMM-3x3x4-Q` | `eng-12` (BoxD) | 82.9 | `numpy` | `False` | — | Script runtime error: ValueError: could not convert string to float: '67/274' (^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^) |
| `OPEN-BKLC-GF2-36-11` | `eng-04` (BoxB) | 88.2 | `g++_native+numpy` | `False` | — | Script runtime error: IndexError: index 11 is out of bounds for axis 0 with size 11 (~^^^^^^^^^^) |
| `OPEN-RAMSEY-R4-6-N36` | `eng-14` (BoxD) | 88.8 | `numpy` | `False` | -150 | [min_viol=150] Graph on n=36 has 150+ I_6 indep-sets (e.g. [[0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 9]]) |
