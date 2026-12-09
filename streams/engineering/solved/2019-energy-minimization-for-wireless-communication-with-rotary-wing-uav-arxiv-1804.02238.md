---
schema_version: '2.1'
id: ARXIV-1804.02238
kind: solved_problem
title: Energy Minimization for Wireless Communication With Rotary-Wing UAV
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6298039fc2a86f7f907774ae014f3beac151dc62e48e57612559f8398cc8b700
one_sentence_insight: A rotary-wing UAV's non-convex propulsion power model and continuous-time trajectory
  variables are tamed by path discretization and successive convex approximation to minimize total flight-and-communication
  energy.
the_trick: Path discretization converts the original continuous-time optimization—with infinitely many
  trajectory and scheduling variables—into a finite-variable problem by sampling the trajectory at discrete
  waypoints, crucially without requiring the mission completion time to be fixed beforehand. Successive
  convex approximation then iteratively linearizes the remaining non-convex constraints (propulsion power,
  rate) around the current iterate, yielding a sequence of convex subproblems guaranteed to converge to
  at least a local optimum.
counterfactual: Without path discretization, standard time-discretization forces the mission completion
  time T_t to be pre-specified, which is incompatible with the energy-minimization objective where T_t
  is itself a free design variable to be jointly optimized. The problem would remain intractable with
  infinitely many continuous-time variables coupled through non-convex constraints.
enabling_conditions:
- Rotary-wing propulsion power admits a convex approximation P(V) ≈ c1 + c2*V^2 valid for V >> v0 (mean
  rotor induced velocity in hover)
- Line-of-sight channel dominance with free-space path loss, making communication rate a tractable function
  of UAV-GN distance
- Acceleration energy is negligible relative to steady-flight propulsion energy (maneuvering time is a
  small fraction of total mission time)
- The non-convex constraints admit tight convex upper or lower bounds suitable for SCA iteration
problem_structure:
  objects: Continuous-time UAV trajectory q(t) in 3-D space, time-varying communication time-allocation
    schedule λ_k(t) for each of K ground nodes, mission completion time T_t, and rotary-wing propulsion
    power P(V) as a function of airspeed V.
  unknown: The optimal trajectory q(t), time-allocation schedule λ_k(t), and mission completion time T_t
    that jointly minimize total UAV energy consumption.
  constraints: Each ground node k must receive at least Q̃_k information bits; the UAV must remain within
    communication range; propulsion power P(V) is non-convex in V (sum of blade profile, induced, and
    parasite components); binary scheduling variables determine whether the UAV communicates or travels
    at each instant; the problem is defined over continuous time yielding infinitely many variables.
  objective: Minimize total UAV energy, defined as the integral of propulsion power P(V(t)) plus communication
    circuit and radiation energy over the mission duration T_t.
  regime: Finite-K ground-node scenario with moderate-to-high UAV airspeed (V >> v0) where the convex
    power approximation holds; LoS-dominated channels; steady-flight regime where acceleration energy
    is negligible.
  invariants: Total information bits Q̃_k per ground node are fixed requirements; the UAV starts and ends
    at specified positions; propulsion power depends only on instantaneous speed V, not on trajectory
    curvature or heading.
failed_attempts:
- approach: Direct application of fixed-wing UAV energy optimization methods (convex speed-dependent power
    model) to rotary-wing UAVs
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Fixed-wing propulsion power is convex in speed with two simple terms, but rotary-wing
    power combines blade profile (quadratic), induced (decreasing), and parasite (cubic) components, making
    P(V) neither convex nor concave in V, so convex optimization techniques designed for fixed-wing models
    cannot be applied directly.
  span: s:019
- approach: Standard time-discretization of the continuous-time trajectory and scheduling problem
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Standard time-discretization requires pre-specifying the mission completion time T_t
    as a fixed parameter, but in the energy-minimization problem T_t is itself a design variable to be
    jointly optimized; fixing it a priori either over-constrains the solution or forces an exhaustive
    search over T_t values, compounding the already infinite-variable continuous-time problem.
  span: s:010
- approach: Direct optimization of the original continuous-time problem (P1) with infinitely many variables
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The original problem involves continuous-time trajectory and scheduling functions constituting
    infinitely many optimization variables, coupled through non-convex constraints and binary scheduling
    variables, making it extremely difficult to solve by any direct method without first reducing to a
    finite-dimensional formulation.
  span: s:026
