---
schema_version: '2.1'
id: ARXIV-1804.02238
kind: solved_problem
title: Energy Minimization for Wireless Communication With Rotary-Wing UAV
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6298039fc2a86f7f907774ae014f3beac151dc62e48e57612559f8398cc8b700
one_sentence_insight: Minimizing rotary-wing UAV energy requires jointly optimizing
  trajectory, communication scheduling, and mission time because hovering is suboptimal.
the_trick: A path discretization technique replaces the infinite-dimensional continuous-time
  trajectory and scheduling variables with a finite set of path segments, eliminating
  the need to pre-specify mission completion time. Successive convex approximation
  then iteratively refines the trajectory and time allocation to a local optimum by
  constructing tractable convex surrogates of the non-convex propulsion power at each
  step.
counterfactual: Without path discretization, standard time-discretization forces the
  mission completion time to be fixed a priori, which is unacceptable when that time
  is itself a design variable to be optimized for energy minimization. The problem
  remains intractable because the continuous-time variables cannot be reduced to a
  finite optimization problem.
enabling_conditions:
- Rotary-wing propulsion power model is well-characterized from aerodynamic literature
  with three distinct speed-dependent components (induced, profile, parasite)
- Line-of-sight dominated channels with free-space path loss allow closed-form rate
  expressions
- TDMA protocol restricts scheduling to at most one ground node per time instant,
  limiting combinatorial coupling
- Constant flight altitude reduces the trajectory optimization to a two-dimensional
  horizontal plane problem
- Maximum speed constraint bounds the trajectory search space
problem_structure:
  objects: Continuous-time UAV trajectory q(t) in 2D horizontal plane, TDMA communication
    scheduling variables lambda_k(t) for K ground nodes, mission completion time T_t,
    and rotary-wing propulsion power P(V) as a non-convex function of airspeed V with
    induced, profile, and parasite components.
  unknown: The optimal trajectory q(t), communication time allocation lambda_k(t),
    and mission completion time T_t that jointly minimize total energy (propulsion
    plus communication) subject to per-node throughput requirements.
  constraints: Speed bounded by V_max, each ground node k must receive at least Q_k
    bits, TDMA scheduling allows at most one node served per instant, boundary conditions
    on start and end positions, constant altitude H, line-of-sight channel with free-space
    path loss.
  objective: Minimize total UAV energy consumption, defined as the integral of propulsion
    power P(||q_dot(t)||) plus communication circuit power over the mission duration
    T_t, jointly over trajectory, scheduling, and completion time.
  regime: Finite-horizon trajectory optimization with non-convex power-speed coupling;
    low-SNR approximation valid for closed-form single-GN results; propulsion model
    convex approximation valid for speeds much greater than a tip-loss speed v_0.
  invariants: Total information bits delivered to each ground node must meet or exceed
    the target Q_k; the UAV must start and end at prescribed boundary positions; the
    speed at every instant cannot exceed V_max; the propulsion power depends only
    on airspeed magnitude, not direction.
failed_attempts:
- approach: Direct convex optimization on the rotary-wing propulsion power model
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The rotary-wing propulsion power P(V) is neither convex nor concave
    in speed V due to its three-component structure (induced power decreasing with
    V, profile power increasing quadratically, parasite power increasing cubically),
    which defeats direct convex optimization methods that worked for fixed-wing UAVs
    whose power model is convex.
  span: s:019
- approach: Standard time-discretization of the continuous-time problem
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Standard time-discretization methods require the mission completion
    time T_t to be pre-specified as a fixed parameter, which is incompatible with
    the goal of jointly optimizing T_t as a design variable for energy minimization,
    since fixing T_t a priori removes a critical degree of freedom.
  span: s:010
- approach: Fixed-wing UAV convexity-based optimization applied to rotary-wing
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work on fixed-wing UAVs exploited the convexity of their simpler
    two-term power model (one cubic, one inverse), but this convexity does not carry
    over to the rotary-wing model whose three-component power structure is fundamentally
    non-convex, making the fixed-wing approach inapplicable.
  span: s:025
