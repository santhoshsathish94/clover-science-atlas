---
id: OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4
kind: open_standing_problem
arena: erdos_lean4
title: "Erdos Open Problem #9 Sub-Theorem (Lean 4.16, 0 sorry): Crocker Double-Power-of-2 Fermat Divisor Obstruction"
open_status_source: "teorth/erdosproblems #9 (status: open, OEIS A006286 — verified sub-theorem, NOT full open problem)"
published_world_best: 0
open_target_bound: 1
sense: max
clover_best_verified: 1
cycles_investigated: 104
investigation_status: OPEN_INVESTIGATION_IN_PROGRESS
best_witness_file: "open_problems/witnesses/OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4_b1bc6d42ea.lean"
updated_utc: "2026-12-09T13:16:26Z"
---

# Erdos Open Problem #9 Sub-Theorem (Lean 4.16, 0 sorry): Crocker Double-Power-of-2 Fermat Divisor Obstruction

- **Canonical Open-Status Source:** `teorth/erdosproblems #9 (status: open, OEIS A006286 — verified sub-theorem, NOT full open problem)`
- **Published Best-Known Bound:** `0` | **Open Unsolved Target:** `1` (`max`)
- **Clover Best Dual-Verified Result So Far:** **`1`** (`OPEN_INVESTIGATION_IN_PROGRESS`)
- **Total Solver Cycles Investigated:** `104` | **Verified Witness:** [`open_problems/witnesses/OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4_b1bc6d42ea.lean`](../../open_problems/witnesses/OPEN-ERDOS-9-TWO-POW2-FERMAT-LEAN4_b1bc6d42ea.lean) (`sha256:b1bc6d42ea01`)

## Recent Solver Attempts & Recorded Deterministic Obstacles
- **Cycle 104** (`eng-16` on `BoxE`, tool=`lean4_kernel`, valid=`True`, score=`1.0`): Machine-checked by Lean 4.16.0 kernel (0 sorry, axioms=['Quot.sound', 'propext'])
- **Cycle 103** (`eng-19` on `BoxE`, tool=`lean4_kernel`, valid=`False`, score=`0.0`): Lean 4 typecheck error: /tmp/clover_lean4_r0d9x60l/Check.lean:9:40: error: tactic 'rewrite' failed, did not find instance of the pattern in the target expression | /tmp/clover_lean4_r0d9x60l/Check.lea
- **Cycle 102** (`eng-13` on `BoxD`, tool=`lean4_kernel`, valid=`False`, score=`0.0`): Lean 4 typecheck error: /tmp/clover_lean4_e4x665wy/Check.lean:9:52: error: tactic 'rewrite' failed, did not find instance of the pattern in the target expression | /tmp/clover_lean4_e4x665wy/Check.lea
- **Cycle 101** (`eng-13` on `BoxD`, tool=`lean4_kernel`, valid=`False`, score=`0.0`): Lean 4 typecheck error: /tmp/clover_lean4_3a438u4p/Check.lean:7:5: error: unknown tactic | /tmp/clover_lean4_3a438u4p/Check.lean:5:10: error: unknown identifier 'pow_add' | /tmp/clover_lean4_3a438u4p/
- **Cycle 100** (`eng-13` on `BoxD`, tool=`lean4_kernel`, valid=`False`, score=`0.0`): Lean 4 typecheck error: /tmp/clover_lean4_wtij5o5m/Check.lean:6:16: error: unsolved goals | /tmp/clover_lean4_wtij5o5m/Check.lean:1:175: error: unsolved goals
- **Cycle 99** (`eng-13` on `BoxD`, tool=`lean4_kernel`, valid=`False`, score=`0.0`): Lean 4 typecheck error: /tmp/clover_lean4_162wz0_8/Check.lean:5:69: error: unknown tactic | /tmp/clover_lean4_162wz0_8/Check.lean:5:54: error: unknown identifier 'zpow_add₀' | /tmp/clover_lean4_162wz0
- **Cycle 98** (`eng-14` on `BoxD`, tool=`lean4_kernel`, valid=`False`, score=`0.0`): Lean 4 typecheck error: /tmp/clover_lean4_yd7amav2/Check.lean:9:18: error: unsolved goals | /tmp/clover_lean4_yd7amav2/Check.lean:19:6: error: unsolved goals | /tmp/clover_lean4_yd7amav2/Check.lean:22
- **Cycle 97** (`eng-14` on `BoxD`, tool=`lean4_kernel`, valid=`False`, score=`0.0`): Lean 4 typecheck error: /tmp/clover_lean4_mklhtsha/Check.lean:6:4: error: tactic 'simp' failed, nested error: | /tmp/clover_lean4_mklhtsha/Check.lean:12:6: error: unsolved goals | /tmp/clover_lean4_mk
- **Cycle 96** (`eng-14` on `BoxD`, tool=`lean4_kernel`, valid=`False`, score=`0.0`): Lean 4 typecheck error: /tmp/clover_lean4_insuv6ne/Check.lean:1:58: error: unknown tactic | /tmp/clover_lean4_insuv6ne/Check.lean:1:54: error: unsolved goals | /tmp/clover_lean4_insuv6ne/Check.lean:11
- **Cycle 95** (`eng-14` on `BoxD`, tool=`lean4_kernel`, valid=`False`, score=`0.0`): Lean 4 typecheck error: /tmp/clover_lean4_bhwf29b3/Check.lean:26:13: error: unknown tactic | /tmp/clover_lean4_bhwf29b3/Check.lean:5:64: error: tactic 'rewrite' failed, did not find instance of the pa
- **Cycle 94** (`eng-14` on `BoxD`, tool=`lean4_kernel`, valid=`False`, score=`0.0`): Lean 4 typecheck error: /tmp/clover_lean4_usq2ub7a/Check.lean:31:52: error: unknown constant 'Int.pow_add' | /tmp/clover_lean4_usq2ub7a/Check.lean:31:52: error: tactic 'rewrite' failed, equality or if
- **Cycle 93** (`eng-14` on `BoxD`, tool=`lean4_kernel`, valid=`False`, score=`0.0`): Lean 4 typecheck error: /tmp/clover_lean4_a9eto3i_/Check.lean:8:5: error: unknown tactic | /tmp/clover_lean4_a9eto3i_/Check.lean:5:8: error: unknown constant 'Int.pow_add' | /tmp/clover_lean4_a9eto3i_
