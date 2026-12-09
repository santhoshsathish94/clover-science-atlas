---
schema_version: '2.1'
id: W2585392941
kind: solved_problem
title: 'Grasshopper Optimisation Algorithm: Theory and application'
year: 2017
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 1234826e99e00f3baa465d574272a2a8d840efa1093da9f06a177d670d9553c8
one_sentence_insight: A grasshopper swarm optimiser models social repulsion, attraction,
  and a shrinking comfort zone to balance global exploration with local exploitation
  without gradients.
the_trick: The algorithm replaces the natural gravity component with a directed vector
  toward the current best solution and introduces a decreasing coefficient c that
  linearly shrinks from 1 to near zero over iterations. This coefficient scales down
  the interaction zones and repulsion forces, forcing the swarm to transition from
  broad exploration to focused convergence on the target.
counterfactual: Without the adaptive coefficient c, grasshoppers would converge to
  a static comfort zone and stop moving entirely, failing to reach a specific global
  optimum. The swarm would stall at a biologically realistic but optimisation-useless
  equilibrium.
enabling_conditions:
- Social force function s(r) with tunable parameters f and l creating distinct repulsion
  and attraction zones
- Linear decrease of coefficient c from c_max to c_min over iterations to shrink search
  space
- Target vector replacing gravity to direct swarm toward current best solution
- Distance-based interaction model where force depends on pairwise separation between
  agents
problem_structure:
  objects: Population of N agents (grasshoppers) in a D-dimensional continuous search
    space bounded by upper and lower limits, each with a position vector updated by
    social interaction forces and a target directive.
  unknown: The optimal position vector in D-dimensional space that minimises or maximises
    a black-box objective function.
  constraints: Positions bounded by upper and lower limits; social forces computed
    pairwise; no gradient information available; function treated as black box.
  objective: Minimise or maximise a continuous objective function by finding the global
    optimum position.
  regime: Continuous multi-dimensional optimisation with potentially multimodal landscapes,
    finite population, and finite iteration budget.
  invariants: The best solution found so far is tracked and never lost; the coefficient
    c monotonically decreases; population size remains constant throughout iterations.
failed_attempts:
- approach: Gradient-based mathematical optimisation
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Gradient-based methods fail when the search space is unknown, the
    function derivation is computationally prohibitive, or the landscape contains
    local optima that trap the algorithm into falsely assuming a local solution is
    global.
  span: s:006
- approach: Natural grasshopper swarming model without convergence modification
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The direct biological model of grasshopper swarming causes agents
    to converge to a comfort zone where they stop moving entirely rather than converging
    to a single optimal point, making it insufficient for optimisation without modification.
  span: s:021
- approach: Existing stochastic swarm intelligence techniques
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Existing swarm intelligence techniques struggle to balance the exploration
    phase (randomised global search) and the exploitation phase (local search) effectively,
    leading to premature convergence or insufficient refinement.
  span: s:008
operator_interface:
  requires:
  - A bounded continuous search space defined by lower and upper bounds per dimension
  - A scalar fitness or objective function evaluable as a black box (no gradient required)
  - A population of agents initialized within the search bounds
  - A current-best (target) solution trackable across iterations
  produces:
  - A converged population concentrated near the global optimum of the objective function
  - Exploration-to-exploitation transition governed by a monotonically decreasing
    coefficient
  conflicts_with:
  - Unbounded or infinite search spaces where the shrinking coefficient cannot guarantee
    convergence
  - Discrete or combinatorial search spaces where continuous distance-based social
    forces are undefined
  - Objective functions with no well-defined global optimum (e.g., non-stationary
    or adversarial landscapes)
