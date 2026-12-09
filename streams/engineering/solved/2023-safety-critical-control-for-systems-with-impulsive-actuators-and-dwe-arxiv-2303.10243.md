---
schema_version: '2.1'
id: ARXIV-2303.10243
kind: solved_problem
title: Safety-Critical Control for Systems with Impulsive Actuators and Dwell Time
  Constraints
year: 2023
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f526116c7af8a1be27d33479f7fb64d369deb4572fe46123d9744f28257b03a8
one_sentence_insight: Safety and stability for impulsive-actuator systems can be certified
  by checking predicted future states at the next decision opportunity rather than
  demanding contraction at every instant.
the_trick: Replace the standard CBF derivative condition with a prediction-based upper-bound
  function ψ_h that guarantees the CBF function stays non-positive over the entire
  dwell interval, even though no control can be applied during coasting. Pair this
  with a one-step MPC stability check that only requires the Lyapunov function to
  be non-increasing at impulse opportunities, eliminating the need for exponential
  decay rates during uncontrolled flows.
counterfactual: Without dwell-time-aware prediction, a controller that only checks
  safety at the instant of the impulse would let the state drift outside the safe
  set during the long coasting phase, violating forward invariance. Without the one-step
  MPC relaxation, the exponential contractivity requirements at jumps conflict with
  practical spacecraft controllers that tolerate weaker jump conditions.
enabling_conditions:
- The flow operator p(τ, t, x) and a tight upper-bound function ψ_h must be computable
  in closed form or efficiently approximated.
- The dwell time ΔT must be fixed and known so the prediction horizon in ψ_h(t+ΔT,
  ·) is well-defined.
- The flow and jump maps must be known and single-valued (no model uncertainty or
  differential inclusions).
- The sampling period Δt and dwell time ΔT must satisfy ΔT ≥ Δt so impulse opportunities
  align with the decision grid.
problem_structure:
  objects: 'A hybrid dynamical system with continuous flow ẋ = f(t,x) punctuated by
    discrete jumps x⁺ = g(t,x,u) at impulse opportunities. A timer variable σ tracks
    elapsed time since the last impulse. A CBF function h defines the safe set S_h(t)
    = {x : h(t,x) ≤ 0}. A Lyapunov function V measures distance to the origin.'
  unknown: A discrete-time control law u that selects whether to fire an impulse (u
    ≠ 0) or coast (u = 0) at each impulse opportunity, subject to safety and stability
    constraints.
  constraints: Impulses are instantaneous state jumps. A minimum dwell time ΔT must
    elapse between consecutive impulses. The controller is sampled at fixed period
    Δt. Between impulses the system flows uncontrolled. The safe set must remain forward-invariant
    for all time, not just at decision instants.
  objective: Render the origin asymptotically stable while guaranteeing forward invariance
    of the safe set S_h(t) for all continuous flow and discrete jump transitions.
  regime: Hybrid time regime with aperiodic, sparsely-actuated jumps governed by fixed
    dwell-time constraints; the problem is non-asymptotic in ΔT (dwell time is a fixed
    design parameter, not a limit).
  invariants: The timer σ resets to zero at each impulse and must reach ΔT before
    the next impulse is permitted. The CBF function h must remain non-positive at
    all times (not just at decision points). The Lyapunov function V must be non-increasing
    across impulse opportunities.
failed_attempts:
- approach: Standard hybrid CBF framework requiring flow-map tangent cone conditions
    and jump-map self-mapping conditions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing hybrid CBF conditions enforce that the flow map lies in
    the tangent cone of the safe set and the jump map sends the set into itself, but
    they have no mechanism to enforce a minimum dwell time between impulses, making
    them inapplicable to systems with mandatory coasting periods.
  span: s:007
- approach: Standard continuous-time or sampled-data CBF theory with continuous or
    zero-order-hold inputs
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Standard CBF theory assumes the input acts continuously or via zero-order
    hold, not via instantaneous state jumps followed by a mandatory coasting period,
    so the derivative-based safety condition cannot capture the uncontrolled flow
    between impulses.
  span: s:005
