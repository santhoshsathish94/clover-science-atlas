# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:36:07 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `1048` (mean decode `85.4 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `126`
- **Solver Tools Used Across Attempts:** `numpy` (325), `lean4_kernel` (264), `g++_native+numpy` (252), `ortools_cpsat+numpy` (55), `sympy+numpy` (30), `scipy+numpy` (28), `g++_native` (23), `ortools_cpsat+g++_native+numpy` (15), `python_stdlib` (9), `z3+numpy` (7)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 76 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 32 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 33 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 32 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 32 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 31 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 155 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 96 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 100 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 81 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 79 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 86 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 42 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 42 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-RAMSEY-R4-6-N36` | `eng-13` (BoxD) | 89.1 | `ortools_cpsat+numpy` | `False` | 0 | [FRESH_RESTART] Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `CAL-FMM-2x2x2-Z` | `eng-14` (BoxD) | 81.9 | `numpy` | `False` | 4 | Rank-4 attempt violated 10/64 exact Brent equations over Q/Z: C[0,0] coeff of A[0,1]B[0,1]=1 (expected 0); C[0,0] coeff of A[0,1]B[1,0] |
| `OPEN-FMM-3x3x4-Q` | `eng-15` (BoxD) | 79.9 | `numpy` | `False` | — | [FRESH_RESTART] Script runtime error: IndentationError: expected an indented block after function definition on line 4 (# The 23 produc |
| `OPEN-CAPSET-F3-6` | `eng-18` (BoxE) | 86.9 | `g++_native+numpy` | `False` | 48 | Invalid cap-set (48 unique pts in F_3^6): 3-term line x+y+z=0 mod 3 found at [((0, 0, 0, 1, 1, 1), (1, 0, 2, 1, 0, 1), (2, 0, 1, 1, 2,  |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-17` (BoxE) | 74.2 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_5h8trks4/Check.lean:203:54: error: unexpected token '#print'; expected term / /tmp/clover_lea |
| `OPEN-RAMSEY-R3-10-N40` | `eng-13` (BoxD) | 88.6 | `g++_native+numpy` | `False` | -150 | [FRESH_RESTART] [min_viol=150] Graph on n=40 has 150+ K_3 cliques (e.g. [[0, 1, 2], [0, 1, 3]]) |
| `OPEN-RAMSEY-R3-10-N40` | `eng-13` (BoxD) | 86.1 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=40 vertices (got bad) |
| `OPEN-BKLC-GF2-35-10` | `eng-14` (BoxD) | 87.3 | `g++_native+numpy` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `CAL-FMM-2x2x2-Z` | `eng-14` (BoxD) | 74.8 | `numpy` | `False` | — | Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail:          &&!A[c][d]&&!A[c][e]&&!A[c][ |
| `OPEN-BKLC-GF2-33-14` | `eng-13` (BoxD) | 85.1 | `g++_native+numpy` | `False` | — | Script runtime error: json.decoder.JSONDecodeError: Extra data: line 1 column 954 (char 953) (raise JSONDecodeError("Extra data", s, en |
| `CAL-BKLC-GF2-24-12` | `eng-17` (BoxE) | 84.5 | `numpy` | `True` | 4 | Exact d_min=4 across all 4095 nonzero codewords (3 words stuck at weight 4: wt=4 from XOR(rows [5, 6]) supported on cols [5, 6, 18, 22] |
| `OPEN-RAMSEY-R4-6-N36` | `eng-18` (BoxE) | 86.3 | `g++_native+numpy` | `False` | 0 | [FRESH_RESTART] Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `CAL-FMM-2x2x3-Z` | `eng-16` (BoxE) | 86.8 | `z3+sympy+numpy` | `False` | 9999 | Term 0 uses non-integer rationals where Z-scheme required |
| `OPEN-BKLC-GF2-32-14` | `eng-14` (BoxD) | 85.6 | `g++_native+numpy` | `True` | 7 | [DUPLICATE_WITNESS sha=b253ea6f] Exact d_min=7 across all 16383 nonzero codewords (11 words stuck at weight 7: wt=7 from XOR(rows [0, 5 |
