# Clover Open-Standing-Problems Discovery Ledger (Live 20+4 GPU + 32-CPU Squad)

- **Updated (UTC):** `2026-12-09 13:01:13 UTC`
- **Fleet Partition:** `20 GPUs` Dedicated New Research (`eng-04..23` + `k3` 32 CPU threads) + `4 GPUs` Problem-Driven Frontier Reading (`eng-00..03`, work-stealing New Research when obstacle queue is clear)
- **Gate-1 Blind Calibrations Passed:** `8 / 10` | **Total Solver Cycles Run:** `1389` (mean decode `85.3 tok/s`) | **Candidate New Records (Pending Gate-3 Audit):** `0` | **Obstacles Sent to Harvester:** `172`
- **Solver Tools Used Across Attempts:** `numpy` (434), `g++_native+numpy` (358), `lean4_kernel` (334), `ortools_cpsat+numpy` (62), `scipy+numpy` (43), `g++_native` (36), `sympy+numpy` (35), `ortools_cpsat+g++_native+numpy` (17), `python_stdlib` (14), `z3+numpy` (9)

## 1. All Active & Calibrated Standing Problems Across the 4 Arenas

| Problem ID | Arena | Stage | Sense | World Baseline | Target | Clover Best | Cycles | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| `CAL-BKLC-GF2-15-7` | `covering_and_codes` | `gate1_calibration` | `max` | `5` | `5` | **5** | 10 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-BKLC-GF2-24-12` | `covering_and_codes` | `gate1_calibration` | `max` | `8` | `8` | **8** | 90 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-COVER-C-7-3-2` | `covering_and_codes` | `gate1_calibration` | `min` | `7` | `7` | **7** | 1 | `CALIBRATED_MATCHED_RECORD` |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `covering_and_codes` | `gate2_open_world_gap` | `min` | `24` | `21` | **64** | 51 | `active` |
| `OPEN-BKLC-GF2-32-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `8` | `9` | **7** | 53 | `active` |
| `OPEN-BKLC-GF2-33-14` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `9` | `10` | **8** | 50 | `active` |
| `OPEN-BKLC-GF2-35-10` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **12** | 47 | `active (ties_known_best=12)` |
| `OPEN-BKLC-GF2-36-11` | `covering_and_codes` | `gate2_open_world_gap` | `max` | `12` | `13` | **10** | 48 | `active` |
| `CAL-LEAN-ERDOS-MOD12-COVER` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 2 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-LEAN-ERDOS-MOD24-DISTINCT` | `erdos_lean4` | `gate1_calibration` | `max` | `1` | `1` | **1** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **—** | 225 | `active` |
| `OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4` | `erdos_lean4` | `gate2_open_world_gap` | `max` | `0` | `1` | **1** | 104 | `VERIFIED_LEAN4_OPEN_SUBTHEOREM` |
| `CAL-CAPSET-F3-4` | `extremal_combinatorics` | `gate1_calibration` | `max` | `20` | `20` | **20** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-RAMSEY-R4-4-N17` | `extremal_combinatorics` | `gate1_calibration` | `max` | `17` | `17` | **17** | 5 | `CALIBRATED_MATCHED_RECORD` |
| `CAL-SIDON-N35` | `extremal_combinatorics` | `gate1_calibration` | `max` | `8` | `8` | **8** | 3 | `CALIBRATED_MATCHED_RECORD` |
| `OPEN-CAPSET-F3-6` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `112` | `112` | **84** | 128 | `active` |
| `OPEN-RAMSEY-R3-10-N40` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `39` | `40` | **—** | 126 | `active` |
| `OPEN-RAMSEY-R4-6-N36` | `extremal_combinatorics` | `gate2_open_world_gap` | `max` | `35` | `36` | **—** | 115 | `active` |
| `CAL-FMM-2x2x2-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `7` | `7` | **8** | 106 | `active` |
| `CAL-FMM-2x2x3-Z` | `matrix_mult_schemes` | `gate1_calibration` | `min` | `11` | `11` | **12** | 107 | `active` |
| `OPEN-FMM-3x3x3-Z` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `23` | `22` | **27** | 54 | `active` |
| `OPEN-FMM-3x3x4-Q` | `matrix_mult_schemes` | `gate2_open_world_gap` | `min` | `29` | `28` | **—** | 58 | `active` |