- approach: Prior impulsive-system stability results requiring exponentially bounded
    divergence during flows and rapid exponential contractivity at jumps
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior impulsive stability results demand exponentially bounded divergence
    during flows paired with rapid exponential contractivity at jumps, which are overly
    restrictive assumptions that conflict with practical spacecraft controllers tolerating
    weaker jump conditions and aperiodic sparsely-actuated jumps.
  span: s:011
operator_interface:
  requires:
  - A known deterministic flow map f(t,x) governing continuous evolution between discrete
    actuation events
  - A known jump map g(t,x,u) parameterized by a bounded control input u
  - A fixed, known minimum dwell time ΔT between consecutive actuation events
  - A computable upper-bound function ψ_h that majorizes the safety function h over
    any flow interval [t, τ]
  - A candidate Lyapunov function V whose predicted future value can be evaluated
    via the flow and jump maps
  produces:
  - Forward invariance of the safe set S_h(t) for all continuous flow and discrete
    jump times
  - Uniform stability of the origin certified by non-increase of V at each decision
    opportunity
  - A feasible control input u at each impulse opportunity satisfying both safety
    and stability constraints simultaneously
  conflicts_with:
  - Systems where the dwell time ΔT is uncertain, time-varying, or state-dependent
  - Systems with unknown or stochastic flow/jump maps where ψ_h cannot be deterministically
    bounded
  - Problems requiring continuous-time feedback rather than discrete impulse actuation
  - Safe sets so restrictive that the ITCBF condition ψ_h(t+ΔT, t, g(x,u)) ≤ 0 has
    no feasible u for any x ∈ S_h
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'Replace instantaneous safety/stability certification with a prediction-based
    condition evaluated at the next feasible decision opportunity, guaranteeing constraint
    satisfaction over the entire uncontrolled interval between discrete actuation
    events.

    '
  before_state: 'A hybrid dynamical system with continuous flow, discrete state jumps,
    and a mandatory minimum dwell time between jumps, where standard safety certificates
    require conditions at every instant and standard stability certificates require
    exponential decay rates incompatible with aperiodic jumps.

    '
  obstacle: 'The controller cannot act during the dwell interval, yet safety and stability
    must hold continuously; existing frameworks either ignore the dwell constraint
    or demand overly restrictive contraction conditions that conflict with sparse
    actuation.

    '
  transformation: 'Define an upper-bound function ψ_h that majorizes the safety function
    over any flow interval, then enforce ψ_h ≤ 0 at the next decision opportunity
    (after predicted flow + jump) rather than at every instant; pair with a one-step
    MPC condition requiring the Lyapunov function to be non-increasing at each decision
    point.

    '
  invariant_exploited: 'The composition of the flow map and jump map over a fixed
    dwell interval defines a deterministic prediction operator; if this operator maps
    the safe set into itself and the Lyapunov function is non-increasing at decision
    points, forward invariance and uniform stability follow without requiring pointwise
    derivative conditions.

    '
  cost_paid: 'Requires solving or tightly bounding the flow ODE over the full dwell
    interval at every optimization step; conservatism increases when ψ_h is loose;
    computational cost scales with prediction horizon length ΔT and dynamics complexity.

    '
  preconditions:
  - Flow and jump maps are known, deterministic, and single-valued
  - Dwell time ΔT is fixed and known a priori
  - A tight upper-bound function ψ_h exists and is computable in closed form or via
    efficient approximation
  - Decision opportunities occur at known, regularly sampled times
  failure_modes:
  - Uncertain or variable dwell time invalidates the fixed prediction horizon in ψ_h(t+ΔT,
    ·)
  - Loose upper bounds ψ_h render the safe set empty by making the ITCBF condition
    infeasible for all states
  - Complex or high-dimensional flow maps make ψ_h computation intractable within
    the optimization loop
  - Model mismatch between the predicted flow and actual dynamics causes silent safety
    violations during coasting
sources:
- id: ARXIV-2303.10243
  title: Safety-Critical Control for Systems with Impulsive Actuators and Dwell Time
    Constraints
  url: https://arxiv.org/abs/2303.10243
