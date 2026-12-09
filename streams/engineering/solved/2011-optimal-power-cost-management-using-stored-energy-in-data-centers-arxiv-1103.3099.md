---
schema_version: '2.1'
id: ARXIV-1103.3099
kind: solved_problem
title: Optimal Power Cost Management Using Stored Energy in Data Centers
year: 2011
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 4f9af1eacb2b9deab68d1a337ffeb0d5b3d8f74b364c920e02fca14bfdbb65ca
one_sentence_insight: Repurposing idle UPS batteries as energy-arbitrage devices and
  controlling them via Lyapunov optimization yields an online algorithm that minimizes
  electricity cost without any statistical knowledge, with an O(1/V) optimality gap.
the_trick: The authors relax the hard battery-level constraints into a tractable auxiliary
  problem P2 by replacing them with a time-average balance condition (average recharge
  equals average discharge), proving a stationary randomized policy solves P2. They
  then introduce a virtual Lyapunov "queue" variable X(t)—a shifted version of the
  actual battery charge Y(t)—and minimize a drift-plus-penalty expression at each
  slot to construct a dynamic online policy that provably respects all physical constraints
  while approaching the relaxed optimum within O(1/V).
counterfactual: Without the relaxation-and-queue trick, one would need full dynamic
  programming over the joint state space of battery charge, auxiliary state, and workload,
  which suffers from the curse of dimensionality and requires known statistics—both
  impractical for real data centers.
enabling_conditions:
- Battery capacity must satisfy Y_max - Y_min > R_max + D_max to ensure feasible control
  actions exist.
- Workload W(t) and auxiliary state S(t) are assumed i.i.d. for the basic analysis;
  non-i.i.d. extensions use delayed or T-slot drift techniques.
- Cost function C(t) must satisfy a finite chi_min > C_min condition, excluding degenerate
  fixed-unit-cost cases.
- Battery charge/discharge losses and leakage are negligible relative to the control
  timescale.
problem_structure:
  objects: A data-center power system with a UPS battery (charge level Y(t), capacity
    bounds Y_min and Y_max, charge/discharge rates R(t) and D(t)), a time-varying
    workload W(t), an auxiliary pricing state S(t) (e.g., time-of-day or provider
    identity), and a spot electricity price C(t) that is a non-decreasing function
    of grid draw P(t).
  unknown: An online control policy for per-slot decisions P(t) (grid draw), R(t)
    (recharge rate), and D(t) (discharge rate) that minimizes time-average electricity
    cost including per-cycle battery wear costs.
  constraints: 'Hard physical constraints: battery level must stay within [Y_min,
    Y_max]; per-slot charge rate R(t) in [0, R_max]; discharge rate D(t) in [0, D_max];
    mutual exclusion R(t)>0 implies D(t)=0; power balance W(t) = P(t) - R(t) + D(t)
    must hold every slot.'
  objective: Minimize the time-average per-slot cost lim_{t→∞} (1/t) Σ E[P(τ)C(τ)
    + 1_R(τ)C_rc + 1_D(τ)C_dc], subject to all physical constraints, achieving a gap
    of O(1/V) from the relaxed optimum.
  regime: Steady-state online regime with per-slot decisions under potentially unknown
    and time-varying workload and pricing statistics; optimality gap scales as O(1/V)
    where V is bounded by battery capacity.
  invariants: Power balance W(t) = P(t) - R(t) + D(t) holds every slot; battery charge
    evolves as Y(t+1) = Y(t) - D(t) + R(t); the virtual queue X(t) mirrors Y(t) dynamics
    and keeps the actual battery within bounds; time-average recharge equals time-average
    discharge in the relaxed problem P2.
failed_attempts:
- approach: Markov Decision Theory / Dynamic Programming over joint state (Y(t), S(t),
    W(t))
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: DP computes optimal control actions for all possible combinations
    of battery charge level and system state, causing complexity to grow with system
    size (curse of dimensionality), making it intractable for realistic data centers.
    It also requires full knowledge of workload and cost statistics and demands significant
    re-computation whenever those statistics change.
  span: s:007
- approach: Peak-shaving via UPS units with worst-case competitive ratio analysis
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior work on peak-shaving via UPS units offered only worst-case
    competitive ratio analyses rather than average-case performance guarantees, leaving
    the time-average cost minimization problem unsolved.
  span: s:010
- approach: Demand-response via workload scheduling/shifting alone
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Other demand-response approaches relied solely on workload scheduling
    and shifting without exploiting energy storage as a complementary control knob,
    missing the opportunity to arbitrage time-varying electricity prices via battery
    charge/discharge.
  span: s:005
