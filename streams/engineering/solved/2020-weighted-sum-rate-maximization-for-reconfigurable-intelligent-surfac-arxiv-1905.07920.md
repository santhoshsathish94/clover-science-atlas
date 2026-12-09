---
schema_version: '2.1'
id: ARXIV-1905.07920
kind: solved_problem
title: Weighted Sum-Rate Maximization for Reconfigurable Intelligent Surface Aided
  Wireless Networks
year: 2020
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7a472adaae8ed94707d12d14e953de91abfd920b0b6c430328c6d93b2f3914c4
one_sentence_insight: Decoupling active and passive beamforming via Lagrangian dual
  transform and fractional programming, then projecting continuous phase-shift solutions
  onto discrete levels, solves IRS-aided WSR maximization without SDR.
the_trick: The logarithmic WSR objective is converted into a tractable auxiliary-variable
  form via a Lagrangian dual transform, and the ratio non-convexity is resolved by
  a quadratic transform from fractional programming, yielding closed-form updates
  for both beamforming vectors and auxiliary variables in an alternating loop. For
  the passive beamforming subproblem, the convex relaxation is solved in closed form
  and then projected onto the nearest discrete phase-shift level (NPP), sidestepping
  the O(N⁶) SDR bottleneck entirely.
counterfactual: Without the dual and fractional-programming transforms, the joint
  non-convex WSR objective over coupled beamforming matrices remains intractable with
  no closed-form updates available. Without the NPP projection, discrete phase-shift
  design would require either heuristic quantization with unpredictable performance
  loss or O(N⁶) semidefinite relaxation that does not scale to large IRS arrays.
enabling_conditions:
- Perfect channel state information (CSI) at both the base station and the IRS
- The passive beamforming objective f₄(θ) is a concave quadratic function of θ because
  the matrix U (sum of positive-semidefinite outer products) preserves positive-definiteness
- The alternating optimization loop is monotonically nondecreasing in objective value,
  guaranteeing convergence
- IRS elements share a common phase-shift codebook so that per-element projection
  onto discrete levels is separable
problem_structure:
  objects: Transmit beamforming matrix W (M×K complex, M BS antennas, K single-antenna
    users), IRS reflection-coefficient vector θ (N complex entries, N IRS elements),
    BS-IRS channel matrix G, cascaded BS-IRS-user channel matrices, direct BS-user
    channel vectors, and auxiliary SINR variables α_k and β_k introduced by the dual
    and fractional transforms.
  unknown: The joint active beamforming matrix W and passive reflection-coefficient
    vector θ that maximize the weighted sum-rate of all users.
  constraints: BS transmit power budget (sum of squared beamforming norms ≤ P_max);
    each IRS element modulus bounded by unity (|θ_n| ≤ 1); discrete phase-shift levels
    are equally spaced points on the unit circle determined by hardware bit-resolution.
  objective: Maximize the weighted sum-rate (WSR) — a sum of logarithms of SINR ratios
    — which couples W and θ through the cascaded channel, making the problem non-convex
    in both variable blocks simultaneously.
  regime: Finite-dimensional multiuser MISO downlink with potentially massive IRS
    element count N; the algorithm must scale efficiently with N, ruling out methods
    whose complexity grows as O(N⁶).
  invariants: The objective function value is monotonically nondecreasing across alternating-optimization
    iterations; the modulus constraint |θ_n| = 1 (or ≤ 1) is preserved at every update;
    the rank-one structure of the beamforming solution is maintained by closed-form
    MRC-style updates.
failed_attempts:
- approach: Semidefinite relaxation (SDR) for joint beamforming or passive beamforming
    design
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: SDR has computational complexity of O(N⁶) because the number of involved
    variables is quadratic in the number of reflection elements, and extracting a
    rank-one solution from the SDR optimum is NP-hard in general, making it unscalable
    for large IRS arrays.
  span: s:008
- approach: Low-complexity approach exploiting the rank-one BS-IRS channel assumption
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The method relies on a rank-one BS-IRS channel model that does not
    hold in the general channel model, so it cannot be applied to the broader multiuser
    MISO downlink scenario addressed in the paper.
  span: s:008
- approach: Heuristic quantization of continuous phase-shift solutions for discrete
    IRS hardware
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Solving the continuous problem numerically and then heuristically
    rounding to discrete levels yields unpredictable performance loss because the
    rounding error is not controlled by any optimality or convergence guarantee.
  span: s:007
- approach: Alternating optimization method designed for single-user MISO
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The single-user alternating optimization method could not be directly
    extended to the multiuser WSR problem because the coupled objective across multiple
    users introduces inter-user interference terms absent in the single-user case.
  span: s:007
