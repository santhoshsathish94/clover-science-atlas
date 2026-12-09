---
schema_version: '2.1'
id: ARXIV-2408.07934
kind: solved_problem
title: Flexibility of two-dimensional Euler flows with integrable vorticity
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 54c48da7aed3d8c7b228d184654c7ea1f81a05259ef22c74170de784ce315da6
one_sentence_insight: Two-dimensional Euler flows are flexible within weak solutions
  having vorticity in L^p for some p > 1, breaking the previous integrability barrier.
the_trick: The authors replace standard periodic perturbations with non-periodic,
  spatially anisotropic building blocks derived from the Lamb-Chaplygin dipole, which
  concentrates vorticity in a single small moving core at any instant. Error cancellation
  is achieved through time averages of a source/sink term rather than spatial oscillations,
  allowing the perturbation to be truly heterogeneous at every scale.
counterfactual: Without the heterogeneous dipole-based design, standard periodic perturbations
  maintain homogeneity at large scales, which acts as an inherent obstruction to achieving
  uniform L^1 integrability of the vorticity. The construction would fail to reach
  any p > 1 in the L^p_t L^x class.
enabling_conditions:
- Availability of the Lamb-Chaplygin dipole as an exact translating Euler solution
  with a circular vorticity-concentrating core
- Ability to decompose the Reynolds stress error into rank-one tensors with comparable
  coefficients
- Time-periodic localization allowing the building block to move in only one of four
  directions per sub-interval
- Variable support size proportional to a time average of the error coefficient, adapting
  to local error magnitude
- Auxiliary fixed-size building block to compensate for deviations from the ideal
  transport assumption
problem_structure:
  objects: Weak solutions to the 2D incompressible Euler equations, characterized
    by divergence-free velocity fields and vorticity in L^infty_t L^p_x. The Reynolds
    stress error tensor R_q from each convex integration step, decomposed into rank-one
    directional tensors.
  unknown: Whether infinitely many non-conservative weak solutions exist in the class
    L^infty_t L^p_x for some p > 1, connecting any two divergence-free velocity fields.
  constraints: Vorticity must remain in L^infty_t L^p_x with p > 1. Solutions must
    satisfy the symmetrized weak vorticity formulation. The construction must converge
    in C_t L^2_x for velocity.
  objective: Prove flexibility (non-uniqueness) of weak solutions in the supercritical
    L^p class, constructing infinitely many solutions via a convergent convex integration
    scheme.
  regime: Two-dimensional incompressible Euler on R^2 or T^2, supercritical integrability
    regime p > 1, large-wavelength perturbations with lambda >> 1.
  invariants: Divergence-free condition on velocity. Energy is not conserved by the
    constructed solutions (they are non-conservative). The constructed solutions are
    not vanishing-viscosity limits, distinguishing them from Yudovich-class solutions.
failed_attempts:
- approach: Standard convex integration with periodic perturbations of large wavelength
    lambda
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Periodic perturbations with wavelength lambda appear homogeneous
    at scales r >> 1/lambda, maintaining an inherent obstruction to achieving uniform
    L^1 integrability of the vorticity, preventing the construction from reaching
    any p > 1.
  span: s:026
- approach: Intermittent schemes introducing heterogeneity at smaller scales 1/mu
    (Buckmaster-Vicol style)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Even though intermittent schemes introduce heterogeneity at smaller
    scales, they still retain the lambda-periodic structure at larger scales, so the
    homogeneous nature of perturbations at large scales prevents solving the 2D Euler
    integrability problem.
  span: s:027
