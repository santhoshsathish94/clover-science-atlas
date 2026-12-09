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
cycles_investigated: 66
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: "open_problems/witnesses/OPEN-BKLC-GF2-32-14_b253ea6f47.json"
updated_utc: "2026-12-09T13:16:26Z"
---

# OPEN [32, 14, d]_2 Binary Linear Code (World Record d=8, Open Upper Bound d=9)

- **Canonical Open-Status Source:** `codetables.de/BKLC?q=2&n=32&k=14 (bounds: 8-9)`
- **Published Best-Known Bound:** `8` | **Open Unsolved Target:** `9` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`7`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `66` | **Verified Witness:** [`open_problems/witnesses/OPEN-BKLC-GF2-32-14_b253ea6f47.json`](../../open_problems/witnesses/OPEN-BKLC-GF2-32-14_b253ea6f47.json) (`sha256:b253ea6f4713`)

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 66** (`eng-15` on `BoxD`, tool=`g++_native+numpy`, valid=`True`, score=`2.0`): Exact d_min=2 across all 16383 nonzero codewords (42 words stuck at weight 2: wt=2 from XOR(rows [0, 2]) supported on cols [0, 2]; wt=2 from XOR(rows [1, 3]) supported on cols [1, 3]; wt=2 from XOR(ro
- **Cycle 65** (`eng-17` on `BoxE`, tool=`g++_native+numpy`, valid=`False`, score=`None`): Script runtime error: subprocess.CalledProcessError: Command '['g++', '-O3', '-o', 'solver', 'solver.cpp']' returned non-zero exit status 1. (raise CalledProcessError(retcode, process.args,)
- **Cycle 64** (`eng-15` on `BoxD`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=01a188da] Exact d_min=7 across all 16383 nonzero codewords (10 words stuck at weight 7: wt=7 from XOR(rows [1, 7, 8, 9, 10]) supported on cols [0, 13, 14, 26, 27, 28, 29]; wt=7 
- **Cycle 63** (`eng-17` on `BoxE`, tool=`scipy+g++_native+numpy`, valid=`False`, score=`0.0`): Generator matrix must have shape (14, 32) with k<=20; got len=12
- **Cycle 62** (`eng-08` on `BoxC`, tool=`ortools_cpsat+numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=b253ea6f] Exact d_min=7 across all 16383 nonzero codewords (11 words stuck at weight 7: wt=7 from XOR(rows [0, 5, 6, 8, 9]) supported on cols [1, 7, 8, 12, 13, 22, 30]; wt=7 fro
- **Cycle 61** (`eng-18` on `BoxE`, tool=`numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=bfd60462] Exact d_min=7 across all 16383 nonzero codewords (14 words stuck at weight 7: wt=7 from XOR(rows [0, 1, 3, 8]) supported on cols [0, 2, 3, 6, 11, 14, 28]; wt=7 from XO
- **Cycle 60** (`eng-04` on `BoxB`, tool=`numpy`, valid=`False`, score=`0.0`): Generator matrix must have shape (14, 32) with k<=20; got len=non-list
- **Cycle 59** (`eng-07` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): [FRESH_RESTART] Exact d_min=7 across all 16383 nonzero codewords (15 words stuck at weight 7: wt=7 from XOR(rows [1, 3, 4, 6, 8, 9]) supported on cols [4, 9, 10, 16, 17, 21, 24]; wt=7 from XOR(rows [1
- **Cycle 58** (`eng-07` on `BoxB`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=b253ea6f] Exact d_min=7 across all 16383 nonzero codewords (11 words stuck at weight 7: wt=7 from XOR(rows [0, 5, 6, 8, 9]) supported on cols [1, 7, 8, 12, 13, 22, 30]; wt=7 fro
- **Cycle 57** (`eng-07` on `BoxB`, tool=`g++_native`, valid=`True`, score=`5.0`): Exact d_min=5 across all 16383 nonzero codewords (1 words stuck at weight 5: wt=5 from XOR(rows [0, 1, 2, 3, 5, 8, 10]) supported on cols [2, 3, 18, 28, 30])
- **Cycle 56** (`eng-04` on `BoxB`, tool=`g++_native+numpy`, valid=`False`, score=`None`): CPU solver timed out (>22.0s hard wall budget); cap internal search loop at <= 10.0s so witness.json always writes cleanly!
- **Cycle 55** (`eng-09` on `BoxC`, tool=`g++_native+numpy`, valid=`True`, score=`7.0`): [DUPLICATE_WITNESS sha=bfd60462] Exact d_min=7 across all 16383 nonzero codewords (14 words stuck at weight 7: wt=7 from XOR(rows [0, 1, 3, 8]) supported on cols [0, 2, 3, 6, 11, 14, 28]; wt=7 from XO
