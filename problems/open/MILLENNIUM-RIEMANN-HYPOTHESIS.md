---
id: OPEN-MILLENNIUM-RIEMANN-HYPOTHESIS
kind: open_problem
title: "The Riemann Hypothesis: All Non-Trivial Zeros of zeta(s) Lie on Re(s) = 1/2"
stream: mathematics
epistemic_status: open_millennium_problem
formalization_status: linked_existing
linked_formalizations:
  - project: leanprover-community/mathlib4
    module: Mathlib.NumberTheory.LSeries.RiemannZeta
    declaration: "def RiemannHypothesis : Prop :="
  - project: AlexKontorovich/PrimeNumberTheoremAnd
    scope: "Lean 4 formalization of Wiener-Ikehara Tauberian theorem and Prime Number Theorem (zeta(1 + i*t) != 0)"
problem_structure:
  objects: "Dirichlet series / meromorphic continuation of the Riemann zeta function zeta(s) and its completed functional-equation form xi(s) = xi(1 - s) on C."
  unknown: "Location of all non-trivial zeros rho of zeta(s) in the critical strip 0 < Re(s) < 1 (equivalent to O(x^{1/2 + eps}) error term in pi(x) - Li(x))."
  constraints: "Euler product over rational primes for Re(s) > 1; functional equation symmetry s <-> 1 - s; reality on the real axis (zeros symmetric across both Re(s)=1/2 and Im(s)=0)."
  objective: "Prove (or exhibit a counterexample zero off) Re(rho) = 1/2 for every non-trivial zero rho."
  regime: "Critical strip 0 < Re(s) < 1 as |Im(s)| -> infinity, where the Euler product diverges and no geometric Frobenius endomorphism is known."
  invariants: "Functional equation symmetry xi(s) = xi(1-s), Hadamard product growth order 1, explicit Weil-Guinand prime-zero duality formula."
prior_programmes_and_obstructions:
  - programme: "Weil-Deligne Finite-Field Function-Field Proof (Curves/Varieties over F_q)"
    attempt_status: obstructed
    what_worked_in_analogue: "Over F_q[t], Spec(C) x_{F_q} Spec(C) is a genuine geometric surface where intersection theory (Castelnuovo-Severi Hodge index inequality) applied to the graph of Frobenius proves |alpha_i| = q^{1/2}."
    exact_obstruction_for_Z: "Spec(Z) x Spec(Z) collapses to Spec(Z) because Z is initial in rings (no base field F_1 to tensor over), there is no Frobenius endomorphism on Z, and the archimedean place at infinity is non-algebraic."
  - programme: "Hilbert-Polya Self-Adjoint Spectral Operator Programme (incl. Berry-Keating xp)"
    attempt_status: open_programme
    exact_obstruction_for_Z: "No canonical Hilbert space and self-adjoint boundary condition is known whose trace formula reproduces BOTH the smooth Riemann-von Mangoldt density and the exact prime Euler-factor signs without circularity."
  - programme: "de Branges Hilbert Spaces of Entire Functions"
    attempt_status: obstructed
    exact_obstruction_for_Z: "Positivity conditions required on the weight/structure function fail for zeta(s) because Dirichlet character L-functions can have close low-lying zeros violating the required monotonicity/positivity hypothesis."
  - programme: "Connes Noncommutative Geometry / Adele-Class Space Trace Formula"
    attempt_status: open_programme
    exact_obstruction_for_Z: "Achieves a spectral realization of zeros ON Re(s)=1/2 as an absorption spectrum and proves Weil's explicit formula positivity equivalence, but proving trace-class positivity off the critical line remains equivalent in difficulty to RH."
  - programme: "Montgomery-Odlyzko Pair Correlation & GUE Random Matrix Statistics"
    attempt_status: heuristic_evidence
    exact_obstruction_for_Z: "Strong numerical and conditional asymptotic alignment with eigenvalues of large random unitary/Hermitian matrices, providing statistical evidence for spectral origin without a deductive zero-free proof."
  - programme: "Li's Criterion (lambda_n >= 0), Nyman-Beurling L^2((0,1)) Closure, and de Bruijn-Newman (Lambda <= 0)"
    attempt_status: equivalent_reformulation
    exact_obstruction_for_Z: "Exact iff reformulations of RH. Rodgers-Tao (arXiv:1801.05914) proved Lambda >= 0 (showing RH, if true, holds 'just barely' at Lambda = 0), while Polymath 15 proved Lambda <= 0.22; closing Lambda <= 0 remains open."
proved_atlas_neighbors_queued:
  - ARXIV-1801.05914
  - ARXIV-1311.4600
  - ARXIV-1407.4897
---

# Open Problem Study Dossier: The Riemann Hypothesis

Stored in `problems/open/` (never counted as a solved breakthrough in `streams/`). Prepared per Lead × Claude Opus 5.5 governance so Clover's `mathematics` stream first ingests the verified proved neighbors (`ARXIV-1801.05914` Rodgers–Tao $\Lambda \ge 0$, `ARXIV-1311.4600` Maynard bounded prime gaps, `ARXIV-1407.4897` Polymath 8b sieve optimization) and existing `Mathlib` / `PrimeNumberTheoremAnd` Lean 4 links at zero GPU diversion.
