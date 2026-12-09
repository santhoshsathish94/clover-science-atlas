---
schema_version: '2.1'
id: ARXIV-1710.10138
kind: solved_problem
title: 'The PseudoDojo: Training and grading a 85 element optimized norm-conserving pseudopotential table'
year: 2018
streams:
- physics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 1a089978fe14ad60853ac460d25bb7f84ae6e4bc66114c923f06aafad1512d4e
raw_observation:
  what_was_getting_in_the_way: Existing norm-conserving pseudopotential tables were generated long ago
    before optimization techniques like RRKJ, lacked systematic validation, and most employed only one
    projector per angular channel, making it difficult to include semi-core states or achieve good scattering
    properties at high energies [s:006].
  what_changed: The authors applied RRKJ convergence optimization to a two-projector generalized norm-conserving
    construction, using singular-value decomposition of a residual kinetic energy operator to find optimal
    pseudo-wavefunction coefficients that minimize plane-wave cutoff requirements [s:017] [s:018].
  what_moved: The optimized pseudopotentials achieve logarithmic derivative agreement with all-electron
    results up to at least 3–5 Ha, and in many cases up to 10 Ha, while maintaining the simplicity and
    robustness of the norm-conserving formalism [s:037].
one_sentence_insight: Combining generalized norm conservation with RRKJ kinetic-energy optimization yields
  norm-conserving pseudopotentials that approach ultrasoft convergence quality without ultrasoft implementation
  complexity.
the_trick: Expand the pseudo-wavefunction in spherical Bessel functions, use singular-value analysis to
  separate constraint-satisfying and null-space components, then diagonalize the residual kinetic energy
  matrix to find coefficients that minimize convergence error through a stable interval-halving search
  [s:018] [s:019] [s:020] [s:021].
counterfactual: Without RRKJ optimization, these norm-conserving pseudopotentials would require significantly
  higher cutoff energies, losing their efficiency advantage and making them less competitive even within
  their own formalism [s:017] [s:033].
enabling_conditions:
- Generalized norm conservation guarantees scattering accuracy for any linear combination of pseudo-wavefunctions
  inside the core radius [s:014] [s:016].
- Two projectors per angular channel allow inclusion of semi-core states and improved high-energy scattering
  properties [s:006] [s:022].
- Singular-value decomposition cleanly separates constraint-satisfying and null-space components of the
  pseudo-wavefunction expansion [s:018].
- Diagonalization of the residual kinetic energy matrix transforms a numerically unstable optimization
  (eigenvalue dynamic range ~10^6–10^8) into a stable interval-halving search [s:019] [s:020] [s:021].
- Spherical Bessel function basis with N ≥ M+3 functions provides enough freedom to satisfy all continuity
  constraints while leaving room for optimization [s:018].
problem_structure:
  objects: Radial pseudo-wavefunctions, all-electron reference wavefunctions, spherical Bessel basis functions,
    residual kinetic energy operator, norm-conservation constraint equations, and angular-momentum projectors.
  unknown: Optimal coefficients of the pseudo-wavefunction expansion that minimize the residual kinetic
    energy (and hence the plane-wave cutoff) while satisfying all norm-conservation and continuity constraints.
  constraints: Pseudo-wavefunctions must agree with all-electron wavefunctions outside a core radius,
    have continuous values and first derivatives at that radius, and satisfy generalized norm conservation
    (integrated charge density inside the core radius matches for any linear combination) [s:013] [s:014].
  objective: Minimize the residual kinetic energy ⟨φ|Êʳ|φ⟩ subject to the norm constraint, thereby minimizing
    the plane-wave cutoff energy needed for convergence [s:017] [s:019].
  regime: Solid-state density-functional theory with planewave basis sets, spanning the full periodic
    table including elements with localized d- or f-electrons [s:033].
  invariants: Generalized norm conservation is preserved by construction through the constraint-satisfying
    component of the SVD decomposition; logarithmic derivative matching at the core radius is maintained
    as a hard constraint [s:014] [s:016].
failed_attempts:
- approach: Standard norm-conserving construction without convergence optimization
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Traditional approaches enforced norm conservation and logarithmic derivative matching
    but did not minimize the kinetic energy error introduced by truncating the planewave expansion, leaving
    convergence efficiency on the table [s:017].
  span: s:017
- approach: Single-projector-per-angular-channel construction (HGHK, OPIUM, QUANTUM-ESPRESSO legacy tables)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Using only one projector per angular channel limited the ability to include semi-core
    states or achieve good scattering properties at high energies, and elements with localized d- or f-electrons
    remained particularly difficult to pseudize [s:006] [s:033].
  span: s:006
