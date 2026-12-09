# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 12:52:48 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `7 / 10` | **Total Solver Cycles Run:** `1263` (mean decode `85.3 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `155`
- **Solver Tools Used Across Attempts:** `numpy` (393), `g++_native+numpy` (325), `lean4_kernel` (303), `ortools_cpsat+numpy` (59), `scipy+numpy` (40), `sympy+numpy` (34), `g++_native` (32), `ortools_cpsat+g++_native+numpy` (16), `python_stdlib` (10), `z3+numpy` (7)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **7** | 87 | `active` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 42 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 44 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **7** | 44 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 41 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 42 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 194 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 119 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 118 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 104 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 97 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 98 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 48 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 54 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-FMM-3x3x4-Q` | `eng-09` (BoxC) | 84.5 | `scipy+numpy` | `False` | 29 | Rank-29 attempt violated 1296/1296 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=357978934527983389343325677176684597337 |
| `OPEN-CAPSET-F3-6` | `eng-14` (BoxD) | 88.6 | `g++_native+numpy` | `False` | 0 | Point 0 is not in {0,1,2}^6 |
| `OPEN-RAMSEY-R3-10-N40` | `eng-16` (BoxE) | 89.3 | `numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=40 vertices (got 16) |
| `OPEN-BKLC-GF2-35-10` | `eng-04` (BoxB) | 88.6 | `numpy` | `True` | 10 | Exact d_min=10 across all 1023 nonzero codewords (7 words stuck at weight 10: wt=10 from XOR(rows [5, 7]) supported on cols [0, 11, 12, |
| `OPEN-RAMSEY-R4-6-N36` | `eng-17` (BoxE) | 86.0 | `g++_native+numpy` | `False` | — | Script runtime error: NameError: name 'k4' is not defined (^^) |
| `CAL-FMM-2x2x3-Z` | `eng-15` (BoxD) | 86.7 | `scipy+numpy` | `False` | 9999 | Term 0 uses non-integer rationals where Z-scheme required |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-19` (BoxE) | 76.9 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_0pezpy8j/Check.lean:4:2: error: tactic 'subst' failed, invalid equality proof, it is not of t |
| `CAL-FMM-2x2x2-Z` | `eng-13` (BoxD) | 84.5 | `numpy` | `False` | — | Script runtime error: Could not find solution! (ERROR: Decomposition does not match target!) |
| `OPEN-BKLC-GF2-32-14` | `eng-07` (BoxB) | 85.7 | `g++_native` | `True` | 5 | [DUPLICATE_WITNESS sha=9d1b57e3] Exact d_min=5 across all 16383 nonzero codewords (3 words stuck at weight 5: wt=5 from XOR(rows [3, 4, |
| `CAL-BKLC-GF2-24-12` | `eng-04` (BoxB) | 82.7 | `g++_native+numpy` | `True` | 4 | Exact d_min=4 across all 4095 nonzero codewords (5 words stuck at weight 4: wt=4 from XOR(rows [0, 6]) supported on cols [0, 6, 17, 23] |
| `CAL-FMM-2x2x3-Z` | `eng-15` (BoxD) | 81.7 | `numpy` | `False` | — | Script runtime error: ValueError: operands could not be broadcast together with shapes (2,2,3) (4,3) (2,2,3) (T += np.outer(np.outer(u, |
| `CAL-FMM-2x2x3-Z` | `eng-17` (BoxE) | 85.7 | `sympy+numpy` | `False` | — | Script runtime error: ValueError: operands could not be broadcast together with shapes (2,2,3) (2,2,2) (2,2,3) (R += np.einsum('ij,jk,i |
| `OPEN-BKLC-GF2-32-14` | `eng-07` (BoxB) | 88.2 | `g++_native+numpy` | `True` | 1 | [DUPLICATE_WITNESS sha=ec67f6aa] Exact d_min=1 across all 16383 nonzero codewords (14 words stuck at weight 1: wt=1 from XOR(rows [0])  |
| `OPEN-FMM-3x3x4-Q` | `eng-12` (BoxD) | 82.6 | `numpy` | `False` | — | Script runtime error: SyntaxError: invalid character '—' (U+2014) (^) |
