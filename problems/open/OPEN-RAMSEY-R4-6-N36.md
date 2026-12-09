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
cycles_investigated: 134
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: ""
updated_utc: "2026-12-09T13:16:26Z"
---

# OPEN Classical Ramsey R(4,6) >= 37: Construct 36-Vertex Graph with Zero K_4 and Zero I_6

- **Canonical Open-Status Source:** `Radziszowski Survey: 36 <= R(4,6) <= 40 (35-vertex witness known; n=36 OPEN!)`
- **Published Best-Known Bound:** `35` | **Open Unsolved Target:** `36` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`none_yet`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `134`

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 134** (`eng-18` on `BoxE`, tool=`g++_native+numpy`, valid=`False`, score=`-150.0`): [min_viol=150] Graph on n=36 has 150+ I_6 indep-sets (e.g. [[0, 2, 4, 6, 8, 10], [0, 2, 4, 6, 8, 11]])
- **Cycle 133** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`-161.0`): [min_viol=161] Graph on n=36 has 150+ K_4 cliques (e.g. [[0, 3, 11, 14], [0, 3, 15, 17]]) and 11 I_6 indep-sets (e.g. [[0, 1, 6, 10, 13, 20], [0, 1, 12, 16, 22, 32]])
- **Cycle 132** (`eng-18` on `BoxE`, tool=`g++_native+numpy`, valid=`False`, score=`0.0`): Adjacency matrix must have EXACTLY n=36 vertices (got bad)
- **Cycle 131** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`None`): Script runtime error: FileNotFoundError: [Errno 2] No such file or directory: './solver' (raise child_exception_type(errno_num, err_msg, err_filename))
- **Cycle 130** (`eng-15` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`-150.0`): [FRESH_RESTART] [min_viol=150] Graph on n=36 has 150+ I_6 indep-sets (e.g. [[0, 2, 3, 4, 8, 9], [0, 2, 3, 4, 8, 10]])
- **Cycle 129** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`0.0`): Adjacency matrix must have EXACTLY n=36 vertices (got bad)
- **Cycle 128** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`0.0`): Adjacency matrix must have EXACTLY n=36 vertices (got bad)
- **Cycle 127** (`eng-18` on `BoxE`, tool=`g++_native+numpy`, valid=`False`, score=`0.0`): Adjacency matrix must have EXACTLY n=36 vertices (got bad)
- **Cycle 126** (`eng-18` on `BoxE`, tool=`g++_native+numpy`, valid=`False`, score=`0.0`): Adjacency matrix must have EXACTLY n=36 vertices (got bad)
- **Cycle 125** (`eng-14` on `BoxD`, tool=`numpy`, valid=`False`, score=`0.0`): Adjacency matrix must have EXACTLY n=36 vertices (got bad)
- **Cycle 124** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`None`): Script runtime error: TypeError: not enough arguments for format string (^^^^)
- **Cycle 123** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`0.0`): [FRESH_RESTART] Adjacency matrix must have EXACTLY n=36 vertices (got bad)
