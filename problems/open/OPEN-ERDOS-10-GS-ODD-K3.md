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
cycles_investigated: 24
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: ""
updated_utc: "2026-12-09T13:16:26Z"
---

# OPEN Erdos #10 / Granville-Soundararajan (1998) Conjecture: Search for Odd Counterexample n > 1 Not Sum of Prime + <=3 Powers of 2

- **Canonical Open-Status Source:** `https://www.erdosproblems.com/10 & FormalConjectures/ErdosProblems/10.lean (@[category research open])`
- **Published Best-Known Bound:** `0` | **Open Unsolved Target:** `1` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`none_yet`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `24`

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 24** (`eng-05` on `BoxB`, tool=`g++_native`, valid=`False`, score=`0.0`): Candidate n=3 must satisfy 3 < n <= 10^18 for fast exhaustive verification
- **Cycle 23** (`eng-05` on `BoxB`, tool=`g++_native`, valid=`False`, score=`None`): [FRESH_RESTART] Script runtime error: subprocess.TimeoutExpired: Command '['./solver']' timed out after 9 seconds (raise TimeoutExpired()
- **Cycle 22** (`eng-06` on `BoxB`, tool=`g++_native`, valid=`False`, score=`0.0`): [FRESH_RESTART] Candidate n=1411136000 is EVEN; Granville-Soundararajan k<=3 requires an ODD integer n > 1
- **Cycle 21** (`eng-05` on `BoxB`, tool=`g++_native`, valid=`False`, score=`0.0`): Candidate n=1 must satisfy 3 < n <= 10^18 for fast exhaustive verification
- **Cycle 20** (`eng-06` on `BoxB`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=149 IS representable (not a counterexample): 149 = 149(prime) + 0; 149 = 139(prime) + 2^1 + 2^3; 149 = 131(prime) + 2^1 + 2^4
- **Cycle 19** (`eng-07` on `BoxB`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=576460753377165313 IS representable (not a counterexample): 576460753377165313 = 576460753372971007(prime) + 2^1 + 2^22; 576460753377165313 = 576460753377161209(prime) + 2^3 + 2^12; 57
- **Cycle 18** (`eng-19` on `BoxE`, tool=`python_stdlib`, valid=`False`, score=`None`): Script runtime error: SyntaxError: unterminated triple-quoted string literal (detected at line 35) (^)
- **Cycle 17** (`eng-07` on `BoxB`, tool=`g++_native`, valid=`False`, score=`0.0`): Expected integer candidate `n` (or dict with `n`), got dict
- **Cycle 16** (`eng-07` on `BoxB`, tool=`g++_native`, valid=`False`, score=`0.0`): Candidate n=3 must satisfy 3 < n <= 10^18 for fast exhaustive verification
- **Cycle 15** (`eng-13` on `BoxD`, tool=`sympy+g++_native+numpy`, valid=`False`, score=`-4.0`): [min_viol=4+] n=1000000007 IS representable (not a counterexample): 1000000007 = 1000000007(prime) + 0; 1000000007 = 999999751(prime) + 2^8; 1000000007 = 999995911(prime) + 2^12
- **Cycle 14** (`eng-05` on `BoxB`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=9 IS representable (not a counterexample): 9 = 7(prime) + 2^1; 9 = 5(prime) + 2^2; 9 = 7(prime) + 2^0 + 2^0
- **Cycle 13** (`eng-07` on `BoxB`, tool=`g++_native`, valid=`False`, score=`-4.0`): [min_viol=4+] n=999999999999999967 IS representable (not a counterexample): 999999999999999967 = 999999999999999967(prime) + 0; 999999999999999967 = 999999999999475679(prime) + 2^19; 99999999999999996
