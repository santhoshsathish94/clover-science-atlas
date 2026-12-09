---
id: OPEN-CAPSET-F3-8
kind: open_standing_problem
arena: extremal_combinatorics
title: "OPEN Cap-Set in F_3^8 (Romera-Paredes Nature 2023 FunSearch World Record = 512; Open >= 513)"
open_status_source: "https://oeis.org/A090245 & Nature doi:10.1038/s41586-023-06924-6 (d=8 best known: 512)"
published_world_best: 512
open_target_bound: 513
sense: max
clover_best_verified: 256
cycles_investigated: 7
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: ""
updated_utc: "2026-12-09T13:11:09Z"
---

# OPEN Cap-Set in F_3^8 (Romera-Paredes Nature 2023 FunSearch World Record = 512; Open >= 513)

- **Canonical Open-Status Source:** `https://oeis.org/A090245 & Nature doi:10.1038/s41586-023-06924-6 (d=8 best known: 512)`
- **Published Best-Known Bound:** `512` | **Open Unsolved Target:** `513` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`256`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `7`

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 7** (`eng-15` on `BoxD`, tool=`numpy`, valid=`False`, score=`0.0`): vectors must be a non-empty list of points in {0,1,2}^d
- **Cycle 6** (`eng-15` on `BoxD`, tool=`numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: TypeError: Object of type int64 is not JSON serializable (raise TypeError(f'Object of type {o.__class__.__name__} ')
- **Cycle 5** (`eng-14` on `BoxD`, tool=`numpy`, valid=`True`, score=`256.0`): [FRESH_RESTART] Valid cap-set in F_3^8 of size 256 (0 collinear triples)
- **Cycle 4** (`eng-17` on `BoxE`, tool=`numpy`, valid=`False`, score=`None`): CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly!
- **Cycle 3** (`eng-16` on `BoxE`, tool=`numpy`, valid=`False`, score=`0.0`): vectors must be a non-empty list of points in {0,1,2}^d
- **Cycle 2** (`eng-16` on `BoxE`, tool=`g++_native`, valid=`False`, score=`1641.0`): Invalid cap-set (1641 unique pts in F_3^8): 3-term line x+y+z=0 mod 3 found at [((0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 1, 1), (0, 0, 0, 0, 0, 0, 2, 2)), ((0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 
- **Cycle 1** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`0.0`): vectors must be a non-empty list of points in {0,1,2}^d
