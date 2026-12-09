---
id: OPEN-ERDOS-10-GS-EVEN-K4
kind: open_standing_problem
arena: erdos_lean4
title: "OPEN Erdos #10 / Granville-Soundararajan (1998) Conjecture: Search for Even Counterexample n > 2 Not Sum of Prime + <=4 Powers of 2"
open_status_source: "https://www.erdosproblems.com/10 & FormalConjectures/ErdosProblems/10.lean (@[category research open]; Grechuk k=3 was 1117175146)"
published_world_best: 0
open_target_bound: 1
sense: max
clover_best_verified: none_yet
cycles_investigated: 12
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: ""
updated_utc: "2026-12-09T13:11:09Z"
---

# OPEN Erdos #10 / Granville-Soundararajan (1998) Conjecture: Search for Even Counterexample n > 2 Not Sum of Prime + <=4 Powers of 2

- **Canonical Open-Status Source:** `https://www.erdosproblems.com/10 & FormalConjectures/ErdosProblems/10.lean (@[category research open]; Grechuk k=3 was 1117175146)`
- **Published Best-Known Bound:** `0` | **Open Unsolved Target:** `1` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`none_yet`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `12`

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 12** (`eng-13` on `BoxD`, tool=`python_stdlib`, valid=`False`, score=`None`): Script runtime error: SyntaxError: unterminated string literal (detected at line 41) (^)
- **Cycle 11** (`eng-06` on `BoxB`, tool=`sympy+g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=999999999999999998 IS representable (not a counterexample): 999999999999999998 = 999999999999999989(prime) + 2^0 + 2^3; 999999999999999998 = 999859262511644669(prime) + 2^0 + 2^47; 999
- **Cycle 10** (`eng-19` on `BoxE`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=1117175146 IS representable (not a counterexample): 1117175146 = 1117175107(prime) + 2^0 + 2^1 + 2^2 + 2^5; 1117175146 = 1117142371(prime) + 2^0 + 2^1 + 2^2 + 2^15; 1117175146 = 111710
- **Cycle 9** (`eng-06` on `BoxB`, tool=`python_stdlib`, valid=`False`, score=`None`): Script runtime error: SyntaxError: unterminated string literal (detected at line 30) (^)
- **Cycle 8** (`eng-13` on `BoxD`, tool=`python_stdlib`, valid=`False`, score=`None`): Script runtime error: SyntaxError: invalid character '≤' (U+2264) (^)
- **Cycle 7** (`eng-19` on `BoxE`, tool=`python_stdlib`, valid=`False`, score=`None`): Script runtime error: SyntaxError: unterminated triple-quoted string literal (detected at line 35) (^)
- **Cycle 6** (`eng-06` on `BoxB`, tool=`sympy+g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=999999999999999998 IS representable (not a counterexample): 999999999999999998 = 999999999999999989(prime) + 2^0 + 2^3; 999999999999999998 = 999859262511644669(prime) + 2^0 + 2^47; 999
- **Cycle 5** (`eng-19` on `BoxE`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=1117175146 IS representable (not a counterexample): 1117175146 = 1117175107(prime) + 2^0 + 2^1 + 2^2 + 2^5; 1117175146 = 1117142371(prime) + 2^0 + 2^1 + 2^2 + 2^15; 1117175146 = 111710
- **Cycle 4** (`eng-19` on `BoxE`, tool=`g++_native+numpy`, valid=`False`, score=`-4.0`): [min_viol=4+] n=1000000000000000000 IS representable (not a counterexample): 1000000000000000000 = 999999999999999967(prime) + 2^0 + 2^5; 1000000000000000000 = 999999999999999487(prime) + 2^0 + 2^9; 1
- **Cycle 3** (`eng-12` on `BoxD`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=14958 IS representable (not a counterexample): 14958 = 14957(prime) + 2^0; 14958 = 13933(prime) + 2^0 + 2^10; 14958 = 10861(prime) + 2^0 + 2^12
- **Cycle 2** (`eng-12` on `BoxD`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=14 IS representable (not a counterexample): 14 = 13(prime) + 2^0; 14 = 11(prime) + 2^0 + 2^1; 14 = 5(prime) + 2^0 + 2^3
- **Cycle 1** (`eng-12` on `BoxD`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=14958 IS representable (not a counterexample): 14958 = 14957(prime) + 2^0; 14958 = 13933(prime) + 2^0 + 2^10; 14958 = 10861(prime) + 2^0 + 2^12
