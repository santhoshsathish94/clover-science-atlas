---
id: OPEN-CAPSET-F3-8
kind: open_standing_problem
arena: extremal_combinatorics
title: "OPEN Cap-Set in F_3^8 (Romera-Paredes Nature 2023 FunSearch World Record = 512; Open >= 513)"
open_status_source: "https://oeis.org/A090245 & Nature doi:10.1038/s41586-023-06924-6 (d=8 best known: 512)"
published_world_best: 512
open_target_bound: 513
sense: max
clover_best_verified: 265
cycles_investigated: 16
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: "open_problems/witnesses/OPEN-CAPSET-F3-8_9a4fd2f646.json"
updated_utc: "2026-12-09T13:16:26Z"
---

# OPEN Cap-Set in F_3^8 (Romera-Paredes Nature 2023 FunSearch World Record = 512; Open >= 513)

- **Canonical Open-Status Source:** `https://oeis.org/A090245 & Nature doi:10.1038/s41586-023-06924-6 (d=8 best known: 512)`
- **Published Best-Known Bound:** `512` | **Open Unsolved Target:** `513` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`265`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `16` | **Verified Witness:** [`open_problems/witnesses/OPEN-CAPSET-F3-8_9a4fd2f646.json`](../../open_problems/witnesses/OPEN-CAPSET-F3-8_9a4fd2f646.json) (`sha256:9a4fd2f64614`)

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 16** (`eng-14` on `BoxD`, tool=`ortools_cpsat+g++_native+numpy`, valid=`True`, score=`256.0`): [DUPLICATE_WITNESS sha=09f51cf6] Valid cap-set in F_3^8 of size 256 (0 collinear triples)
- **Cycle 15** (`eng-15` on `BoxD`, tool=`g++_native+numpy`, valid=`True`, score=`256.0`): [DUPLICATE_WITNESS sha=09f51cf6] Valid cap-set in F_3^8 of size 256 (0 collinear triples)
- **Cycle 14** (`eng-15` on `BoxD`, tool=`numpy`, valid=`False`, score=`0.0`): vectors must be a non-empty list of points in {0,1,2}^d
- **Cycle 13** (`eng-14` on `BoxD`, tool=`numpy`, valid=`True`, score=`265.0`): Valid cap-set in F_3^8 of size 265 (0 collinear triples)
- **Cycle 12** (`eng-17` on `BoxE`, tool=`g++_native+numpy`, valid=`True`, score=`256.0`): Valid cap-set in F_3^8 of size 256 (0 collinear triples)
- **Cycle 11** (`eng-16` on `BoxE`, tool=`numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail: After greedy: best cap set size = 260 
- **Cycle 10** (`eng-18` on `BoxE`, tool=`g++_native+numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: IndexError: boolean index did not match indexed array along axis 0; size of axis is 6561 but size of corresponding boolean axis is 1 (~~~~^^^)
- **Cycle 9** (`eng-15` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`None`): Script runtime error: TypeError: 'int' object is not iterable (^^^^^^^^)
- **Cycle 8** (`eng-14` on `BoxD`, tool=`numpy`, valid=`True`, score=`259.0`): Valid cap-set in F_3^8 of size 259 (0 collinear triples)
- **Cycle 7** (`eng-15` on `BoxD`, tool=`numpy`, valid=`False`, score=`0.0`): vectors must be a non-empty list of points in {0,1,2}^d
- **Cycle 6** (`eng-15` on `BoxD`, tool=`numpy`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: TypeError: Object of type int64 is not JSON serializable (raise TypeError(f'Object of type {o.__class__.__name__} ')
- **Cycle 5** (`eng-14` on `BoxD`, tool=`numpy`, valid=`True`, score=`256.0`): [FRESH_RESTART] Valid cap-set in F_3^8 of size 256 (0 collinear triples)
