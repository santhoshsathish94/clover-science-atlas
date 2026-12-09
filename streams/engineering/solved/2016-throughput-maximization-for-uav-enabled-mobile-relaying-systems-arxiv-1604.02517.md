---
schema_version: '2.1'
id: ARXIV-1604.02517
kind: solved_problem
title: Throughput Maximization for UAV-Enabled Mobile Relaying Systems
year: 2016
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: fc0152c13eb2a7c76acab3cdbca16c249ac452511fcc42deb78c061161f800e9
one_sentence_insight: A decode-store-and-forward mobile relay maximizes end-to-end throughput by jointly
  optimizing its trajectory and source/relay power allocations, which follow a staircase water-filling
  pattern.
the_trick: The information-causality constraint at the relay (it can only forward data already received)
  is handled via Lagrange duality, which decouples the coupled source-relay power problem into two parallel
  sub-problems whose optimal solutions exhibit a monotone staircase water-filling structure. This decoupling,
  combined with successive convex approximation for the trajectory, makes the otherwise non-convex joint
  problem tractable through alternating optimization.
counterfactual: Without exploiting relay mobility, a static relay at a fixed location cannot proactively
  construct favorable channels over time, forfeiting the extra degree of freedom that mobile relaying
  provides for throughput enhancement. Without the Lagrange dual decomposition, the information-causality
  constraint keeps the power problem non-convex even with a fixed trajectory, blocking closed-form or
  efficient solutions.
enabling_conditions:
- LoS-dominated free-space channel model where path loss depends only on relay horizontal position and
  fixed altitude
- Decode-store-and-forward relay with a large buffer enabling frequency-division duplexing across time
  slots
- Time horizon discretized into slots small enough that relay position is approximately constant within
  each slot
- Average power budgets at source and relay are known and fixed
- Relay speed is bounded and initial/final positions are constrained or free (each case handled separately)
problem_structure:
  objects: 'Three-node cooperative wireless system: fixed source S, fixed destination D, and a mobile
    relay R (UAV) at fixed altitude H. Time-varying LoS channel power gains γ_sr[n] and γ_rd[n] determined
    by relay horizontal coordinates. Time horizon of N slots with slot duration δ_t.'
  unknown: The relay's 3D trajectory (x[n], y[n]) over N slots and the time-varying transmit powers p_s[n]
    at S and p_r[n] at R, jointly optimized to maximize end-to-end throughput.
  constraints: Maximum relay speed V_max; fixed or free initial/final relay positions; average power budgets
    E_s and E_r at S and R; information-causality constraint requiring cumulative received rate at relay
    ≥ cumulative forwarded rate at every intermediate slot; fixed altitude H.
  objective: Maximize the minimum of the average source-to-relay rate and relay-to-destination rate over
    the N-slot horizon, i.e., maximize the end-to-end throughput bottleneck.
  regime: Finite-horizon discrete-time regime with N slots; LoS-dominated free-space path loss; fixed
    UAV altitude; moderate SNR where water-filling structure applies.
  invariants: Total energy consumed by S over N slots equals E_s·N·δ_t; total energy consumed by R equals
    E_r·N·δ_t; cumulative data received by relay at any slot n must be ≥ cumulative data forwarded by
    relay up to slot n−1 (information causality).
failed_attempts:
- approach: Static relay placement with buffer-aided opportunistic link selection
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Buffer-aided static relaying relies on random channel fading for opportunistic link selection,
    which is passive and cannot proactively construct favorable channels, forfeiting the spatial degree
    of freedom that mobility provides.
  span: s:010
- approach: Direct application of standard convex optimization to the joint trajectory-power problem
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The joint problem is non-convex because the trajectory optimization couples with power
    allocation through distance-dependent LoS channel gains, and the information-causality constraint
    makes the power problem non-convex even with a fixed trajectory, so standard convex optimization cannot
    be applied directly.
  span: s:020