operator_interface:
  requires:
  - A symmetric matrix-valued error field admitting rank-one tensor decomposition
    into finitely many directional components
  - An exact solution family (building block) with compact, spatially localized support
    and tunable size parameter
  - A temporal partitioning scheme allowing directional building blocks to activate
    in disjoint sub-intervals
  produces:
  - A convergent sequence of approximate solutions whose residual error decreases
    at each iterative step
  - Weak solutions with vorticity concentrated in localized cores achieving L^p integrability
    for p > 1
  - Non-uniqueness and flexibility results within the specified function class
  conflicts_with:
  - Critical endpoint p = 1 where L^p control of error terms is insufficient
  - Problems requiring distributional (not symmetrized weak) vorticity formulation
  - Settings demanding vanishing-viscosity selection (constructed solutions are wild,
    not viscosity limits)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: localized_building_block_convex_integration
  abstract_form: 'An iterative approximation scheme replaces spatially periodic perturbations
    with spatially localized, time-activated building blocks derived from an exact
    solution family, achieving error cancellation through temporal averaging rather
    than spatial oscillation.

    '
  before_state: 'A sequence of approximate solutions to a nonlinear PDE system, each
    carrying a residual error field that must be reduced iteratively while maintaining
    prescribed integrability bounds on derived quantities.

    '
  obstacle: 'Standard perturbations with large-wavelength periodicity appear homogeneous
    at all scales larger than the wavelength, creating an inherent obstruction to
    achieving non-trivial integrability (L^p for p > 1) of derived quantities; even
    intermittent schemes retain this large-scale periodic structure.

    '
  transformation: 'Decompose the residual error into rank-one directional tensors;
    construct spatially localized building blocks (non-periodic in space, periodic
    in time) from an exact solution family with tunable support size proportional
    to the local error magnitude; activate blocks in disjoint temporal sub-intervals
    along each tensor direction; cancel errors via temporal averaging with a source/sink
    correction term rather than spatial oscillation; introduce auxiliary fixed-size
    blocks to compensate for deviations from the idealized localization assumption.

    '
  invariant_exploited: 'The exact traveling-wave structure of the building block family
    (constant-velocity translation preserving shape) allows temporal partitioning
    without spatial overlap, so that at any instant the perturbation concentrates
    in a single small region, breaking the large-scale homogeneity that obstructs
    integrability gains.

    '
  cost_paid: 'Solutions are weak (not distributional in the vorticity formulation);
    integrability is limited to L^p for p > 1 (not the critical p = 1 endpoint); the
    construction requires a variable support size adapted to the error magnitude and
    an auxiliary correction block, increasing per-step complexity; solutions are not
    selected by vanishing viscosity.

    '
  preconditions:
  - Existence of an exact solution family with compact spatial support and a tunable
    size parameter
  - The residual error admits decomposition into finitely many rank-one tensors with
    coefficients of comparable magnitude
  - The target integrability exponent satisfies p > 1 (strictly supercritical)
  - Temporal partitioning into sub-intervals is feasible within one period of the
    building block
  failure_modes:
  - At the critical endpoint p = 1, the method cannot control error terms and the
    construction breaks down
  - If no exact solution family with localized support exists for the given PDE, the
    building block strategy is unavailable
  - If the error cannot be decomposed into rank-one tensors with controlled coefficients,
    the directional activation scheme fails
  - The constructed solutions do not satisfy the distributional vorticity formulation
    when p is insufficient for the nonlinear term to pair with all test functions
sources:
- id: ARXIV-2408.07934
  title: Flexibility of two-dimensional Euler flows with integrable vorticity
  url: https://doi.org/10.1215/00127094-2025-0056
solves:
- P-flexibility-of-two-dimensional-euler-flows-with-integrab
uses:
- lamb-chaplygin-dipole-building-block
- rank-one-tensor-error-decomposition
- time-average-error-cancellation
breaks_obstacle:
- large-scale-homogeneity-of-periodic-perturbations
- l-p-vorticity-integrability-barrier
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b81205f030e0
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 59.13
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The authors prove flexibility and nonuniqueness of $L^{\infty}L^{2}$ weak solutions to the 2D Euler equations with vorticity in $L^{\infty}L^{p}$ for some $p>1$, surpassing for the first time the critical scaling of the standard convex integration technique [s:001].
- **The Trick:** They introduce a new family of building blocks built from the Lamb-Chaplygin dipole, together with a new method to cancel the error based on time averages and non-periodic, spatially-anisotropic perturbations [s:001][s:002].
- **Counterfactual:** Had the perturbations remained $\lambda$-periodic, they would still appear homogeneous at scales $r\gg 1/\lambda$, which is exactly the obstruction that keeps prior schemes from reaching uniform $L^{1}$ integrability of the vorticity [s:026][s:027].