operator_interface:
  requires:
  - A coupled non-convex objective that factorizes into a sum of concave functions
    of disjoint variable blocks after an auxiliary-variable lift
  - A constraint set on at least one block that is either convex or a finite discrete
    subset of a continuous manifold admitting a nearest-point projection
  - Closed-form or low-complexity solvability of each block subproblem when the other
    blocks are held fixed
  produces:
  - A monotonically nondecreasing sequence of objective values guaranteeing convergence
    to a stationary point of the original coupled problem
  - Per-block closed-form or near-closed-form update rules that avoid semidefinite
    relaxation or other O(N^6) procedures
  conflicts_with:
  - When the coupling between variable blocks cannot be decoupled by any auxiliary-variable
    lift (e.g., multiplicative coupling that survives fractional programming)
  - When the discrete feasible set has no efficient nearest-point projection (e.g.,
    combinatorial or non-Euclidean discrete structures)
  - When the concave subproblem in a block is itself non-convex after fixing the other
    blocks, breaking the closed-form solvability precondition
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'A coupled non-convex optimization over two variable blocks is solved
    by introducing auxiliary variables via a Lagrangian dual transform and a fractional-programming
    quadratic transform to decouple the blocks, then alternating closed-form block
    updates with a nearest-point projection onto a discrete feasible set for the passive
    block.

    '
  before_state: 'A joint optimization problem over two interdependent variable blocks
    **W** and **Θ**, where the objective is a non-convex function coupling both blocks
    through logarithmic ratio terms, and at least one block is constrained to a non-convex
    discrete feasible set.

    '
  obstacle: 'The non-convex coupling in the objective prevents simultaneous closed-form
    optimization of both blocks, and the discrete constraint set on one block rules
    out convex relaxation; existing semidefinite relaxation scales as O(N^6) and is
    intractable for large problem sizes.

    '
  transformation: '(1) Introduce auxiliary SINR variables α via a Lagrangian dual
    transform to convert the logarithmic coupled objective into a tractable form.
    (2) Apply a quadratic transform from fractional programming to resolve ratio non-convexity,
    yielding closed-form updates for each block independently. (3) For the discrete-constrained
    block, solve the convex relaxation in closed form and project onto the nearest
    feasible discrete point (NPP), accepting the projection only when the objective
    is nondecreasing.

    '
  invariant_exploited: 'The quadratic expansion identity |b + θᴴa|² = |b|² + 2Re(b*θᴴa)
    + θᴴaaᴴθ, which renders the passive-block subproblem a concave QCQP in θ because
    aaᴴ is positive semi-definite and the sum over all terms preserves this property;
    additionally, the monotone nondecreasing objective property of alternating optimization
    guarantees convergence to a stationary point.

    '
  cost_paid: 'The NPP projection onto the discrete feasible set sacrifices global
    optimality (the projected solution is not guaranteed to be a local optimum of
    the original non-convex problem); the LDD closed-form solution for the convex
    case still requires O(N³) matrix inversion per iteration; the entire framework
    assumes perfect knowledge of all channel state information, which is an idealization
    that may not hold in practice.

    '
  preconditions:
  - The coupled objective must be decomposable into concave subproblems in each variable
    block after the auxiliary-variable lift (Lagrangian dual + fractional programming
    transforms)
  - The discrete feasible set must admit an efficient nearest-point projection (e.g.,
    equally spaced points on the unit circle for phase shifters)
  - Each block subproblem must admit a closed-form or polynomial-time solvable update
    when the other block is fixed
  - Perfect channel state information for all links must be available at the optimizer
  failure_modes:
  - If the auxiliary-variable lift fails to fully decouple the blocks (e.g., residual
    multiplicative coupling survives the fractional programming transform), the alternating
    optimization does not yield closed-form updates
  - If the discrete feasible set is combinatorial or lacks a Euclidean nearest-point
    projection, the NPP step is undefined or suboptimal
  - The alternating optimization converges only to a stationary point, not a global
    optimum; poor initialization can lead to suboptimal solutions
  - The perfect-CSI assumption is violated in practical settings, degrading performance
    unpredictably
sources:
- id: ARXIV-1905.07920
  title: Weighted Sum-Rate Maximization for Reconfigurable Intelligent Surface Aided
    Wireless Networks
  url: https://doi.org/10.1109/twc.2020.2970061