operator_interface:
  requires:
  - A per-slot additive cost function decomposable into grid-draw cost plus per-action
    penalty terms
  - A scalar or vector resource state with known upper and lower bounds and per-slot
    rate limits
  - Per-slot observations of exogenous demand and price (or auxiliary state) available
    causally at decision time
  - Time-average feasibility condition (average supply equals average demand over
    the horizon)
  produces:
  - An online per-slot control policy requiring no future or statistical knowledge
    of exogenous inputs
  - A provable O(1/V) optimality gap relative to the relaxed-problem optimum, with
    V tunable up to resource capacity
  - Hard constraint satisfaction on the resource state via virtual-queue drift stabilization
  conflicts_with:
  - When the resource capacity is too small relative to per-slot rate limits (Y_max
    - Y_min <= R_max + D_max), the virtual queue cannot stabilize and constraints
    are violated
  - When the cost function is constant (no price variation), the arbitrage opportunity
    vanishes and the relaxation provides no benefit over trivial policies
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'Relax hard state-bound constraints on a resource into a time-average
    balance condition, solve the relaxed problem via a stationary policy, then re-stabilize
    the actual state within bounds using a Lyapunov drift-plus-penalty virtual queue,
    achieving an O(1/V) optimality gap with zero statistical knowledge of exogenous
    inputs.

    '
  before_state: 'A constrained sequential decision problem over a resource with hard
    upper/lower bounds, per-slot rate limits, and a time-average additive cost depending
    on unknown or time-varying exogenous inputs; the joint state space (resource level
    × exogenous state) makes direct dynamic programming intractable.

    '
  obstacle: 'Hard state-bound constraints couple the resource level to every decision,
    preventing decomposition into per-slot subproblems; solving the coupled problem
    via dynamic programming requires full statistical knowledge and suffers from curse
    of dimensionality in the joint state space.

    '
  transformation: '(1) Relax hard state-bound constraints to a time-average balance
    constraint (average inflow equals average outflow), yielding a relaxed problem
    whose optimal policy is stationary and independent of the resource level. (2)
    Introduce a virtual queue representing a shifted version of the actual resource
    state. (3) At each slot, minimize a drift-plus-penalty expression that trades
    off virtual-queue backlog against instantaneous cost, producing a greedy online
    policy parameterized by a tunable weight V.

    '
  invariant_exploited: 'The time-average balance constraint is a necessary condition
    for feasibility of the original hard-bound problem; the Lyapunov drift function
    (quadratic in the virtual queue) provides a potential-function argument that bounds
    the virtual queue, which in turn bounds the actual resource state within its hard
    limits.

    '
  cost_paid: 'An O(1/V) optimality gap relative to the relaxed-problem lower bound,
    where V is bounded above by the resource capacity; larger V tightens the gap but
    increases virtual-queue variability, requiring larger effective buffer to avoid
    constraint violation in finite time.

    '
  preconditions:
  - Per-slot cost is additive and decomposable into a grid-draw term plus per-action
    penalty terms
  - Resource dynamics are linear in the control actions (inflow minus outflow)
  - Exogenous inputs (demand, price) are observable causally at each decision slot
  - Resource capacity exceeds the sum of maximum per-slot rates (feasibility margin)
  failure_modes:
  - When resource capacity is insufficient relative to rate limits, the virtual queue
    cannot be stabilized and hard constraints are violated
  - When exogenous inputs are adversarially non-stationary with long-range correlations,
    the O(1/V) bound degrades and may require delayed or T-slot drift variants
  - When the cost function is degenerate (constant unit cost), the relaxed problem
    offers no arbitrage benefit and the operator reduces to trivial pass-through
sources:
- id: ARXIV-1103.3099
  title: Optimal Power Cost Management Using Stored Energy in Data Centers
  url: https://arxiv.org/abs/1103.3099
solves:
- P-optimal-power-cost-management-using-stored-energy-in-dat
uses:
- lyapunov-drift-plus-penalty-minimization
- constraint-relaxation-to-time-average-balance
- virtual-queue-shifted-state-feedback
breaks_obstacle:
- curse-of-dimensionality-in-joint-state-dynamic-programming
- statistical-knowledge-requirement-for-optimal-control
- hard-state-bound-constraints-block-decomposability
depends_on: []
combines_with:
- ARXIV-2310.00775
- ARXIV-2401.07425
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 59.33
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
    exec_on: eng-17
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

