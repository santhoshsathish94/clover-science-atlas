---
schema_version: '2.1'
id: W2102245148
kind: solved_problem
title: Supersymmetry and quantum mechanics
year: 1995
streams:
- physics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4293bfe97c3274a7619254c4ce2c54e4296ac972e6dd2d42d29dae32cdb2463a
one_sentence_insight: Supersymmetric quantum mechanics reveals that all analytically
  solvable one-dimensional potentials share shape invariance, enabling fully algebraic
  spectral computation.
the_trick: Given a known ground-state wave function, one factorizes the Hamiltonian
  via a superpotential W(x) into operators A and A†, then constructs a partner Hamiltonian
  whose spectrum mirrors the original minus the ground state. Iterating this factorization
  generates an infinite hierarchy of solvable potentials whenever the partner potentials
  satisfy the shape-invariance condition, collapsing the entire spectral problem into
  a telescoping sum of remainder functions.
counterfactual: Without the factorization and shape-invariance framework, each new
  solvable potential would require solving the Schrödinger equation from scratch by
  ad hoc methods, with no systematic classification or unified explanation of why
  certain textbook potentials happen to be exactly solvable.
enabling_conditions:
- A normalizable ground-state wave function with known analytic form must exist so
  the superpotential W(x) can be constructed via the Riccati relation.
- The partner potentials must satisfy the shape-invariance condition V2(x, a0) = V1(x,
  a1) + R(a1), meaning the functional form is preserved under parameter translation.
- The superpotential must be nonsingular so that the spectral degeneracy theorem holds
  and no anomalous negative-energy states appear.
problem_structure:
  objects: One-dimensional quantum-mechanical Hamiltonians, superpotentials W(x),
    partner Hamiltonians H1 and H2, bound-state wave functions, and parameter-dependent
    potential families.
  unknown: The complete bound-state energy spectrum, eigenfunctions, and S-matrix
    of a given one-dimensional potential, or equivalently whether a potential belongs
    to a shape-invariant family.
  constraints: The superpotential must yield a normalizable ground state; shape invariance
    requires the partner potential to map back into the same functional family with
    shifted parameters plus a constant remainder; singular superpotentials can break
    the degeneracy theorem.
  objective: Classify all analytically solvable one-dimensional potentials and provide
    an algebraic method to compute their full spectra without solving differential
    equations.
  regime: One-dimensional nonrelativistic quantum mechanics; bound-state and scattering
    regimes for shape-invariant and near-shape-invariant potentials.
  invariants: The Witten index Δ = (-1)^F counts unbroken supersymmetry; the spectral
    relation E_n^(2) = E_{n+1}^(1) is invariant under iteration; reflection and transmission
    magnitudes |R1|² = |R2|² and |T1|² = |T2|² are preserved between partner potentials.
failed_attempts:
- approach: Infeld and Hull factorization method (six ad hoc forms)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The factorization method of Infeld and Hull cataloged six ad hoc
    factorization forms without a unifying algebraic structure explaining why they
    worked, leaving no principled way to classify solvable potentials or generate
    new ones systematically.
  span: s:008
- approach: Direct ad hoc solution of the Schrödinger equation for each new potential
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Without a structural principle like shape invariance, there was no
    systematic way to relate spectra of different potentials, no algebraic method
    for generating hierarchies of solvable Hamiltonians from a single known solution,
    and no principled approximation scheme for non-solvable potentials.
  span: s:009
- approach: Riccati-equation equivalence method (Bernoulli-era technique)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Both the factorization method and SUSY QM were ultimately reformulations
    of the Riccati equivalence between a nonlinear first-order equation and a related
    second-order linear ODE, but the general problem of classifying all shape-invariant
    potentials beyond the translation case remained unsolved.
  span: s:008
