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
one_sentence_insight: A dual-role decreasing coefficient simultaneously shrinks grasshopper interaction
  zones and search coverage, converting biological swarming into a gradient-free global optimiser.
the_trick: 'The algorithm replaces gravity and wind in the biological grasshopper model with a target-directed
  term and a single coefficient c that decreases linearly from 1 to 0.00001 over iterations. This coefficient
  plays two roles at once: the outer c scales the entire social interaction sum (shrinking the exploration
  cloud around the best solution), while the inner c scales the distance normalization factor, proportionally
  contracting the repulsion, comfort, and attraction zones between agents. This dual action eliminates
  the need for separate exploration-exploitation tuning parameters.'
counterfactual: Without the adaptive c coefficient, grasshoppers quickly reach the comfort zone and the
  swarm stalls without converging to any specified point, as the raw biological model in Eq. 2.6 demonstrates.
  The swarm would neither explore broadly enough early on nor exploit tightly enough late, failing to
  locate global optima.
enabling_conditions:
- Social force function s(r) = f·e^(−r/l) − e^(−r) with parameters l=1.5 and f=0.5 produces a well-defined
  comfort zone at r≈2.079 separating repulsion from attraction.
- Distances between agents are mapped to [1, 4] to ensure strong interaction forces between distant grasshoppers.
- The coefficient c decreases linearly from c_max=1 to c_min=0.00001, providing a smooth exploration-to-exploitation
  transition.
- Only a position vector per agent is needed (no velocity), simplifying the update rule compared to PSO.
problem_structure:
  objects: Continuous decision variables in a bounded search space, represented as position vectors for
    N swarm agents. Each agent occupies a point in a D-dimensional domain bounded by upper and lower bounds
    per dimension.
  unknown: The global optimum (minimum or maximum) of a black-box objective function over continuous variables,
    where the function landscape may contain multiple local optima.
  constraints: Variables are bounded within known upper and lower limits per dimension. No gradient information
    is available or assumed. The objective function is treated as a black box requiring only evaluation,
    not differentiation.
  objective: Minimise (or maximise) a scalar objective function by finding the best position vector among
    all agents, evaluated purely through function calls.
  regime: Continuous, finite-dimensional, unconstrained or box-constrained optimisation with unknown or
    expensive derivatives. Benchmark regime uses 30 agents, 500 iterations, and 30 independent runs on
    CEC2005 test suites.
  invariants: The global best position (target) is monotonically non-worsening across iterations. The
    coefficient c is monotonically decreasing, ensuring the search radius never expands. Agent positions
    remain within bounds at all times.
failed_attempts:
- approach: Gradient-based mathematical optimisation
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Gradient-based methods require known or computable derivatives, which fail for problems
    with unknown or computationally expensive gradients. They are also prone to local optima entrapment,
    where a local solution is mistakenly assumed to be the global solution.
  span: s:006
- approach: Particle Swarm Optimisation (PSO)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: PSO updates each particle based only on its current position, personal best, and global
    best, meaning no other particles contribute to updating any given particle's position. This limits
    the information flow during optimisation and restricts the diversity of search behaviour.
  span: s:025
- approach: Raw biological grasshopper swarming model (Eq. 2.6)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The unmodified biological model cannot solve optimisation because grasshoppers quickly
    reach the comfort zone and the swarm does not converge to a specified point, breaking down as an optimisation
    mechanism.
  span: s:021
operator_interface:
  requires:
  - A bounded continuous search space with known per-dimension upper and lower bounds
  - A black-box scalar objective function evaluable without gradient information
  - A population of N agents initialized uniformly within the bounds
  produces:
  - A single best-position vector approximating the global optimum of the objective
  - A monotone exploration-to-exploitation transition governed by the annealing schedule of c
  conflicts_with:
  - Discrete or combinatorial search spaces where continuous distance-based social forces are undefined
  - Objective landscapes with complex composite sub-structure where the single-target attraction traps
    the swarm in sub-optimal basins