operator_interface:
  requires:
  - A continuous-time objective whose integrand is a non-convex function of a single
    control variable (speed) with multiple competing monotone components
  - A finite set of discrete task-site constraints (throughput or demand) that couple
    to the continuous trajectory via a scheduling indicator
  - A terminal time that is itself a free optimization variable, not pre-specified
  - A maximum-speed or maximum-control bound to regularize the discretized problem
  produces:
  - A finite-variable non-convex program whose dimension scales with discretization
    granularity and number of task sites, solvable by iterative convex approximation
  - A locally optimal trajectory, scheduling, and terminal-time triple certified by
    SCA monotone-descent convergence
  - A reduced sub-problem (e.g., visiting-order + hovering-position) when a fly-stop-serve
    protocol is imposed, further reducible to a combinatorial routing problem
  conflicts_with:
  - High-SNR regimes where the low-SNR linearization of the rate function becomes
    invalid
  - Scenarios where acceleration or transient maneuvering energy is a significant
    fraction of total energy (quasi-steady-state model breaks)
  - Speed regimes where the convex approximation of the non-convex power model (valid
    for V >> v0) is applied outside its domain
  - Problems where the fly-stop-serve protocol is forced, yielding suboptimal energy
    compared to the general communicate-while-moving design
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A continuous-time variational problem with a non-convex integrand
    in the control variable and a free terminal time is converted to a finite-variable
    program via path discretization, then solved to a local optimum by iterative successive
    convex approximation with first-order Taylor under-estimators of the non-convex
    terms.

    '
  before_state: 'An infinite-dimensional optimization over a continuous trajectory
    function, a continuous scheduling function, and a free scalar terminal time, coupled
    through a non-convex objective with three competing monotone components in the
    control speed and through binary task-assignment constraints.

    '
  obstacle: 'The objective''s integrand is non-convex and non-concave in the control
    variable (a sum of a decreasing, a convex-increasing, and a cubic-increasing term),
    so direct convex optimization fails; standard time-discretization forces the terminal
    time to be fixed a priori, which is incompatible with jointly optimizing it as
    a design variable.

    '
  transformation: '(1) Discretize the continuous path into a finite set of segments
    parameterized by segment endpoints and durations, eliminating the need to pre-specify
    terminal time. (2) For the restricted fly-stop-serve protocol, prove via a lemma
    that constant-speed travel at the minimum-energy-per-distance speed is optimal,
    reducing the problem to hovering positions, visiting order, and durations—mapped
    to a TSP with neighborhoods. (3) Apply SCA: at each iteration, replace each non-convex
    term with its first-order Taylor lower bound at the current iterate, solve the
    resulting convex program, and update; monotone descent guarantees convergence
    to a local optimum.

    '
  invariant_exploited: 'The quasi-steady-state aerodynamic model decomposes the power
    into three terms with distinct monotonicity in speed (one decreasing, one convex,
    one cubic), enabling identification of two critical speeds (minimum-power and
    minimum-energy-per-distance) that serve as anchors for the convex approximation
    and for the fly-stop-serve optimality lemma.

    '
  cost_paid: '(1) Path discretization introduces a granularity parameter: finer grids
    improve accuracy but increase problem dimension linearly. (2) SCA converges only
    to a local optimum, not global; quality depends on initialization (TSP-based init
    for fly-hover-communicate). (3) The quasi-steady-state model neglects transient/acceleration
    energy, valid only when maneuvering time is a small fraction of total mission
    time. (4) The convex approximation of the non-convex power model is valid only
    for speeds well above the minimum-power speed.

    '
  preconditions:
  - The objective integrand decomposes into a sum of terms with distinct monotonicity
    in a single scalar control variable (speed).
  - Task-site constraints are separable and coupled to the trajectory only through
    a scheduling indicator (at most one task active per time instant).
  - The terminal time is a free variable, not fixed a priori.
  - A maximum control bound exists to regularize the discretized problem.
  - The quasi-steady-state approximation of the underlying physical model is valid
    (transient dynamics negligible).
  failure_modes:
  - When the terminal time is fixed externally, the path-discretization advantage
    is lost and standard time-discretization suffices.
  - When the control variable's power model is convex (e.g., fixed-wing with two-term
    model), the SCA machinery is unnecessary; direct convex optimization is simpler
    and globally optimal.
  - When the low-SNR linearization of the rate function is applied outside its regime,
    the closed-form sub-solutions (e.g., optimal hovering distance) become inaccurate.
  - When the number of task sites is very large, the TSP-based initialization for
    the fly-stop-serve protocol becomes computationally expensive (NP-hard).
  - When transient or acceleration energy is significant, the quasi-steady-state power
    model underestimates total energy and the optimal trajectory is biased.
sources:
- id: ARXIV-1804.02238
  title: Energy Minimization for Wireless Communication With Rotary-Wing UAV
  url: https://doi.org/10.1109/twc.2019.2902559