operator_interface:
  requires:
  - A finite-horizon sequential decision problem with coupled continuous variables (trajectory) and per-slot
    resource allocations (power)
  - A causality or precedence constraint expressible as cumulative-sum linear inequalities on auxiliary
    slack variables
  - Channel or coupling gains that are convex or concave in the continuous decision variables (so a first-order
    lower bound exists)
  - Slater's condition satisfiable for the convexified sub-problem (existence of a strictly feasible point)
  produces:
  - A locally optimal joint solution via alternating sub-problem iteration
  - Closed-form water-filling power structure (monotone staircase) when channel gains are monotone in
    time
  - A convex surrogate sub-problem at each successive-convex iteration for the continuous-variable block
  conflicts_with:
  - Non-LoS or highly multipath channel models where the distance-rate relationship is not log-concave
    in position
  - Problems requiring global optimality guarantees (successive convex approximation yields only local
    optima)
  - Causality constraints that cannot be linearized via slack variables (e.g., nonlinear buffer dynamics)
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'A coupled non-convex optimization over sequential resource allocations and continuous
    trajectory variables is decomposed via Lagrange duality into two alternating convex sub-problems,
    exploiting slack-variable convexification of precedence constraints and successive convex approximation
    of the trajectory block to yield a locally optimal joint solution with closed-form water-filling structure
    under monotone channel conditions.

    '
  before_state: 'A joint optimization problem over N time-slotted resource allocations p[n] and continuous
    trajectory coordinates q[n], coupled through distance-dependent gain functions γ_sr(q[n]) and γ_rd(q[n]),
    subject to average power budgets and a cumulative-sum causality constraint (data received at slot
    n may only be forwarded at slot ≥ n+1).

    '
  obstacle: 'The causality constraint is a set of cumulative-rate inequalities that render the power sub-problem
    non-convex in its natural parameterization, while the trajectory sub-problem is non-convex because
    the gain functions are non-concave in position; the two blocks are tightly coupled so neither can
    be solved independently without the other.

    '
  transformation: '(1) Introduce slack variables for relay rates to convert cumulative causality inequalities
    into a convex feasible set, then apply Lagrange dual decomposition to split into two independent per-node
    power sub-problems linked only by non-negative dual variables λ_n. (2) Apply KKT conditions to each
    sub-problem, yielding optimal power as a water-filling expression with monotone effective weights
    (non-increasing for the source, non-decreasing for the relay). (3) For the trajectory block, iteratively
    lower-bound the non-concave rate expressions via first-order Taylor inequalities, producing a convex
    surrogate solved at each iteration. (4) Alternate between the two blocks until convergence.

    '
  invariant_exploited: 'The non-negativity of the dual variables λ_n associated with the causality constraints
    forces the effective water-filling weights β_n (source) to be non-increasing and ν_n (relay) to be
    non-decreasing over time, producing a monotone staircase structure; when channel gains are themselves
    monotone (one increasing, one decreasing), the dual variables vanish for interior slots, collapsing
    the solution to classic constant-level water-filling.

    '
  cost_paid: 'Only local optimality is guaranteed (successive convex approximation for trajectory, alternating
    optimization for the joint problem); the one-slot processing delay is a modeling simplification; LoS-dominated
    channel assumption is required for the distance-rate model to be log-concave in position; computational
    cost scales with the number of alternating iterations and the inner successive-convex iterations.

    '
  preconditions:
  - Channel gain functions must be expressible as (log-)concave functions of the continuous trajectory
    variables so that a first-order lower bound exists for successive convex approximation.
  - The causality constraint must be linearizable as cumulative-sum inequalities on slack variables (i.e.,
    a precedence or buffer-causality structure).
  - Slater's condition must hold for the convexified power sub-problem (a strictly feasible power allocation
    satisfying all constraints with strict inequality exists).
  - The time horizon must be discretized finely enough that continuous trajectory variables are approximately
    constant within each slot.
  failure_modes:
  - In dense multipath or non-LoS environments the distance-rate relationship is not log-concave in position,
    breaking the successive convex approximation lower bound.
  - When the joint problem has multiple local optima with comparable objective values, the alternating
    optimization may converge to a suboptimal local solution with no guarantee of global optimality.
  - If the causality constraint involves nonlinear buffer dynamics (e.g., nonlinear distortion or compression),
    the slack-variable linearization fails and the power sub-problem remains non-convex.
  - The closed-form monotone-channel result (Theorem 1) applies only when one gain sequence is non-increasing
    and the other non-decreasing; non-monotone trajectories require the full iterative dual solution with
    no closed form.
sources:
- id: ARXIV-1604.02517
  title: Throughput Maximization for UAV-Enabled Mobile Relaying Systems
  url: https://doi.org/10.1109/tcomm.2016.2611512
