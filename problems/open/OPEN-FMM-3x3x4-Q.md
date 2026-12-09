---
id: OPEN-FMM-3x3x4-Q
kind: open_standing_problem
arena: matrix_mult_schemes
title: "OPEN <3x3x4> Exact Matrix Multiplication over Z/Q (Smirnov Record R=29, Open <=28)"
open_status_source: "fmm.univ-lille.fr/#3x3x4 (best known: 29, open <=28)"
published_world_best: 29
open_target_bound: 28
sense: min
clover_best_verified: none_yet
cycles_investigated: 62
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: ""
updated_utc: "2026-12-09T13:05:01Z"
---

# OPEN <3x3x4> Exact Matrix Multiplication over Z/Q (Smirnov Record R=29, Open <=28)

- **Canonical Open-Status Source:** `fmm.univ-lille.fr/#3x3x4 (best known: 29, open <=28)`
- **Published Best-Known Bound:** `29` | **Open Unsolved Target:** `28` (`min`)
- **Clover Best Dual-Verified Result So Far:** **`none_yet`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `62`

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 62** (`eng-16` on `BoxE`, tool=`scipy+numpy`, valid=`False`, score=`9999.0`): factors must be a non-empty list of {'U','V','W'} rank-1 terms
- **Cycle 61** (`eng-18` on `BoxE`, tool=`sympy+numpy`, valid=`False`, score=`9999.0`): Term 0 parse/shape error: Invalid literal for Fraction: '/'
- **Cycle 60** (`eng-18` on `BoxE`, tool=`python_stdlib`, valid=`False`, score=`None`): Script runtime error: FileNotFoundError: [Errno 2] No such file or directory: 'problem.json' (^^^^^^^^^^^^^^^^^^^^)
- **Cycle 59** (`eng-12` on `BoxD`, tool=`numpy`, valid=`False`, score=`None`): Script runtime error: ValueError: could not convert string to float: '67/274' (^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^)
- **Cycle 58** (`eng-08` on `BoxC`, tool=`python_stdlib`, valid=`False`, score=`None`): Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail: 
- **Cycle 57** (`eng-17` on `BoxE`, tool=`python_stdlib`, valid=`False`, score=`None`): Script runtime error: SyntaxError: invalid syntax (^)
- **Cycle 56** (`eng-17` on `BoxE`, tool=`scipy+numpy`, valid=`False`, score=`None`): Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail: 
- **Cycle 55** (`eng-17` on `BoxE`, tool=`numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: IndexError: index 9 is out of bounds for axis 0 with size 9 (~^^^^^^^^^)
- **Cycle 54** (`eng-09` on `BoxC`, tool=`scipy+numpy`, valid=`False`, score=`29.0`): Rank-29 attempt violated 1296/1296 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=35797893452798338934332567717668459733704783822836465056159666960404297527512328200305112720218477524609
- **Cycle 53** (`eng-12` on `BoxD`, tool=`numpy`, valid=`False`, score=`None`): Script runtime error: SyntaxError: invalid character '—' (U+2014) (^)
- **Cycle 52** (`eng-12` on `BoxD`, tool=`numpy`, valid=`False`, score=`29.0`): Rank-29 attempt violated 1296/1296 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=35797893452798338934332567717668459733704783822836465056159666960404297527512328200305112720218477524609
- **Cycle 51** (`eng-13` on `BoxD`, tool=`numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: ValueError: operands could not be broadcast together with shapes (144,144) (28,28) (~~~~~~~~~~^~~~~~~~~~~~~~~~~~~~~~~~~~)