solves:
- P-weighted-sum-rate-maximization-for-reconfigurable-intell
uses:
- lagrangian-dual-transform
- fractional-programming-quadratic-transform
- alternating-block-coordinate-optimization
- nearest-point-projection-onto-discrete-feasible-set
breaks_obstacle:
- nonconvex-coupled-ratio-objective
- nonconvex-discrete-constraint-set
- sdr-scalability-wall
depends_on: []
combines_with:
- W2107396783
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 50.92
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-14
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
- **One-Sentence Insight:** The weighted sum-rate maximization for an IRS-aided multiuser MISO downlink can be solved by decoupling active and passive beamforming via a Lagrangian dual transform and then applying fractional programming to obtain closed-form updates in an alternating optimization loop [s:002][s:009].
- **The Trick:** Relax the discrete/continuous reflection-coefficient constraint to an ideal convex set, solve the resulting concave QCQP in closed form, then project the solution onto the nearest feasible discrete point — a method called nearest point projection (NPP) — which avoids the O(N⁶) SDR bottleneck entirely [s:010][s:036][s:037].
- **Counterfactual:** Without the Lagrangian dual transform and fractional programming decoupling, the joint optimization of the non-convex WSR objective over both beamforming matrices remains intractable, and without the NPP projection trick, discrete phase-shift design would require either heuristic quantization with unpredictable performance loss or O(N⁶) semidefinite relaxation that does not scale to large IRS arrays [s:007][s:008][s:035].