## 2. Latest Golden-Rule Solver Cycles (`Look -> Act -> Exact Dual Verifier`)

| Problem | Eng (Box) | tok/s | Solver Used | Valid (A&B) | Score | Observed Residual Obstruction |
|---|---|---:|---|---|---:|---|
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-06` (BoxB) | 80.6 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_0adm6tu3/Check.lean:9:5: error: unknown tactic / /tmp/clover_lean4_0adm6tu3/Check.lean:7:68:  |
| `OPEN-CAPSET-F3-6` | `eng-18` (BoxE) | 84.8 | `numpy` | `True` | 78 | [DUPLICATE_WITNESS sha=489b2386] Valid cap-set in F_3^6 of size 78 (0 collinear triples) |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-16` (BoxE) | 74.7 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_romp5isu/Check.lean:1:0: error: unexpected identifier; expected command / /tmp/clover_lean4_r |
| `OPEN-BKLC-GF2-32-14` | `eng-05` (BoxB) | 89.2 | `g++_native+numpy` | `False` | 0 | [FRESH_RESTART] Generator matrix must have shape (14, 32) with k<=20; got len=10 |
| `OPEN-BKLC-GF2-35-10` | `eng-04` (BoxB) | 87.2 | `g++_native+numpy` | `True` | 10 | [DUPLICATE_WITNESS sha=f47e88ea] Exact d_min=10 across all 1023 nonzero codewords (5 words stuck at weight 10: wt=10 from XOR(rows [1,  |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-17` (BoxE) | 76.6 | `lean4_kernel` | `False` | 0 | Lean 4 typecheck error: /tmp/clover_lean4_cpa6chqk/Check.lean:19:13: error: unknown tactic / /tmp/clover_lean4_cpa6chqk/Check.lean:11:8 |
| `CAL-FMM-2x2x3-Z` | `eng-13` (BoxD) | 86.0 | `z3+numpy` | `False` | 9999 | Term 0 parse/shape error: 'int' object is not subscriptable |
| `OPEN-BKLC-GF2-33-14` | `eng-04` (BoxB) | 88.7 | `numpy` | `False` | — | CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly! |
| `OPEN-ERDOS-10-POLIGNAC-COVER-LEAN4` | `eng-18` (BoxE) | 72.9 | `lean4_kernel` | `False` | 0 | Missing or altered immutable theorem header: `theorem erdos_1950_polignac_covering (m k : Nat) : let N : Int := 992077 + 5592405 * (m + |
| `OPEN-CAPSET-F3-6` | `eng-14` (BoxD) | 90.1 | `numpy` | `True` | 78 | [DUPLICATE_WITNESS sha=489b2386] Valid cap-set in F_3^6 of size 78 (0 collinear triples) |
| `NEED-DIAG-POOL-2DISJUNCT-64` | `eng-15` (BoxD) | 86.3 | `numpy` | `False` | — | Script runtime error: IndexError: index 63 is out of bounds for axis 0 with size 63 (~^^^^^^) |
| `OPEN-RAMSEY-R4-6-N36` | `eng-14` (BoxD) | 88.5 | `g++_native+numpy` | `False` | -150 | [min_viol=150] Graph on n=36 has 150+ K_4 cliques (e.g. [[0, 1, 4, 27], [0, 1, 24, 27]]) |
| `OPEN-RAMSEY-R4-6-N36` | `eng-15` (BoxD) | 86.7 | `g++_native+numpy` | `False` | — | [FRESH_RESTART] CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes clea |
| `CAL-FMM-2x2x2-Z` | `eng-12` (BoxD) | 86.4 | `numpy` | `False` | — | [FRESH_RESTART] Script runtime error: ValueError: einstein sum subscripts string included output subscript 'l' which never appeared in  |
