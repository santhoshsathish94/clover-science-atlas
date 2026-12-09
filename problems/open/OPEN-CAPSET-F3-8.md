---
id: OPEN-CAPSET-F3-8
kind: open_standing_problem
arena: extremal_combinatorics
title: "OPEN Cap-Set in F_3^8 (Romera-Paredes Nature 2023 FunSearch World Record = 512; Open >= 513)"
open_status_source: "https://oeis.org/A090245 & Nature doi:10.1038/s41586-023-06924-6 (d=8 best known: 512)"
published_world_best: 512
open_target_bound: 513
sense: max
clover_best_verified: none_yet
cycles_investigated: 3
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: ""
updated_utc: "2026-12-09T13:08:05Z"
---

# OPEN Cap-Set in F_3^8 (Romera-Paredes Nature 2023 FunSearch World Record = 512; Open >= 513)

- **Canonical Open-Status Source:** `https://oeis.org/A090245 & Nature doi:10.1038/s41586-023-06924-6 (d=8 best known: 512)`
- **Published Best-Known Bound:** `512` | **Open Unsolved Target:** `513` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`none_yet`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `3`

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 3** (`eng-16` on `BoxE`, tool=`numpy`, valid=`False`, score=`0.0`): vectors must be a non-empty list of points in {0,1,2}^d
- **Cycle 2** (`eng-16` on `BoxE`, tool=`g++_native`, valid=`False`, score=`1641.0`): Invalid cap-set (1641 unique pts in F_3^8): 3-term line x+y+z=0 mod 3 found at [((0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 1, 1), (0, 0, 0, 0, 0, 0, 2, 2)), ((0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 
- **Cycle 1** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`0.0`): vectors must be a non-empty list of points in {0,1,2}^d