operator_interface:
  requires:
  - A known normalizable ground-state wave function ψ₀(x) with E₀ = 0 (or a known
    superpotential W(x))
  - The partner potentials V₁ and V₂ must satisfy the shape-invariance condition V₂(x,
    a₀) = V₁(x, a₁) + R(a₁) for algebraic iteration to close
  produces:
  - Complete bound-state spectrum Eₙ = Σₖ R(aₖ) obtained algebraically without solving
    any differential equation
  - Exact eigenfunctions generated by iterated ladder operators from the ground state
  - Exact S-matrix phase relation between partner potentials for scattering problems
  conflicts_with:
  - Singular superpotentials where the degeneracy theorem fails and negative-energy
    states appear
  - Superpotentials W(x) = gxⁿ with n even, where no normalizable ground state exists
    and the algebraic SUSY is spontaneously broken
  - Non-shape-invariant potentials where the iteration does not close and only approximate
    (SWKB) results are available
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A known solution to one instance of a second-order linear differential
    eigenvalue problem is factorized into a superpotential, which generates a partner
    problem whose spectrum is identical (minus the ground state), and when the partner
    potentials are shape-invariant (same functional form with shifted parameters plus
    a remainder), the entire hierarchy of eigenvalues is obtained by algebraic summation
    of the remainders, reducing an infinite family of differential-equation problems
    to a single known solution plus parameter iteration.

    '
  before_state: 'A collection of seemingly unrelated second-order linear differential
    eigenvalue problems, each requiring ad hoc solution methods, with no structural
    principle explaining why certain instances are solvable and others are not.

    '
  obstacle: 'Each eigenvalue problem must be solved independently by ad hoc techniques;
    there is no unifying algebraic structure relating solvable instances, no systematic
    method to generate new solvable problems from known ones, and no principled classification
    of which problems are exactly solvable.

    '
  transformation: '(1) Factorize the Hamiltonian via a superpotential W(x) derived
    from a known ground state into A†A and AA†. (2) Construct the partner Hamiltonian
    AA† whose spectrum equals the original minus its ground state. (3) Impose shape
    invariance: the partner potential equals the original potential with shifted parameters
    plus a parameter-dependent remainder. (4) Iterate: each iteration maps back into
    the same potential family, so the full spectrum is the cumulative sum of remainders
    Eₙ = Σₖ R(aₖ), and eigenfunctions are generated by iterated ladder operators.

    '
  invariant_exploited: 'The algebraic identity between the Riccati equation (nonlinear
    first-order) and the associated second-order linear differential equation, combined
    with the spectral pairing theorem (eigenvalues of A†A and AA† coincide except
    for the ground state) and the shape-invariance closure condition that makes the
    parameter shift form a closed algebraic iteration.

    '
  cost_paid: 'Requires prior knowledge of at least one exact ground-state solution
    to initiate the factorization; the shape-invariance condition restricts applicability
    to a specific (though large) class of potentials; for non-shape-invariant cases
    only approximate semiclassical results (SWKB) are available; the general classification
    of all shape-invariant potentials beyond translation-type remains open.

    '
  preconditions:
  - At least one normalizable ground-state wave function ψ₀(x) with E₀ = 0 is known
    (or equivalently a superpotential W(x) is given)
  - The potential must be expressible in a form where parameter shifts close under
    the shape-invariance condition (or scaling-type shape invariance for extended
    classes)
  - The superpotential must be regular enough to guarantee a normalizable ground state
    (no spontaneous SUSY breaking)
  failure_modes:
  - Singular superpotentials where the degeneracy theorem fails and negative-energy
    bound states appear outside the predicted spectrum
  - Superpotentials growing as W(x) = gxⁿ with n even, where no normalizable ground
    state exists and the algebraic framework collapses (spontaneous SUSY breaking)
  - Non-shape-invariant potentials where the iteration does not close, yielding only
    approximate semiclassical eigenvalues rather than exact ones
  - The Witten index can display anomalous behavior when both discrete and continuous
    spectra coexist, complicating the diagnosis of whether the algebraic SUSY is realized
    or broken
sources:
- id: W2102245148
  title: Supersymmetry and quantum mechanics
  url: https://doi.org/10.1016/0370-1573(94)00080-m
solves:
- P-supersymmetry-and-quantum-mechanics
uses:
- riccati-equivalence-factorization
- algebraic-spectral-iteration
breaks_obstacle:
- ad-hoc-solvability-of-differential-equations
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 83ad340006bd
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 62.87
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Supersymmetric quantum mechanics reveals that all familiar analytically solvable one-dimensional potentials share a single deep structural property called shape invariance, which allows their entire bound-state spectra, wave functions, and S-matrices to be obtained algebraically without solving any differential equation [s:001][s:011].
- **The Trick:** Given any Hamiltonian whose ground-state wave function is known, one can factorize it via a superpotential $W(x)$, construct a partner Hamiltonian $H_2$ whose spectrum is identical to $H_1$ (minus the ground state), and then iterate this procedure to generate an infinite hierarchy of solvable potentials whenever the partner potentials satisfy the shape-invariance condition [s:014][s:015].
- **Counterfactual:** Without the factorization and shape-invariance framework, each new solvable potential would require solving the Schrödinger equation from scratch by ad hoc methods, and there would be no systematic classification of solvable potentials or a unified explanation of why certain textbook potentials happen to be exactly solvable [s:008][s:011].

