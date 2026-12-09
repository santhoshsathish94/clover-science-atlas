---
id: OPEN-BKLC-GF2-32-14
kind: open_standing_problem
arena: covering_and_codes
title: "OPEN [32, 14, d]_2 Binary Linear Code (World Record d=8, Open Upper Bound d=9)"
open_status_source: "codetables.de/BKLC?q=2&n=32&k=14 (bounds: 8-9)"
published_world_best: 8
open_target_bound: 9
sense: max
clover_best_verified: 7
cycles_investigated: 55
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: "open_problems/witnesses/OPEN-BKLC-GF2-32-14_b253ea6f47.json"
updated_utc: "2026-12-09T13:05:01Z"
---

# OPEN [32, 14, d]_2 Binary Linear Code (World Record d=8, Open Upper Bound d=9)

- **Canonical Open-Status Source:** `codetables.de/BKLC?q=2&n=32&k=14 (bounds: 8-9)`
- **Published Best-Known Bound:** `8` | **Open Unsolved Target:** `9` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`7`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `55` | **Verified Witness:** [`open_problems/witnesses/OPEN-BKLC-GF2-32-14_b253ea6f47.json`](../../open_problems/witnesses/OPEN-BKLC-GF2-32-14_b253ea6f47.json) (`sha256:b253ea6f4713`)

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 55** (`eng-09` on `BoxC`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=bfd60462] Exact d_min=7 across all 16383 nonzero codewords (14 words stuck at weight 7: wt=7 from XOR(rows [0, 1, 3, 8]) supported on cols [0, 2, 3, 6, 11, 14, 28]; wt=7 from XO
- **Cycle 54** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`False`, score=`None`): Script runtime error: TypeError: only integer scalar arrays can be converted to a scalar index (^^^^^^)
- **Cycle 53** (`eng-05` on `BoxB`, tool=`g++_native+numpy`, valid=`False`, score=`0.0`): [FRESH_RESTART] Generator matrix must have shape (14, 32) with k<=20; got len=10
- **Cycle 52** (`eng-16` on `BoxE`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): Exact d_min=7 across all 16383 nonzero codewords (14 words stuck at weight 7: wt=7 from XOR(rows [0, 1, 3, 8]) supported on cols [0, 2, 3, 6, 11, 14, 28]; wt=7 from XOR(rows [1, 2, 3, 6, 8, 9, 10]) su
- **Cycle 51** (`eng-07` on `BoxB`, tool=`g++_native`, valid=`True`, score=`6.0`): [DUPLICATE_WITNESS sha=6fdbf46e] Exact d_min=6 across all 16383 nonzero codewords (2 words stuck at weight 6: wt=6 from XOR(rows [1, 3, 4, 5, 6, 9, 10, 11, 12, 13]) supported on cols [1, 2, 9, 10, 15,
- **Cycle 50** (`eng-17` on `BoxE`, tool=`g++_native+numpy`, valid=`False`, score=`None`): Script runtime error: numpy._core._exceptions._UFuncOutputCastingError: Cannot cast ufunc 'bitwise_xor' output from dtype('int64') to dtype('uint8') with casting rule 'same_kind' (xor_row ^= G[i])
- **Cycle 49** (`eng-09` on `BoxC`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=b253ea6f] Exact d_min=7 across all 16383 nonzero codewords (11 words stuck at weight 7: wt=7 from XOR(rows [0, 5, 6, 8, 9]) supported on cols [1, 7, 8, 12, 13, 22, 30]; wt=7 fro
- **Cycle 48** (`eng-13` on `BoxD`, tool=`g++_native+numpy`, valid=`True`, score=`6.0`): [DUPLICATE_WITNESS sha=1fe4e357] Exact d_min=6 across all 16383 nonzero codewords (3 words stuck at weight 6: wt=6 from XOR(rows [0]) supported on cols [0, 15, 19, 22, 27, 28]; wt=6 from XOR(rows [1, 
- **Cycle 47** (`eng-16` on `BoxE`, tool=`g++_native+numpy`, valid=`True`, score=`6.0`): [DUPLICATE_WITNESS sha=1fe4e357] Exact d_min=6 across all 16383 nonzero codewords (3 words stuck at weight 6: wt=6 from XOR(rows [0]) supported on cols [0, 15, 19, 22, 27, 28]; wt=6 from XOR(rows [1, 
- **Cycle 46** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`1.0`): [DUPLICATE_WITNESS sha=ec67f6aa] Exact d_min=1 across all 16383 nonzero codewords (14 words stuck at weight 1: wt=1 from XOR(rows [0]) supported on cols [0]; wt=1 from XOR(rows [1]) supported on cols 
- **Cycle 45** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`6.0`): Exact d_min=6 across all 16383 nonzero codewords (3 words stuck at weight 6: wt=6 from XOR(rows [0]) supported on cols [0, 15, 19, 22, 27, 28]; wt=6 from XOR(rows [1, 7, 10]) supported on cols [1, 7, 
- **Cycle 44** (`eng-07` on `BoxB`, tool=`g++_native`, valid=`True`, score=`5.0`): [DUPLICATE_WITNESS sha=9d1b57e3] Exact d_min=5 across all 16383 nonzero codewords (3 words stuck at weight 5: wt=5 from XOR(rows [3, 4, 6, 7, 9, 12]) supported on cols [3, 18, 21, 27, 28]; wt=5 from X