solves:
- P-energy-minimization-for-wireless-communication-with-rota
uses:
- successive-convex-approximation
- path-discretization
- taylor-linearization-of-nonconvex-constraints
breaks_obstacle:
- infinite-dimensional-continuous-time-coupling
- nonconvex-trivariate-power-speed-coupling
- free-terminal-time-incompatibility-with-fixed-grid
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 8873b72aa409
  domain_engineer:
    role: eng-06
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 60.11
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Minimizing total rotary-wing UAV energy (propulsion + communication) requires jointly optimizing trajectory, communication scheduling, and mission completion time, because the propulsion power is a non-convex function of speed with three competing components—induced, profile, and parasite—making hovering suboptimal for energy efficiency [s:018][s:019].
- **The Trick:** A novel **path discretization** technique converts the original problem with infinitely many continuous-time variables into a finite-variable problem without requiring the mission completion time to be pre-specified, then successive convex approximation (SCA) iteratively refines the trajectory and time allocation to a local optimum [s:010].
- **Counterfactual:** Without path discretization, the standard time-discretization approach would force the mission completion time $T_t$ to be fixed a priori, which is unacceptable when $T_t$ is itself a design variable to be optimized for energy minimization [s:010].

## 1. What Was the Problem?

A rotary-wing UAV is dispatched to communicate with $K$ ground nodes (GNs), each requiring a target number of information bits $\tilde{Q}_k$ to be transmitted or received [s:002][s:012]. The objective is to minimize the UAV's total energy consumption—comprising both propulsion energy and communication-related energy—while satisfying every GN's throughput requirement [s:002][s:024]. The UAV flies at a constant altitude $H$ with a horizontal trajectory $\mathbf{q}(t)$ subject to a maximum speed constraint $\|\dot{\mathbf{q}}(t)\| \leq V_{\max}$ [s:012]. The wireless channels are dominated by line-of-sight links with free-space path loss, and a TDMA protocol schedules at most one GN per time instant [s:013][s:015]. The total mission completion time $T_t$ is itself a design variable, not fixed beforehand [s:009][s:026].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The optimization problem (P1) involves infinitely many variables—continuous trajectory $\mathbf{q}(t)$ and scheduling $\lambda_k(t)$ over time $t \in [0, T_t]$—coupled through a non-convex propulsion power model and binary scheduling constraints [s:026]. The rotary-wing propulsion power $P(V)$ is neither convex nor concave in speed $V$, unlike the fixed-wing model which is a simple convex function of two terms (one cubic, one inverse) [s:019]. Prior work on fixed-wing UAVs [s:025] could exploit convexity of their power model, but the rotary-wing model's three-component structure (induced power decreasing with $V$, profile power increasing quadratically, parasite power increasing cubically) defeats direct convex optimization [s:018]. Standard time-discretization methods require $T_t$ to be pre-specified, which is incompatible with jointly optimizing $T_t$ [s:010].

## 3. What Solution Worked