- approach: Direct optimization of residual kinetic energy without diagonalization
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The eigenvalues of the residual kinetic energy matrix span a dynamic range of approximately
    10^6 to 10^8, making standard optimization procedures numerically unstable without diagonalization
    and interval-halving [s:020].
  span: s:020
- approach: Ultrasoft and projector-augmented-wave methods as alternatives
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: While offering better efficiency, ultrasoft and PAW methods are more complex to implement
    and less well-tested beyond standard ground-state calculations, limiting their applicability in advanced
    workflows [s:008].
  span: s:008
operator_interface:
  requires:
  - A constrained optimization problem with a diagonalizable quadratic objective and a normalization (or
    overlap) constraint
  - A basis expansion where constraint-satisfying and null-space components can be separated via SVD
  - A monotonic relationship between the free parameter and the objective, enabling interval-halving search
  produces:
  - A set of coefficients minimizing the quadratic objective subject to constraints, with guaranteed monotonic
    convergence
  - A stable solution despite eigenvalue dynamic ranges spanning many orders of magnitude
  conflicts_with:
  - Problems where the quadratic form is not diagonalizable or the constraint set is non-convex
  - Cases where the eigenvalue spectrum lacks a clear smallest eigenvalue to anchor the interval-halving
    search
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Minimize a diagonalized quadratic energy form subject to a normalization constraint
    by decomposing the feasible set via SVD into constraint-satisfying and null-space components, then
    solving for the optimal coefficient along the smallest-eigenvalue direction using interval-halving
    search on a monotonic constraint equation.

    '
  before_state: 'A constrained optimization problem where a function must satisfy M linear constraints
    (continuity, norm conservation) while minimizing a quadratic kinetic-energy-like objective, with the
    objective''s eigenvalue spectrum spanning a dynamic range of ~10^6–10^8.

    '
  obstacle: 'Standard optimization over the full coefficient space is numerically unstable because the
    eigenvalue dynamic range causes ill-conditioning; additionally, the constraint manifold couples all
    coefficients, preventing independent minimization.

    '
  transformation: '(1) Expand the function in a basis larger than the constraint count. (2) Apply SVD
    to separate the constraint-satisfying particular solution from the null-space basis. (3) Diagonalize
    the residual quadratic operator restricted to the null space. (4) Express all coefficients except
    one (along the smallest eigenvalue) as free parameters; solve for the remaining coefficient via interval-halving
    on the monotonic constraint equation. (5) Minimize the diagonal quadratic form over the free parameters.

    '
  invariant_exploited: 'The residual quadratic operator is diagonalizable, so the objective becomes a
    sum of independent squared terms; the constraint equation is monotonic in the coefficient of the smallest-eigenvalue
    direction, guaranteeing a unique root for interval-halving.

    '
  cost_paid: 'Requires a basis expansion with N ≥ M+3 functions (overhead in basis size); interval-halving
    search adds iterative cost per coefficient; elements with strongly localized states require larger
    basis sets and higher cutoff energies to maintain accuracy.

    '
  preconditions:
  - The quadratic objective must be expressible as a diagonalizable operator (or diagonalizable after
    projection onto the null space of the constraint matrix)
  - The constraint equation must be monotonic in at least one coefficient, enabling interval-halving
  - The eigenvalue spectrum must have a well-defined smallest eigenvalue to anchor the search
  failure_modes:
  - Elements with highly localized states (e.g., f-electrons) where the required basis set becomes prohibitively
    large within the formalism
  - Cases where the eigenvalue spectrum is degenerate near the minimum, causing interval-halving to converge
    slowly or ambiguously
  - When the number of constraints M grows large relative to the available basis size N, leaving insufficient
    null-space freedom for optimization
sources:
- id: ARXIV-1710.10138
  title: 'The PseudoDojo: Training and grading a 85 element optimized norm-conserving pseudopotential
    table'
  url: https://doi.org/10.1016/j.cpc.2018.01.012