operator_interface:
  requires:
  - A non-convex objective or constraint whose continuous-time variables can be discretized along a path
    without fixing a global time horizon
  - A convex or convexifiable surrogate (e.g., first-order Taylor or SCA-compatible relaxation) available
    for the non-convex sub-problem at each iteration
  - A well-defined scalar cost or energy function of a continuous speed/parameter variable admitting identifiable
    minima (e.g., endurance and range speeds)
  produces:
  - A finite-dimensional convex program (per SCA iteration) whose solution yields a locally optimal trajectory
    and time allocation
  - A provable convergence guarantee to at least a local optimum of the original non-convex problem
  - Closed-form or near-closed-form optimal operating points (e.g., V_mr) for special-case sub-problems
  conflicts_with:
  - Problems where the non-convexity is global and SCA surrogates have no basin of attraction containing
    the true optimum
  - Systems where the continuous-time variables cannot be meaningfully discretized along a single path
    (e.g., multi-agent with coupled trajectories)
  - Regimes where the convex approximation of the power model is invalid (e.g., near-hovering with V comparable
    to induced velocity)
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Minimize a non-convex energy functional over continuous-time trajectories by (a) deriving
    a convex surrogate of the non-convex cost via local approximation, (b) discretizing the infinite-dimensional
    path into finite variables without fixing the time horizon, and (c) iteratively solving the resulting
    convex program via successive convex approximation until convergence to a local optimum.

    '
  before_state: 'A continuous-time optimization problem with infinitely many variables (trajectory function,
    time-allocation function, and mission duration) coupled through a non-convex cost function of speed
    and non-convex constraints, where the mission duration is itself a free design variable rather than
    a fixed parameter.

    '
  obstacle: 'The cost function is non-convex in the speed variable (combining quadratic, inverse, and
    cubic terms), and the problem has infinitely many continuous-time decision variables. Standard time-discretization
    forces the mission duration to be pre-specified, which is incompatible with jointly optimizing it.
    Direct solution of the infinite-dimensional non-convex program is intractable.

    '
  transformation: 'Three-step operator: (1) Construct a convex approximation of the non-convex speed-cost
    function via first-order Taylor expansion or SCA-compatible relaxation around the current iterate.
    (2) Apply path discretization—sampling the trajectory at a finite set of waypoints along the path—converting
    continuous-time functions into finite-dimensional variables while keeping the mission duration as
    a free variable. (3) Solve the resulting finite convex program at each SCA iteration, updating the
    linearization point until convergence.

    '
  invariant_exploited: 'The energy-per-unit-distance function E_0(V) = P(V)/V admits a unique interior
    minimum (the maximum-range speed V_mr) found by setting dE_0/dV = 0, exploiting the AM-GM inequality
    structure c_1/V + c_2*V >= 2*sqrt(c_1*c_2). The convex surrogate preserves the first-order stationarity
    conditions of the original non-convex function at the linearization point, ensuring SCA descent.

    '
  cost_paid: 'SCA converges only to a local optimum, not the global optimum, since the original problem
    remains non-convex. The convex approximation P(V) ≈ c_1 + c_2*V^2 is valid only when V >> v_0 (induced
    velocity), introducing model error near hovering. Path discretization introduces a spatial resolution
    trade-off: finer discretization improves accuracy but increases the finite-variable dimension. Acceleration
    energy is neglected, valid only when maneuvering time is a small fraction of total mission time.

    '
  preconditions:
  - The non-convex cost function must admit a convex surrogate (e.g., via first-order Taylor expansion)
    that is tight at the current iterate and globally convex
  - The continuous-time trajectory must be discretizable along a single path (or a set of paths) without
    loss of essential dynamics
  - The mission duration must be expressible as a function of the discretized variables (not an independent
    constraint requiring pre-specification)
  - The speed-cost function must have identifiable minima (endurance and range speeds) that can be computed
    numerically or in closed form
  failure_modes:
  - When the operating speed is near the induced velocity (V ~ v_0), the convex approximation breaks down
    and the full non-convex model must be used, requiring global optimization methods
  - When the problem has strong combinatorial structure (e.g., visiting order of many waypoints), SCA
    alone cannot resolve the discrete decisions and requires outer-loop heuristics (e.g., TSP solvers)
  - When multiple agents have coupled trajectories, single-path discretization does not extend and the
    infinite-dimensional coupling remains intractable
  - When the LoS channel assumption is violated (e.g., dense urban obstruction), the communication cost
    model becomes inaccurate and the energy-optimal trajectory may be suboptimal in practice