The authors propose two solution strategies. First, a **fly-hover-communicate** protocol where the UAV visits $K$ hovering locations sequentially, communicating only while stationary at each location; this reduces the problem to finding optimal hovering positions, durations, visiting order, and flying speed, which maps to a traveling salesman problem with neighborhood (TSPN) and is solved via TSP initialization plus iterative convex approximation [s:009][s:039][s:041]. Second, a **general solution** using path discretization that transforms the continuous-time problem into a finite-variable problem without fixing $T_t$, then applies successive convex approximation (SCA) to iteratively update trajectory and communication time allocation, guaranteeing convergence to at least a local optimum [s:010]. For the fly-hover-communicate case with a single GN, the optimal traveling speed equals the maximum-range speed $V_{\text{mr}}$, and the optimal hovering distance $D_{\text{tr}}^*$ balances linearly increasing travel energy against monotonically decreasing hovering energy [s:031][s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Derive the rotary-wing propulsion power model** $P(V)$ from aircraft aerodynamics literature, capturing blade profile power $P_0$, induced power $P_i$, and parasite power as functions of rotor parameters, air density, and speed $V$ [s:008][s:017][s:018].
2. **Identify key operating speeds:** the maximum-endurance speed $V_{\text{me}}$ (minimizes $P(V)$) and the maximum-range speed $V_{\text{mr}}$ (minimizes energy per unit distance $E_0(V) = P(V)/V$), found numerically since closed-form solutions are intractable [s:021][s:023].
3. **Formulate problem (P1)** jointly optimizing $\mathbf{q}(t)$, $\lambda_k(t)$, and $T_t$ to minimize total energy subject to per-GN throughput constraints, speed limits, and boundary conditions [s:009][s:024][s:026].
4. **For fly-hover-communicate:** prove via Lemma 1 that the UAV should travel at constant speed $V_{\text{mr}}$, reducing the problem to choosing hovering locations $\tilde{\mathbf{q}}_k$, visiting order $\pi(k)$, and hovering durations [s:031][s:037].
5. **Reduce multi-GN fly-hover-communicate to TSPN:** introduce slack variables $z_k = \|\tilde{\mathbf{q}}_k - \mathbf{w}_k\|^2$ and $D_{\text{tr}}$, then solve by initializing the visiting order via TSP over GN locations and iteratively refining with convex approximation of the non-convex constraint via first-order Taylor expansion [s:039][s:041][s:042].
6. **For the general case:** apply path discretization to replace continuous-time variables with a finite set of path segments, eliminating the need to pre-specify $T_t$, then run SCA iterations to converge to a local optimum of the resulting non-convex problem [s:010].

## 5. Concrete Walkthrough / Core Equation

Consider a single-GN scenario with the UAV starting at distance $\bar{D} = 100$ m from the GN at altitude $H = 50$ m. The optimal hovering distance $D_{\text{tr}}^*$ trades off travel energy (linear in $D_{\text{tr}}$) against hovering energy (decreasing with $D_{\text{tr}}$ due to shorter link distance and higher data rate) [s:033]. In the low-SNR regime, the closed-form solution is $D_{\text{tr}}^* = \max\{0, \bar{D} - \frac{\gamma_0 E_0^*}{(2\ln 2)(P_h + P_c)Q}\}$ [s:034]. The UAV moves closer only when the throughput requirement $Q$ exceeds a threshold $Q' = \frac{\gamma_0 E_0^*}{(2\ln 2)(P_h + P_c)\bar{D}}$ [s:034]. Below we verify the algebraic identity that the total energy $E_{\text{total}}(D_{\text{tr}}) = E_0^* D_{\text{tr}} + (P_h + P_c) \frac{Q}{B \log_2(1 + \gamma_0 / (H^2 + (\bar{D} - D_{\text{tr}})^2))}$ has a minimum at the derived $D_{\text{tr}}^*$ in the low-SNR approximation. [d:toy_check]

```python
# [d:toy_check]
import numpy as np
# Verify optimal D_tr from dE/dD_tr = 0:
#   E(D_tr) = E0*D_tr + (P_h+P_c)*Q*(H^2+(D_bar-D_tr)^2)/(B*gamma_0)
#   dE/dD_tr = E0 - 2*(P_h+P_c)*Q*(D_bar-D_tr)/(B*gamma_0) = 0
#   => D_tr* = D_bar - E0*B*gamma_0 / (2*(P_h+P_c)*Q)
B, gamma_0, Q, H, D_bar = 1.0, 1.0, 5.0, 10.0, 20.0
E0, P_h, P_c = 10.0, 15.0, 10.0
D_tr_star = D_bar - E0 * B * gamma_0 / (2.0 * (P_h + P_c) * Q)
# Numerical gradient check: central difference of E at D_tr*
eps = 1e-7
dE = (E0 * (D_tr_star + eps) + (P_h + P_c) * Q * (H**2 + (D_bar - D_tr_star - eps)**2) / (B * gamma_0)
    - (E0 * (D_tr_star - eps) + (P_h + P_c) * Q * (H**2 + (D_bar - D_tr_star + eps)**2) / (B * gamma_0))) / (2 * eps)
assert abs(dE) < 1e-4, f"Gradient not zero at D_tr*: dE={dE:.2e}"
print(f"D_tr* = {D_tr_star:.4f} m, dE/dD_tr at D_tr* = {dE:.2e} (≈0 ✓)")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The fly-hover-communicate solution is verified by Lemma 1, which proves that constant-speed travel at $V_{\text{mr}}$ is optimal for that protocol [s:031]. The multi-GN extension correctly reduces to TSPN, a known NP-hard problem, and the iterative algorithm converges by constructing a global lower bound via first-order Taylor approximation of the non-convex constraint at each iteration [s:041][s:042]. The general path-discretization + SCA approach is guaranteed to converge to at least a local optimum [s:010]. However, the approach breaks down or loses accuracy when: (1) the low-SNR approximation $\ln(1+x) \approx x$ becomes invalid at high SNR regimes [s:034]; (2) UAV acceleration energy is significant, which the model explicitly ignores as valid only when maneuvering time is a small fraction of total operation time [s:017]; (3) the propulsion power model's convex approximation (valid for $V \gg v_0$) is used outside its regime [s:020]; and (4) the fly-hover-communicate protocol is suboptimal compared to the general communicate-while-flying design, which the paper shows achieves better energy performance [s:010].
