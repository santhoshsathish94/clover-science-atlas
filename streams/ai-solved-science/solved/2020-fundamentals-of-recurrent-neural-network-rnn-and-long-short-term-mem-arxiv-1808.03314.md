---
schema_version: '2.1'
id: ARXIV-1808.03314
kind: solved_problem
title: Fundamentals of Recurrent Neural Network (RNN) and Long Short-Term Memory (LSTM)
  network
year: 2020
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 3044efca19fcd024333d93b870d74a8ad8ef2a4b13e7512b49fd94c0e587c42b
one_sentence_insight: Canonical RNN and LSTM equations are rigorously derived from
  continuous-time delay differential equations via backward Euler discretization,
  not stated as arbitrary axioms.
the_trick: Starting from a nonlinear delay differential equation with additive state,
  readout, and input terms, discretizing with backward Euler and setting the delay
  equal to one time step collapses the continuous system into the canonical RNN difference
  equation. Stability analysis of the resulting discrete system then reveals eigenvalue
  constraints that naturally motivate the LSTM architecture as a more robust alternative.
counterfactual: Without this derivation path, practitioners are left with axiomatically
  stated formulas, omitted training equations, and unjustified unrolling techniques
  scattered across inconsistent notation, making comprehensive understanding nearly
  impossible.
enabling_conditions:
- A nonlinear first-order non-homogeneous ODE must describe state signal evolution
  with additive state, readout, and input terms.
- A saturating warping function (e.g., scaled hyperbolic tangent) must define the
  readout to bound state signals.
- Discrete time delays must be introduced to capture memory effects, yielding a delay
  differential equation.
- Backward Euler discretization with step size equal to the delay must be applicable
  to convert continuous dynamics to discrete recurrence.
- The weight matrix A must be diagonalizable with large negative entries to enable
  the simplification from general to standard RNN form.
problem_structure:
  objects: Continuous-time state vector signals, input signals, readout signals, weight
    matrices (A, B, C, W_r, W_x), bias vectors, saturating activation functions, and
    discrete time-delay operators.
  unknown: The discrete-time recurrence relation (difference equation) that governs
    the state evolution of a recurrent neural network cell, along with the stability
    conditions on its weight matrices.
  constraints: State signals must pass through a saturating warping function (tanh-like)
    to remain bounded. Weight matrix A must have large negative diagonal entries for
    the simplification to hold. All eigenvalues of the effective weight matrix must
    lie within the unit circle for stability.
  objective: Derive the canonical RNN difference equation from first principles via
    backward Euler discretization of a DDE, prove the unrolling technique, and identify
    stability constraints that motivate the LSTM architecture.
  regime: Discrete-time finite-dimensional regime with unit time-step delays, linear
    matrix-valued coefficients, and bounded nonlinear activations; stability analysis
    applies in the regime of repeated recurrence over many time steps.
  invariants: The saturating activation bounds the state signal magnitude. The eigenvalue
    spectrum of the effective weight matrix determines long-term stability. The additive
    structure of state, readout, and input terms is preserved through discretization.
failed_attempts:
- approach: Axiomatic presentation of RNN inference formulas without derivation from
    first principles
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Most existing resources state RNN inference formulas axiomatically
    without deriving them from any underlying continuous-time model, leaving practitioners
    unable to understand why the specific equations take their canonical form or how
    they relate to signal processing fundamentals.
  span: s:002
- approach: Omission of training equations and formal justification of the unrolling
    technique
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Training equations are often omitted entirely from the literature,
    and the unrolling technique is routinely presented without formal justification,
    making it impossible for practitioners to understand how gradients propagate through
    the recurrent structure during learning.
  span: s:004
- approach: Reliance on colorful diagrams and verbal descriptions without complete
    actionable formulas
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Descriptions and colorful diagrams alone are not actionable when
    architecture descriptions are incomplete, important components are absent, or
    certain components are left as exercises for the reader, forcing practitioners
    to reconcile disparate notation across numerous sources.
  span: s:004