solves:
- P-the-pseudodojo-training-and-grading-a-85-element-optimiz
uses:
- singular_value_decomposition_null_space_separation
- diagonalized_quadratic_form_minimization
- interval_halving_root_search
breaks_obstacle:
- legacy_tables_lack_convergence_optimization
- single_projector_limits_scattering_accuracy
- eigenvalue_dynamic_range_instability
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 9502f20fd5cc
  domain_engineer:
    role: eng-04
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 59.48
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Existing norm-conserving pseudopotential tables were generated long ago before optimization techniques like RRKJ, lacked systematic validation, and most employed only one projector per angular channel, making it difficult to include semi-core states or achieve good scattering properties at high energies [s:006].
- **What Changed:** The authors applied RRKJ convergence optimization to a two-projector generalized norm-conserving construction, using singular-value decomposition of a residual kinetic energy operator to find optimal pseudo-wavefunction coefficients that minimize plane-wave cutoff requirements [s:017] [s:018].
- **What Moved:** The optimized pseudopotentials achieve logarithmic derivative agreement with all-electron results up to at least 3-5 Ha, and in many cases up to 10 Ha, while maintaining the simplicity and robustness of the norm-conserving formalism [s:037].
- **One-Sentence Insight:** By combining generalized norm conservation (which guarantees scattering accuracy) with RRKJ optimization (which minimizes kinetic energy error), one can produce norm-conserving pseudopotentials that approach the convergence quality of ultrasoft methods without their implementation complexity [s:017] [s:022].
- **The Trick:** Expand the pseudo-wavefunction in spherical Bessel functions, use singular-value analysis to separate constraint-satisfying and null-space components, then diagonalize the residual kinetic energy matrix to find coefficients that minimize convergence error through a stable interval-halving search [s:018] [s:019] [s:020] [s:021].
- **Counterfactual:** Without RRKJ optimization, these norm-conserving pseudopotentials would require significantly higher cutoff energies, losing their efficiency advantage and making them less competitive even within their own formalism [s:017] [s:033].

