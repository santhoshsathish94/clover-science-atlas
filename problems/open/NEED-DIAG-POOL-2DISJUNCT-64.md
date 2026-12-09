---
id: NEED-DIAG-POOL-2DISJUNCT-64
kind: open_standing_problem
arena: covering_and_codes
title: "HUMANITY NEED: 2-Disjunct Single-Round Clinical Pooling Matrix for N=64 Patients (Minimize Assays T < 24)"
open_status_source: "problems/humanity_needs/NEED-01-LOW-COST-NONADAPTIVE-CLINICAL-POOLING.md (GF(8) algebraic baseline = 24. Published tables report smaller designs. Engineering assay-reduction target, not a claimed open record until checked against exact T(2,64) tables.)"
published_world_best: 24
open_target_bound: 21
sense: min
clover_best_verified: 64
cycles_investigated: 63
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: "open_problems/witnesses/NEED-DIAG-POOL-2DISJUNCT-64_45a5628301.json"
updated_utc: "2026-12-09T13:18:26Z"
---

# HUMANITY NEED: 2-Disjunct Single-Round Clinical Pooling Matrix for N=64 Patients (Minimize Assays T < 24)

- **Canonical Open-Status Source:** `problems/humanity_needs/NEED-01-LOW-COST-NONADAPTIVE-CLINICAL-POOLING.md (GF(8) algebraic baseline = 24. Published tables report smaller designs. Engineering assay-reduction target, not a claimed open record until checked against exact T(2,64) tables.)`
- **Published Best-Known Bound:** `24` | **Open Unsolved Target:** `21` (`min`)
- **Clover Best Dual-Verified Result So Far:** **`64` (trivial 1-assay-per-patient baseline — no reduction achieved yet)** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `63` | **Verified Witness:** [`open_problems/witnesses/NEED-DIAG-POOL-2DISJUNCT-64_45a5628301.json`](../../open_problems/witnesses/NEED-DIAG-POOL-2DISJUNCT-64_45a5628301.json) (`sha256:45a5628301fb`)

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 63** (`eng-04` on `BoxB`, tool=`numpy`, valid=`False`, score=`9999.0`): Pooling matrix must have 4..64 test rows (got bad)
- **Cycle 62** (`eng-13` on `BoxD`, tool=`python_stdlib`, valid=`False`, score=`None`): Script runtime error: Greedy failed: (1, 0, 2) (Attempt 900, 21 failures)
- **Cycle 61** (`eng-08` on `BoxC`, tool=`numpy`, valid=`False`, score=`20.0`): [min_viol=5+] 20x64 pooling matrix is NOT 2-disjunct: patient 0 masked by positive pair (2,51); patient 0 masked by positive pair (3,51); patient 0 masked by positive pair (44,51)
- **Cycle 60** (`eng-15` on `BoxD`, tool=`python_stdlib`, valid=`False`, score=`None`): Script runtime error: SyntaxError: unterminated triple-quoted string literal (detected at line 363) (^)
- **Cycle 59** (`eng-04` on `BoxB`, tool=`numpy`, valid=`False`, score=`9999.0`): [FRESH_RESTART] Test row 0 is not a 0/1 list of length N=64
- **Cycle 58** (`eng-18` on `BoxE`, tool=`ortools_cpsat+numpy`, valid=`True`, score=`64.0`): [DUPLICATE_WITNESS sha=45a56283] Exact 2-disjunct clinical pooling matrix: 64 assays screen 64 patients in 1 round (0.0% reagent reduction, 0 false masks)
- **Cycle 57** (`eng-16` on `BoxE`, tool=`numpy`, valid=`False`, score=`8.0`): [min_viol=5+] 8x64 pooling matrix is NOT 2-disjunct: patient 0 masked by positive pair (1,2); patient 0 masked by positive pair (2,3); patient 0 masked by positive pair (3,4)
- **Cycle 56** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`False`, score=`9999.0`): Pooling matrix must have 4..64 test rows (got bad)
- **Cycle 55** (`eng-06` on `BoxB`, tool=`ortools_cpsat+numpy`, valid=`False`, score=`9999.0`): Test row 0 is not a 0/1 list of length N=64
- **Cycle 54** (`eng-06` on `BoxB`, tool=`numpy`, valid=`False`, score=`9999.0`): Test row 0 is not a 0/1 list of length N=64
- **Cycle 53** (`eng-17` on `BoxE`, tool=`python_stdlib`, valid=`False`, score=`9999.0`): Pooling matrix must have 4..64 test rows (got bad)
- **Cycle 52** (`eng-17` on `BoxE`, tool=`numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: IndexError: index 11 is out of bounds for axis 0 with size 8 (~~~~^^^^^)
