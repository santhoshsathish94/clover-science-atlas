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
cycles_investigated: 76
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: ""
updated_utc: "2026-12-09T13:16:26Z"
---

# OPEN <3x3x4> Exact Matrix Multiplication over Z/Q (Smirnov Record R=29, Open <=28)

- **Canonical Open-Status Source:** `fmm.univ-lille.fr/#3x3x4 (best known: 29, open <=28)`
- **Published Best-Known Bound:** `29` | **Open Unsolved Target:** `28` (`min`)
- **Clover Best Dual-Verified Result So Far:** **`none_yet`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `76`

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 76** (`eng-16` on `BoxE`, tool=`numpy`, valid=`False`, score=`None`): Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail: 
- **Cycle 75** (`eng-18` on `BoxE`, tool=`numpy`, valid=`False`, score=`None`): Script runtime error: ValueError: operands could not be broadcast together with shapes (9,4) (3,3,4) (~~~~~~~~~~~~~~^~~~~~~~)
- **Cycle 74** (`eng-10` on `BoxC`, tool=`numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: ValueError: operands could not be broadcast together with shapes (3,3,4) (9,4) (3,3,4) (R += np.outer(np.outer(U[r], V[r]), W[r]))
- **Cycle 73** (`eng-13` on `BoxD`, tool=`scipy+numpy`, valid=`False`, score=`9999.0`): [FRESH_RESTART] factors must be a non-empty list of {'U','V','W'} rank-1 terms
- **Cycle 72** (`eng-12` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: FileNotFoundError: [Errno 2] No such file or directory: 'problem.json' (^^^^^^^^^^^^^^^^^^^^)
- **Cycle 71** (`eng-13` on `BoxD`, tool=`ortools_cpsat+g++_native+numpy`, valid=`False`, score=`9999.0`): factors must be a non-empty list of {'U','V','W'} rank-1 terms
- **Cycle 70** (`eng-17` on `BoxE`, tool=`g++_native`, valid=`False`, score=`None`): Script runtime error: AssertionError: Verification failed at (0,0,0): got 0 (^^^^^^^^)
- **Cycle 69** (`eng-12` on `BoxD`, tool=`ortools_cpsat+g++_native+numpy`, valid=`False`, score=`None`): Script runtime error: FileNotFoundError: [Errno 2] No such file or directory: 'target_tensor.json' (^^^^^^^^^^^^^^^^^^^^^^^^^^)
- **Cycle 68** (`eng-17` on `BoxE`, tool=`g++_native+numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: ValueError: operand has more dimensions than subscripts given in einstein sum, but no '...' ellipsis provided to broadcast the extra dimensions. (^^^^^^^^^^^^^^^^
- **Cycle 67** (`eng-13` on `BoxD`, tool=`numpy`, valid=`False`, score=`None`): Script runtime error: ValueError: operands could not be broadcast together with shapes (3,3,4) (9,4) (3,3,4) (recon += np.outer(np.outer(U, V), W))
- **Cycle 66** (`eng-17` on `BoxE`, tool=`scipy+numpy`, valid=`False`, score=`9999.0`): Term 0 parse/shape error: list index out of range
- **Cycle 65** (`eng-13` on `BoxD`, tool=`scipy+g++_native+numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: ValueError: operands could not be broadcast together with shapes (3,3,4) (9,4) (3,3,4) (reconstructed += np.outer(np.outer(U[r], V[r]), W[r]))
