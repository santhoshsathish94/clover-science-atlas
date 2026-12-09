---
id: OPEN-RAMSEY-R3-10-N40
kind: open_standing_problem
arena: extremal_combinatorics
title: "OPEN Classical Ramsey R(3,10) >= 41: Construct 40-Vertex Graph with Zero K_3 and Zero I_10"
open_status_source: "Radziszowski Survey: 40 <= R(3,10) <= 42 (39-vertex witness known; n=40 OPEN!)"
published_world_best: 39
open_target_bound: 40
sense: max
clover_best_verified: none_yet
cycles_investigated: 130
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: ""
updated_utc: "2026-12-09T13:08:05Z"
---

# OPEN Classical Ramsey R(3,10) >= 41: Construct 40-Vertex Graph with Zero K_3 and Zero I_10

- **Canonical Open-Status Source:** `Radziszowski Survey: 40 <= R(3,10) <= 42 (39-vertex witness known; n=40 OPEN!)`
- **Published Best-Known Bound:** `39` | **Open Unsolved Target:** `40` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`none_yet`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `130`

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 130** (`eng-19` on `BoxE`, tool=`g++_native+numpy`, valid=`False`, score=`None`): Script runtime error: subprocess.CalledProcessError: Command '['g++', '-O3', '-std=c++17', '-o', 'solver', '/dev/stdin']' returned non-zero exit status 1. (raise CalledProcessError(retcode, process.ar
- **Cycle 129** (`eng-15` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`-150.0`): [FRESH_RESTART] [min_viol=150] Graph on n=40 has 150+ I_10 indep-sets (e.g. [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [0, 1, 2, 3, 4, 5, 6, 7, 8, 10]])
- **Cycle 128** (`eng-14` on `BoxD`, tool=`ortools_cpsat+numpy`, valid=`False`, score=`0.0`): [FRESH_RESTART] Adjacency matrix must have EXACTLY n=40 vertices (got bad)
- **Cycle 127** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`None`): CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly!
- **Cycle 126** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`None`): CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly!
- **Cycle 125** (`eng-05` on `BoxB`, tool=`numpy`, valid=`False`, score=`0.0`): Adjacency matrix must have EXACTLY n=40 vertices (got bad)
- **Cycle 124** (`eng-17` on `BoxE`, tool=`numpy`, valid=`False`, score=`0.0`): [FRESH_RESTART] Adjacency matrix must have EXACTLY n=40 vertices (got bad)
- **Cycle 123** (`eng-14` on `BoxD`, tool=`numpy`, valid=`False`, score=`-150.0`): [FRESH_RESTART] [min_viol=150] Graph on n=40 has 150+ I_10 indep-sets (e.g. [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [0, 1, 2, 3, 4, 5, 6, 7, 8, 10]])
- **Cycle 122** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`0.0`): Adjacency matrix must have EXACTLY n=40 vertices (got bad)
- **Cycle 121** (`eng-14` on `BoxD`, tool=`numpy`, valid=`False`, score=`None`): CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly!
- **Cycle 120** (`eng-18` on `BoxE`, tool=`numpy`, valid=`False`, score=`None`): CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly!
- **Cycle 119** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`None`): CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly!