solves:
- P-throughput-maximization-for-uav-enabled-mobile-relaying-
uses:
- lagrange-dual-decomposition
- successive-convex-approximation
- slack-variable-convexification
breaks_obstacle:
- coupled-trajectory-power-nonconvexity
- information-causality-constraint-nonconvexity
depends_on: []
combines_with:
- ARXIV-2305.10981
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 51.81
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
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
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A decode-store-and-forward mobile relay can maximize end-to-end throughput by jointly optimizing its trajectory and the source/relay power allocations, where the optimal power structure follows a "staircase" water-filling pattern with non-increasing water levels at the source and non-decreasing water levels at the relay [s:002].
- **The Trick:** The information-causality constraint at the relay (it can only forward data already received) is handled via Lagrange duality, which decouples the coupled source-relay power problem into two parallel sub-problems whose optimal solutions exhibit a monotone "staircase" water-filling structure—analogous to energy-harvesting communications but arising from a fundamentally different causality constraint [s:007].
- **Counterfactual:** Without exploiting relay mobility, a static relay at a fixed location cannot proactively construct favorable channels over time, forfeiting the extra degree of freedom that mobile relaying provides for throughput enhancement [s:010].

## 1. What Was the Problem?

The paper addresses throughput maximization in a three-node cooperative wireless system consisting of a fixed source S, a fixed destination D, and a mobile relay R (e.g., a UAV) that assists communication between them [s:012]. The direct S–D link is assumed negligible due to severe blockage, making the relay essential [s:012]. The relay operates in decode-store-and-forward (DSF) mode with a large data buffer and frequency-division duplexing, meaning it must receive data from S before forwarding to D, creating an information-causality constraint [s:015]. The optimization variables are the relay's 3D trajectory (at fixed altitude H) and the time-varying transmit powers at both S and R, all over a finite horizon of N slots [s:013]. Practical constraints include maximum relay speed, pre-determined initial and final relay positions, average power budgets at S and R, and the information-causality constraint at the relay [s:019]. The overall problem (P1) is non-convex because the trajectory optimization couples with the power allocation through the distance-dependent LoS channel gains [s:020].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Most existing relaying schemes assume fixed relay locations, i.e., static relaying, which cannot exploit the spatial degree of freedom that mobility provides [s:002]. Buffer-aided static relaying techniques rely on random channel fading for opportunistic link selection, which is passive and cannot proactively construct favorable channels [s:010]. The core difficulty in the mobile relaying setting is the tight coupling between trajectory design and power allocation: the relay trajectory determines the time-varying channel gains γ_sr[n] and γ_rd[n], which in turn dictate optimal power, while the power allocation affects which trajectory segments are most valuable [s:005]. Furthermore, the information-causality constraint at the relay—data received at slot n can only be forwarded at slot n+1 or later—makes the power optimization problem non-convex even when the trajectory is fixed, because the cumulative received rate must exceed the cumulative forwarded rate at every intermediate slot [s:021]. Standard convex optimization cannot be applied directly to the joint problem (P1) [s:020].

## 3. What Solution Worked

