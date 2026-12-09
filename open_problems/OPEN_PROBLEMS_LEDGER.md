# Clover Open-Standing-Problems Discovery Ledger (Live 12-GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:09:48 UTC`
- **Fleet Partition:** `12 GPUs` Loop 1 (Research-Paper Atlas `eng-00..11`) + `12 GPUs` Loop 2 (Open-Problem Discovery `eng-12..23` + `k3` 32 CPU threads)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `829` (mean decode `85.8 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `96`
- **Solver Tools Used Across Attempts:** `numpy` (255), `lean4_kernel` (213), `g++_native+numpy` (194), `ortools_cpsat+numpy` (44), `sympy+numpy` (28), `scipy+numpy` (18), `g++_native` (17), `ortools_cpsat+g++_native+numpy` (12), `python_stdlib` (8), `z3+numpy` (6)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 59 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **—** | 9 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 29 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 28 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 28 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 28 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 104 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 78 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 77 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 65 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 62 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 64 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 34 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 33 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-RAMSEY-R4-6-N36` | `eng-14` (BoxD) | 87.1 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=36 vertices (got bad) |
| `OPEN-CAPSET-F3-6` | `eng-19` (BoxE) | 87.8 | `numpy` | `True` | 77 | Valid cap-set in F_3^6 of size 77 (0 collinear triples) |
| `OPEN-BKLC-GF2-32-14` | `eng-14` (BoxD) | 87.8 | `g++_native+numpy` | `False` | 0 | Generator matrix must have shape (14, 32) with k<=20; got len=non-list |
| `CAL-FMM-2x2x3-Z` | `eng-18` (BoxE) | 85.9 | `scipy+numpy` | `False` | 9999 | Term 0 parse/shape error: list index out of range |
| `CAL-FMM-2x2x2-Z` | `eng-16` (BoxE) | 82.9 | `numpy` | `False` | — | [FRESH_RESTART] Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail:  |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-12` (BoxD) | 79.7 | `lean4_kernel` | `False` | 0 | Rejected banned Lean token `native_decide` |
| `OPEN-CAPSET-F3-6` | `eng-19` (BoxE) | 85.5 | `numpy` | `True` | 79 | Valid cap-set in F_3^6 of size 79 (0 collinear triples) |
| `CAL-FMM-2x2x3-Z` | `eng-17` (BoxE) | 86.6 | `numpy` | `False` | 4 | Rank-4 attempt violated 14/144 exact Brent equations over Q/Z: C[0,0] coeff of A[0,1]B[1,0]=0 (expected 1); C[0,0] coeff of A[1,1]B[1,0 |
| `CAL-BKLC-GF2-24-12` | `eng-12` (BoxD) | 89.1 | `g++_native` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `OPEN-RAMSEY-R3-10-N40` | `eng-18` (BoxE) | 84.2 | `g++_native+numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=40 vertices (got bad) |
| `CAL-FMM-2x2x3-Z` | `eng-15` (BoxD) | 85.3 | `numpy` | `False` | 17 | Rank-17 attempt violated 143/144 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=-28 (expected 1); C[0,0] coeff of A[0,0]B |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-13` (BoxD) | 75.7 | `lean4_kernel` | `False` | 0 | Missing or altered immutable theorem header: `theorem erdos_1950_polignac_covering (m k : Nat) : let N : Int := 992077 + 5592405 * (m + |
| `OPEN-RAMSEY-R4-6-N36` | `eng-17` (BoxE) | 87.8 | `g++_native+numpy` | `False` | 0 | [FRESH_RESTART] Adjacency matrix must have EXACTLY n=36 vertices (got 10) |
| `OPEN-BKLC-GF2-36-11` | `eng-14` (BoxD) | 87.1 | `g++_native+numpy` | `True` | 2 | Exact d_min=2 across all 2047 nonzero codewords (25 words stuck at weight 2: wt=2 from XOR(rows [0, 2]) supported on cols [0, 2]; wt=2  |
