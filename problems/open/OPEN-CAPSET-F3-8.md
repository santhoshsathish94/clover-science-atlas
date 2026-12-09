---
id: OPEN-CAPSET-F3-8
kind: open_standing_problem
arena: extremal_combinatorics
title: "OPEN Cap-Set in F_3^8 (Romera-Paredes Nature 2023 FunSearch World Record = 512; Open >= 513)"
open_status_source: "https://oeis.org/A090245 & Nature doi:10.1038/s41586-023-06924-6 (d=8 best known: 512)"
published_world_best: 512
open_target_bound: 513
sense: max
clover_best_verified: 275
cycles_investigated: 53
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: "open_problems/witnesses/OPEN-CAPSET-F3-8_28989da20d.json"
updated_utc: "2026-12-09T13:36:34Z"
---

# OPEN Cap-Set in F_3^8 (Romera-Paredes Nature 2023 FunSearch World Record = 512; Open >= 513)

- **Canonical Open-Status Source:** `https://oeis.org/A090245 & Nature doi:10.1038/s41586-023-06924-6 (d=8 best known: 512)`
- **Published Best-Known Bound:** `512` | **Open Unsolved Target:** `513` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`275` (valid witness, still below trivial Cartesian-product baseline `45×9 = 405` / `20×20 = 400`; seeded `400` product baseline into elite pool toward `513`)**
- **Total Solver Cycles Investigated:** `53` | **Verified Witness:** [`open_problems/witnesses/OPEN-CAPSET-F3-8_28989da20d.json`](../../open_problems/witnesses/OPEN-CAPSET-F3-8_28989da20d.json) (`sha256:c7ab65dbc884`)

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 53** (`eng-14` on `BoxD`, tool=`g++_native`, valid=`False`, score=`0.0`): vectors must be a non-empty list of points in {0,1,2}^d
- **Cycle 52** (`eng-14` on `BoxD`, tool=`g++_native`, valid=`True`, score=`268.0`): [FRESH_RESTART] Valid cap-set in F_3^8 of size 268 (0 collinear triples)
- **Cycle 51** (`eng-16` on `BoxE`, tool=`g++_native`, valid=`True`, score=`275.0`): [DUPLICATE_WITNESS sha=c7ab65db] Valid cap-set in F_3^8 of size 275 (0 collinear triples)
- **Cycle 50** (`eng-16` on `BoxE`, tool=`g++_native+numpy`, valid=`False`, score=`None`): Script runtime error: |                           ~~~~^~~~ (20 | static inline void decode(int code, int* p) {)
- **Cycle 49** (`eng-15` on `BoxD`, tool=`g++_native`, valid=`False`, score=`0.0`): Point 0 is not in {0,1,2}^8
- **Cycle 48** (`eng-18` on `BoxE`, tool=`g++_native`, valid=`True`, score=`1.0`): Valid cap-set in F_3^8 of size 1 (0 collinear triples)
- **Cycle 47** (`eng-15` on `BoxD`, tool=`g++_native+numpy`, valid=`True`, score=`259.0`): [DUPLICATE_WITNESS sha=0ca653ca] Valid cap-set in F_3^8 of size 259 (0 collinear triples)
- **Cycle 46** (`eng-15` on `BoxD`, tool=`g++_native+numpy`, valid=`True`, score=`267.0`): [DUPLICATE_WITNESS sha=28989da2] Valid cap-set in F_3^8 of size 267 (0 collinear triples)
- **Cycle 45** (`eng-17` on `BoxE`, tool=`g++_native`, valid=`False`, score=`None`): Script runtime error: subprocess.CalledProcessError: Command '['g++', '-O3', '-o', 'solver', 'lns_solver.cpp']' returned non-zero exit status 1. (raise CalledProcessError(retcode, process.args,)
- **Cycle 44** (`eng-14` on `BoxD`, tool=`g++_native+numpy`, valid=`False`, score=`None`): Script exited 0 but neither wrote `witness.json` nor printed `WITNESS_JSON: <json>`. stdout tail: (order.begin(), order.end(), rng);       |                                             ^~~ Compilation
- **Cycle 43** (`eng-17` on `BoxE`, tool=`g++_native+numpy`, valid=`True`, score=`267.0`): [DUPLICATE_WITNESS sha=28989da2] Valid cap-set in F_3^8 of size 267 (0 collinear triples)
- **Cycle 42** (`eng-17` on `BoxE`, tool=`g++_native`, valid=`False`, score=`0.0`): vectors must be a non-empty list of points in {0,1,2}^d