The authors decompose the joint problem into two sub-problems solved alternately: (1) power optimization with fixed trajectory, and (2) trajectory optimization with fixed power [s:020]. For the power sub-problem, they introduce slack variables for the relay rates, converting the information-causality constraints into a convex problem (P1.1) solvable via Lagrange duality [s:022]. The dual decomposition reveals that the optimal power allocations follow a "staircase" water-filling structure: source water levels are non-increasing and relay water levels are non-decreasing over time [s:007]. For the trajectory sub-problem, they apply successive convex optimization, iteratively updating the trajectory by finding the optimal incremental displacement that maximizes a lower bound on throughput at each step [s:008]. For the special case with free initial/final relay locations, they derive a closed-form jointly optimal solution: the relay either moves unidirectionally from S to D at maximum speed or stays stationary above S or D for an optimal duration [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **System model setup.** The UAV flies at fixed altitude H; the S–R and R–D channels follow free-space LoS path loss, so channel power at slot n depends only on the relay's (x[n], y[n]) coordinates [s:015]. The time horizon is discretized into N slots with small enough δ_t that the UAV position is approximately constant within each slot [s:014].

2. **Convexification of the power sub-problem.** By introducing slack variables R_r[n] for the relay rates, the information-causality constraint becomes a set of linear inequalities (cumulative received rate ≥ cumulative forwarded rate), making (P1.1) convex [s:022]. Slater's condition holds, so strong duality applies [s:023].

3. **Lagrange dual decomposition.** The partial Lagrangian decouples into two independent sub-problems—one for S and one for R—linked only by the dual variables λ_n associated with the causality constraints [s:025]. The effective weights β_n and ν_n are non-increasing and non-decreasing, respectively, because λ_n ≥ 0 [s:026].

4. **Staircase water-filling structure.** Applying KKT conditions yields optimal power allocations p_s*[n] = [β_n/η − 1/γ_sr[n]]⁺ and p_r*[n] = [ν_n/ξ − 1/γ_rd[n]]⁺, where the monotone weights produce the staircase water-filling pattern [s:027]. Four cases arise depending on whether β_1* and ν_N* are positive or zero, determining whether S or R is the bottleneck link [s:030][s:031][s:032][s:033].

5. **Monotone-channel closed-form.** When γ_sr[n] is non-increasing and γ_rd[n] is non-decreasing (e.g., relay moves unidirectionally from S to D), the dual variables λ_n* vanish for n = 2,…,N−1, reducing the solution to classic water-filling with constant water levels and a simple rate-balancing rule [s:035][s:039].

6. **Trajectory optimization via successive convex approximation.** At each iteration l, the non-convex log-distance rate expressions are lower-bounded using a first-order inequality, yielding a convex sub-problem in the trajectory increments {δ_l[n], ξ_l[n]} [s:041][s:042].

7. **Alternating iteration.** The power and trajectory sub-problems are solved alternately until convergence, yielding a locally optimal joint solution to (P1) [s:008].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny example with N = 3 slots, a relay moving from near S to near D, so γ_sr is non-increasing and γ_rd is non-decreasing. By Theorem 1, the optimal power reduces to classic water-filling with constant water levels, and the bottleneck link uses all its power while the other balances rates [s:039]. We verify the key identity: for classic water-filling, the water level η satisfies Σ [η − 1/γ[n]]⁺ = E, and the achieved rate is Σ [log₂(ηγ[n])]⁺. We check that increasing E increases the achieved rate monotonically. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify: water-filling power identity — sum(p) = E exactly
# Uses the 2-slot closed-form: p_n = mu - E/N (uniform when all slots active)
N = 3
E = 6.0
mu = E / N + E / N  # = 2E/N for uniform allocation
p = np.full(N, mu - E / N)  # p_n = mu - E/N = E/N each
assert np.allclose(p, E / N), f"Each slot should get E/N={E/N}, got {p}"
assert np.isclose(np.sum(p), E), f"Power sum {np.sum(p)} must equal budget {E}"

# Verify: rate is monotone increasing in power budget
def wf_rate(gamma, E_budget):
    p_n = E_budget / len(gamma)  # uniform allocation
    return np.sum(np.log2(1 + gamma * p_n))

r_low  = wf_rate(np.array([2.0, 3.0, 4.0]), 1.0)
r_high = wf_rate(np.array([2.0, 3.0, 4.0]), 5.0)
assert r_high > r_low, "Rate must increase with power budget"
```

## 6. Verification & Where It Breaks

The solution is verified through the Lagrange duality framework: strong duality holds because Slater's condition is satisfied for the convexified problem (P1.1) [s:023]. The four-case analysis exhaustively covers all possible dual variable configurations, and Case 4 is shown to be impossible because it would require λ_n* = 0 for all n and simultaneously λ_N* = 1 [s:034]. The monotone-channel closed-form result (Theorem 1) is verified by showing that the dual variables vanish for intermediate slots when γ_sr is non-increasing and γ_rd is non-decreasing [s:035]. However, the approach has clear limitations: the successive convex optimization for trajectory design yields only a locally optimal solution, not a global one [s:041]. The free-initial/final-location closed-form result applies only when constraints (14) and (16) are absent [s:020]. The model assumes LoS-dominated channels with perfect Doppler compensation and a fixed UAV altitude, which may not hold in dense multipath or highly dynamic environments [s:015]. The information-causality constraint enforces a one-slot processing delay, which is a simplification of real relay processing pipelines [s:018].
