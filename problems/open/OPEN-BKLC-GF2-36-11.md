---
id: OPEN-BKLC-GF2-36-11
kind: open_standing_problem
arena: covering_and_codes
title: "OPEN [36, 11, d]_2 Binary Linear Code (World Record d=12, Open Upper Bound d=13)"
open_status_source: "codetables.de/BKLC?q=2&n=36&k=11 (bounds: 12-13)"
published_world_best: 12
open_target_bound: 13
sense: max
clover_best_verified: 10
cycles_investigated: 51
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: "open_problems/witnesses/OPEN-BKLC-GF2-36-11_ff88895e80.json"
updated_utc: "2026-12-09T13:05:01Z"
---

# OPEN [36, 11, d]_2 Binary Linear Code (World Record d=12, Open Upper Bound d=13)

- **Canonical Open-Status Source:** `codetables.de/BKLC?q=2&n=36&k=11 (bounds: 12-13)`
- **Published Best-Known Bound:** `12` | **Open Unsolved Target:** `13` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`10`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `51` | **Verified Witness:** [`open_problems/witnesses/OPEN-BKLC-GF2-36-11_ff88895e80.json`](../../open_problems/witnesses/OPEN-BKLC-GF2-36-11_ff88895e80.json) (`sha256:ff88895e8000`)

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 51** (`eng-08` on `BoxC`, tool=`g++_native+numpy`, valid=`True`, score=`10.0`): [DUPLICATE_WITNESS sha=30ff0ae6] Exact d_min=10 across all 2047 nonzero codewords (7 words stuck at weight 10: wt=10 from XOR(rows [0, 1, 5, 7]) supported on cols [4, 5, 7, 8, 15, 19, 26, 29, 31, 35];
- **Cycle 50** (`eng-13` on `BoxD`, tool=`g++_native+numpy`, valid=`True`, score=`2.0`): Exact d_min=2 across all 2047 nonzero codewords (25 words stuck at weight 2: wt=2 from XOR(rows [0, 2]) supported on cols [0, 2]; wt=2 from XOR(rows [1, 3]) supported on cols [1, 3]; wt=2 from XOR(row
- **Cycle 49** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`False`, score=`None`): Script runtime error: IndexError: index 11 is out of bounds for axis 0 with size 11 (~^^^^^^^^^^)
- **Cycle 48** (`eng-04` on `BoxB`, tool=`numpy`, valid=`True`, score=`10.0`): Exact d_min=10 across all 2047 nonzero codewords (9 words stuck at weight 10: wt=10 from XOR(rows [2, 4]) supported on cols [3, 5, 10, 16, 17, 18, 25, 28, 29, 35]; wt=10 from XOR(rows [2, 3, 5, 8, 9])
- **Cycle 47** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: IndexError: index 25 is out of bounds for axis 1 with size 11 (~~^^^^^^^^^^^^^^)
- **Cycle 46** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`10.0`): [DUPLICATE_WITNESS sha=ff88895e] Exact d_min=10 across all 2047 nonzero codewords (11 words stuck at weight 10: wt=10 from XOR(rows [0, 2, 3, 4, 7]) supported on cols [3, 6, 7, 12, 16, 25, 27, 28, 32,
- **Cycle 45** (`eng-18` on `BoxE`, tool=`numpy`, valid=`True`, score=`10.0`): [DUPLICATE_WITNESS sha=ff88895e] Exact d_min=10 across all 2047 nonzero codewords (11 words stuck at weight 10: wt=10 from XOR(rows [0, 2, 3, 4, 7]) supported on cols [3, 6, 7, 12, 16, 25, 27, 28, 32,
- **Cycle 44** (`eng-18` on `BoxE`, tool=`ortools_cpsat+g++_native+numpy`, valid=`True`, score=`6.0`): [FRESH_RESTART] Exact d_min=6 across all 2047 nonzero codewords (1 words stuck at weight 6: wt=6 from XOR(rows [4, 7, 10]) supported on cols [0, 7, 10, 13, 23, 31])
- **Cycle 43** (`eng-11` on `BoxC`, tool=`g++_native+numpy`, valid=`True`, score=`10.0`): [FRESH_RESTART] Exact d_min=10 across all 2047 nonzero codewords (20 words stuck at weight 10: wt=10 from XOR(rows [1, 2, 3, 4, 7]) supported on cols [5, 6, 9, 10, 13, 17, 19, 26, 27, 34]; wt=10 from 
- **Cycle 42** (`eng-16` on `BoxE`, tool=`numpy`, valid=`True`, score=`10.0`): [DUPLICATE_WITNESS sha=28f0fa9e] Exact d_min=10 across all 2047 nonzero codewords (7 words stuck at weight 10: wt=10 from XOR(rows [1, 3, 4, 5, 7]) supported on cols [6, 9, 10, 12, 16, 18, 22, 24, 26,
- **Cycle 41** (`eng-15` on `BoxD`, tool=`g++_native+numpy`, valid=`True`, score=`10.0`): [DUPLICATE_WITNESS sha=28f0fa9e] Exact d_min=10 across all 2047 nonzero codewords (7 words stuck at weight 10: wt=10 from XOR(rows [1, 3, 4, 5, 7]) supported on cols [6, 9, 10, 12, 16, 18, 22, 24, 26,
- **Cycle 40** (`eng-14` on `BoxD`, tool=`numpy`, valid=`True`, score=`10.0`): [DUPLICATE_WITNESS sha=e27f3924] Exact d_min=10 across all 2047 nonzero codewords (8 words stuck at weight 10: wt=10 from XOR(rows [2, 5, 6, 9]) supported on cols [2, 14, 15, 20, 25, 26, 27, 30, 32, 3