sources:
- id: ARXIV-1804.02238
  title: Energy Minimization for Wireless Communication With Rotary-Wing UAV
  url: https://doi.org/10.1109/twc.2019.2902559
solves:
- P-energy-minimization-for-wireless-communication-with-rota
uses:
- successive_convex_approximation
- path_discretization
- convex_approximation_of_nonconvex_power_model
- tsp_reduction_for_hovering_sequence
breaks_obstacle:
- infinite_dimensional_continuous_time_optimization
- nonconvex_propulsion_power_in_speed
- mission_time_coupled_to_trajectory
depends_on:
- id: ARXIV-1608.01828
  span: s:019
  reason: Span s:019 explicitly contrasts the fixed-wing convex propulsion power model (cubic-increasing
    and inverse-decreasing terms in V) from the rotary-wing non-convex model, building on the energy-efficiency
    framework established in that node.
combines_with:
- ARXIV-1805.06146
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 54.88
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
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
    exec_on: eng-01
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The paper derives an analytical propulsion power model for rotary-wing UAVs—comprising blade profile, induced, and parasite power components—and formulates a joint trajectory-and-time-allocation optimization to minimize total UAV energy consumption while meeting per-ground-node throughput requirements [s:002][s:018].
- **The Trick:** A novel **path discretization** technique converts the original problem with infinitely many continuous-time variables into a finite-variable problem without requiring the mission completion time to be pre-specified, then applies successive convex approximation (SCA) to iteratively solve the resulting non-convex program [s:010].
- **Counterfactual:** Without path discretization, the standard time-discretization approach would force the mission completion time $T_t$ to be fixed a priori, which is incompatible with the energy-minimization objective where $T_t$ is itself a design variable to be optimized [s:010][s:026].

## 1. What Was the Problem?
A rotary-wing UAV is dispatched to communicate with $K$ ground nodes (GNs), each requiring a target number of information bits $\tilde{Q}_k$ to be transmitted or received [s:007]. The UAV's total energy consumption includes both propulsion energy (to stay aloft and move) and communication-related energy (circuitry, signal processing, radiation) [s:017]. The propulsion power is typically much higher than communication power, making energy-efficient design fundamentally different from terrestrial systems [s:006]. The objective is to minimize total UAV energy while satisfying each GN's throughput requirement, jointly optimizing the UAV trajectory $\mathbf{q}(t)$, communication time allocation $\lambda_k(t)$, and total mission completion time $T_t$ [s:002][s:024]. The problem is non-convex and involves infinitely many variables over continuous time, making it extremely difficult to solve directly [s:026].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work on energy-efficient UAV communication focused on fixed-wing UAVs, whose propulsion power model is a convex function of speed with two simple terms—one increasing cubically and one decreasing inversely with $V$ [s:019]. Rotary-wing UAVs have a fundamentally different and more complex power model: the propulsion power $P(V)$ is neither convex nor concave with respect to $V$, combining blade profile power (quadratic in $V$), induced power (decreasing with $V$), and parasite power (cubic in $V$) [s:018][s:019]. This non-convexity makes direct optimization far harder than for fixed-wing cases. Additionally, the original problem (P1) involves continuous-time trajectory and scheduling functions, constituting infinitely many optimization variables coupled through non-convex constraints and binary scheduling variables [s:026]. Standard time-discretization methods require pre-specifying the mission completion time $T_t$, which cannot be done when $T_t$ is itself an optimization variable [s:010].

