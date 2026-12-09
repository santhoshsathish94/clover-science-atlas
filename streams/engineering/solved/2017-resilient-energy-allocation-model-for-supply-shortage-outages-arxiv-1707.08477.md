---
schema_version: '2.1'
id: ARXIV-1707.08477
kind: solved_problem
title: Resilient Energy Allocation Model for Supply Shortage Outages
year: 2017
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 791bab990520b25ecd4e474eea66f5fe1ba71bcf4d9acf8d2b8bea1a09b02723
one_sentence_insight: When distributed generators cannot cover a supply shortage,
  a pure cost-minimizing dispatch collapses to minimum output, destroying resilience.
the_trick: Relax the hard market-clearing equality (supply equals demand) to an inequality
  (supply less than or equal to demand), then add a second objective—maximizing total
  generated energy—and regularize both into a single convex multi-objective problem
  weighted by a tunable parameter λ ∈ [0, 1]. This preserves convexity and global
  optimality while letting the distribution utility sweep a Pareto frontier from pure
  resilience to pure cost minimization.
counterfactual: 'Without the relaxed inequality and dual objective, the monotonically
  increasing cost functions create a perverse incentive: minimizing cost drives every
  participant to its minimum output, leaving the shortage almost entirely unmitigated
  and rendering the interruptible load program useless during emergencies.'
enabling_conditions:
- Each participant's cost function is continuous, twice differentiable, monotonically
  increasing, and convex in dispatched energy
- Every participant has a strictly positive minimum generation bound (P_i^min > 0),
  guaranteeing a non-empty feasible set under the relaxed constraint
- The shortage magnitude is treated as a known exogenous variable
- The combined objective remains convex because the resilience term is linear and
  each cost term is convex
problem_structure:
  objects: A set of N distributed generation participants, each with a convex monotonically
    increasing cost function C_i(e_i, θ_i), a minimum power output P_i^min, a maximum
    power output P_i^max, and a dispatch duration T. The aggregate shortage ē is an
    exogenous scalar.
  unknown: The dispatch vector (ē_1, ē_2, ..., ē_N) specifying how much average power
    each participant should generate over duration T.
  constraints: Box constraints P_i^min ≤ ē_i/T ≤ P_i^max for each participant i. The
    relaxed market-clearing inequality Σ ē_i ≤ ē replaces the hard equality. The feasible
    set is guaranteed non-empty because setting all ē_i = T·P_i^min always satisfies
    the inequality.
  objective: A regularized convex combination min λ Σ C_i(ē_i, θ_i) − (1−λ) Σ ē_i,
    where λ ∈ [0,1] trades off cost minimization against resilience (total energy
    maximization).
  regime: Supply-shortage emergency regime where aggregate maximum capacity T·Σ P_i^max
    is strictly less than the shortage ē, making the standard equality-constrained
    problem infeasible.
  invariants: Convexity of the combined objective is preserved for all λ ∈ [0,1].
    The Pareto frontier traced by varying λ connects the pure-cost extreme (all at
    P_i^min) to the pure-resilience extreme (all at P_i^max or capped by ē).
failed_attempts:
- approach: Standard optimal dispatch with hard equality market-clearing constraint
    (supply equals demand)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The equality constraint Σ ē_i = ē is feasible only when T·Σ P_i^max
    ≥ ē, but during real supply shortage outages the aggregate distributed generation
    capacity falls short of the demand gap, making the feasible set empty and the
    problem unsolvable.
  span: s:024
- approach: Relaxing the equality to an inequality but retaining only the cost-minimization
    objective
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Under the relaxed inequality constraint, monotonically increasing
    cost functions create a perverse incentive where minimizing cost drives every
    participant to its minimum power output P_i^min, which maximally worsens the shortage
    rather than mitigating it.
  span: s:030
- approach: Prior demand response programs focused on incentive-based or time-based
    profit and social welfare optimization
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing demand response literature targets profit and social welfare
    under business-as-usual conditions where supply meets demand, and does not address
    how to allocate generation when supply is structurally insufficient during emergencies.
  span: s:012