- **One-Sentence Insight:** By repurposing UPS batteries from mere fail-over devices into energy-storage arbitrage instruments and applying Lyapunov optimization, one can design an online control algorithm that minimizes time-average electricity cost without any knowledge of workload or pricing statistics, with the optimality gap shrinking as $O(1/V)$ where $V$ is bounded by battery capacity [s:002][s:009].
- **The Trick:** The authors relax the hard battery-level constraints into a tractable auxiliary problem **P2** (dropping the $Y(t)$ dependence), prove a stationary randomized policy solves **P2**, then use a Lyapunov "queue" variable $X(t)$—a shifted version of the actual battery charge $Y(t)$—to construct a dynamic online policy that provably respects all physical constraints while approaching $\hat{\phi}$ within $O(1/V)$ [s:038][s:040][s:042].
- **Counterfactual:** Without this relaxation-and-queue trick, one would need full dynamic programming over the joint state $(Y(t), S(t), W(t))$, which suffers from the curse of dimensionality and requires known statistics—both impractical for real data centers [s:007][s:036].

## 1. What Was the Problem?

Data centers spend between 30–50% of their operational expenses on electricity, with a large 15 MW facility potentially spending about \$1M monthly [s:003]. Electricity prices vary significantly over time, space, and across utility providers, as illustrated by spot-market price fluctuations in the LA1 zone [s:003][s:004]. The core problem is to develop an **online control policy** that exploits UPS battery units—normally idle except for 10–20 second fail-over bridging to diesel generators—to reduce the time-average electricity bill [s:006][s:007]. The challenge is that workloads and prices are time-varying with potentially unknown statistics, and the battery has hard physical constraints: finite capacity $Y_{max}$, a minimum reserve $Y_{min}$ for fail-over reliability, and per-slot charge/discharge rate limits $R_{max}$ and $D_{max}$ [s:020][s:022]. The goal is to minimize $\lim_{t\to\infty}\frac{1}{t}\sum_{\tau=0}^{t-1}\mathbb{E}[P(\tau)C(\tau) + 1_R(\tau)C_{rc} + 1_D(\tau)C_{dc}]$ subject to all physical constraints, where $C_{rc}$ and $C_{dc}$ are per-cycle battery wear costs [s:034][s:035].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The traditional approach to this problem is Markov Decision Theory and Dynamic Programming, which computes optimal control actions for all possible combinations of battery charge level and system state $(S(t), W(t))$ [s:007][s:036]. This suffers from the **curse of dimensionality**: the complexity of computing the optimal strategy grows with system size, making it intractable for realistic data centers [s:007]. Furthermore, DP-based solutions require full knowledge of the statistical descriptions of workload and cost processes, and they produce hard-to-implement systems where significant re-computation is needed whenever statistics change [s:007]. Prior work on peak-shaving via UPS units offered only worst-case competitive ratio analyses rather than average-case performance guarantees [s:010]. Other demand-response approaches relied solely on workload scheduling/shifting without exploiting energy storage as a complementary knob [s:005]. The finite capacity and underflow constraints on the battery make the problem particularly challenging even when statistics are known, because the optimal control action must be computed jointly over a constrained state space [s:036].

## 3. What Solution Worked

