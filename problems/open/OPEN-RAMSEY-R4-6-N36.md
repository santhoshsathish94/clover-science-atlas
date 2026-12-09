---
id: OPEN-RAMSEY-R4-6-N36
kind: open_standing_problem
arena: extremal_combinatorics
title: "OPEN Classical Ramsey R(4,6) >= 37: Construct 36-Vertex Graph with Zero K_4 and Zero I_6"
open_status_source: "Radziszowski Survey: 36 <= R(4,6) <= 40 (35-vertex witness known; n=36 OPEN!)"
published_world_best: 35
open_target_bound: 36
sense: max
clover_best_verified: none_yet
cycles_investigated: 120
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: ""
updated_utc: "2026-12-09T13:05:01Z"
---

# OPEN Classical Ramsey R(4,6) >= 37: Construct 36-Vertex Graph with Zero K_4 and Zero I_6

- **Canonical Open-Status Source:** `Radziszowski Survey: 36 <= R(4,6) <= 40 (35-vertex witness known; n=36 OPEN!)`
- **Published Best-Known Bound:** `35` | **Open Unsolved Target:** `36` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`none_yet`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `120`

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 120** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`-150.0`): [FRESH_RESTART] [min_viol=150] Graph on n=36 has 150+ I_6 indep-sets (e.g. [[0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 6]])
- **Cycle 119** (`eng-14` on `BoxD`, tool=`numpy`, valid=`False`, score=`None`): CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly!
- **Cycle 118** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`0.0`): Adjacency matrix must have EXACTLY n=36 vertices (got bad)
- **Cycle 117** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`None`): Script runtime error: FileNotFoundError: [Errno 2] No such file or directory: './solver' (raise child_exception_type(errno_num, err_msg, err_filename))
- **Cycle 116** (`eng-14` on `BoxD`, tool=`numpy`, valid=`False`, score=`-150.0`): [min_viol=150] Graph on n=36 has 150+ I_6 indep-sets (e.g. [[0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 9]])
- **Cycle 115** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`-150.0`): [min_viol=150] Graph on n=36 has 150+ K_4 cliques (e.g. [[0, 1, 4, 27], [0, 1, 24, 27]])
- **Cycle 114** (`eng-15` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`None`): [FRESH_RESTART] CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly!
- **Cycle 113** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`0.0`): Adjacency matrix must have EXACTLY n=36 vertices (got bad)
- **Cycle 112** (`eng-14` on `BoxD`, tool=`numpy`, valid=`False`, score=`-150.0`): [min_viol=150] Graph on n=36 has 150+ I_6 indep-sets (e.g. [[0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 9]])
- **Cycle 111** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`0.0`): Adjacency matrix must have EXACTLY n=36 vertices (got bad)
- **Cycle 110** (`eng-19` on `BoxE`, tool=`numpy`, valid=`False`, score=`0.0`): Adjacency matrix must have EXACTLY n=36 vertices (got bad)
- **Cycle 109** (`eng-09` on `BoxC`, tool=`numpy`, valid=`False`, score=`None`): CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly!