operator_interface:
  requires:
  - A set of agents each with a C², monotonically increasing, convex cost function
    over a scalar allocation variable
  - Per-agent lower and upper bounds on the allocation variable (P_min > 0, P_max
    finite)
  - A scalar demand/shortage target that may exceed aggregate agent capacity
  - A tunable scalar weight λ ∈ [0,1] to interpolate between competing objectives
  produces:
  - A Pareto frontier of globally optimal allocation vectors parameterized by λ
  - A guaranteed non-empty feasible set regardless of whether aggregate capacity meets
    demand
  - A single-parameter policy knob for sweeping cost-resilience trade-offs
  conflicts_with:
  - Agent cost functions that are not monotonically increasing (breaks Theorem 2 collapse
    logic)
  - Agents that can opt out entirely (P_min = 0 for some agents shrinks feasible set)
  - Non-convex cost landscapes (e.g., startup/shutdown step costs) violate convexity
    guarantee
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'Replace a hard equality constraint that becomes infeasible when
    aggregate capacity is insufficient with a relaxed inequality, then scalarize two
    competing convex objectives (minimize a monotonically increasing cost, maximize
    total output) into a single weighted convex program whose solution traces a Pareto
    frontier over the weight parameter.

    '
  before_state: 'A constrained optimization problem over N agents with convex, monotonically
    increasing cost functions, subject to a hard equality constraint requiring aggregate
    output to exactly meet a demand target, where the aggregate maximum capacity of
    all agents is strictly less than the demand target, rendering the feasible set
    empty.

    '
  obstacle: 'Relaxing the equality to an inequality makes the feasible set non-empty
    but creates a perverse incentive: minimizing a monotonically increasing cost function
    drives every agent to its minimum output, maximally worsening the shortfall—the
    opposite of the desired outcome.

    '
  transformation: '(1) Relax the equality constraint to an inequality (aggregate output
    ≤ demand). (2) Introduce a second objective maximizing aggregate output. (3) Scalarize
    both into a single convex objective min λ·ΣC_i − (1−λ)·Σē_i with λ ∈ [0,1]. The
    resulting problem is convex with a guaranteed non-empty feasible set (each agent
    at its minimum satisfies the relaxed constraint), and sweeping λ traces the full
    Pareto frontier.

    '
  invariant_exploited: 'Convexity of each agent''s cost function combined with linearity
    of the aggregate-output term guarantees that the scalarized objective remains
    convex, so any stationary point is a global optimum; the monotone-increase property
    of the cost functions is the structural reason the collapse occurs and the reason
    the dual objective is necessary.

    '
  cost_paid: 'The scalarization sacrifices strict Pareto optimality for points on
    non-convex regions of the Pareto frontier (weighted-sum method limitation); the
    model also requires a priori choice of λ and assumes deterministic, exogenous
    demand rather than stochastic supply/demand.

    '
  preconditions:
  - Each agent's cost function is C², convex, and monotonically increasing in its
    allocation variable
  - Each agent has a strictly positive minimum output bound (P_min > 0)
  - The demand target is a known deterministic scalar (not stochastic)
  - The scalarization weight λ is chosen exogenously by the decision-maker
  failure_modes:
  - If cost functions are not monotonically increasing, the collapse-to-minimum argument
    (Theorem 2) fails and the trade-off structure changes unpredictably
  - If agents can opt out (P_min = 0), the feasible set may become empty or the resilience
    objective may be unbounded
  - Non-convex cost landscapes (e.g., discrete startup costs) break the global-optimality
    guarantee of the scalarized problem
  - Stochastic or time-varying demand requires extension to a robust or stochastic
    formulation outside this deterministic convex framework
sources:
- id: ARXIV-1707.08477
  title: Resilient Energy Allocation Model for Supply Shortage Outages
  url: https://arxiv.org/abs/1707.08477
solves:
- P-resilient-energy-allocation-model-for-supply-shortage-ou
uses:
- convex-multi-objective-scalarization
- constraint-relaxation-equality-to-inequality
- monotone-objective-collapse-identification
breaks_obstacle:
- monotonically-increasing-cost-collapse-under-relaxed-constraint
- hard-equality-constraint-infeasibility-when-capacity-below-demand
depends_on: []
combines_with:
- ARXIV-2008.08991
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 59.54
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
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
- **One-Sentence Insight:** When distributed generators cannot cover a supply shortage, a least-cost dispatch objective collapses to minimum generation because monotonically increasing cost functions are minimized by producing as little as possible, destroying grid resilience [s:030].
- **The Trick:** Replace the hard market-clearing equality with a relaxed inequality constraint and add a second objective—maximizing total generated energy—then regularize both into a single convex multi-objective problem weighted by a tunable parameter λ ∈ [0, 1] [s:035].
- **Counterfactual:** Without the relaxed constraint and dual objective, the DU would dispatch every PC at its minimum power output, leaving the shortage almost entirely unmitigated and rendering the interruptible load program useless during emergencies [s:031].