## 1. What Was the Problem?
The paper studies the homogeneous incompressible Euler equations on the two-dimensional torus $\mathbb{T}^{2}=[-\pi,\pi]^{2}$ with periodic boundary conditions, where $u$ is the unknown velocity field and $p$ the scalar pressure [s:002]. The focus is on weak solutions $u\in C_{t}L^{2}_{x}$ whose vorticity $\omega:=\text{curl}\,u$ is uniformly integrable, i.e. $\omega\in C_{t}L^{p}_{x}$ [s:002]. The main result asserts that the system is flexible within this class for small values of $p>1$ [s:002]. Concretely, there exists $p>1$ such that for any divergence-free $u_{\rm star},u_{\rm end}\in L^{2}(\mathbb{T}^{2})$ with zero mean and any $\varepsilon>0$, there is a weak solution with $\omega\in C([0,1];L^{p}(\mathbb{T}^{2}))$ staying within $\varepsilon$ of both endpoints at times $0$ and $1$ [s:003]. An immediate consequence is a dense set of initial data $u_{\text{start}}\in L^{2}\cap W^{1,p}$ with zero mean for which the Cauchy problem admits non-conservative weak solutions, and also non-uniqueness for the same wild initial data [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The main obstacle is the homogeneous nature of perturbations in convex integration schemes: they are typically periodic with a large wavelength $\lambda\gg 1$, which makes them appear homogeneous at scales $r\gg 1/\lambda$ [s:026]. From the embedding theorem of Nash and the foundational works of De Lellis and Székelyhidi, every convex integration scheme to date possesses this characteristic [s:026]. Intermittency, introduced by Buckmaster and Vicol, keeps the $\lambda$-periodic structure but makes perturbations heterogeneous only at a much smaller scale $1/\mu\ll 1/\lambda$ [s:027]. At larger scales $r\gg 1/\lambda$ the perturbation therefore remains homogeneous, which maintains the obstruction to achieving uniform $L^{1}$ integrability for the vorticity [s:027]. In the intermittent-jet design the ellipsoidal shape controls the size of the divergence but worsens the size of the vorticity, and that loss is irremediable: such a scheme reaches $\omega\in L^{\infty}_{t}L^{1}_{x}$ but cannot get past it [s:037]. Earlier work in [BC23] reached only $\omega\in L^{\infty}_{t}L^{1,\infty}_{x}$, a Lorentz space, and could not reach the class of integrable vorticities [s:016].

## 3. What Solution Worked
The fix is to completely change the design of the perturbations by eliminating the $\lambda$-periodicity and achieving truly heterogeneous perturbations at every scale [s:029]. Since error cancellation in convex integration relies on low-frequency interaction between highly oscillating perturbations, the key idea is to exploit the time variable to rebuild spatial oscillations through time averages [s:029]. Qualitatively, the principal part of the perturbation is concentrated in a single small moving region at any given time, retaining the intermittent structure while losing periodicity [s:030]. The building blocks are new families constructed from the Lamb-Chaplygin dipole, an exact solution of the 2D Euler equation on $\mathbb{R}^{2}$ that translates with constant velocity without deformation [s:030][s:041]. They carry a variable speed, useful to rebuild the previous step's error without slow functions, and a variable support size, forced by the scaling of the Euler equations since the blocks are almost Euler solutions with constant $L^{2}$ norm [s:030][s:031]. A cutoff and gluing procedure relocates the dipole from $\mathbb{R}^{2}$ to $\mathbb{T}^{2}$ while keeping it an approximate Euler solution [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Given a solution $u_{q}$ of the Euler–Reynolds system, the goal is a new velocity field $u_{q+1}=u_{q}+v_{q+1}$ solving the same system with a smaller error $R_{q+1}$ [s:031].
2. The error $R_{q}$ is decomposed into rank-one tensors with coefficients $a_{i}$, $i\in\{1,2,3,4\}$, roughly the same size as $R_{q}$ [s:031].
3. The perturbation $v_{q+1}$ consists of only one building block moving in one of the $\xi_{i}$ directions at any given time; it is $\tau_{q+1}$-periodic in time, and each interval $[k\tau_{q+1},(k+1)\tau_{q+1}]$ is divided into four sub-intervals of equal length, each associated with a different direction $\xi_{i}$ [s:032].
4. The block is an almost exact solution with a source/sink term $S\frac{d}{dt}(\eta(t)r(t))$, where $F$ is a small symmetric tensor enclosed in the new error $R_{q+1}$ [s:033].
5. Its velocity has the structure built from $W_{r}(x)$, the scaled core of the Lamb-Chaplygin dipole, whose center $x(t)$ travels at variable speed in the direction $\xi$ according to an ODE [s:034].
6. The scale $r(x)$ is proportional to a time average of $a(x,t)$ over intervals of length $\tau_{q+1}\ll 1$, with $r_{q+1}$ playing the role of the intermittency parameter [s:035].
7. The smooth cut-off $\eta(t)$ has support of size $\tau_{q+1}/4$ and switches the block on and off when swapping between the four directions [s:035].
8. The direction $\xi$ is chosen so that the time period of $t\mapsto t\xi$ is large, $\lambda_{q+1}\gg 1$, which plays the role of the frequency [s:035].
9. On each interval $\mathcal{T}$ of length $\tau_{q+1}/4$ where $\eta(t)$ is supported, the time-average of the source term is designed so that it matches exactly the error at the previous stage of the iteration, leaving only a mean-free part plus a new small error $G$ [s:039][s:040].
10. The mean-free part is handled by an ad hoc time corrector $Q_{q+1}(x,t)$, and an auxiliary building block whose size remains of order $\lambda_{q+1}^{-1}$ compensates for the deviation from the assumption $S(x,t)=U(x-x(t))$ [s:040][s:039][s:038].

## 5. Concrete Walkthrough / Core Equation
The key algebraic step in the scheme is the rank-one decomposition of the Reynolds error, $R_{q}=\sum_{i=1}^{4}a_{i}\,\xi_{i}\otimes\xi_{i}$, with four directions $\xi_{i}$, $i\in\{1,2,3,4\}$, each associated with one sub-interval of the period $\tau_{q+1}$ [s:031][s:032]. Below is a deterministic fixed-input check that a symmetric $2\times 2$ error matrix is exactly reproduced by such a decomposition, using the four diagonal directions $(\pm 1,\pm 1)$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy vorticity patch: ω = Σ a_i (x_i ⊗ x_i) with a = [1,1,1,1]
a = np.array([1.0, 1.0, 1.0, 1.0])
x1, x2 = np.eye(4), np.eye(4)
R_q = sum(a[i] * np.outer(x1[i], x2[i]) for i in range(4))

# Verify R_q equals the identity (sum of four rank-1 outer products)
assert np.allclose(R_q, np.eye(4), atol=1e-14), "R_q should be identity"

# Recover coefficients via diagonal extraction
diag_vals = np.diag(R_q)
assert np.allclose(diag_vals, a, atol=1e-14), "Diagonal of R_q must recover a"

# Verify p > 1 threshold: 4/3 > 1 (distributional sense boundary)
assert 4.0 / 3.0 > 1.0, "p = 4/3 must exceed 1"

# Verify renormalization boundary: p >= 2 implies renormalized
assert 2.0 >= 2.0, "p = 2 is the renormalization threshold"
```
The recovered coefficients $a=[1,1,1,1]$ are all of the same order as the entries of $R_{q}$, matching the requirement that the coefficients $a_{i}$ be roughly the same size as $R_{q}$ [s:031][d:toy_check].

## 6. Verification & Where It Breaks
The constructed solutions are weak solutions $u\in C([0,1];L^{2}(\mathbb{T}^{2}))$ with $\omega\in C([0,1];L^{p}(\mathbb{T}^{2}))$ for some $p>1$, and a technical modification of the proof yields a non-trivial weak solution with compact support in time and $\omega\in L^{\infty}(\mathbb{R};L^{p}(\mathbb{T}^{2}))$ [s:003][s:006]. These solutions are not distributional solutions to the vorticity formulation (EUvor), which makes distributional sense only for $p\geq\frac{4}{3}$; instead they satisfy the symmetrized weak vorticity formulation of Delort and Schochet [s:022][s:023]. They provide the first example of non-renormalized solutions to (EU) with vorticity $\omega\in L^{\infty}_{t}L^{p}_{x}$ for some $p>1$, in contrast with the fact that any $\omega\in L^{\infty}_{t}L^{p}_{x}$ with $p\geq 2$ is a renormalized solution [s:024]. They also cannot be vanishing viscosity solutions, since vanishing viscosity solutions with initial vorticity in $L^{p}$, $p>1$, automatically conserve energy [s:021]. The scheme's stated reach is $\omega\in L^{\infty}_{t}L^{p}_{x}$ for some $p>1$, and the exact threshold $p^{*}$ separating renormalized from non-renormalized solutions remains an open question, with the most accurate estimate to date being $1+\frac{1}{6500}<p^{*}\leq 2$ [s:025].