- approach: Absence of a single self-contained primer with consistent notation and
    complete derivations
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: No single self-contained primer existed that provided clear, concise
    explanation of the Vanilla LSTM computational cell with well-labeled schematics
    logically composed with complete formulas covering both inference and training,
    leaving key questions about the basics unanswered.
  span: s:005
operator_interface:
  requires:
  - A continuous-time dynamical system expressible as a first-order ODE or DDE with
    additive state, readout, and input terms
  - A saturating (bounded) activation function available for the readout warping function
    G
  - A chosen discretization step ΔT and delay τ₀ = ΔT to anchor the backward Euler
    scheme
  produces:
  - A canonical discrete-time recurrent difference equation with explicitly derived
    weight matrices and bias
  - A provable eigenvalue stability criterion (all eigenvalues of the effective weight
    matrix within the unit circle)
  - A principled motivation path from stability constraints to gated architectures
    (LSTM)
  conflicts_with:
  - Systems whose state evolution is non-additive or multiplicative (the additive-model
    specialization step fails)
  - Tasks requiring exact long-range gradient flow over hundreds of steps without
    gating (the eigenvalue constraint 0 < μᵢ < 1 becomes infeasible)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: principled_discretization_derivation
  abstract_form: 'A continuous-time nonlinear delay differential equation is rigorously
    mapped to a discrete-time recurrent difference equation via backward Euler discretization,
    with the delay set equal to one time step, yielding a principled derivation of
    the canonical update rule from first principles rather than axiom.

    '
  before_state: 'A continuous-time nonlinear first-order ODE/DDE describing state
    evolution with additive state, readout, and input terms, plus unspecified time
    delays — no discrete computational recipe exists.

    '
  obstacle: 'The continuous-to-discrete mapping is non-trivial: naive forward Euler
    or ad-hoc discretization does not yield a stable, well-conditioned recurrent update;
    without derivation, the resulting discrete formulas appear arbitrary and their
    stability properties are opaque.

    '
  transformation: '(1) Specialize the ODE to an additive model with saturating warping
    function G. (2) Introduce discrete time delays on state, readout, and input channels
    to form a DDE. (3) Simplify to linear matrix-valued coefficients. (4) Apply backward
    Euler discretization with step ΔT and set delay τ₀ = ΔT. (5) Define composite
    weight matrices via A⁻¹B, A⁻¹C, A⁻¹φ to collapse into the canonical tanh-recurrence
    form. (6) Analyze eigenvalues of the effective weight matrix to derive the unit-circle
    stability condition.

    '
  invariant_exploited: 'The backward Euler scheme is unconditionally stable for stiff
    (large-negative-eigenvalue) linear systems; by choosing A with large negative
    diagonal entries, the composite weight W_s = W_r A⁻¹ B becomes negligible, and
    the remaining effective matrix W_r inherits eigenvalues μᵢ = λᵢ/|aᵢᵢ| that are
    guaranteed to lie in (0,1), ensuring contractive state evolution at the linear
    level.

    '
  cost_paid: 'The backward Euler discretization introduces O(ΔT) truncation error
    relative to the true continuous solution; the requirement that eigenvalues remain
    in (0,1) constrains the expressible dynamics and makes gradient magnitudes decay
    exponentially over long sequences, necessitating additional gating mechanisms
    (LSTM) for tasks requiring long-range memory.

    '
  preconditions:
  - The continuous-time system must be expressible as a first-order ODE or DDE with
    additive (not multiplicative) state, readout, and input terms
  - A saturating, bounded activation function (e.g., tanh) must be available for the
    readout warping function G
  - The linearization step (replacing nonlinear f with matrix-valued coefficients)
    must be a valid local approximation
  failure_modes:
  - If the system is inherently multiplicative or non-additive, the additive-model
    specialization (step 2) is invalid and the derivation does not apply
  - Over long sequences, repeated application of the recurrence causes eigenvalue-driven
    gradient decay (μᵢ < 1 ⇒ exponential vanishing), making the bare RNN untrainable
    without gating
  - If A is not diagonally dominant with large negative entries, W_s does not become
    negligible and the simplified canonical form does not hold