operator_card:
  operator_class: evolutionary_or_program_search
  abstract_form: 'A population-based stochastic search where agents interact via a
    signed distance-dependent force kernel (repulsion at short range, attraction at
    medium range) and are simultaneously drawn toward a tracked best solution, with
    a monotonically decreasing coefficient that linearly anneals the interaction zone
    from broad exploration to focused exploitation.

    '
  before_state: 'A population of N agents randomly distributed in a bounded continuous
    search space, with no knowledge of the global optimum and a black-box scalar objective
    function that may contain multiple local optima.

    '
  obstacle: 'Gradient-based methods fail when the objective function is non-differentiable
    or its derivatives are computationally prohibitive; naive swarm models converge
    to a static equilibrium (comfort zone) rather than a single optimal point, failing
    to achieve convergence toward a specific target.

    '
  transformation: 'Each agent''s position is updated as the sum of (1) a scaled social
    interaction term—computed pairwise via a signed exponential force kernel s(r)
    = f·exp(-r/l) - exp(-r) that repels at short distances and attracts at medium
    distances—and (2) a unit vector directed toward the current best solution. A decreasing
    coefficient c (linearly annealed from c_max to c_min) multiplies the social interaction
    term, shrinking the comfort zone, repulsion zone, and attraction zone over iterations,
    thereby forcing the swarm from dispersed exploration to concentrated exploitation
    around the target.

    '
  invariant_exploited: 'The social force kernel s(r) has a unique zero-crossing at
    r = ln(f·l) (the comfort zone), creating a natural equilibrium distance that separates
    repulsion from attraction regimes. The monotonic decrease of c guarantees that
    the interaction range contracts to zero, ensuring the swarm collapses onto the
    target—a contraction-like property enforced by the annealing schedule rather than
    by a mathematical contraction mapping.

    '
  cost_paid: 'O(N²) pairwise distance computations per iteration (one per agent pair);
    O(T) iterations with a fixed linear annealing schedule; sensitivity to kernel
    parameters f and l (if mis-tuned, the repulsion or attraction zones become negligibly
    small, degrading search diversity); no formal convergence guarantee to the global
    optimum.

    '
  preconditions:
  - Search space is bounded and continuous (finite lower and upper bounds per dimension)
  - Objective function is evaluable as a black box without requiring gradient information
  - A current-best solution can be identified and tracked across iterations
  - The annealing schedule (c_max to c_min over T iterations) is specified a priori
  failure_modes:
  - If the annealing coefficient c decreases too rapidly, the swarm collapses prematurely
    into a local optimum before sufficient exploration
  - If kernel parameters f and l are poorly chosen, the comfort zone shifts such that
    agents neither repel nor attract effectively, causing stagnation
  - In very high-dimensional spaces, the O(N²) pairwise computation becomes prohibitive
    and the distance-based force kernel loses discriminative power (curse of dimensionality)
  - For non-stationary or adversarial objective landscapes, the fixed target vector
    may track a moving optimum poorly, leading to oscillation or divergence
sources:
- id: W2585392941
  title: 'Grasshopper Optimisation Algorithm: Theory and application'
  url: https://doi.org/10.1016/j.advengsoft.2017.01.004
solves:
- P-grasshopper-optimisation-algorithm-theory-and-applicatio
uses:
- distance-dependent-social-force-kernel
- linear-annealing-coefficient
- target-directed-drift
breaks_obstacle:
- gradient-free-optimisation-without-local-optima-entrapment
- exploration-exploitation-tradeoff-in-swarm-search
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dfb143b771df
  domain_engineer:
    role: eng-02
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 54.96
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The Grasshopper Optimisation Algorithm (GOA) mathematically models the swarming behaviour of grasshoppers—specifically their social interaction forces, gravity, and wind advection—to create a stochastic optimiser that balances exploration and exploitation without requiring gradient information [s:003].
- **The Trick:** The algorithm modifies the natural swarm equation by introducing a decreasing coefficient $c$ that linearly shrinks the comfort zone, repulsion zone, and attraction zone over iterations, while replacing gravity with a directed vector toward the current best solution (target) [s:023].
- **Counterfactual:** Without the adaptive coefficient $c$, grasshoppers would quickly reach a static "comfort zone" and stop moving, failing to converge to a specific global optimum in the search space [s:021].

## 1. What Was the Problem?

