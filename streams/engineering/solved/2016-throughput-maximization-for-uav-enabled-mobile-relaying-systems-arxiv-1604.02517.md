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
one_sentence_insight: A UAV relay at fixed altitude maximizes end-to-end throughput
  by jointly optimizing its 3D trajectory and transmit powers, exploiting predictable
  distance-driven channel variation instead of random fading.
the_trick: The tightly coupled non-convex joint problem is decomposed into two tractable
  sub-problems—power allocation with a fixed trajectory (convex via Lagrange duality,
  yielding staircase water-filling) and trajectory optimization with fixed power (solved
  by successive convex approximation)—then solved alternately until convergence. This
  alternating scheme sidesteps the intractability of solving both variable families
  simultaneously.
counterfactual: Without mobility control, a static relay cannot proactively construct
  favorable channels; buffer-aided static relaying relies on random channel fading
  for opportunistic link selection, which is strictly less capable than proactive
  mobility-based channel construction. Without the decomposition, the joint non-convex
  problem cannot be solved by any standard convex optimization technique.
enabling_conditions:
- Direct source-destination link is negligible (severe blockage), forcing all traffic
  through the relay.
- Relay operates in decode-store-and-forward mode with a sufficiently large buffer,
  creating a well-defined information-causality constraint.
- Channel follows deterministic free-space path loss dependent only on relay position,
  making channel variation predictable from trajectory.
- UAV flies at fixed altitude, reducing the trajectory optimization to two horizontal
  coordinates.
- Time horizon is discretized into slots short enough that UAV position is approximately
  constant within each slot.
problem_structure:
  objects: 'Three-node cooperative wireless system: fixed source S at (0,0,0), fixed
    destination D at (D,0,0), and a mobile UAV relay at altitude H with horizontal
    coordinates (x[n], y[n]). Discrete-time slots n = 1..N with slot duration delta_t.
    Distance-dependent free-space path-loss channels gamma_sr[n] and gamma_rd[n].'
  unknown: The relay trajectory {x[n], y[n]} and the source/relay transmit power allocations
    {p_s[n]}, {p_r[n]} over N time slots.
  constraints: Maximum UAV speed V, fixed or free initial/final relay positions, average
    transmit power budgets P_bar_s and P_bar_r, information-causality constraint from
    decode-store-and-forward (relay can only forward data already received), and non-negative
    power allocations.
  objective: Maximize end-to-end throughput (sum of minimum of source-relay and relay-destination
    rates across slots) over the finite time horizon.
  regime: Finite-horizon discrete-time regime with N slots; free-space path-loss channel
    model; fixed altitude; no random fading exploited.
  invariants: Total transmit energy per node is bounded by average power budgets.
    The relay buffer causality ensures forwarded data was previously received. The
    UAV altitude H is constant throughout the mission.
failed_attempts:
- approach: Static relay placement with fixed locations
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Most existing relaying schemes are based on relays with fixed locations
    or static relaying, which cannot exploit mobility as a degree of freedom for performance
    enhancement, leaving a critical optimization dimension unused.
  span: s:002
- approach: Buffer-aided static relaying relying on random channel fading
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Buffer-aided static relaying techniques rely on random channel fading
    for opportunistic link selections, which is reactive rather than proactive, making
    them strictly less capable than proactive mobility-based channel construction.
  span: s:010
- approach: Direct joint optimization of trajectory and power (P1) via standard convex
    methods
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The joint problem (P1) is non-convex because trajectory and power
    variables are tightly coupled through distance-dependent free-space path-loss
    channels, making it impossible to solve directly with standard convex optimization
    techniques.
  span: s:020