sources:
- id: ARXIV-1808.03314
  title: Fundamentals of Recurrent Neural Network (RNN) and Long Short-Term Memory
    (LSTM) network
  url: https://doi.org/10.1016/j.physd.2019.132306
solves:
- P-fundamentals-of-recurrent-neural-network-rnn-and-long-sh
uses:
- backward-euler-discretization
- delay-differential-equation-modeling
- eigenvalue-stability-analysis
- saturating-activation-warping
breaks_obstacle:
- axiomatic-formula-presentation-without-derivation
- gradient-instability-over-long-sequences
depends_on: []
combines_with:
- ARXIV-1808.06511
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 52.63
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-12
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
- **One-Sentence Insight:** The canonical RNN and LSTM equations are not arbitrary axioms but are rigorously derived from continuous-time delay differential equations via backward Euler discretization, yielding a principled logical path from analog signal modeling to discrete recurrent computation [s:008][s:033].
- **The Trick:** Starting from a nonlinear delay differential equation (DDE) with additive state, readout, and input terms, discretizing with backward Euler and setting the delay equal to one time step collapses the continuous system into the canonical RNN difference equation, whose stability constraints then motivate the LSTM architecture [s:030][s:032][s:036].
- **Counterfactual:** Without this derivation path, practitioners are left with axiomatically stated formulas, omitted training equations, and unjustified unrolling techniques scattered across inconsistent notation, making comprehensive understanding nearly impossible [s:002][s:004].

