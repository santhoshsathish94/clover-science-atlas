# Clover Open-Standing-Problems Discovery Ledger (Live 12-GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:03:29 UTC`
- **Fleet Partition:** `12 GPUs` Loop 1 (Research-Paper Atlas `eng-00..11`) + `12 GPUs` Loop 2 (Open-Problem Discovery `eng-12..23` + `k3` 32 CPU threads)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `774` (mean decode `85.9 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `92`
- **Solver Tools Used Across Attempts:** `numpy` (240), `lean4_kernel` (201), `g++_native+numpy` (180), `ortools_cpsat+numpy` (41), `sympy+numpy` (28), `scipy+numpy` (15), `g++_native` (14), `ortools_cpsat+g++_native+numpy` (11), `python_stdlib` (7), `ortools_cpsat+sympy+numpy` (5)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 56 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **—** | 6 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 27 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 27 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 27 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 27 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 92 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 70 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 73 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 60 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 58 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 59 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 31 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 30 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-CAPSET-F3-6` | `eng-19` (BoxE) | 89.2 | `g++_native+numpy` | `False` | 92 | Invalid cap-set (92 unique pts in F_3^6): 3-term line x+y+z=0 mod 3 found at [((0, 0, 0, 2, 0, 2), (0, 0, 1, 0, 1, 2), (0, 0, 2, 1, 2,  |
| `CAL-FMM-2x2x3-Z` | `eng-15` (BoxD) | 88.3 | `numpy` | `False` | — | Script runtime error: TypeError: list indices must be integers or slices, not tuple (~~^^^^^^) |
| `OPEN-FMM-3x3x3-Z` | `eng-16` (BoxE) | 80.9 | `ortools_cpsat+sympy+scipy+numpy` | `False` | — | Script runtime error: IndentationError: expected an indented block after 'try' statement on line 296 (try:) |
| `OPEN-RAMSEY-R3-10-N40` | `eng-18` (BoxE) | 84.8 | `numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=40 vertices (got bad) |
| `OPEN-RAMSEY-R4-6-N36` | `eng-18` (BoxE) | 87.7 | `ortools_cpsat+sympy+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `CAL-FMM-2x2x2-Z` | `eng-17` (BoxE) | 89.3 | `numpy` | `False` | 7 | Rank-7 attempt violated 18/64 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=3 (expected 1); C[0,0] coeff of A[0,0]B[0,1] |
| `CAL-FMM-2x2x2-Z` | `eng-17` (BoxE) | 84.8 | `sympy+numpy` | `False` | — | Script runtime error: FileNotFoundError: [Errno 2] No such file or directory: 'target.json' (^^^^^^^^^^^^^^^^^^^) |
| `CAL-FMM-2x2x3-Z` | `eng-15` (BoxD) | 83.9 | `scipy+numpy` | `False` | 9999 | factors must be a non-empty list of {'U','V','W'} rank-1 terms |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-13` (BoxD) | 75.1 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_xkp6hugg/Check.lean:1:0: error: unexpected identifier; expected command / /tmp/clover_lean4_x |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-14` (BoxD) | 76.2 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_01n93ylq/Check.lean:9:10: error: unknown identifier 'pow_succ' / /tmp/clover_lean4_01n93ylq/C |
| `OPEN-CAPSET-F3-6` | `eng-19` (BoxE) | 86.4 | `numpy` | `True` | 84 | [DUPLICATE_WITNESS sha=58245636] Valid cap-set in F_3^6 of size 84 (0 collinear triples) |
| `OPEN-RAMSEY-R3-10-N40` | `eng-18` (BoxE) | 86.9 | `numpy` | `False` | -124 | [min_viol=124] Graph on n=40 has 120 K_3 cliques (e.g. [[0, 1, 2], [0, 1, 3]]) and 4 I_10 indep-sets (e.g. [[0, 4, 8, 12, 16, 20, 24, 2 |
| `OPEN-CAPSET-F3-6` | `eng-19` (BoxE) | 88.2 | `g++_native+numpy` | `True` | 76 | [DUPLICATE_WITNESS sha=8e571e5a] Valid cap-set in F_3^6 of size 76 (0 collinear triples) |
| `CAL-BKLC-GF2-24-12` | `eng-14` (BoxD) | 86.3 | `g++_native+numpy` | `True` | 6 | Exact d_min=6 across all 4095 nonzero codewords (69 words stuck at weight 6: wt=6 from XOR(rows [0, 2, 3, 5]) supported on cols [1, 3,  |