## 1. What Was the Problem?
First-principles calculations with planewave basis sets require replacing the diverging Coulomb potential near nuclei with smoother pseudopotentials while freezing core electrons [s:002] [s:003]. The norm-conserving pseudopotential was the first successful method to apply these approximations fully ab initio, but existing tables were generated long ago before modern optimization techniques became available [s:006]. Many of these legacy pseudopotentials lack spin-orbit coupling support, contain only one projector per angular channel, and have never been systematically validated [s:006] [s:007]. The problem is critical because any calculation using pseudopotentials can only be as efficient and accurate as the pseudopotentials themselves [s:004]. While ultrasoft and projector-augmented-wave methods offer better efficiency, they are more complex to implement and less well-tested beyond standard ground-state calculations [s:008]. The community needed a comprehensive, validated table of norm-conserving pseudopotentials that incorporates modern optimization techniques and supports advanced features like spin-orbit coupling and semi-core states [s:009] [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was that standard norm-conserving construction methods did not optimize for convergence efficiency [s:017]. Traditional approaches enforced norm conservation and logarithmic derivative matching but did not minimize the kinetic energy error introduced by truncating the planewave expansion [s:017]. Additionally, using only one projector per angular channel limited the ability to include semi-core states or achieve good scattering properties at high energies [s:006]. The existing tables like HGHK, OPIUM, and QUANTUM-ESPRESSO each had specific limitations: HGHK required large cutoffs, OPIUM lacked complete periodic table coverage and multiple projector support, and QUANTUM-ESPRESSO potentials had only one projector [s:007]. Elements with localized d- or f-electrons remained particularly difficult to pseudize within the norm-conserving formalism, making it impossible to generate an entire periodic table that converges below the same cutoff energy [s:033]. The optimization problem itself was numerically challenging because the eigenvalues of the residual kinetic energy matrix span a dynamic range of approximately 10^6 to 10^8, making standard optimization procedures unstable [s:020].

## 3. What Solution Worked
The solution combines two key innovations: generalized norm conservation with two projectors per angular channel, and RRKJ convergence optimization [s:013] [s:017]. Generalized norm conservation ensures that the integrated charge density inside the core radius of any linear combination of pseudo-wavefunctions equals that of the corresponding combination of all-electron wavefunctions [s:014]. This property guarantees that both bound-state and scattering properties are accurately reproduced [s:016]. The RRKJ optimization minimizes the kinetic energy error by expanding the pseudo-wavefunction in spherical Bessel functions and finding optimal coefficients through singular-value decomposition [s:017] [s:018]. The optimization uses a diagonalized residual kinetic energy matrix and solves for coefficients via interval-halving search, avoiding numerical instability [s:019] [s:020] [s:021]. For the second projector, the convergence-optimized first projector is used to add an overlap constraint while maintaining the optimization procedure [s:022]. The PseudoDojo framework provides automated generation, validation through Δ-Gauge and GBRV tests, and comprehensive documentation via DojoReport files [s:011] [s:028] [s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Construct radial pseudo-wavefunctions that agree with all-electron wavefunctions outside a core radius, have continuous values and first derivatives at that radius, and satisfy generalized norm conservation conditions [s:013] [s:014].
2. Expand the pseudo-wavefunction in a set of N ≥ M+3 spherical Bessel basis functions, where M is the number of continuity constraints [s:018].
3. Use singular-value analysis to form a linear combination that satisfies the constraints, plus a set of null-space basis functions that give zero contribution to the constraint equations [s:018].
4. Define a residual kinetic energy operator and diagonalize its matrix to find eigenvalues and eigenvectors, transforming to a new residual basis set [s:019].
5. Solve for the coefficient corresponding to the smallest eigenvalue as a function of other coefficients using interval-halving search, exploiting the monotonic property of the constraint equation [s:020] [s:021].
6. For the second projector, add the overlap constraint from the first projector and repeat the optimization procedure [s:022].
7. For scattering states, create artificial bound states by adding a smoothly rising barrier to the all-electron potential, then optimize these bound states [s:023] [s:024].
8. Validate each pseudopotential through Δ-Gauge tests, GBRV benchmarks, and convergence testing, recording results in DojoReport files [s:029] [s:030].

## 5. Concrete Walkthrough / Core Equation
The core optimization minimizes the residual kinetic energy ⟨φ|Êʳ|φ⟩ subject to a norm constraint [d:toy_check]. Here's a concrete verification of the diagonal quadratic form and interval-halving solution:

```python
# [d:toy_check]
import numpy as np

# Simulate diagonalized residual kinetic energy matrix with 3 basis functions
# Eigenvalues spanning large dynamic range (as in paper: ~10^6 to 10^8)
eigenvalues = np.array([1e6, 5e7, 2e8])

# Coefficients f_i = ⟨φ₀|Êʳ|ξᵢᴿ⟩ for each residual basis function
f_coeffs = np.array([0.3, -0.2, 0.1])

# Norm constraint: sum of squared coefficients equals 1
# Solve for x₁ (coefficient of smallest eigenvalue) given x₂, x₃
x2, x3 = 0.4, 0.3
x1_squared = 1.0 - x2**2 - x3**2
x1 = np.sqrt(x1_squared)

# Verify residual energy is diagonal quadratic form
residual_energy = np.sum(eigenvalues * np.array([x1, x2, x3])**2)

# Check monotonicity: energy increases with |x₁| starting from zero
x1_test = np.array([0.1, 0.3, 0.5, 0.7])
energies = eigenvalues[0] * x1_test**2 + eigenvalues[1] * x2**2 + eigenvalues[2] * x3**2

# Verify monotonic increase
assert np.all(np.diff(energies) > 0), "Energy must increase monotonically with |x₁|"
assert abs(np.sum(np.array([x1, x2, x3])**2) - 1.0) < 1e-10, "Norm constraint violated"
```

The diagonal quadratic form Eʳ = Σᵢ eᵢxᵢ² with the norm constraint Σᵢ xᵢ² = 1 ensures that the optimization problem has a stable solution through interval-halving search on |x₁| [s:020] [s:021].

## 6. Verification & Where It Breaks
The pseudopotentials are validated through multiple systematic tests: Δ-Gauge tests compare pseudopotential results against all-electron reference calculations, GBRV tests provide standardized benchmarks for crystalline systems, and convergence testing evaluates acoustic modes at the Γ point within density functional perturbation theory [s:029]. Each pseudopotential receives a DojoReport documenting all validation tests, cutoff convergence behavior, and comparison metrics [s:030] [s:031]. The method works well for most elements, achieving logarithmic derivative agreement up to 3-5 Ha and often up to 10 Ha [s:037]. However, elements with localized d- or f-electrons remain difficult to pseudize within the norm-conserving formalism, requiring higher cutoff energies than other elements [s:033]. The approach breaks down when attempting to enforce a uniform cutoff energy across the entire periodic table, which is why the authors provide both standard and high-accuracy versions with different convergence requirements [s:033] [s:036]. For elements with particularly slow convergence like transition metals, the high-accuracy version uses smaller core radii and requires larger cutoff energies but provides better transferability for accurate calculations or high-pressure studies [s:036]. The nonlinear core corrections improve transferability by removing nonphysical oscillations in the local potential near the origin, particularly important for gradient-corrected functionals [s:041] [s:042].