solves:
- P-safety-critical-control-for-systems-with-impulsive-actua
uses:
- control-barrier-function-safety-certification
- model-predictive-control-one-step-stability
- hybrid-systems-timer-augmentation
- flow-map-upper-bound-prediction
breaks_obstacle:
- dwell-time-blind-cbf-infeasibility
- exponential-decay-impulsive-stability-overconstraint
- uncontrolled-coasting-phase-safety-violation
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 56.84
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** When actuators fire only as instantaneous impulses and must rest for a minimum dwell time ΔT, safety and stability can still be certified by checking predicted future states at the *next* decision opportunity rather than demanding contraction at every instant [s:002][s:032].
- **The Trick:** Replace the standard CBF condition (which requires the derivative of h to be negative) with a *prediction-based* condition: use an upper-bound function ψ_h to guarantee that the state stays inside the safe set for the entire dwell interval, even though no control can be applied during that interval [s:027][s:029].
- **Counterfactual:** Without the dwell-time-aware prediction, a controller that only checks safety at the instant of the impulse would let the state drift outside the safe set during the long coasting phase, violating forward invariance [s:009][s:007].

## 1. What Was the Problem?

Spacecraft with chemical thrusters evolve via ODEs punctuated by impulsive velocity changes, and thrusters cannot fire again until a minimum dwell time ΔT has elapsed after the last impulse [s:013][s:014]. The controller is sampled at fixed period Δt, but impulses are only permitted at sample times that are at least ΔT apart, creating a hybrid system with time-dependent jumps [s:015][s:016]. The core problem is to design a control law u that (1) keeps the state inside a safe set S_safe(t) for all time, and (2) renders the origin asymptotically stable, despite the fact that control can only be applied at discrete, aperiodic impulse opportunities [s:019]. This is fundamentally harder than standard CBF problems because between impulses the system flows uncontrolled, and the controller cannot react until the dwell time expires [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing hybrid CBF work (e.g., references in [s:006][s:007]) requires two conditions: the flow map lies in the tangent cone of the safe set, and the jump map sends the set into itself. These conditions have no mechanism to enforce a minimum dwell time between impulses [s:007]. Standard CBF theory assumes continuous-time or sampled-data control where the input acts continuously or via zero-order hold, not via instantaneous state jumps followed by a mandatory coasting period [s:005][s:009]. On the stability side, prior impulsive-system results (e.g., [s:011][s:032]) demand exponentially bounded divergence during flows paired with rapid exponential contractivity at jumps — overly restrictive assumptions that conflict with practical spacecraft controllers which tolerate weaker jump conditions [s:011]. The bottleneck is thus twofold: no existing CBF framework accounts for dwell-time constraints, and no existing impulsive stability result is compatible with aperiodic, sparsely-actuated jumps.

## 3. What Solution Worked

The authors introduce **Impulsive Timed Control Barrier Functions (ITCBFs)** and a **one-step MPC stability strategy** [s:021][s:041]. For safety, they define an ITCBF via a prediction-based condition: a function h is an ITCBF if there exists a control u such that ψ_h(t+ΔT, t, g(t,x,u)) ≤ 0, where ψ_h upper-bounds the evolution of h during uncontrolled flow [s:027][s:024]. The safety theorem then requires two checks: if the controller coasts (u=0), verify ψ_h(t+Δt, t, x) ≤ 0; if the controller fires (u≠0), verify ψ_h(t+ΔT, t, y) ≤ 0 where y is the post-jump state [s:029][s:030]. For stability, they replace the classical exponential-decay conditions with a one-step MPC check: the Lyapunov function evaluated at the *predicted future state* (after flow and/or jump) must not exceed its current value [s:034][s:035][s:036]. This avoids requiring explicit bounds on V-growth during flows and naturally accommodates aperiodic impulses [s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model the hybrid system.** The state x flows via ẋ = f(t,x) between impulses, and jumps via x⁺ = g(t,x,u) at impulse opportunities. An auxiliary timer σ counts time since the last impulse; an impulse is only allowed when σ ≥ ΔT [s:016][s:015].

2. **Define the flow operator and upper bound.** The flow operator p(τ, t, x) predicts the state at time τ given no jumps in [t, τ]. The bounding function ψ_h(τ, t, x) ≥ h(s, p(s,t,x)) for all s ∈ [t, τ] upper-bounds the CBF function during coasting [s:023][s:024].

3. **Define the ITCBF.** A function h is an ITCBF if for every safe state x ∈ S_h(t), there exists a control u such that ψ_h(t+ΔT, t, g(t,x,u)) ≤ 0 — i.e., after jumping and coasting for ΔT, the predicted h remains non-positive [s:027].

4. **Enforce safety at each decision point.** At every impulse opportunity, if the controller coasts, check ψ_h(t+Δt, t, x) ≤ 0 (safety over one sample period). If the controller fires, check ψ_h(t+ΔT, t, y) ≤ 0 (safety over the full dwell period after the jump) [s:029][s:030].

5. **Enforce stability via one-step MPC.** At each impulse opportunity, check that V evaluated at the predicted future state (after flow for Δt or ΔT) does not exceed V at the current state. This guarantees uniform stability without requiring exponential decay rates on flows [s:034][s:035][s:036][s:040].

6. **Combine online.** Both conditions are enforced in an optimization-based control law at each impulse opportunity, solving a nonlinear program (acceptable cost given the long dwell time ΔT) [s:020][s:042].

## 5. Concrete Walkthrough / Core Equation

Consider a 1-D toy system where the state x flows as ẋ = 0 (no drift), the jump map is g(x, u) = x + u, the safe set is S_h = {x : h(x) = x − 1 ≤ 0}, and Δt = 1, ΔT = 3 [d:toy_check]. The flow operator gives p(τ, t, x) = x (no dynamics), so ψ_h(τ, t, x) = x − 1 for any τ ≥ t [d:toy_check]. The ITCBF condition requires ψ_h(t+ΔT, t, g(x,u)) = (x+u) − 1 ≤ 0, so u ≤ 1 − x [d:toy_check]. If x = −0.5 and the controller coasts, we check ψ_h(t+Δt, t, x) = −0.5 − 1 = −1.5 ≤ 0, which passes — the state is already safe and will remain safe during coasting [d:toy_check]. If x = 0.8 and the controller must fire, we need u ≤ 1 − 0.8 = 0.2, so the post-jump state y = 0.8 + u ≤ 1.0, and ψ_h(t+ΔT, t, y) = y − 1 ≤ 0 is satisfied [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters
dt = 1.0
dT = 3.0
t = 0.0  # current time (needed for psi_h signature)

# Flow operator: no dynamics, so p(tau, t, x) = x
def p(tau, t, x_state):
    return x_state

# Upper bound on h during flow: psi_h(tau, t, x) = x - 1
def psi_h(tau, t, x_state):
    return x_state - 1.0

# Jump map: g(x, u) = x + u
def g(x_state, u):
    return x_state + u

# ITCBF condition: find u such that psi_h(t+dT, t, g(x,u)) <= 0
# psi_h(t+dT, t, g(x,u)) = (x + u) - 1 <= 0  =>  u <= 1 - x
x = 0.8  # current state, near boundary of safe set h(x) = x - 1 <= 0
u_max = 1.0 - x  # = 0.2
u = u_max  # choose maximum allowed control
y = g(x, u)

# Verify safety condition after jump + dwell
assert psi_h(t + dT, t, y) <= 0, "ITCBF safety condition violated"

# Verify coasting condition for a safe state
x_safe = -0.5
assert psi_h(t + dt, t, x_safe) <= 0, "Coasting safety condition violated"

print("All ITCBF toy checks passed.")
```

## 6. Verification & Where It Breaks

The safety theorem is verified by partitioning time into intervals between impulse opportunities and showing that conditions (1) and (2) in Theorem 1 guarantee the state remains in S_h(t) at every future time [s:030]. The stability lemma is verified by showing V is non-increasing at impulse opportunities and uniformly bounded between them, yielding uniform stability [s:037][s:038][s:039]. The approach was demonstrated on a spacecraft docking problem with multiple obstacles [s:003]. However, the method breaks down or becomes conservative in several ways: (1) the bounding function ψ_h must be computable and tight — loose bounds make the ITCBF condition overly restrictive, potentially rendering the safe set empty [s:024][s:028]; (2) the one-step MPC conditions require solving or approximating the flow ODE at every optimization iteration, which can be computationally expensive for complex dynamics [s:042]; (3) the dwell time ΔT must be fixed and known — if it varies or is uncertain, the prediction horizon in ψ_h(t+ΔT, ·) becomes invalid [s:014]; and (4) the framework assumes known, single-valued flow and jump maps, so model uncertainty or differential inclusions are not directly handled [s:016].
