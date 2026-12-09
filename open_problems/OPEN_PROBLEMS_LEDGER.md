# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:58:13 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `8 / 10` | **Total Solver Cycles Run:** `1342` (mean decode `85.3 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `165`
- **Solver Tools Used Across Attempts:** `numpy` (417), `g++_native+numpy` (343), `lean4_kernel` (325), `ortools_cpsat+numpy` (61), `scipy+numpy` (42), `sympy+numpy` (35), `g++_native` (35), `ortools_cpsat+g++_native+numpy` (17), `python_stdlib` (13), `z3+numpy` (7)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **8** | 90 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 49 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 48 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **8** | 47 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 43 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 45 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 216 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 125 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 123 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 111 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 102 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 103 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 52 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 57 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `CAL-BKLC-GF2-24-12` | `eng-07` (BoxB) | 85.7 | `ortools_cpsat+numpy` | `True` | 8 | Exact d_min=8 across all 4095 nonzero codewords (759 words stuck at weight 8: wt=8 from XOR(rows [0]) supported on cols [0, 1, 5, 6, 7, |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-19` (BoxE) | 81.6 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_f88cwm2v/Check.lean:30:9: error: unknown tactic / /tmp/clover_lean4_f88cwm2v/Check.lean:17:10 |
| `OPEN-CAPSET-F3-6` | `eng-14` (BoxD) | 86.3 | `g++_native+numpy` | `True` | 80 | [DUPLICATE_WITNESS sha=8d9addeb] Valid cap-set in F_3^6 of size 80 (0 collinear triples) |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `eng-18` (BoxE) | 84.1 | `numpy` | `False` | 9999 | Pooling matrix must have 4..64 test rows (got 1) |
| `OPEN-FMM-3x3x3-Z` | `eng-12` (BoxD) | 89.2 | `numpy` | `True` | 27 | [DUPLICATE_WITNESS sha=b7381e03] Exact 3x3x3 rank-27 identity verified over Z (0/729 Brent errors) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-05` (BoxB) | 73.0 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_1t6fecf8/Check.lean:12:15: error: unknown identifier 'pow_succ' / /tmp/clover_lean4_1t6fecf8/ |
| `OPEN-BKLC-GF2-33-14` | `eng-04` (BoxB) | 89.7 | `g++_native+numpy` | `True` | 8 | Exact d_min=8 across all 16383 nonzero codewords (32 words stuck at weight 8: wt=8 from XOR(rows [1, 2, 4, 6, 7, 8]) supported on cols  |
| `CAL-FMM-2x2x3-Z` | `eng-13` (BoxD) | 76.0 | `numpy` | `False` | 9999 | [FRESH_RESTART] Term 0 parse/shape error: 'int' object is not subscriptable |
| `OPEN-BKLC-GF2-32-14` | `eng-13` (BoxD) | 86.9 | `g++_native+numpy` | `True` | 6 | [DUPLICATE_WITNESS sha=1fe4e357] Exact d_min=6 across all 16383 nonzero codewords (3 words stuck at weight 6: wt=6 from XOR(rows [0]) s |
| `CAL-FMM-2x2x2-Z` | `eng-12` (BoxD) | 84.1 | `numpy` | `False` | — | Script runtime error: [0 0 0 1]]] ([0 0 1 0]) |
| `CAL-BKLC-GF2-24-12` | `eng-04` (BoxB) | 89.6 | `g++_native+numpy` | `False` | — | Script runtime error: ValueError: invalid literal for int() with base 10: '0]' (^^^^^^^^^^^^^^^^^^^^^^^^^^^^) |
| `OPEN-BKLC-GF2-36-11` | `eng-18` (BoxE) | 87.0 | `numpy` | `True` | 10 | [DUPLICATE_WITNESS sha=ff88895e] Exact d_min=10 across all 2047 nonzero codewords (11 words stuck at weight 10: wt=10 from XOR(rows [0, |
| `OPEN-RAMSEY-R3-10-N40` | `eng-14` (BoxD) | 85.9 | `numpy` | `False` | -150 | [FRESH_RESTART] [min_viol=150] Graph on n=40 has 150+ I_10 indep-sets (e.g. [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [0, 1, 2, 3, 4, 5, 6, 7, 8 |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-06` (BoxB) | 85.0 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_qnj9joz5/Check.lean:2:12: error: unexpected token 'have'; expected ':=', 'where' or '/' / /tm |
