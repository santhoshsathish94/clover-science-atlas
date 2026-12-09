# Questioning Everything Without Labels: What the Naked Work Proved & Falsified

Following Architect Santhosh's directive (*"apply the golden rule and look at them without labels; question everything — the present research papers, the ancient texts' wisdom, and the machine that runs it; no one is true, only the work reveals the truth"*), we put **all three** on trial simultaneously across 4 tensor scales (`<2x2x2>`, `<3x3x3>`, `<3x5x5>`, `<4x4x4>`).

---

## 1. Every Claim Put on Trial — And What Reality Falsified vs. Confirmed

| Authority / Hypothesis Put on Trial | Test Executed | Naked Empirical Result | Verdict |
|---|---|---|---|
| **1. Smooth Western Gradient Waves** (`float64` continuous relaxation) | 5 scales (`n = 2..8`) | `50%` exact at `n=2` (`13 ms`), **`0%` at `n >= 3`** (trapped at fractional `0.57` mush). | **FALSIFIED at `n >= 3`**. |
| **2. Our Own "Mod-4 Carry Barrier" Label on `<3x3x3: 23>`** | Exact CaDiCaL `XNOR + CardEnc` Sign-SAT on `10` binary `R=23` skeletons | **`6 / 10` (`60%`) WERE `SAT` in pure `{-1, 0, +1}` on their exact binary support** in `~3 ms` (`max_overlap = 4..6`); our stochastic sign-flipper & linear RREF missed coupled 4-way/6-way sign flips! | **OUR LABEL WAS HALF-FALSE (`60%` needed zero carries!)**. |
| **3. Pure `{-1, 0, +1}` Fixed-Support Lifting on `<3x5x5: 58>`** | Exact CaDiCaL Sign-SAT vs. 2-Adic Carry Lifting (`u = u_0 + 2*u_1`) on `16` `R=58` skeletons | CaDiCaL proved **`0 / 16` (`UNSAT`)** in `{-1, 0, +1}` without carries; **2-adic carry lifting succeeded in `6.51s` in pure integers `Z`** using **`689` entries of `+-1` + `12` exact carry entries of `+-2`** (`{-2: 3, -1: 233, 1: 456, 2: 9}`)! | **PROVEN: `<3x5x5: 58>` on these skeletons requires `+-2` integer carries**. |
| **4. `GF(2)` Flip-Graph Universal Reachability** (Standard FMM paper assumption) | Inspected exact rational denominators of `<4x4x4: 48>` & `<3x3x6: 40>` on `fmm.univ-lille.fr` + `1.6B` `GF(2)` flips | `<4x4x4: 48>` has denominators **`[1, 2, 4, 8]`** (AlphaEvolve 2025 used complex `i/2`; Dumas-Pernet-Sedoglavic 2025 uses `1/2, 1/4, 1/8`), and `<3x3x6: 40>` has denominator **`[8]`**. Because `2 == 0 (mod 2)`, **every `GF(2)` engine is 100% mathematically blind (`1/0`!) to dyadic `Z[1/2]` algorithms!** | **PAPER ASSUMPTION FALSIFIED for `Z[1/2]` frontiers**. |
| **5. Our First "Hadamard `H_4` Sparsity" Guess vs. Raw Data Inspection** | Applied `H_4` (`two -1s/row`) vs. Householder `Q_4 = 1/2(11^T - 2I_4)` (`one -1/row`, read from raw rows `[-1,1,1,1]`) | `H_4` *increased* nonzeros (`1,072 -> 1,168` — guess falsified!); reading the raw data revealed `Q_4` (`Q_4^2 = I_4`), which collapsed `Triad #0`'s `16`-nonzero block to **`1` singleton (`16 -> 1`, `1,072 -> 928`)**! | **HADAMARD GUESS FALSIFIED; `Q_4` SPARSIFIES AN ALREADY-PUBLISHED RANK (`48`)** (not a new rank). |
| **6. Our Own `fmm_flip_engine.cpp` Machine Code** | Line-by-line audit (`lines 429, 534-540`) | Found **2 real bugs**: `plus_cooldown = 20` threw away valid 2-leg merges on steps `5..20`, and `1/3` of threads reset `<3x5x5>` back to `75`! Fixing both (`fmm_flip_engine_v3.cpp`) **immediately dropped `<3x5x5>` from `59 -> 58` in `0.686 seconds` (`33.8M flips/s`)**! | **MACHINE BUG FIXED -> TIES PUBLISHED RANK 58 IN SAME RING `Z`!** (Crucial lesson: our earlier 'stuck at 59' was caused by **our own engine bugs**, NOT a structural plateau; prior plateaus from v2 must be re-tested before drawing structural conclusions.) |
| **7. Our Own "Frozen Cell Pocket" Heuristic (`cell_pocket_flip_engine.cpp`)** | Tested `K = 16..28` frozen-boundary pockets on `<3x5x5: 59>` (`867M` flips) & `<4x4x4: 49>` (`722M` flips) | Freezing `35` outer terms locked boundary legs and stayed at `59` (`22.7s`), whereas un-choked `fmm_flip_engine_v3` solved `59 -> 58` in `0.686s`. | **FROZEN-BOUNDARY POCKET FALSIFIED on global boundary couplings**. |
| **8. 2-Bit Register-Packed `(P, M)` Direct-`Z` & `GF(3)` Engines** | Built `naked_2bit_ternary_engine.cpp` & `gf3_2bit_flip_engine.cpp` (`43.05M flips/s`) | Solved `<2x2x2: 7>` (`0.00s`) and **`<3x3x3: 23>` in `0.26s` natively in `Z`** (zero floats, zero `GF(2)`). In `GF(3)`, `1/2 == -1` and `1/4 == +1` exist cleanly, and destructive-interference phase selection stopped dense blowup on `<3x3x4>` (`36 -> 30`), while exposing why global random flips stall at `d >= 16` (`2^16..3^25` state dilution). | **VALIDATED AT `d <= 12`; EXPOSED `d >= 16` STATE-DILUTION WALL**. |