operator_card:
  operator_class: evolutionary_or_program_search
  abstract_form: 'A population of agents updates positions via a pairwise distance-dependent force function
    (repulsion at short range, attraction at long range) plus a target-directed advection term, all scaled
    by a monotonically decreasing coefficient that simultaneously shrinks interaction zones and search
    coverage, achieving gradient-free global optimization through an implicit exploration-to-exploitation
    transition.

    '
  before_state: 'N agents distributed randomly in a bounded continuous search space; a black-box scalar
    objective function with no accessible gradient; no prior knowledge of the global optimum location.

    '
  obstacle: 'Gradient-based methods fail when derivatives are unknown or expensive and are prone to local-optima
    entrapment; existing swarm methods (e.g., PSO) restrict information flow to only personal-best and
    global-best, limiting inter-agent interaction; a raw biological swarming model without an adaptive
    coefficient stalls because agents reach their comfort zone without converging.

    '
  transformation: 'Each agent''s position is updated by (1) summing a social force s(r) = f·e^(−r/l) −
    e^(−r) over all other agents'' distances, producing repulsion below a comfort-zone radius and attraction
    above it; (2) adding a target vector (current global best) as an advection analogue; (3) scaling the
    entire social-interaction term by a dual-role coefficient c that decreases linearly from c_max to
    c_min over iterations, where c simultaneously reduces the outer search coverage and the inner interaction-zone
    radii via the normalization factor (ub_d − lb_d)/2.

    '
  invariant_exploited: 'The sign change of the social force s(r) at a fixed comfort-zone radius r* = ln(1/f)/(1
    − 1/l) creates a natural repulsion-attraction boundary; the monotone annealing of c guarantees that
    the ratio of exploration (repulsion-driven fluctuation) to exploitation (target-directed convergence)
    decreases deterministically, preventing premature convergence while ensuring eventual contraction
    toward the target.

    '
  cost_paid: 'O(N²) pairwise distance evaluations per iteration (all-pairs social force computation);
    O(N · T) total objective evaluations for N agents over T iterations; no convergence guarantee (heuristic);
    performance degrades on composite landscapes with complex sub-structure where the single-target attraction
    is insufficient.

    '
  preconditions:
  - Search space must be continuous and bounded with known per-dimension bounds
  - Objective function must be evaluable as a black box (no gradient required)
  - Social force parameters f and l must be chosen so that the comfort-zone radius r* falls within the
    normalized distance range [1, 4]
  - The annealing schedule for c must decrease from c_max to c_min over the iteration budget
  failure_modes:
  - On composite objective functions with complex sub-structure, the single-target attraction causes premature
    convergence to sub-optimal basins (observed on CEC2005 F15 and F19)
  - The O(N²) all-pairs interaction cost becomes prohibitive for very high-dimensional or large-population
    settings
  - If the annealing schedule is too aggressive (c_min reached prematurely), the swarm collapses before
    adequately exploring the search space
  - The algorithm assumes a single global target; multi-modal landscapes with multiple equally-optimal
    basins may cause the swarm to commit to the first-discovered basin
sources:
- id: W2585392941
  title: 'Grasshopper Optimisation Algorithm: Theory and application'
  url: https://doi.org/10.1016/j.advengsoft.2017.01.004
solves:
- P-grasshopper-optimisation-algorithm-theory-and-applicatio
uses:
- pairwise-distance-dependent-social-force
- linearly-annealed-dual-role-coefficient
- target-directed-advection-analogue
breaks_obstacle:
- gradient-unavailability-or-expensive-derivatives
- local-optima-entrapment-in-gradient-methods
- premature-swarm-convergence-in-biological-model
- limited-information-flow-in-pso-style-updates
depends_on: []
combines_with:
- W2132984323
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 53.88
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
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
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The Grasshopper Optimisation Algorithm (GOA) converts the biological swarming behaviour of grasshoppers—governed by social interaction forces, gravity, and wind advection—into a position-only update rule with a decreasing coefficient that shrinks exploration zones over iterations, enabling gradient-free global optimisation [s:003][s:027].
- **The Trick:** The key mechanism is a dual-role decreasing coefficient *c* in Eq. (2.7): the outer *c* reduces the search coverage around the target (analogous to PSO inertia weight), while the inner *c* simultaneously shrinks the comfort zone, repulsion zone, and attraction zone between grasshoppers, balancing exploration and exploitation without separate tuning [s:026][s:027].
- **Counterfactual:** Without the adaptive *c* coefficient, grasshoppers would quickly reach the comfort zone and the swarm would stall without converging to a specified point, as demonstrated by the raw biological model in Eq. (2.6) [s:021].