operator_interface:
  requires:
  - A joint optimization problem whose variables partition into two blocks, each block
    convex when the other is held fixed
  - A convex sub-problem admitting strong duality (Slater's condition satisfiable)
    for at least one block
  - A non-convex sub-problem whose constraints admit a tractable convex lower bound
    at each iteration
  - A finite time horizon with discretized dynamics so that per-slot channel/state
    expressions are well-defined
  produces:
  - A locally optimal solution to the original joint non-convex problem via alternating
    block iteration
  - Closed-form or near-closed-form optimal power allocation structure (staircase
    water-filling) for the convex block
  - Monotonically improving lower bound on the objective at each SCA iteration for
    the non-convex block
  conflicts_with:
  - Problems where both blocks are simultaneously non-convex with no tractable convex
    lower bound
  - Problems requiring global optimality guarantees (alternating scheme yields only
    local optima)
  - Continuous-time dynamics where per-slot discretization introduces unbounded approximation
    error
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A coupled non-convex optimization over two interacting variable
    blocks is decomposed into two sub-problems—each convex when the other block is
    fixed—and solved by alternating iteration until convergence to a local optimum.

    '
  before_state: 'A joint optimization problem over two variable blocks (one governing
    resource allocation, one governing a controllable dynamic configuration) whose
    coupling through a shared nonlinear constraint renders the full problem non-convex
    and intractable by direct methods.

    '
  obstacle: 'The two variable blocks are tightly coupled through a nonlinear, distance-dependent
    interaction term, so fixing one block does not trivially solve the other; the
    joint feasible set is non-convex and standard convex solvers cannot be applied
    directly.

    '
  transformation: 'Partition the variable set into two blocks. For block A (resource
    allocation), introduce slack variables to absorb the coupling constraints, verify
    Slater''s condition, and solve via Lagrange duality to obtain a closed-form water-filling
    structure. For block B (dynamic configuration), apply successive convex approximation:
    at each iteration, replace the non-convex constraint with a proven convex lower
    bound and maximize the bound over the block variables. Alternate between blocks
    A and B until the objective converges.

    '
  invariant_exploited: 'Block-wise convexity: when one block is held fixed, the remaining
    sub-problem is convex (verified via Slater''s condition and strong duality). The
    alternating scheme monotonically improves the objective because each sub-step
    maximizes over a superset of the feasible set (exact for block A, lower-bound
    for block B).

    '
  cost_paid: 'Only local optimality is guaranteed (no global certificate for the joint
    non-convex problem). Each SCA iteration for block B requires solving a convex
    surrogate, adding O(L) convex solves where L is the number of SCA iterations.
    The alternating loop adds further outer iterations. The closed-form water-filling
    structure for block A holds only under monotone channel-gain ordering; general
    trajectories with non-monotone profiles lose this closed form.

    '
  preconditions:
  - The joint variable set admits a partition into two blocks such that each block
    is convex when the other is fixed
  - At least one block satisfies Slater's constraint qualification, enabling strong
    duality
  - The non-convex block's constraints admit a convex lower bound expressible in closed
    form at each SCA iteration
  - The problem is discretized over a finite horizon so that per-slot expressions
    are well-defined and bounded
  failure_modes:
  - If both blocks are simultaneously non-convex with no tractable convex relaxation,
    the decomposition fails
  - If the coupling term is so strong that fixing one block yields a trivial or degenerate
    sub-problem, the alternating scheme stalls
  - If the SCA lower bound is loose (large gap between bound and true constraint),
    convergence to a useful local optimum is not guaranteed
  - If the problem requires global optimality, the alternating scheme provides no
    certificate of globality
sources:
- id: ARXIV-1604.02517
  title: Throughput Maximization for UAV-Enabled Mobile Relaying Systems
  url: https://doi.org/10.1109/tcomm.2016.2611512
solves:
- P-throughput-maximization-for-uav-enabled-mobile-relaying-
uses:
- successive-convex-approximation
- lagrangian-duality-water-filling
breaks_obstacle:
- coupled-nonconvex-block-optimization
- information-causality-constraint
depends_on: []
combines_with:
- ARXIV-1705.02723
provenance:
  memory_snapshot_sha: db0a67b22061
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 57.05
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A UAV relay flying at fixed altitude can maximize end-to-end throughput by jointly optimizing its 3D trajectory and the source/relay transmit power allocations over a finite time horizon, exploiting the predictable channel variation induced by relay movement rather than relying on random fading [s:002][s:005].
- **The Trick:** The non-convex joint problem (P1) is decomposed into two tractable sub-problems—power allocation with fixed trajectory (convex via Lagrange duality) and trajectory optimization with fixed power (solved by successive convex approximation)—then iterated alternately until convergence [s:008][s:020].
- **Counterfactual:** Without mobility control, a static relay cannot proactively construct favorable channels; buffer-aided static relaying relies on random channel fading for opportunistic link selection, which is strictly less capable than proactive mobility-based channel construction [s:010].

