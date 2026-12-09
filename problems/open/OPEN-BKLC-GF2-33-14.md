---
id: OPEN-BKLC-GF2-33-14
kind: open_standing_problem
arena: covering_and_codes
title: "OPEN [33, 14, d]_2 Binary Linear Code (World Record d=9, Open Upper Bound d=10)"
open_status_source: "codetables.de/BKLC?q=2&n=33&k=14 (bounds: 9-10)"
published_world_best: 9
open_target_bound: 10
sense: max
clover_best_verified: 8
cycles_investigated: 55
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: "open_problems/witnesses/OPEN-BKLC-GF2-33-14_12fc2fb0b1.json"
updated_utc: "2026-12-09T13:11:09Z"
---

# OPEN [33, 14, d]_2 Binary Linear Code (World Record d=9, Open Upper Bound d=10)

- **Canonical Open-Status Source:** `codetables.de/BKLC?q=2&n=33&k=14 (bounds: 9-10)`
- **Published Best-Known Bound:** `9` | **Open Unsolved Target:** `10` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`8`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `55` | **Verified Witness:** [`open_problems/witnesses/OPEN-BKLC-GF2-33-14_12fc2fb0b1.json`](../../open_problems/witnesses/OPEN-BKLC-GF2-33-14_12fc2fb0b1.json) (`sha256:12fc2fb0b1e2`)

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 55** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`1.0`): [FRESH_RESTART] Exact d_min=1 across all 16383 nonzero codewords (14 words stuck at weight 1: wt=1 from XOR(rows [0]) supported on cols [0]; wt=1 from XOR(rows [1]) supported on cols [1]; wt=1 from XO
- **Cycle 54** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`8.0`): [DUPLICATE_WITNESS sha=12fc2fb0] Exact d_min=8 across all 16383 nonzero codewords (32 words stuck at weight 8: wt=8 from XOR(rows [1, 2, 4, 6, 7, 8]) supported on cols [1, 2, 4, 5, 19, 21, 23, 25]; wt
- **Cycle 53** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): Exact d_min=7 across all 16383 nonzero codewords (7 words stuck at weight 7: wt=7 from XOR(rows [0, 1, 2, 3, 6]) supported on cols [8, 14, 17, 20, 23, 29, 31]; wt=7 from XOR(rows [0, 1, 2, 3, 12]) sup
- **Cycle 52** (`eng-13` on `BoxD`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): Exact d_min=7 across all 16383 nonzero codewords (10 words stuck at weight 7: wt=7 from XOR(rows [3, 5, 6, 7, 8, 9]) supported on cols [1, 10, 11, 12, 17, 27, 30]; wt=7 from XOR(rows [1, 2, 3, 4, 8, 1
- **Cycle 51** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): [FRESH_RESTART] Exact d_min=7 across all 16383 nonzero codewords (14 words stuck at weight 7: wt=7 from XOR(rows [1, 2, 3, 5, 6, 11]) supported on cols [4, 5, 9, 11, 14, 23, 31]; wt=7 from XOR(rows [3
- **Cycle 50** (`eng-04` on `BoxB`, tool=`numpy`, valid=`False`, score=`None`): CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly!
- **Cycle 49** (`eng-05` on `BoxB`, tool=`numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=f90ed5f3] Exact d_min=7 across all 16383 nonzero codewords (6 words stuck at weight 7: wt=7 from XOR(rows [9]) supported on cols [9, 16, 17, 19, 27, 30, 32]; wt=7 from XOR(rows 
- **Cycle 48** (`eng-05` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=f90ed5f3] Exact d_min=7 across all 16383 nonzero codewords (6 words stuck at weight 7: wt=7 from XOR(rows [9]) supported on cols [9, 16, 17, 19, 27, 30, 32]; wt=7 from XOR(rows 
- **Cycle 47** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`8.0`): Exact d_min=8 across all 16383 nonzero codewords (32 words stuck at weight 8: wt=8 from XOR(rows [1, 2, 4, 6, 7, 8]) supported on cols [1, 2, 4, 5, 19, 21, 23, 25]; wt=8 from XOR(rows [3, 5, 8, 9]) su
- **Cycle 46** (`eng-18` on `BoxE`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=bc68d955] Exact d_min=7 across all 16383 nonzero codewords (11 words stuck at weight 7: wt=7 from XOR(rows [0, 5, 6]) supported on cols [5, 6, 9, 10, 11, 21, 32]; wt=7 from XOR(
- **Cycle 45** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`6.0`): [DUPLICATE_WITNESS sha=d1d53b3b] Exact d_min=6 across all 16383 nonzero codewords (2 words stuck at weight 6: wt=6 from XOR(rows [5, 10, 12]) supported on cols [4, 10, 12, 25, 26, 30]; wt=6 from XOR(r
- **Cycle 44** (`eng-16` on `BoxE`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=19e933e9] Exact d_min=7 across all 16383 nonzero codewords (8 words stuck at weight 7: wt=7 from XOR(rows [4, 6]) supported on cols [4, 6, 17, 19, 21, 24, 31]; wt=7 from XOR(row