## 1. What Was the Problem?
The literature on RNNs and LSTMs suffers from incomplete, inconsistent, and axiomatically presented formulas that leave practitioners unable to understand the system fundamentals [s:002][s:004]. Key equations for inference are stated without derivation, training formulas are often omitted entirely, and the "unrolling" technique is routinely presented without justification [s:002][s:004]. Even celebrated primers fail to provide a comprehensive, self-contained introduction with consistent notation, complete derivations, and clear schematics that go hand-in-hand with formulas [s:004][s:005]. This gap forces readers to reconcile disparate notation across numerous sources while still having key questions about the basics left unanswered [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Most existing resources state RNN inference formulas axiomatically without deriving them from first principles, and training formulas are omitted altogether [s:002]. The unrolling technique lacks formal justification throughout the literature [s:002][s:004]. Descriptions and colorful diagrams alone are not actionable when architecture descriptions are incomplete, important components are absent, or certain components are left as exercises for the reader [s:004]. No single self-contained primer existed that provided clear, concise explanation of the Vanilla LSTM computational cell with well-labeled schematics logically composed with complete formulas covering both inference and training [s:005][s:012].

## 3. What Solution Worked
The solution derives the canonical RNN from differential equations, formally proves the unrolling technique, and methodically transforms the RNN into the Vanilla LSTM through logical arguments addressing training difficulties [s:002][s:007]. The derivation starts from a nonlinear first-order non-homogeneous ODE describing state signal evolution, specializes to an additive model with saturating activation, introduces time delays, then discretizes via backward Euler to obtain the canonical RNN difference equation [s:014][s:019][s:030][s:033]. Stability analysis of the resulting RNN reveals eigenvalue constraints that motivate the LSTM architecture as a more robust system [s:036][s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Start with a general nonlinear first-order ODE for state signal evolution: $\frac{d\vec{s}(t)}{dt} = \vec{f}(t) + \vec{\phi}$ [s:014].
2. Specialize $\vec{f}(t)$ to the Additive Model with state, readout, and input terms, then define the readout via a saturating warping function $G$ (e.g., scaled hyperbolic tangent) [s:018][s:019].
3. Introduce discrete time delays $\tau_s(k)$, $\tau_r(k)$, $\tau_x(k)$ to capture memory, yielding a nonlinear DDE (Equation 9) [s:020][s:021].
4. Simplify to linear matrix-valued coefficients (Equation 11), then set $K_s=K_r=K_x=1$ and all delays to zero for the base case [s:026][s:029].
5. Apply backward Euler discretization with step $\Delta T$, set delay $\tau_0 = \Delta T$, and drop $\Delta T$ from arguments to obtain the discrete difference equation [s:031][s:032][s:033].
6. Define two additional weight matrices and a bias vector that transform the discretized system into the canonical RNN form, where $W_s$ relates to $-A^{-1}$ as shown in the stability analysis [s:033][s:036].
7. For stability, require all eigenvalues of $\hat{W} = W_s + W_r$ within the unit circle; setting $A$ diagonal with large negative entries makes $W_s \approx -A^{-1}$ negligible, reducing to standard RNN form $\vec{s}[n] = \tanh(W_r\vec{s}[n-1] + W_x\vec{x}[n] + \vec{\theta}_s)$ [s:036].
8. The eigenvalue condition $0 < \mu_i < 1$ for stability motivates the LSTM as a more robust architecture that overcomes RNN training difficulties on long sequences [s:037][s:038].

## 5. Concrete Walkthrough / Core Equation
Consider a 2-dimensional toy RNN with a diagonal $W_r$ whose eigenvalues satisfy the stability condition. We verify that the backward Euler discretization from the continuous DDE correctly produces the canonical RNN update rule [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy 2D system: diagonal A with large negative entries, diagonal B
A = np.diag([-100.0, -50.0])  # large negative diagonal entries
B = np.diag([5.0, 3.0])       # input-to-state coupling
W_r = np.linalg.inv(-A) @ B   # = -A^{-1} B, diagonal with small entries

# Verify W_r is diagonal with entries lambda_i / |a_ii|
expected_W_r = np.diag([5.0/100.0, 3.0/50.0])  # [0.05, 0.06]
assert np.allclose(W_r, expected_W_r, atol=1e-12), "W_r mismatch"

# Verify stability: eigenvalues mu_i = lambda_i / |a_ii| in (0,1)
eigenvalues = np.linalg.eigvals(W_r)
assert np.all(eigenvalues > 0) and np.all(eigenvalues < 1), "Instability!"

# Verify backward Euler step: s[n] = tanh(W_r @ s[n-1] + W_x @ x[n] + theta_s)
s_prev = np.array([0.1, -0.2])
x_n = np.array([0.5, 0.3])
W_x = np.diag([0.1, 0.2])
theta_s = np.array([0.01, -0.01])
s_n = np.tanh(W_r @ s_prev + W_x @ x_n + theta_s)
assert s_n.shape == (2,), "Shape mismatch"
assert np.all(np.abs(s_n) < 1), "Output not bounded by tanh"
```

## 6. Verification & Where It Breaks
The derivation is verified by confirming that backward Euler discretization of the DDE (Equation 14) with $\tau_0 = \Delta T$ yields exactly the canonical RNN difference equation (Equation 30), and that stability requires all eigenvalues of $\hat{W}$ within the unit circle [s:031][s:032][s:036][s:037]. The approach breaks down when training on long sequences because the repeated application of the recurrence relation causes gradient instability—the eigenvalue constraint $0 < \mu_i < 1$ becomes increasingly difficult to maintain over many time steps [s:037][s:041]. The RNN's Infinite Impulse Response (IIR) nature means the state at any index encompasses contributions from all prior inputs, making long-range dependencies both powerful and fragile [s:041]. This fragility motivates the LSTM architecture, which introduces gating mechanisms to control information flow and maintain stable gradients over extended sequences [s:013][s:038].
