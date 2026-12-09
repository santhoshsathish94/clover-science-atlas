---
id: OPEN-BKLC-GF2-32-14
kind: open_standing_problem
arena: covering_and_codes
title: "OPEN [32, 14, d]_2 Binary Linear Code (World Record d=8, Open Upper Bound d=9)"
open_status_source: "codetables.de/BKLC?q=2&n=32&k=14 (bounds: 8-9)"
published_world_best: 8
open_target_bound: 9
sense: max
clover_best_verified: 8
cycles_investigated: 81
investigation_status: TIES_PUBLISHED_WORLD_BEST
best_witness_file: "open_problems/witnesses/OPEN-BKLC-GF2-32-14_7f78baa6ff.json"
updated_utc: "2026-12-09T13:36:34Z"
---

# OPEN [32, 14, d]_2 Binary Linear Code (World Record d=8, Open Upper Bound d=9)

- **Canonical Open-Status Source:** `codetables.de/BKLC?q=2&n=32&k=14 (bounds: 8-9)`
- **Published Best-Known Bound:** `8` | **Open Unsolved Target:** `9` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`8`** (`ties the best-known value d=8; whether d=9 is possible remains open`)
- **Total Solver Cycles Investigated:** `81` | **Verified Witness:** [`open_problems/witnesses/OPEN-BKLC-GF2-32-14_7f78baa6ff.json`](../../open_problems/witnesses/OPEN-BKLC-GF2-32-14_7f78baa6ff.json) (`sha256:7f78baa6ffa4`)

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 81** (`eng-16` on `BoxE`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=bfd60462] Exact d_min=7 across all 16383 nonzero codewords (14 words stuck at weight 7: wt=7 from XOR(rows [0, 1, 3, 8]) supported on cols [0, 2, 3, 6, 11, 14, 28]; wt=7 from XO
- **Cycle 80** (`eng-05` on `BoxB`, tool=`numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=b253ea6f] Exact d_min=7 across all 16383 nonzero codewords (11 words stuck at weight 7: wt=7 from XOR(rows [0, 5, 6, 8, 9]) supported on cols [1, 7, 8, 12, 13, 22, 30]; wt=7 fro
- **Cycle 79** (`eng-07` on `BoxB`, tool=`numpy`, valid=`True`, score=`6.0`): [FRESH_RESTART] Exact d_min=6 across all 16383 nonzero codewords (4 words stuck at weight 6: wt=6 from XOR(rows [0, 1, 4, 7, 8, 9, 10]) supported on cols [6, 10, 12, 17, 28, 30]; wt=6 from XOR(rows [3
- **Cycle 78** (`eng-07` on `BoxB`, tool=`numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=5a6557ef] Exact d_min=7 across all 16383 nonzero codewords (15 words stuck at weight 7: wt=7 from XOR(rows [0, 3, 4, 5]) supported on cols [1, 2, 9, 10, 11, 15, 27]; wt=7 from X
- **Cycle 77** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=b253ea6f] Exact d_min=7 across all 16383 nonzero codewords (11 words stuck at weight 7: wt=7 from XOR(rows [0, 5, 6, 8, 9]) supported on cols [1, 7, 8, 12, 13, 22, 30]; wt=7 fro
- **Cycle 76** (`eng-08` on `BoxC`, tool=`g++_native+numpy`, valid=`True`, score=`8.0`): Exact d_min=8 across all 16383 nonzero codewords (236 words stuck at weight 8: wt=8 from XOR(rows [6]) supported on cols [3, 7, 11, 15, 19, 23, 27, 31]; wt=8 from XOR(rows [1, 6]) supported on cols [1
- **Cycle 75** (`eng-18` on `BoxE`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=b253ea6f] Exact d_min=7 across all 16383 nonzero codewords (11 words stuck at weight 7: wt=7 from XOR(rows [0, 5, 6, 8, 9]) supported on cols [1, 7, 8, 12, 13, 22, 30]; wt=7 fro
- **Cycle 74** (`eng-04` on `BoxB`, tool=`scipy+numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=5a6557ef] Exact d_min=7 across all 16383 nonzero codewords (15 words stuck at weight 7: wt=7 from XOR(rows [0, 3, 4, 5]) supported on cols [1, 2, 9, 10, 11, 15, 27]; wt=7 from X
- **Cycle 73** (`eng-04` on `BoxB`, tool=`numpy`, valid=`False`, score=`None`): CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly!
- **Cycle 72** (`eng-06` on `BoxB`, tool=`g++_native+numpy`, valid=`False`, score=`None`): Script runtime error: Compilation failed! (|                           c1)
- **Cycle 71** (`eng-04` on `BoxB`, tool=`numpy`, valid=`True`, score=`7.0`): [FRESH_RESTART] Exact d_min=7 across all 16383 nonzero codewords (19 words stuck at weight 7: wt=7 from XOR(rows [1, 2, 3, 4, 5, 6, 8, 9]) supported on cols [5, 19, 20, 21, 26, 29, 31]; wt=7 from XOR(
- **Cycle 70** (`eng-04` on `BoxB`, tool=`numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: ValueError: could not broadcast input array from shape (13,31) into shape (14,31) (~~~^^^^^^^^)