## 1. What Was the Problem?

The paper addresses throughput maximization in a three-node cooperative wireless system consisting of a fixed source S at $(0,0,0)$, a fixed destination D at $(D,0,0)$, and a mobile UAV relay flying at fixed altitude $H$ [s:012][s:013]. The direct S–D link is assumed negligible due to severe blockage, so all data must pass through the relay [s:012]. The relay operates in decode-store-and-forward (DSF) mode with a sufficiently large buffer, meaning it can only forward data already received from S, creating an information-causality constraint [s:015][s:018]. The objective is to jointly optimize the relay trajectory $\{x[n], y[n]\}$ and the source/relay power allocations $\{p_s[n]\}, \{p_r[n]\}$ over $N$ time slots, subject to mobility constraints (maximum speed $V$, fixed initial/final positions) and average transmit power limits $\bar{P}_s, \bar{P}_r$ [s:019]. The problem (P1) is non-convex because the trajectory and power variables are tightly coupled through the distance-dependent free-space path-loss channels [s:020].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Most existing relaying schemes are based on relays with fixed locations or static relaying, which cannot exploit mobility as a degree of freedom for performance enhancement [s:002][s:003]. Buffer-aided static relaying techniques rely on random channel fading for opportunistic link selections, which is reactive rather than proactive [s:010]. The core difficulty in the mobile relaying formulation is that trajectory planning and adaptive communication are two design aspects that are closely coupled: transmit power allocation should exploit predictable channel variation induced by relay movement, while the optimal trajectory must balance source-relay versus relay-destination throughput, which itself depends on the power allocation [s:005]. This coupling renders the joint problem (P1) non-convex, making it impossible to solve directly with standard convex optimization techniques [s:020]. Additionally, the information-causality constraint at the relay—enforced by its decode-store-and-forward strategy—introduces non-convex cumulative-rate constraints that further complicate the power sub-problem [s:002][s:021].

## 3. What Solution Worked

