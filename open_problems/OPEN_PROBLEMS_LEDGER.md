# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:50:09 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `1222` (mean decode `85.3 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `147`
- **Solver Tools Used Across Attempts:** `numpy` (384), `g++_native+numpy` (312), `lean4_kernel` (295), `ortools_cpsat+numpy` (59), `scipy+numpy` (34), `sympy+numpy` (33), `g++_native` (28), `ortools_cpsat+g++_native+numpy` (16), `python_stdlib` (10), `z3+numpy` (7)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 86 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 41 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 41 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 41 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 39 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 40 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 186 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 115 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 115 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 100 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 94 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 94 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 47 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 52 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-CAPSET-F3-6` | `eng-17` (BoxE) | 89.6 | `g++_native+numpy` | `False` | 31 | [FRESH_RESTART] Invalid cap-set (31 unique pts in F_3^6): 3-term line x+y+z=0 mod 3 found at [((0, 0, 1, 0, 0, 0), (1, 2, 1, 0, 2, 0),  |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-19` (BoxE) | 74.6 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_he5czzhp/Check.lean:1:0: error: unexpected identifier; expected command / /tmp/clover_lean4_h |
| `CAL-BKLC-GF2-24-12` | `eng-04` (BoxB) | 84.8 | `numpy` | `True` | 2 | Exact d_min=2 across all 4095 nonzero codewords (6 words stuck at weight 2: wt=2 from XOR(rows [0]) supported on cols [0, 12]; wt=2 fro |
| `OPEN-FMM-3x3x3-Z` | `eng-11` (BoxC) | 77.6 | `sympy+scipy+numpy` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `OPEN-FMM-3x3x4-Q` | `eng-12` (BoxD) | 86.2 | `numpy` | `False` | 29 | Rank-29 attempt violated 1296/1296 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=357978934527983389343325677176684597337 |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-06` (BoxB) | 82.5 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_zx1cbfr2/Check.lean:5:55: error: maximum recursion depth has been reached / /tmp/clover_lean4 |
| `CAL-FMM-2x2x2-Z` | `eng-05` (BoxB) | 84.6 | `numpy` | `False` | — | Script runtime error: SyntaxError: unterminated string literal (detected at line 336) (^) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-07` (BoxB) | 81.8 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_7wvowk3x/Check.lean:38:7: error: unknown tactic / /tmp/clover_lean4_7wvowk3x/Check.lean:17:43 |
| `OPEN-BKLC-GF2-33-14` | `eng-06` (BoxB) | 88.8 | `ortools_cpsat+numpy` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `OPEN-RAMSEY-R4-6-N36` | `eng-14` (BoxD) | 85.8 | `numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `OPEN-RAMSEY-R3-10-N40` | `eng-16` (BoxE) | 88.8 | `numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=40 vertices (got bad) |
| `OPEN-RAMSEY-R4-6-N36` | `eng-18` (BoxE) | 87.2 | `numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `OPEN-RAMSEY-R3-10-N40` | `eng-17` (BoxE) | 84.2 | `numpy` | `False` | — | Script runtime error: NameError: name 'deque' is not defined (^^^^^) |
| `CAL-FMM-2x2x3-Z` | `eng-10` (BoxC) | 76.0 | `numpy` | `False` | — | Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail:  |
