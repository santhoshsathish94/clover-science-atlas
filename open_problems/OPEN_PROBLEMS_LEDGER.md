# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 13:47:34 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `8 / 10` | **Total Solver Cycles Run:** `2075` (mean decode `85.6 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `282`
- **Solver Tools Used Across Attempts:** `g++_native+numpy` (577), `numpy` (575), `lean4_kernel` (348), `g++_native` (202), `ortools_cpsat+numpy` (81), `scipy+numpy` (76), `python_stdlib` (69), `sympy+numpy` (44), `ortools_cpsat+g++_native+numpy` (22), `z3+numpy` (12)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **8** | 90 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 82 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **8** | 90 | `active (ties_known_best=8)` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **8** | 82 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 78 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **11** | 80 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 89 | `active` |
| `OPEN-ERDOS-10-GS-ODD-K3` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 92 | `active` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 239 | `retired_solved_calibration` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 132 | `retired_solved_calibration` |
| `OPEN-CAPSET-F3-8` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `512` | `513` | **400** | 76 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 171 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 173 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 109 | `retired_solved_calibration` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 110 | `retired_solved_calibration` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 124 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 127 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-FMM-3x3x4-Q` | `eng-15` (BoxD) | 87.2 | `numpy` | `False` | 9999 | Term 0 parse/shape error: list index out of range |
| `OPEN-CAPSET-F3-8` | `eng-16` (BoxE) | 89.2 | `g++_native` | `False` | 0 | vectors must be a non-empty list of points in {0,1,2}^d |
| `OPEN-FMM-3x3x3-Z` | `eng-13` (BoxD) | 85.1 | `g++_native+numpy` | `False` | 9999 | [FRESH_RESTART] Term 0 parse/shape error: 'int' object is not subscriptable |
| `OPEN-BKLC-GF2-36-11` | `eng-17` (BoxE) | 88.3 | `numpy` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `OPEN-ERDOS-10-GS-ODD-K3` | `eng-05` (BoxB) | 94.1 | `g++_native` | `False` | — | Script runtime error: IndexError: list index out of range (~~~~~~~~~~~~~~~~~^^^) |
| `OPEN-CAPSET-F3-8` | `eng-03` (BoxA) | 89.4 | `g++_native` | `False` | 0 | Point 0 is not in {0,1,2}^8 |
| `OPEN-ERDOS-10-GS-EVEN-K4` | `eng-09` (BoxC) | 84.7 | `g++_native` | `False` | 0 | Candidate n=0 must satisfy 3 < n <= 10^18 for fast exhaustive verification |
| `OPEN-BKLC-GF2-33-14` | `eng-01` (BoxA) | 88.0 | `numpy` | `True` | 1 | Exact d_min=1 across all 16383 nonzero codewords (12 words stuck at weight 1: wt=1 from XOR(rows [1]) supported on cols [1]; wt=1 from  |
| `OPEN-ERDOS-10-GS-ODD-K3` | `eng-19` (BoxE) | 91.9 | `g++_native` | `False` | 0 | [FRESH_RESTART] Candidate n=3 must satisfy 3 < n <= 10^18 for fast exhaustive verification |
| `OPEN-ERDOS-10-GS-ODD-K3` | `eng-13` (BoxD) | 91.8 | `g++_native` | `False` | — | Script runtime error: /            ^ (20 / int main() {) |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `eng-05` (BoxB) | 83.1 | `g++_native` | `False` | — | [FRESH_RESTART] CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes clea |
| `OPEN-FMM-3x3x4-Q` | `eng-10` (BoxC) | 81.2 | `numpy` | `False` | 0 | Rank-0 attempt violated 36/1296 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=0 (expected 1); C[0,0] coeff of A[0,1]B[1, |
| `OPEN-RAMSEY-R3-10-N40` | `eng-14` (BoxD) | 89.6 | `numpy` | `False` | 0 | Adjacency matrix must have EXACTLY n=40 vertices (got bad) |
| `OPEN-FMM-3x3x3-Z` | `eng-15` (BoxD) | 82.2 | `numpy` | `False` | — | Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail:  |