The authors decompose (P1) into two sub-problems and solve them alternately [s:008][s:020]. For power optimization with a fixed trajectory, the problem is reformulated with slack variables $\{R_r[n]\}$ into a convex problem (P1.1), whose optimal solution is obtained via Lagrange duality [s:021][s:022]. The key structural result is that the optimal power allocations follow a "staircase" water-filling (WF) structure, with non-increasing water levels at the source and non-decreasing water levels at the relay [s:007][s:030]. For trajectory optimization with fixed power, the non-convex problem (P1.2) is tackled by successive convex optimization: at each iteration, a lower bound of the throughput is maximized by finding the optimal trajectory increment $\{\delta_l[n], \xi_l[n]\}$ [s:008][s:041]. For the special case with free initial and final relay locations, the jointly optimal solution is derived analytically: the relay either moves unidirectionally from S to D at maximum speed or stays stationary above S or D for an optimal duration [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **System model:** The UAV flies at fixed altitude $H$; the time horizon $T$ is discretized into $N$ slots of length $\delta_t$, small enough that the UAV position is approximately constant within each slot [s:014]. Channels follow free-space path loss: $d_{sr}[n] = \sqrt{H^2 + x^2[n] + y^2[n]}$ and $d_{rd}[n] = \sqrt{H^2 + (D - x[n])^2 + y^2[n]}$ [s:016][s:017].

2. **Power sub-problem (P1.1):** With fixed trajectory, slack variables $\{R_r[n]\}$ convert the information-causality constraints into a convex problem [s:021][s:022]. Slater's condition holds, so strong duality applies [s:023]. The partial Lagrangian decouples S and R into two parallel weighted sum-rate maximization problems over $N-1$ sub-channels, with weights $\{\beta_n\}$ (non-increasing) and $\{\nu_n\}$ (non-decreasing) determined by dual variables $\{\lambda_n\}$ [s:026].

3. **Water-filling structure:** Applying KKT conditions yields optimal power allocations $p_s^*[n] = [\eta/\beta_n - 1/\gamma_{sr}[n]]^+$ and $p_r^*[n] = [\xi/\nu_n - 1/\gamma_{rd}[n]]^+$, which are staircase water-filling solutions [s:027][s:030]. Four cases arise depending on whether $\beta_1^*$ and $\nu_N^*$ are positive or zero [s:030][s:031][s:033][s:034].

4. **Trajectory sub-problem (P1.2):** With fixed power, the non-convex constraints (30)–(31) are handled by successive convex approximation: at each iteration $l$, a lower bound of the throughput is maximized over trajectory increments $\{\delta_l[n], \xi_l[n]\}$ using convex inequalities derived from the distance-dependent channel expressions [s:041][s:042].

5. **Alternating iteration:** The power and trajectory sub-problems are solved alternately until convergence, yielding a locally optimal solution to (P1) [s:008][s:020].

6. **Special case (free endpoints):** When initial/final relay locations are free, the optimal trajectory has only two states: unidirectional maximum-speed flight from S to D, or stationary hovering above S or D [s:009].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny example with $N=4$ slots, $D=100$ m, $H=10$ m, and a relay moving linearly from $x[1]=0$ to $x[4]=100$ with $y[n]=0$ for all $n$ [d:toy_check]. The S–R and R–D channel power ratios are $\gamma_{sr}[n] = \gamma_0 / (H^2 + x^2[n])$ and $\gamma_{rd}[n] = \gamma_0 / (H^2 + (D - x[n])^2)$ [s:016][s:017]. When $\gamma_{sr}[n]$ is non-increasing and $\gamma_{rd}[n]$ is non-decreasing (as in unidirectional flight), Theorem 1 guarantees that the optimal power allocations reduce to classic water-filling with constant water levels, and the bottleneck link uses up all its power [s:039]. We verify the classic water-filling identity: for a set of channel gains, the water-filling power allocation $p[n] = [\eta - 1/\gamma[n]]^+$ with $\eta$ chosen so that $\sum p[n] = E$ satisfies $\sum p[n] = E$ exactly [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Classic water-filling identity check (Theorem 1, constant water level)
gamma = np.array([4.0, 2.0, 1.0, 0.5])  # decreasing channel gains (S->R link)
E = 3.0  # total power budget

# Solve for water level eta such that sum([eta - 1/gamma[n], 0]) = E
# Active slots: those where eta > 1/gamma[n]
# Try all active sets of size k
for k in range(1, len(gamma) + 1):
    # Sort descending, take top-k as active
    idx = np.argsort(-gamma)[:k]
    inv_sum = np.sum(1.0 / gamma[idx])
    eta = (E + inv_sum) / k
    p = np.maximum(eta - 1.0 / gamma, 0.0)
    if np.allclose(np.sum(p), E) and np.all(p[idx] > 0):
        break

# Verify: total power equals budget, and p[n] = [eta - 1/gamma[n]]+
assert np.allclose(np.sum(p), E), "Water-filling power sum mismatch"
assert np.all(p >= 0), "Negative power found"
# Verify monotonicity: better channels get more power
assert np.all(np.diff(p[np.argsort(-gamma)]) <= 1e-12), "WF monotonicity violated"
```

## 6. Verification & Where It Breaks

The power optimization sub-problem (P1.1) is verified convex via Slater's condition, guaranteeing strong duality and a unique optimal solution obtainable by the ellipsoid method on the dual [s:023][s:028]. The staircase water-filling structure is confirmed by KKT analysis across four exhaustive cases of dual variable activity [s:030][s:031][s:033][s:034]. The successive convex approximation for trajectory optimization is guaranteed to converge to a local optimum of (P1.2) because each iteration maximizes a proven lower bound of the throughput [s:041][s:042]. However, the overall alternating algorithm for (P1) is only guaranteed to converge to a locally optimal (not globally optimal) solution, since (P1) itself is non-convex [s:020]. The closed-form Theorem 1 result applies only when $\gamma_{sr}[n]$ is non-increasing and $\gamma_{rd}[n]$ is non-decreasing over $n$, which holds for unidirectional relay flight but not for general trajectories with turns [s:035][s:039]. The free-endpoint analytical solution (two-state trajectory) holds only when constraints (14) and (16) on initial/final positions are absent [s:009][s:020].