Optimisation problems require finding the best values for variables to minimise or maximise an objective function, often involving complex constraints and parameters [s:004]. Traditional mathematical optimisation relies on gradient-based information, which fails when the problem involves local optima entrapment or when the derivation of the function is unknown or computationally expensive [s:006]. Stochastic optimisation methods address this by using random operators to avoid local optima and treating the problem as a black box, but existing swarm intelligence techniques often struggle to balance the "exploration" (randomised global search) and "exploitation" (local search) phases effectively [s:008]. The specific challenge was to design a new algorithm that mimics natural swarming behaviour to solve continuous optimisation problems and real-world structural engineering tasks like truss design [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Gradient-based methods are ineffective for problems where the search space is unknown or the function derivation is computationally prohibitive, leading to "local optima entrapment" where the algorithm falsely assumes a local solution is global [s:006]. While stochastic methods avoid gradients, they must carefully manage the trade-off between exploring new regions and exploiting known good solutions [s:008]. The authors identified that while natural swarms (like grasshoppers) exhibit these behaviours naturally, the direct mathematical model of grasshopper swarming ($X_i = S_i + G_i + A_i$) causes agents to converge to a "comfort zone" where they stop moving entirely, rather than converging to a single optimal point [s:021]. This natural behaviour, while biologically accurate for swarming, is insufficient for optimisation without modification to force convergence toward a specific target [s:021].

## 3. What Solution Worked

The GOA algorithm models the position update of grasshoppers using a modified equation that incorporates social forces ($S$) and a target vector ($T$), while removing the gravity component ($G$) [s:023]. The position update rule is defined as:
$$X_i^d = c \left( \sum_{j=1, j\neq i}^N c \frac{ub_d - lb_d}{2} s(|x_j^d - x_i^d|) \frac{x_j - x_i}{d_{ij}} \right) + \hat{T_d}$$
Here, $s(r)$ is a social force function that creates repulsion at short distances and attraction at medium distances [s:014]. Crucially, the algorithm employs a decreasing coefficient $c$ (ranging from $c_{max}$ to $c_{min}$) that shrinks the search space and interaction zones over time [s:026]. This forces the swarm to transition from broad exploration (high repulsion) to focused exploitation (movement toward the target $\hat{T_d}$) [s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1.  **Initialisation:** The algorithm starts with a population of grasshoppers randomly distributed in the search space, defined by upper ($ub$) and lower ($lb$) bounds [s:023].
2.  **Social Force Calculation:** For each grasshopper, the algorithm calculates the distance to all other grasshoppers. It applies the function $s(r) = f e^{-r/l} - e^{-r}$ to determine if a grasshopper should be repelled (too close) or attracted (optimal distance) [s:014].
3.  **Target Integration:** Unlike natural swarms, GOA adds a vector $\hat{T_d}$ pointing toward the current best solution found so far, simulating the grasshoppers' tendency to move toward a food source [s:023].
4.  **Adaptive Shrinking:** The coefficient $c$ decreases linearly from 1 to 0.00001 over the iterations. This scales down the $(ub - lb)$ term, effectively shrinking the "comfort zone" and repulsion forces, forcing grasshoppers to converge [s:029].
5.  **Position Update:** The new position is the sum of the social interaction (scaled by $c$) and the target vector. This allows grasshoppers to navigate around each other while being pulled toward the best solution [s:027].
6.  **Convergence:** As $c$ approaches zero, the repulsion forces vanish, and the swarm collapses onto the target, achieving high precision in exploitation [s:029].

## 5. Concrete Walkthrough / Core Equation

We verify the social force function $s(r)$ which dictates the interaction between grasshoppers. The function is defined as $s(r) = f e^{-r/l} - e^{-r}$. The paper specifies parameters $l=1.5$ and $f=0.5$ [s:015]. We verify that at a specific distance $r=2.079$ (the "comfort zone"), the force is approximately zero, indicating equilibrium.

```python
# [d:toy_check]
import numpy as np

def social_force(r, f, l):
    """
    Calculates the social force s(r) = f * exp(-r/l) - exp(-r)
    Based on Eq 2.3 in [s:014]
    """
    return f * np.exp(-r / l) - np.exp(-r)

# Parameters from [s:015]
f = 0.5
l = 1.5

# Test at the comfort zone distance mentioned in [s:015]
# "When a grasshopper is 2.079 units away from another grasshopper, 
# there is neither attraction nor repulsion."
r_comfort = 2.079

force_at_comfort = social_force(r_comfort, f, l)

# Verify the force is near zero (equilibrium)
# The paper implies s(d) is 0 here.
assert np.isclose(force_at_comfort, 0, atol=1e-3), f"Force at comfort zone should be 0, got {force_at_comfort}"

# Test Repulsion (r < 2.079)
# "Repulsion occurs in the interval [0 2.079]"
r_repulsion = 1.0
force_repulsion = social_force(r_repulsion, f, l)
assert force_repulsion < 0, f"Force at r=1.0 should be negative (repulsion), got {force_repulsion}"

# Test Attraction (r > 2.079)
# "attraction increases from 2.079 unit of distance to nearly 4"
r_attraction = 3.0
force_attraction = social_force(r_attraction, f, l)
assert force_attraction > 0, f"Force at r=3.0 should be positive (attraction), got {force_attraction}"
``` [d:toy_check]

## 6. Verification & Where It Breaks

The GOA algorithm was benchmarked against several established algorithms including PSO, GSA, BA, FPA, SMS, FA, GA, and DE [s:034].
- **Unimodal Functions:** GOA showed superior performance, achieving an average of `0.0000` on functions F1, F4, F5, F6, and F7, significantly outperforming PSO (e.g., `0.2391` on F1) [s:040].
- **Multimodal Functions:** The algorithm demonstrated strong local optima avoidance. For instance, on function F14, GOA achieved `0.0000` compared to `0.6083` for PSO [s:042].
- **Composite Functions:** On function F16, GOA achieved `0.0000` with a standard deviation of `0.0000`, whereas GSA had `0.4799` [s:042].
- **Real Application:** The algorithm was successfully applied to structural problems, specifically finding the optimal shape for a 52-bar truss, 3-bar truss, and cantilever beam [s:003].
- **Limitations:** The text notes that for some parameter values (e.g., $l=1.0$ or $f=1.0$), the attraction or repulsion regions become very small, which might limit performance if parameters are not tuned correctly [s:015]. Additionally, the raw biological model fails for optimisation because agents stop moving at the comfort zone, necessitating the specific $c$ coefficient modification [s:021].
