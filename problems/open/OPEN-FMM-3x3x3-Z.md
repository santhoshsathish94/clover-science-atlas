---
id: OPEN-FMM-3x3x3-Z
kind: open_standing_problem
arena: matrix_mult_schemes
title: "OPEN <3x3x3> Exact Matrix Multiplication over Z/Q (Laderman Record R=23, Lower Bound 19)"
open_status_source: "fmm.univ-lille.fr/#3x3x3 (best known: 23, open <=22)"
published_world_best: 23
open_target_bound: 22
sense: min
clover_best_verified: 27
cycles_investigated: 60
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: "open_problems/witnesses/OPEN-FMM-3x3x3-Z_b7381e0324.json"
updated_utc: "2026-12-09T13:08:05Z"
---

# OPEN <3x3x3> Exact Matrix Multiplication over Z/Q (Laderman Record R=23, Lower Bound 19)

- **Canonical Open-Status Source:** `fmm.univ-lille.fr/#3x3x3 (best known: 23, open <=22)`
- **Published Best-Known Bound:** `23` | **Open Unsolved Target:** `22` (`min`)
- **Clover Best Dual-Verified Result So Far:** **`27`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `60` | **Verified Witness:** [`open_problems/witnesses/OPEN-FMM-3x3x3-Z_b7381e0324.json`](../../open_problems/witnesses/OPEN-FMM-3x3x3-Z_b7381e0324.json) (`sha256:b7381e0324eb`)

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 60** (`eng-05` on `BoxB`, tool=`numpy`, valid=`False`, score=`22.0`): Rank-22 attempt violated 205/729 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,1]=-1 (expected 0); C[0,0] coeff of A[0,0]B[0,2]=1 (expected 0); C[0,0] coeff of A[0,0]B[1,1]=-1 (expected 0)
- **Cycle 59** (`eng-12` on `BoxD`, tool=`scipy+numpy`, valid=`False`, score=`23.0`): Rank-23 attempt violated 729/729 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=3358628500179655013204907200910828316947864173/32829365557188434364212784898711437958609801920 (expected 1
- **Cycle 58** (`eng-12` on `BoxD`, tool=`scipy+numpy`, valid=`False`, score=`16.0`): Rank-16 attempt violated 216/729 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=29/27 (expected 1); C[0,0] coeff of A[0,0]B[1,1]=8/9 (expected 0); C[0,0] coeff of A[0,0]B[2,2]=8/9 (expec
- **Cycle 57** (`eng-18` on `BoxE`, tool=`scipy+numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: ValueError: operands could not be broadcast together with shapes (27,) (81,) (~~^~~~~~~~~~)
- **Cycle 56** (`eng-12` on `BoxD`, tool=`scipy+numpy`, valid=`False`, score=`0.0`): Rank-0 attempt violated 27/729 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=0 (expected 1); C[0,0] coeff of A[0,1]B[1,0]=0 (expected 1); C[0,0] coeff of A[0,2]B[2,0]=0 (expected 1); C[
- **Cycle 55** (`eng-11` on `BoxC`, tool=`scipy+numpy`, valid=`False`, score=`9999.0`): [FRESH_RESTART] factors must be a non-empty list of {'U','V','W'} rank-1 terms
- **Cycle 54** (`eng-12` on `BoxD`, tool=`numpy`, valid=`False`, score=`23.0`): Rank-23 attempt violated 708/729 exact Brent equations over Q/Z: C[0,0] coeff of A[0,0]B[0,0]=3 (expected 1); C[0,0] coeff of A[0,0]B[0,1]=2 (expected 0); C[0,0] coeff of A[0,0]B[0,2]=1 (expected 0); 
- **Cycle 53** (`eng-12` on `BoxD`, tool=`scipy+numpy`, valid=`False`, score=`None`): Script runtime error: ValueError: could not convert string to float: '23/38' (^^^^^^^^^^^^^^)
- **Cycle 52** (`eng-12` on `BoxD`, tool=`numpy`, valid=`True`, score=`27.0`): [DUPLICATE_WITNESS sha=b7381e03] Exact 3x3x3 rank-27 identity verified over Z (0/729 Brent errors)
- **Cycle 51** (`eng-10` on `BoxC`, tool=`python_stdlib`, valid=`False`, score=`None`): Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail: 
- **Cycle 50** (`eng-11` on `BoxC`, tool=`numpy`, valid=`True`, score=`27.0`): [DUPLICATE_WITNESS sha=b7381e03] Exact 3x3x3 rank-27 identity verified over Z (0/729 Brent errors)
- **Cycle 49** (`eng-12` on `BoxD`, tool=`numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail: Building naive 27-product decomposition... R = 27 Fast verification: True, OK Tensor v