## 1. What Was the Problem?
Optimisation problems require finding the best values for variables to minimise or maximise an objective function, spanning continuous vs. discrete parameters, constrained vs. unconstrained settings, and single- vs. multi-objective formulations [s:004]. Traditional mathematical optimisation relies on gradient-based information, which fails for problems with unknown or computationally expensive derivatives and is prone to local optima entrapment—assuming a local solution is the global solution [s:006]. Stochastic optimisation methods avoid these issues by using random operators and treating the problem as a black box, needing only objective function evaluations rather than gradients [s:006]. The specific challenge addressed was designing a new swarm-intelligence algorithm that could solve both standard benchmark functions and real engineering problems (52-bar truss, 3-bar truss, cantilever beam) with unknown search spaces [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Gradient-based mathematical optimisation techniques suffer from two critical drawbacks: local optima entrapment and inability to handle problems with unknown or expensive derivatives [s:006]. Among existing swarm intelligence methods, PSO updates each particle's position based only on its current position, personal best, and global best—meaning no other particles contribute to updating any given particle's position [s:025]. This limits the information flow during optimisation. The paper identifies that a proper balance of exploration (large randomised changes) and exploitation (small local changes) is essential for finding global optima, but many algorithms struggle to maintain this balance [s:008]. The raw biological grasshopper model (Eq. 2.6) itself cannot solve optimisation because grasshoppers quickly reach the comfort zone and the swarm does not converge to a specified point [s:021].

## 3. What Solution Worked
The GOA algorithm mathematically models grasshopper swarming behaviour through a modified position update rule (Eq. 2.7) that replaces the biological gravity and wind components with a target-directed term and a decreasing coefficient *c* [s:022][s:023]. The social force function *s(r) = f·e^(−r/l) − e^(−r)* defines three zones: repulsion (distances 0 to 2.079), comfort zone (at 2.079), and attraction (beyond 2.079 up to nearly 4) [s:015]. Distances are mapped to [1, 4] to ensure strong forces between distant grasshoppers [s:017]. The algorithm uses only a position vector per search agent (unlike PSO's position + velocity), and updates each agent based on its current position, the global best (target), and the positions of all other search agents [s:025]. The coefficient *c* decreases linearly from *c_max* = 1 to *c_min* = 0.00001 over iterations [s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initialisation:** Create N random grasshopper positions in the search space bounded by *ub_d* and *lb_d* per dimension [s:022].
2. **Social force computation:** For each grasshopper *i*, compute the sum of social interaction forces from all other grasshoppers *j* using *s(|x_j − x_i|)*, which produces repulsion at short distances and attraction at longer distances [s:014][s:022].
3. **Target attraction:** Add the target vector *T_d* (best solution found so far) as the wind-advection analogue, directing all grasshoppers toward the food source [s:023][s:027].
4. **Adaptive shrinking:** Apply the dual-role coefficient *c*: the outer *c* scales the entire social interaction term (reducing search coverage around the target), while the inner *c* scales the distance normalization factor *(ub_d − lb_d)/2*, shrinking repulsion/attraction/comfort zones proportionally to iteration count [s:026][s:027].
5. **Exploration-to-exploitation transition:** Early iterations have high repulsion rates causing large abrupt changes (exploration); as *c* decreases, fluctuation diminishes and grasshoppers converge toward the target (exploitation) [s:037][s:038].
6. **Convergence:** The gradual convergence pattern—verified in 2D, 3D, and on unimodal/multimodal test functions—ensures the swarm does not converge prematurely [s:029][s:030].

## 5. Concrete Walkthrough / Core Equation
Let us verify the social force function *s(r) = f·e^(−r/l) − e^(−r)* with the paper's chosen parameters *l* = 1.5 and *f* = 0.5 [s:015]. The comfort zone occurs where *s(r) = 0*, i.e., *f·e^(−r/l) = e^(−r)*. Taking logarithms of both sides: *ln(f) − r/l = −r*, which rearranges to *r·(1 − 1/l) = −ln(f)*, giving *r = −ln(f) / (1 − 1/l)*. With *f* = 0.5 and *l* = 1.5, this yields *r* = −ln(0.5) / (1 − 1/1.5) = ln(2) / (1/3) = 3·ln(2), which the paper states equals 2.079 [s:015]. We also verify that *s(r) < 0* (repulsion) for *r* < 2.079 and *s(r) > 0* (attraction) for *r* > 2.079 [s:015].

```python
# [d:toy_check]
import numpy as np

f, l = 0.5, 1.5  # parameters from paper [s:015]

def s(r):
    return f * np.exp(-r / l) - np.exp(-r)

# Verify comfort zone: s(r) = 0 at r = 2.079 (paper's stated value) [s:015]
r_comfort = 2.079
assert abs(s(r_comfort)) < 1e-3, f"s({r_comfort}) = {s(r_comfort)}, expected ~0"

# Verify repulsion for r < comfort zone
assert s(1.0) < 0, "s(1.0) should be negative (repulsion)"

# Verify attraction for r > comfort zone
assert s(3.0) > 0, "s(3.0) should be positive (attraction)"

# Verify exact comfort zone derivation: r = -ln(f) / (1 - 1/l)
r_exact = -np.log(f) / (1 - 1/l)
assert abs(s(r_exact)) < 1e-10, f"s(r_exact) = {s(r_exact)}, should be ~0"
```

## 6. Verification & Where It Breaks
GOA was benchmarked on CEC2005 unimodal, multimodal, and composite test functions with 30 search agents, 500 iterations, and 30 independent runs [s:034]. On unimodal functions, GOA achieved 0.0000 average on F1, F4, F5, F6, and F7, substantially outperforming PSO, GSA, BA, FPA, SMS, FA, GA [s:040]. On composite functions, GOA achieved 0.0000 on F14, F16, and F18 [s:042]. However, GOA underperformed on some composite functions: F15 (average 0.4892 vs. GSA's 0.0672) and F19 (average 0.7863 vs. PSO's 0.0000) [s:042]. The algorithm's strength lies in unimodal exploitation and moderate multimodal exploration, but its performance degrades on composite functions with complex sub-structure. The paper also demonstrates applicability to real engineering problems (52-bar truss, 3-bar truss, cantilever beam) with unknown search spaces [s:003], confirming the black-box advantage of the gradient-free approach [s:006].