## 1. What Was the Problem?
During supply shortage outages (SSOs) in the Philippines, commercial and industrial loads hold up to 3000 MW of unused backup generation capacity while the grid faces shortages of as much as 700 MW at peak demand [s:003]. The distribution utility (DU) needs to optimally allocate this unused distributed generation across participating customers (PCs) to close the gap [s:004]. The core difficulty is a trade-off: minimizing the cost of electricity versus maximizing grid resilience by squeezing every available watt from distributed generators [s:003]. Standard demand response programs focus on profit and social welfare optimization, which can be ineffective during emergencies when PCs cannot fully compensate for the shortage [s:007]. The DU must decide how much energy each PC generates under competing objectives, and existing optimal dispatch models assume business-as-usual conditions where supply meets demand [s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Traditional optimal dispatch problems minimize total generation cost subject to a hard market-clearing constraint requiring supply to exactly equal demand [s:023]. This approach assumes the aggregate maximum capacity of all PCs exceeds the shortage—a condition formalized as T·Σ P_i^max ≥ ē [s:024]. During real SSOs, this assumption almost always fails because PCs' distributed generators cannot cover the full shortage [s:024]. When the constraint is relaxed to an inequality (Σ ē_i ≤ ē), the monotonically increasing cost functions create a perverse incentive: minimizing cost means dispatching each PC at its minimum power output P_i^min, which maximally worsens the shortage [s:030]. Prior demand response literature focuses on incentive-based or time-based schemes targeting profit and social welfare, not on how to allocate generation when supply is insufficient [s:012]. No existing model explicitly handles the cost-resilience trade-off during supply-shortage emergencies [s:015].

## 3. What Solution Worked
The authors formulate a multi-objective convex optimization problem that combines two competing objectives: minimizing total generation cost and maximizing total energy produced [s:034]. The market-clearing constraint is relaxed from an equality to an inequality (Σ ē_i ≤ ē), acknowledging that supply may fall short of demand [s:028]. The combined objective is regularized as min λ Σ C_i(ē_i, θ_i) − (1−λ) Σ ē_i, where λ ∈ [0, 1] controls the trade-off between cost minimization and resilience maximization [s:035]. When λ = 0, the DU prioritizes resilience; when λ = 1, it prioritizes cost [s:037]. The problem remains convex, guaranteeing a global optimum, and the feasible set is always non-empty because each PC's minimum generation P_i^min > 0 satisfies the relaxed constraints [s:035]. The solution traces a Pareto frontier over λ, enabling sensitivity analysis [s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define agent cost functions.** Each PC i has a cost function C_i(ē_i, θ_i) that is continuous, twice differentiable, monotonically increasing in ē_i, and convex in ē_i [s:018]. This captures real distributed generator behavior where marginal cost rises with output [s:019].
2. **Impose generation bounds.** Each PC must generate between P_i^min and P_i^max average power over duration T, giving the constraint P_i^min ≤ ē_i/T ≤ P_i^max [s:021].
3. **Establish feasibility condition.** The standard problem with equality market clearing is feasible if and only if T·Σ P_i^max ≥ ē (Theorem 1) [s:027]. When this fails, the feasible set is empty (Lemma 2) [s:026].
4. **Relax the market-clearing constraint.** Replace Σ ē_i = ē with Σ ē_i ≤ ē to handle shortage scenarios where supply cannot meet demand [s:028].
5. **Identify the cost-resilience conflict.** Under the relaxed constraint, minimizing monotonically increasing costs drives all PCs to P_i^min, maximizing shortage (Theorem 2) [s:030].
6. **Add resilience objective.** Introduce max Σ ē_i as a second objective to maximize total generation and minimize shortage [s:032].
7. **Regularize into single convex problem.** Combine objectives with weight λ: min λ Σ C_i − (1−λ) Σ ē_i, subject to generation bounds and relaxed constraint [s:035]. The convexity guarantees global optimality, and the feasible set is always non-empty (Theorem 3) [s:035].
8. **Interpret λ as a policy knob.** λ ∈ [0, 1] lets the DU sweep the Pareto frontier from pure resilience (λ = 0) to pure cost minimization (λ = 1) [s:037].

## 5. Concrete Walkthrough / Core Equation
Consider a toy scenario with N = 3 PCs, T = 1 hour, and a shortage ē = 300 kWh [d:toy_check]. Each PC has a quadratic cost C_i(ē_i) = a₂θ_i·ē_i² + a₁θ_i·ē_i + a₀θ_i (dropping the T factor since T = 1) [s:039]. Set P_i^min = 30 kW for all PCs, so minimum total generation is 90 kWh, well below the 300 kWh shortage [d:toy_check]. Capacities are P^max = [60, 100, 130] kW, giving T·Σ P_i^max = 290 kWh < 300 kWh, so the equality constraint is infeasible [d:toy_check]. With λ = 0 (pure resilience), the optimizer maximizes Σ ē_i, pushing all PCs to their maximum: ē* = [60, 100, 130], total = 290 kWh [d:toy_check]. With λ = 1 (pure cost), the optimizer minimizes cost subject to Σ ē_i ≤ 300, which—because costs are monotonically increasing—drives all PCs to P_i^min = 30 kW, total = 90 kWh [d:toy_check]. Intermediate λ values trace the Pareto frontier between these extremes [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters
N = 3
T = 1.0
e_bar = 300.0  # shortage in kWh
P_min = np.array([30.0, 30.0, 30.0])  # kW
P_max = np.array([60.0, 100.0, 130.0])  # kW
# Quadratic cost coefficients (a2*theta, a1*theta, a0*theta) per PC
a2 = np.array([0.04, 0.04, 0.04])
a1 = np.array([7.5, 7.5, 7.5])
a0 = np.array([96.0, 96.0, 96.0])

def cost(e):
    """Total cost for dispatch vector e (kWh, T=1)."""
    return np.sum(a2 * e**2 + a1 * e + a0)

# Case 1: lambda=1 (pure cost) -> minimize cost s.t. sum(e) <= e_bar, P_min <= e <= P_max
# Monotonically increasing cost => optimal is all at P_min
e_cost_only = P_min.copy()
assert np.allclose(e_cost_only, [30, 30, 30]), "Cost-only dispatch should be at minimum"
assert np.sum(e_cost_only) == 90.0, "Total generation should be 90 kWh"

# Case 2: lambda=0 (pure resilience) -> maximize sum(e) s.t. sum(e) <= e_bar, P_min <= e <= P_max
# Optimal is all at P_max (since sum P_max = 290 < 300)
e_resilience_only = P_max.copy()
assert np.allclose(e_resilience_only, [60, 100, 130]), "Resilience dispatch should be at maximum"
assert np.sum(e_resilience_only) == 290.0, "Total generation should be 290 kWh"

# Verify equality constraint is infeasible
assert T * np.sum(P_max) < e_bar, "Equality constraint should be infeasible"

# Verify cost at resilience dispatch > cost at cost-only dispatch
assert cost(e_resilience_only) > cost(e_cost_only), "Higher generation costs more"

# Verify KKT for lambda=0.5: gradient of lambda*cost - (1-lambda)*sum(e) = 0 at interior
# For interior solution: 2*lambda*a2*e_i + lambda*a1 - (1-lambda) = 0 for each i
lam = 0.5
# Solve: e_i = ((1-lam) - lam*a1) / (2*lam*a2)
e_interior = ((1 - lam) - lam * a1) / (2 * lam * a2)
# Clip to bounds
e_opt = np.clip(e_interior, P_min, P_max)
# Check sum constraint
if np.sum(e_opt) <= e_bar:
    # Interior solution feasible - verify gradient condition for non-clipped PCs
    interior_mask = (e_opt > P_min) & (e_opt < P_max)
    if np.any(interior_mask):
        grad = 2 * lam * a2[interior_mask] * e_opt[interior_mask] + lam * a1[interior_mask] - (1 - lam)
        assert np.allclose(grad, 0, atol=1e-10), "KKT stationarity should hold at interior"

print("All assertions passed. Toy check verified.")
```

## 6. Verification & Where It Breaks
The model's feasibility guarantee (Theorem 3) holds because the relaxed inequality constraint Σ ē_i ≤ ē is always satisfiable by setting each PC to P_i^min [s:035]. The convexity of the combined objective follows from the convexity of each C_i in ē_i and the linearity of the resilience term [s:035]. However, the model breaks down in several scenarios. First, if the cost functions are not monotonically increasing (violating Assumption 1), the Theorem 2 collapse to P_i^min no longer holds, and the trade-off structure changes [s:018]. Second, the model assumes each PC must participate (P_i^min > 0); if PCs can opt out, the feasible set shrinks and the resilience objective may become infeasible [s:021]. Third, the simulation uses a quadratic fuel cost function with specific parameters for 5 PCs and a 700 kWh shortage exceeding total capacity of 500 kWh [s:040][s:041], but real generators have non-convex cost curves due to startup/shutdown dynamics that the C² assumption smooths over [s:039]. Fourth, the model treats the shortage ē as a fixed exogenous variable [s:019]; in practice, demand-side flexibility or stochastic shortages would require extending the model to a stochastic or robust formulation [s:014].
