---
id: OPEN-BKLC-GF2-36-11
kind: open_standing_problem
arena: covering_and_codes
title: "OPEN [36, 11, d]_2 Binary Linear Code (World Record d=12, Open Upper Bound d=13)"
open_status_source: "codetables.de/BKLC?q=2&n=36&k=11 (bounds: 12-13)"
published_world_best: 12
open_target_bound: 13
sense: max
clover_best_verified: 11
cycles_investigated: 80
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: "open_problems/witnesses/OPEN-BKLC-GF2-36-11_e06e47251c.json"
updated_utc: "2026-12-09T13:47:34Z"
---

# OPEN [36, 11, d]_2 Binary Linear Code (World Record d=12, Open Upper Bound d=13)

- **Canonical Open-Status Source:** `codetables.de/BKLC?q=2&n=36&k=11 (bounds: 12-13)`
- **Published Best-Known Bound:** `12` | **Open Unsolved Target:** `13` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`11` (valid suboptimal attempt vs published best-known `12`; whether `13` exists is open)**
- **Total Solver Cycles Investigated:** `80` | **Verified Witness:** [`open_problems/witnesses/OPEN-BKLC-GF2-36-11_e06e47251c.json`](../../open_problems/witnesses/OPEN-BKLC-GF2-36-11_e06e47251c.json) (`sha256:e06e47251c06`)

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 80** (`eng-17` on `BoxE`, tool=`numpy`, valid=`False`, score=`None`): CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly!
- **Cycle 79** (`eng-03` on `BoxA`, tool=`g++_native+numpy`, valid=`True`, score=`11.0`): [DUPLICATE_WITNESS sha=18b412d3] Exact d_min=11 across all 2047 nonzero codewords (26 words stuck at weight 11: wt=11 from XOR(rows [1, 4, 5, 6]) supported on cols [0, 6, 11, 12, 14, 16, 19, 21, 27, 2
- **Cycle 78** (`eng-13` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`0.0`): Rank-deficient over GF(2): rank=6 < k=11 (linearly dependent generator rows)
- **Cycle 77** (`eng-01` on `BoxA`, tool=`g++_native+numpy`, valid=`False`, score=`None`): Script runtime error: TypeError: only 0-dimensional arrays can be converted to Python scalars (^^^^^^)
- **Cycle 76** (`eng-13` on `BoxD`, tool=`g++_native+numpy`, valid=`True`, score=`11.0`): [FRESH_RESTART] Exact d_min=11 across all 2047 nonzero codewords (18 words stuck at weight 11: wt=11 from XOR(rows [1, 3]) supported on cols [1, 3, 11, 17, 21, 22, 23, 25, 27, 29, 30]; wt=11 from XOR(
- **Cycle 75** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`11.0`): Exact d_min=11 across all 2047 nonzero codewords (26 words stuck at weight 11: wt=11 from XOR(rows [1, 4, 5, 6]) supported on cols [0, 6, 11, 12, 14, 16, 19, 21, 27, 28, 31]; wt=11 from XOR(rows [2, 3
- **Cycle 74** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`False`, score=`None`): Script runtime error: NameError: name 'G' is not defined (^)
- **Cycle 73** (`eng-15` on `BoxD`, tool=`numpy`, valid=`True`, score=`10.0`): [DUPLICATE_WITNESS sha=28f0fa9e] Exact d_min=10 across all 2047 nonzero codewords (7 words stuck at weight 10: wt=10 from XOR(rows [1, 3, 4, 5, 7]) supported on cols [6, 9, 10, 12, 16, 18, 22, 24, 26,
- **Cycle 72** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`11.0`): [FRESH_RESTART] Exact d_min=11 across all 2047 nonzero codewords (17 words stuck at weight 11: wt=11 from XOR(rows [1, 2, 3, 5, 6]) supported on cols [2, 4, 8, 11, 13, 18, 19, 21, 24, 33, 34]; wt=11 f
- **Cycle 71** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`10.0`): [DUPLICATE_WITNESS sha=e27f3924] Exact d_min=10 across all 2047 nonzero codewords (8 words stuck at weight 10: wt=10 from XOR(rows [2, 5, 6, 9]) supported on cols [2, 14, 15, 20, 25, 26, 27, 30, 32, 3
- **Cycle 70** (`eng-07` on `BoxB`, tool=`numpy`, valid=`True`, score=`10.0`): [FRESH_RESTART] Exact d_min=10 across all 2047 nonzero codewords (7 words stuck at weight 10: wt=10 from XOR(rows [0, 1, 3, 5]) supported on cols [4, 8, 13, 19, 20, 23, 25, 30, 32, 34]; wt=10 from XOR
- **Cycle 69** (`eng-07` on `BoxB`, tool=`numpy`, valid=`False`, score=`None`): Script runtime error: IndexError: index 11 is out of bounds for axis 0 with size 11 (~^^^^^^)
