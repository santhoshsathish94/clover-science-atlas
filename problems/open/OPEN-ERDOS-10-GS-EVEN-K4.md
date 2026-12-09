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
cycles_investigated: 24
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: ""
updated_utc: "2026-12-09T13:16:26Z"
---

# OPEN Erdos #10 / Granville-Soundararajan (1998) Conjecture: Search for Even Counterexample n > 2 Not Sum of Prime + <=4 Powers of 2

- **Canonical Open-Status Source:** `https://www.erdosproblems.com/10 & FormalConjectures/ErdosProblems/10.lean (@[category research open]; Grechuk k=3 was 1117175146)`
- **Published Best-Known Bound:** `0` | **Open Unsolved Target:** `1` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`none_yet`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `24`

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 24** (`eng-07` on `BoxB`, tool=`g++_native`, valid=`False`, score=`-3.0`): [min_viol=3+] n=4 IS representable (not a counterexample): 4 = 3(prime) + 2^0; 4 = 2(prime) + 2^1; 4 = 2(prime) + 2^0 + 2^0
- **Cycle 23** (`eng-05` on `BoxB`, tool=`g++_native`, valid=`False`, score=`None`): Script runtime error: subprocess.TimeoutExpired: Command '['./solver']' timed out after 9.5 seconds (raise TimeoutExpired()
- **Cycle 22** (`eng-09` on `BoxC`, tool=`g++_native`, valid=`False`, score=`0.0`): Candidate n=0 must satisfy 3 < n <= 10^18 for fast exhaustive verification
- **Cycle 21** (`eng-19` on `BoxE`, tool=`g++_native`, valid=`False`, score=`0.0`): Candidate n=2 must satisfy 3 < n <= 10^18 for fast exhaustive verification
- **Cycle 20** (`eng-18` on `BoxE`, tool=`g++_native`, valid=`False`, score=`-3.0`): [FRESH_RESTART] [min_viol=3+] n=4 IS representable (not a counterexample): 4 = 3(prime) + 2^0; 4 = 2(prime) + 2^1; 4 = 2(prime) + 2^0 + 2^0
- **Cycle 19** (`eng-19` on `BoxE`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=1117175148 IS representable (not a counterexample): 1117175148 = 1117171051(prime) + 2^0 + 2^12; 1117175148 = 1117109611(prime) + 2^0 + 2^16; 1117175148 = 848739691(prime) + 2^0 + 2^28
- **Cycle 18** (`eng-05` on `BoxB`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=1000000000000000000 IS representable (not a counterexample): 1000000000000000000 = 999999999999999967(prime) + 2^0 + 2^5; 1000000000000000000 = 999999999999999487(prime) + 2^0 + 2^9; 1
- **Cycle 17** (`eng-06` on `BoxB`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=1000000000000000000 IS representable (not a counterexample): 1000000000000000000 = 999999999999999967(prime) + 2^0 + 2^5; 1000000000000000000 = 999999999999999487(prime) + 2^0 + 2^9; 1
- **Cycle 16** (`eng-05` on `BoxB`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=1350 IS representable (not a counterexample): 1350 = 1093(prime) + 2^0 + 2^8; 1350 = 1283(prime) + 2^0 + 2^1 + 2^6; 1350 = 1091(prime) + 2^0 + 2^1 + 2^8
- **Cycle 15** (`eng-06` on `BoxB`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=999999999999999998 IS representable (not a counterexample): 999999999999999998 = 999999999999999989(prime) + 2^0 + 2^3; 999999999999999998 = 999859262511644669(prime) + 2^0 + 2^47; 999
- **Cycle 14** (`eng-06` on `BoxB`, tool=`python_stdlib`, valid=`False`, score=`-4.0`): [FRESH_RESTART] [min_viol=4+] n=1000000000000000000 IS representable (not a counterexample): 1000000000000000000 = 999999999999999967(prime) + 2^0 + 2^5; 1000000000000000000 = 999999999999999487(prime
- **Cycle 13** (`eng-19` on `BoxE`, tool=`python_stdlib`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: SyntaxError: unterminated triple-quoted string literal (detected at line 39) (^)