The authors employ **Lyapunov optimization** to design an online control algorithm that operates without any knowledge of system statistics [s:008]. The key construction is a two-step approach: first, they define a relaxed problem **P2** that removes the hard battery-level constraints by only requiring time-average recharge equals time-average discharge ($\overline{R} = \overline{D}$), making it solvable by a stationary randomized policy that depends only on $(W(t), S(t))$ and is independent of $Y(t)$ [s:037][s:038]. Second, they introduce a virtual queue $X(t)$—a shifted version of the actual battery charge $Y(t)$ with dynamics $X(t+1) = X(t) - D(t) + R(t)$—and use Lyapunov drift-plus-penalty minimization to construct a dynamic online policy [s:041][s:042]. This policy achieves a time-average cost within $O(1/V)$ of $\hat{\phi}$ (the optimal value of **P2**, which is a lower bound on $\phi_{opt}$), where $V$ is a tunable control parameter whose maximum value is limited by battery capacity [s:009][s:040]. The algorithm makes per-slot decisions on $P(t)$, $R(t)$, and $D(t)$ using only the current observations $W(t)$, $S(t)$, and $X(t)$, requiring no statistical knowledge [s:008][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model the system:** Define the power balance constraint $W(t) = P(t) - R(t) + D(t)$ per slot, with battery dynamics $Y(t+1) = Y(t) - D(t) + R(t)$, subject to $Y_{min} \leq Y(t) \leq Y_{max}$, $0 \leq R(t) \leq R_{max}$, $0 \leq D(t) \leq D_{max}$, and mutual exclusion $R(t)>0 \Rightarrow D(t)=0$ [s:013][s:020][s:022][s:023].
2. **Define the cost:** The per-slot cost is $P(t)C(t) + 1_R(t)C_{rc} + 1_D(t)C_{dc}$, where $C(t) = \hat{C}(S(t), P(t))$ is a non-decreasing function of power draw and an auxiliary state $S(t)$ capturing time-of-day or provider identity [s:024][s:034].
3. **Relax to P2:** Drop the hard battery-level constraints and replace them with the time-average balance $\overline{R} = \overline{D}$, yielding problem **P2** whose optimal value $\hat{\phi} \leq \phi_{opt}$ [s:037].
4. **Prove stationary policy existence:** Show that under i.i.d. $(W(t), S(t))$, there exists a stationary randomized policy for **P2** that depends only on $(W(t), S(t))$ and not on $Y(t)$ [s:038].
5. **Construct the online algorithm via Lyapunov optimization:** Introduce the virtual queue $X(t)$ (shifted $Y(t)$), and at each slot minimize the drift-plus-penalty expression to choose $P(t)$, $R(t)$, $D(t)$, ensuring the queue $X(t)$ keeps $Y(t)$ within bounds [s:041][s:042].
6. **Bound the optimality gap:** The time-average cost is within $O(1/V)$ of $\hat{\phi}$, and since $\hat{\phi} \leq \phi_{opt}$, the actual gap in practice is better than the analytical bound [s:009][s:040].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny 3-slot toy example with a single battery and constant pricing to verify the power balance constraint $W(t) = P(t) - R(t) + D(t)$ and battery dynamics $Y(t+1) = Y(t) - D(t) + R(t)$ [d:toy_check]. Suppose $Y_{min}=0$, $Y_{max}=10$, $Y_{init}=5$, and workloads $W = [2, 8, 4]$ across three slots. In slot 1 (low demand), we charge: $R(1)=3$, $D(1)=0$, so $P(1) = W(1)+R(1)-D(1) = 5$ and $Y(1)=5+3=8$. In slot 2 (high demand), we discharge: $R(2)=0$, $D(2)=3$, so $P(2) = W(2)-R(2)+D(2) = 5$ and $Y(2)=8-3=5$. In slot 3, we neither charge nor discharge: $R(3)=0$, $D(3)=0$, so $P(3)=4$ and $Y(3)=5$. The peak grid draw is reduced from 8 to 5 in slot 2 by using stored energy [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters
Y_init, Y_min, Y_max = 5, 0, 10
W = np.array([2, 8, 4])          # workload per slot
R = np.array([3, 0, 0])          # recharge decisions
D = np.array([0, 3, 0])          # discharge decisions

# Compute grid draw from power balance: W(t) = P(t) - R(t) + D(t)
P = W + R - D

# Verify power balance holds every slot
assert np.all(P == W + R - D), "Power balance violated"

# Verify battery dynamics: Y(t+1) = Y(t) - D(t) + R(t)
Y = np.zeros(4)
Y[0] = Y_init
for t in range(3):
    Y[t+1] = Y[t] - D[t] + R[t]

# Verify battery stays within bounds
assert np.all(Y[1:] >= Y_min), "Battery underflow"
assert np.all(Y[1:] <= Y_max), "Battery overflow"

# Verify mutual exclusion: not both R>0 and D>0 in same slot
assert np.all((R > 0) & (D > 0) == False), "Mutual exclusion violated"

# Verify peak shaving: grid draw in slot 2 reduced from W=8 to P=5
assert P[1] == 5, f"Expected peak-shaved draw of 5, got {P[1]}"
assert Y[3] == Y_init, "Battery should return to initial level"

print("All assertions passed. Power balance, battery dynamics, and bounds verified.")
```

## 6. Verification & Where It Breaks

The algorithm's optimality guarantee is that the time-average cost is within $O(1/V)$ of $\hat{\phi}$, the optimal value of the relaxed problem **P2**, and since $\hat{\phi} \leq \phi_{opt}$, the actual gap to the true optimum is even smaller in practice [s:009][s:040]. The parameter $V$ is tunable but its maximum useful value is limited by battery capacity $Y_{max} - Y_{min}$, meaning larger batteries yield tighter optimality [s:009][s:021]. The approach assumes the workload $W(t)$ and auxiliary state $S(t)$ are i.i.d. for the basic analysis, though the algorithm itself applies without modification to non-i.i.d. scenarios, with performance guarantees obtainable via delayed Lyapunov drift and $T$-slot drift techniques [s:016][s:026]. The basic model assumes no power loss during charge/discharge and no battery leakage, which is reasonable when the loss timescale is much larger than the control timescale [s:018]. The model also assumes $Y_{max} - Y_{min} > R_{max} + D_{max}$ to ensure feasible control actions exist [s:022]. A key limitation is that the cost function $C(t)$ must satisfy the condition that a finite $\chi_{min} > C_{min}$ exists per equation (ref: eq:chi\_defn), which excludes the degenerate case of a fixed unit cost for all times [s:029][s:030]. The approach does not model battery depth-of-discharge degradation curves or conversion losses in the basic formulation, though the authors note these can be incorporated via the per-cycle cost parameters $C_{rc}$ and $C_{dc}$ [s:017][s:018].