## 3. What Solution Worked
The authors propose two solution approaches. First, for the **fly-hover-communicate** protocol, the UAV visits optimized hovering locations and communicates only while hovering; this reduces the problem to finding hovering locations, durations, visiting order, and flying speed, which is NP-hard (containing TSP as a special case) but can be approximately solved using TSP algorithms and convex optimization with SCA [s:009][s:039]. For the single-GN case, the optimal traveling speed equals the maximum-range (MR) speed $V_{\text{mr}}$, and the problem reduces to a one-dimensional search over traveling distance [s:031][s:032]. Second, for the **general case** where the UAV communicates while flying, the authors introduce **path discretization** to convert the infinite-variable problem into a finite-variable problem without fixing $T_t$, then apply SCA for an efficient iterative algorithm guaranteed to converge to at least a local optimum [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Derive the rotary-wing propulsion power model** $P(V)$ from aircraft literature, capturing blade profile, induced, and parasite power components as functions of speed $V$ [s:017][s:018].
2. **Identify key speeds:** The maximum-endurance speed $V_{\text{me}}$ minimizes $P(V)$, and the maximum-range speed $V_{\text{mr}}$ minimizes energy per unit distance $E_0(V) = P(V)/V$; both are found numerically [s:021][s:023].
3. **Formulate problem (P1)** jointly optimizing trajectory, scheduling, and mission time to minimize total energy subject to per-GN throughput constraints [s:024][s:026].
4. **For fly-hover-communicate with one GN:** Prove the UAV should travel at constant speed $V_{\text{mr}}$, reducing the problem to a single-variable optimization over traveling distance $D_{\text{tr}}$ that balances traveling energy (linear in $D_{\text{tr}}$) against hovering energy (decreasing in $D_{\text{tr}}$) [s:031][s:033].
5. **For multiple GNs:** Reduce to a TSP-with-neighborhood problem over hovering locations, solved via iterative SCA with slack variables [s:039][s:041].
6. **For the general case:** Apply path discretization to convert continuous-time variables into finite variables, then use SCA to iteratively update trajectory and time allocation [s:010].

## 5. Concrete Walkthrough / Core Equation
Consider the convex approximation of the rotary-wing power model for $V \gg v_0$: $P(V) \approx c_1 + c_2 V^2$, where $c_1$ and $c_2$ are positive constants derived from the full model [s:020]. The energy per unit distance is $E_0(V) = P(V)/V = c_1/V + c_2 V$. Minimizing $E_0(V)$ gives $V_{\text{mr}} = \sqrt{c_1/c_2}$, and the minimum energy per distance is $E_0^* = 2\sqrt{c_1 c_2}$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Constructed toy parameters for convex approx of rotary-wing power model
c1 = 50.0   # constant power term (W)
c2 = 2.0    # quadratic coefficient (W/(m/s)^2)

# Energy per unit distance: E0(V) = c1/V + c2*V
def E0(V):
    return c1 / V + c2 * V

# Optimal MR speed: V_mr = sqrt(c1/c2)
V_mr = np.sqrt(c1 / c2)

# Minimum energy per distance: E0* = 2*sqrt(c1*c2)
E0_star = 2.0 * np.sqrt(c1 * c2)

# Verify: E0(V_mr) == E0_star
assert np.isclose(E0(V_mr), E0_star), f"E0(V_mr)={E0(V_mr)} != E0_star={E0_star}"

# Verify: derivative of E0 at V_mr is zero (first-order condition)
dE0 = -c1 / V_mr**2 + c2
assert np.isclose(dE0, 0.0), f"dE0/dV at V_mr = {dE0}, expected 0"
```

## 6. Verification & Where It Breaks
The convex approximation $P(V) \approx c_1 + c_2 V^2$ is valid only when $V \gg v_0$ (the mean rotor induced velocity in hover), obtained via first-order Taylor approximation of $(1+x)^{1/2} \approx 1 + \frac{1}{2}x$ for $|x| \ll 1$ [s:020]. At low speeds near hovering, the full non-convex model must be used, and $V_{\text{me}}$ and $V_{\text{mr}}$ must be found numerically [s:021][s:023]. The fly-hover-communicate protocol assumes the UAV travels at constant MR speed between hovering stops, which is optimal only when traveling energy is linear in distance at that fixed speed [s:031]. The general path-discretization-plus-SCA approach converges to at least a local optimum, not necessarily the global optimum, since the underlying problem remains non-convex [s:010]. The model ignores acceleration energy, which is valid when maneuvering time is a small fraction of total operation time [s:017]. The LoS channel assumption and free-space path loss model limit applicability in dense urban or obstructed environments [s:013].