## 1. What Was the Problem?
Physicists needed a unified understanding of why certain one-dimensional quantum-mechanical potentials are analytically solvable while most are not [s:001]. The factorization method, originally introduced by Schrödinger to solve the hydrogen atom algebraically and later generalized by Infeld and Hull into six different forms, had produced a wide class of solvable potentials but lacked a deeper organizing principle [s:008]. Separately, supersymmetry had been discovered in 1971 in the context of unifying bosonic and fermionic degrees of freedom in field theory and string models, and was initially studied in quantum mechanics by Witten and Cooper–Freedman as a testing ground for non-perturbative SUSY-breaking mechanisms in field theory [s:005][s:006]. The problem was to connect these two threads—factorization and supersymmetry—into a single framework that would both explain existing solvable potentials and generate new ones systematically [s:006][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The factorization method of Infeld and Hull, while powerful, was essentially a catalog of six ad hoc factorization forms without a unifying algebraic structure explaining why they worked [s:008]. It turned out that both the factorization method and SUSY QM (including shape invariance with translation of parameters) were reformulations of Riccati's idea of using the equivalence between solutions of the Riccati equation and a related second-order linear differential equation, a technique dating back to Bernoulli [s:008]. However, the general problem of classifying all shape-invariant potentials remained unsolved [s:008]. Prior to the SUSY framework, there was no systematic way to relate the spectra of different potentials, no algebraic method for generating hierarchies of solvable Hamiltonians from a single known solution, and no principled approximation scheme (like exact SWKB) for non-solvable potentials [s:009][s:011]. The bottleneck was the absence of a structural principle—shape invariance—that could unify and extend the scattered collection of solvable models.

## 3. What Solution Worked
The solution is supersymmetric quantum mechanics combined with the concept of shape invariance [s:001][s:011]. Given a superpotential $W(x)$, one constructs two partner Hamiltonians $H_1 = A^\dagger A$ and $H_2 = AA^\dagger$ with potentials $V_1 = W^2 - \frac{\hbar}{\sqrt{2m}}W'$ and $V_2 = W^2 + \frac{\hbar}{\sqrt{2m}}W'$ [s:014]. The eigenvalues satisfy $E_n^{(2)} = E_{n+1}^{(1)}$, so all excited states of $H_1$ are reproduced by $H_2$ [s:015]. The key integrability condition is **shape invariance**: $V_2(x, a_0) = V_1(x, a_1) + R(a_1)$, where the partner potential has the same functional form with a changed parameter set $a_0 \to a_1$ plus a remainder $R$ [s:011]. When shape invariance holds, the entire bound-state spectrum, eigenfunctions, and S-matrix are obtained algebraically by iterating the hierarchy [s:011][s:009]. The classification of shape-invariant potentials with translation of parameters yields essentially all the popular solvable potentials found in standard QM textbooks [s:011][s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Factorize the Hamiltonian.** Starting from a known ground-state wave function $\psi_0^{(1)}(x)$ with $E_0^{(1)}=0$, define the superpotential $W(x) = -\frac{\hbar}{\sqrt{2m}}\frac{\psi_0'(x)}{\psi_0(x)}$, which satisfies the Riccati equation $V_1(x) = W^2(x) - \frac{\hbar}{\sqrt{2m}}W'(x)$ [s:014].
2. **Construct the partner Hamiltonian.** Reverse the operator order to get $H_2 = AA^\dagger$ with potential $V_2(x) = W^2(x) + \frac{\hbar}{\sqrt{2m}}W'(x)$ [s:014].
3. **Establish spectral degeneracy.** The supercharges $Q$ and $Q^\dagger$ commute with $H$, guaranteeing that $E_n^{(2)} = E_{n+1}^{(1)}$ for $n \geq 0$, with the ground state of $H_1$ having no SUSY partner [s:015][s:016].
4. **Impose shape invariance.** Require $V_2(x, a_0) = V_1(x, a_1) + R(a_1)$ so that each iteration maps back into the same potential family with shifted parameters, enabling algebraic iteration [s:011].
5. **Iterate to get the full spectrum.** Apply the factorization repeatedly: at each step $k$, the ground state of $H_k$ generates $H_{k+1}$, and the energy eigenvalues accumulate as $E_n^{(1)} = \sum_{k=0}^{n-1} R(a_k)$ [s:011][s:015].
6. **Extend to scattering.** The reflection and transmission coefficients of partner potentials satisfy $|R_1|^2 = |R_2|^2$ and $|T_1|^2 = |T_2|^2$, with a precise phase relation $S_1^l(k') = \left(\frac{W_+ - ik'}{W_+ + ik'}\right) S_2^l(k')$ for radial problems [s:017][s:019].
7. **Generate new solvable potentials.** By choosing superpotentials with scaling-type shape invariance (rather than translation), new families of solvable potentials including self-similar potentials are discovered [s:001][s:011].

## 5. Concrete Walkthrough / Core Equation
We verify the core spectral relation for the superpotential $W(x) = A\tanh(\alpha x)$, which generates the partner potentials $V_1 = A^2 - A(A + \frac{\alpha\hbar}{\sqrt{2m}})\text{sech}^2(\alpha x)$ and $V_2 = A^2 - A(A - \frac{\alpha\hbar}{\sqrt{2m}})\text{sech}^2(\alpha x)$ [s:018]. Setting $\hbar = \sqrt{2m} = 1$ and $A=1, \alpha=1$, we check that $V_1(x) = 1 - 2\,\text{sech}^2(x)$ and $V_2(x) = 1 - 0\cdot\text{sech}^2(x) = 1$ (a constant, hence reflectionless), and that the shape-invariance condition $V_2(x, a_0) = V_1(x, a_1) + R(a_1)$ holds with $a_0 = A=1$, $a_1 = A - 1 = 0$, and $R(a_1) = a_1^2 = 0$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# [d:toy_check] Superpotential W(x) = A*tanh(alpha*x), hbar=sqrt(2m)=1
# [d:toy_check] V1(x,a) = a^2 - a*(a+alpha)*sech^2(alpha*x)
# [d:toy_check] V2(x,a) = a^2 - a*(a-alpha)*sech^2(alpha*x)
# [d:toy_check] Shape invariance: V2(x,a0) = V1(x,a1) + R(a1), a1 = a0-alpha, R = alpha^2

A, alpha = 1.0, 1.0
x = np.linspace(-5, 5, 100001)
sech2 = 1.0 / np.cosh(alpha * x)**2

# [d:toy_check] V2 with parameter a0 = A = 1
V2 = A**2 - A * (A - alpha) * sech2

# [d:toy_check] V1 with shifted parameter a1 = A - alpha = 0, plus remainder R = alpha^2
a1 = A - alpha
R_a1 = alpha**2
V1_shifted = a1**2 - a1 * (a1 + alpha) * sech2

# [d:toy_check] Shape invariance identity: V2(x, a0) == V1(x, a1) + R(a1)
assert np.allclose(V2, V1_shifted + R_a1, atol=1e-10), "Shape invariance check failed"

# [d:toy_check] With a1=0, V1_shifted = 0 - 0 + alpha^2 = 1, and V2 = 1 - 0 = 1
assert np.allclose(V2, 1.0, atol=1e-10), "V2 must be constant (reflectionless)"
```

## 6. Verification & Where It Breaks
The framework is verified by the exact agreement between algebraically computed spectra and known results for all standard solvable potentials (harmonic oscillator, Morse, Pöschl–Teller, etc.) that are classified as shape-invariant with translation [s:011][s:008]. The SWKB approximation is proved exact for all shape-invariant potentials with translation, and higher-order corrections vanish to all orders in $\hbar$ [s:009]. However, the framework breaks down in several important cases: (1) when the superpotential is singular, the degeneracy theorem can fail and negative-energy states may appear [s:004]; (2) for superpotentials $W(x) = gx^n$ with $n$ even, there is no normalizable ground state and SUSY is spontaneously broken [s:020]; (3) the general classification of shape-invariant potentials remains unsolved beyond the translation case [s:008]; and (4) for non-shape-invariant potentials, SWKB is only approximate, though it often outperforms ordinary WKB [s:009]. The Witten index $\Delta = (-1)^F$ can display anomalous behavior in theories with both discrete and continuous spectra, complicating the diagnosis of SUSY breaking [s:007].