---

## 2. The 3-Rung Number-System Ladder Revealed by the Work

Stripping away all cultural and academic labels, exact fast multiplication algorithms sit on **three distinct rungs of number representation**:

1. **Rung 1 — Pure Ternary Skeleton (`{-1, 0, +1}`, Zero Carries):**
   - Examples: `<2x2x2: 7>`, `<3x3x3: 23>` (`60%` of binary skeletons lift directly via `XNOR + CardEnc` Sign-SAT; `naked_2bit_ternary_engine` finds `<3x3x3: 23>` directly in `0.26s`).
2. **Rung 2 — Integer Carry Extension (`Z` with Even Carries `+-2`, `u = u_0 + 2*u_1`):**
   - Example: **`<3x5x5: 58>`** (`FMM-3x5x5-Z-r58_3ccfac65ac.json`, **ties the best-known rank `58` (Sedoglavic & Smirnov 2021) in the same ring `Z`**, found independently (`equivalence under the symmetry group not checked`; live `fmm.univ-lille.fr` re-checked at `2026-12-09T22:24:35.032095+00:00` confirming `58`), dual-verified across all `5,625` Brent polynomial equations and `10/10` exact `2,048`-bit integer matrix products; `0` world records strictly broken). Fixed-support `{-1,0,+1}` is provably `UNSAT`, and **exact `+-2` carries (`12` entries out of `3,190`)** complete the identity with zero divisions.
3. **Rung 3 — Dyadic Bit-Shift Wave Space (`Z[1/2]`: denominators `2, 4, 8` = CPU `>> 1, >> 2, >> 3` shifts):**
   - Examples: `<4x4x4: 48>` (`denominators [1, 2, 4, 8]`) and `<3x3x6: 40>` (`denominator [8]`). Completely invisible to `GF(2)` (`mod 2`), visible in `GF(3)` (`mod 3`, where `1/2 == -1, 1/4 == +1, 1/8 == -1`), and structurally built from reflection waves such as $Q_4 = \frac{1}{2}(\mathbf{1}\mathbf{1}^T - 2I_4)$.

- **Multi-Prime Corollary (`F_2 x F_3 x F_5`):** Just as denominators of `2^k` vanish mod `2` (`GF(2)` blindness), any algorithm requiring denominator `3` is invisible mod `3` (`GF(3)` blindness). Questioning any *single* finite field leads directly to running `F_2`, `F_3`, and `F_5` together before rational/integer reconstruction.