## 1. What Was the Problem?
The paper addresses joint active and passive beamforming design in an IRS-aided multiuser MISO downlink system, where a multi-antenna base station serves multiple single-antenna users with the help of an IRS deployed to overcome deep fading and shadowing on direct links [s:004]. The objective is to maximize the weighted sum-rate (WSR) of all users by jointly optimizing the transmit beamforming matrix **W** at the BS and the reflection-coefficient matrix **Θ** at the IRS, subject to a BS transmit power constraint [s:021]. The problem is non-convex for two fundamental reasons: the WSR objective involves a logarithmic function of SINR ratios that couple **W** and **Θ**, and the reflection-coefficient constraint set for practical discrete phase shifters is itself non-convex [s:022]. The IRS elements can only shift the incident signal to discrete phase levels due to hardware limitations, making the feasible set **F₃** a finite set of equally spaced points on the unit circle rather than a continuous manifold [s:020]. Additionally, the number of IRS elements N can be massive, so any algorithm must scale efficiently with N [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work on IRS beamforming fell into two camps, each with a critical limitation. First, existing joint beamforming designs either minimized transmit power via semidefinite relaxation (SDR) or maximized sum-rate/energy efficiency using zero-forcing beamforming at the BS, but none addressed the WSR maximization problem [s:006]. Second, for the passive beamforming subproblem specifically, SDR has computational complexity of O(N⁶) because the number of involved variables is quadratic in the number of reflection elements, and extracting a rank-one solution from the SDR optimum is NP-hard in general — making SDR unscalable for large IRS arrays [s:008][s:035]. An alternative low-complexity approach exploiting the rank-one BS-IRS channel assumption was proposed but is not applicable to the general channel model [s:008]. For discrete phase shifters, one prior method solved the continuous problem numerically and then heuristically quantized the result, with unpredictable performance loss, while another alternating optimization method for single-user MISO could not be directly extended to the multiuser WSR problem [s:007]. The core bottleneck was thus the combination of a non-convex coupled objective and a non-convex discrete constraint set, with no scalable algorithm available for either simultaneously [s:022].

## 3. What Solution Worked
The authors propose an iterative alternating optimization algorithm that decouples the joint problem into three tractable subproblems solved in sequence: update the auxiliary SINR variables **α**, then optimize **W** via fractional programming, then optimize **Θ** via a QCQP solved with closed-form or low-complexity methods [s:009][s:025]. The Lagrangian dual transform converts the logarithmic WSR objective into a tractable form, and the quadratic transform from fractional programming resolves the ratio non-convexity, yielding closed-form expressions for both the auxiliary variables and the beamforming vectors [s:023][s:026][s:027]. For the passive beamforming subproblem, three algorithms are designed that work across all three reflection-coefficient models (ideal, continuous, discrete): a Lagrangian dual decomposition (LDD) method for the convex ideal case, a nearest point projection (NPP) method that solves the convex relaxation and projects onto the discrete feasible set, and an iterative coordinate-wise updating method that finds a local optimum with very low complexity [s:010][s:036][s:037][s:041][s:042]. All algorithms avoid SDR and achieve closed-form or near-closed-form solutions at each step [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Lagrangian dual transform on the WSR objective:** The logarithmic WSR objective is transformed by introducing auxiliary variables α_k for each user's SINR, converting the original problem (P1) into an equivalent form (P1') that is more tractable [s:023].
2. **Alternating optimization framework:** With α fixed, the problem decouples into subproblems for **W** and **Θ** that are solved alternately; after each update, α is refreshed, and the process repeats until convergence [s:025][s:032].
3. **Active beamforming via fractional programming:** Given fixed **Θ** and **α**, the combined channel for each user is formed, and the quadratic transform introduces auxiliary variables β_k to convert the multiple-ratio fractional program into a biconvex problem (P2a), yielding closed-form updates for both β_k and **w**_k [s:026][s:027].
4. **Passive beamforming as QCQP:** Given fixed **W** and **α**, the objective becomes a concave quadratic function f₄(**θ**) of the reflection vector **θ**, subject to element-wise modulus constraints, forming a QCQP (P4) [s:029][s:031].
5. **Ideal RC case — LDD with closed-form solution:** When the constraint is convex (|θ_n|² ≤ 1), Lagrangian dual decomposition yields a closed-form optimal **θ°** = (**U** + Σλ_n **e**_n**e**_nᴴ)⁻¹**ν**, with dual variables found via the ellipsoid method [s:038][s:039].
6. **Discrete RC case — NPP projection:** The convex solution is projected onto the nearest feasible discrete point by rounding each phase angle to the closest discrete level, with a convergence guarantee requiring the objective to be nondecreasing after projection [s:037][s:040].
7. **Low-complexity iterative updating:** Each element θ_n is optimized individually while others are held fixed, exploiting the quadratic structure of f₄(**θ**) to obtain a closed-form update per element, achieving a local optimum with complexity far below O(N⁶) [s:041][s:042].

## 5. Concrete Walkthrough / Core Equation
We verify the key algebraic identity used in the passive beamforming derivation: the expansion of |b_{i,k} + **θ**ᴴ**a**_{i,k}|² into a quadratic form in **θ**, which is the step that transforms the objective into the concave QCQP structure [s:029][s:030]. Specifically, for a single user (K=1) and a single transmit beam (i=1), we have |b + **θ**ᴴ**a**|² = |b|² + 2Re(b* **θ**ᴴ**a**) + **θ**ᴴ**a a**ᴴ**θ**. We construct a tiny 3-element example with known vectors and verify this identity numerically. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# [d:toy_check] Define a 3-element reflection vector and small test vectors
theta = np.array([0.5 + 0.3j, 0.2 - 0.7j, 0.9 + 0.1j])
a = np.array([1.0 + 0.5j, 0.3 - 0.2j, 0.8 + 0.1j])
b = 0.4 + 0.6j  # scalar b_{i,k}

# [d:toy_check] Direct computation: |b + theta^H a|^2
lhs = abs(b + np.dot(np.conj(theta), a))**2

# [d:toy_check] Quadratic expansion: |b|^2 + 2*Re(conj(b)*theta^H a) + theta^H (a a^H) theta
rhs = (abs(b)**2
       + 2 * np.real(np.conj(b) * np.dot(np.conj(theta), a))
       + np.dot(np.conj(theta), np.outer(a, np.conj(a)) @ theta).real)

# [d:toy_check] Verify the identity |b + theta^H a|^2 = |b|^2 + 2Re(b* theta^H a) + theta^H a a^H theta
assert np.isclose(lhs, rhs, atol=1e-12), f"Mismatch: {lhs} vs {rhs}"
```

This identity is the algebraic foundation that makes f₄(**θ**) a concave quadratic function of **θ**, since **a**_{i,k}**a**_{i,k}ᴴ is positive-definite and the sum **U** over all i,k preserves positive-definiteness [s:031].

## 6. Verification & Where It Breaks
Simulation results verify that the proposed algorithms achieve significant capacity gains against benchmark schemes, that continuous phase shifters perform nearly as well as ideal RC, and that even 2-bit phase shifters work well with only small performance degradation [s:012]. The alternating optimization algorithm is guaranteed to converge because the objective function is monotonically nondecreasing after each iteration, provided the RC update satisfies the condition in Proposition 1 (equation 29) [s:032][s:033]. However, the NPP projection solution is not guaranteed to be a local optimum of the original non-convex problem — it only updates **θ** when the convergence condition is met [s:040]. The LDD method, while exact for the convex case, still carries O(N⁶) complexity due to matrix inversion, making it impractical for large N; the iterative updating method was designed specifically to overcome this scalability issue [s:041]. The entire framework assumes perfect CSI at both the BS and IRS, which is acknowledged as an idealistic assumption — the algorithms serve as a theoretical performance reference and as training labels for machine learning-based designs, but practical CSI acquisition at the IRS remains an open challenge [s:017].
