---
id: OPEN-ERDOS-10-GS-ODD-K3
kind: open_standing_problem
arena: erdos_lean4
title: "OPEN Erdos #10 / Granville-Soundararajan (1998) Conjecture: Search for Odd Counterexample n > 1 Not Sum of Prime + <=3 Powers of 2"
open_status_source: "https://www.erdosproblems.com/10 & FormalConjectures/ErdosProblems/10.lean (@[category research open])"
published_world_best: 0
open_target_bound: 1
sense: max
clover_best_verified: none_yet
cycles_investigated: 11
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: ""
updated_utc: "2026-12-09T13:11:09Z"
---

# OPEN Erdos #10 / Granville-Soundararajan (1998) Conjecture: Search for Odd Counterexample n > 1 Not Sum of Prime + <=3 Powers of 2

- **Canonical Open-Status Source:** `https://www.erdosproblems.com/10 & FormalConjectures/ErdosProblems/10.lean (@[category research open])`
- **Published Best-Known Bound:** `0` | **Open Unsolved Target:** `1` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`none_yet`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `11`

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 11** (`eng-07` on `BoxB`, tool=`g++_native`, valid=`False`, score=`None`): Script runtime error: subprocess.CalledProcessError: Command '['g++', '-O3', '-o', 'solver', 'solver.cpp']' returned non-zero exit status 1. (raise CalledProcessError(retcode, process.args,)
- **Cycle 10** (`eng-16` on `BoxE`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=1000000027 IS representable (not a counterexample): 1000000027 = 1000000021(prime) + 2^1 + 2^2; 1000000027 = 1000000009(prime) + 2^1 + 2^4; 1000000027 = 999999001(prime) + 2^1 + 2^10
- **Cycle 9** (`eng-07` on `BoxB`, tool=`python_stdlib`, valid=`False`, score=`None`): Script runtime error: SyntaxError: invalid character '×' (U+00D7) (^)
- **Cycle 8** (`eng-16` on `BoxE`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=100000000000000003 IS representable (not a counterexample): 100000000000000003 = 100000000000000003(prime) + 0; 100000000000000003 = 99999999999999997(prime) + 2^1 + 2^2; 1000000000000
- **Cycle 7** (`eng-06` on `BoxB`, tool=`g++_native`, valid=`False`, score=`0.0`): Expected integer candidate `n` (or dict with `n`), got dict
- **Cycle 6** (`eng-07` on `BoxB`, tool=`python_stdlib`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: SyntaxError: unterminated triple-quoted string literal (detected at line 33) (^)
- **Cycle 5** (`eng-11` on `BoxC`, tool=`python_stdlib`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: SyntaxError: unterminated triple-quoted string literal (detected at line 18) (^)
- **Cycle 4** (`eng-07` on `BoxB`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=905908457 IS representable (not a counterexample): 905908457 = 905907433(prime) + 2^10; 905908457 = 889131241(prime) + 2^24; 905908457 = 905907943(prime) + 2^1 + 2^9
- **Cycle 3** (`eng-17` on `BoxE`, tool=`g++_native`, valid=`False`, score=`None`): Script runtime error: subprocess.CalledProcessError: Command '['g++', '-O3', '-o', 'solver', 'solver.cpp']' returned non-zero exit status 1. (raise CalledProcessError(retcode, process.args,)
- **Cycle 2** (`eng-06` on `BoxB`, tool=`g++_native`, valid=`False`, score=`0.0`): Candidate n=1000000000000000001 must satisfy 3 < n <= 10^18 for fast exhaustive verification
- **Cycle 1** (`eng-06` on `BoxB`, tool=`g++_native`, valid=`False`, score=`0.0`): Candidate n=0 must satisfy 3 < n <= 10^18 for fast exhaustive verification
