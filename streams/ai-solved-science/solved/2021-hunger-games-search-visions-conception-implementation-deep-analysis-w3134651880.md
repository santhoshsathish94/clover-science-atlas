---
schema_version: '2.1'
id: W3134651880
kind: solved_problem
title: 'Hunger games search: Visions, conception, implementation, deep analysis, perspectives,
  and towards performance shifts'
year: 2021
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 60f0d8dea7167cc0b392eea7f2d35a3767ab1e82e1fcb7ddcc082a93aec06dbf
one_sentence_insight: Hunger Games Search converts hunger-driven cooperative behaviour
  into a population-based metaheuristic where each agent's search range scales with
  its fitness deficit, adaptively balancing exploration and exploitation.
the_trick: Three stochastic game rules partition each agent's update into self-dependent
  random search (Game 1), cooperative exploitation toward the best individual (Game
  2), and cooperative exploration away from the best individual (Game 3). Hunger weights
  W1 and W2 scale the influence of cooperative moves proportionally to each agent's
  fitness deficit relative to the best and worst solutions, so poorly-fit agents take
  larger, more exploratory steps while well-fit agents refine locally.
counterfactual: Without the hunger-weight mechanism, the algorithm degenerates into
  a standard position-update scheme with uniform step sizes, losing fitness-proportional
  adaptivity and the ability to modulate exploration breadth per individual based
  on distance from the current optimum.
enabling_conditions:
- A population of candidate solutions with computable scalar fitness values enabling
  relative ranking
- Bounded search space with defined upper and lower bounds to normalize fitness deficits
- Stochastic switching parameters l and E to probabilistically select between self-dependent
  and cooperative search modes
- Hunger lower bound LH to prevent degenerate zero-hunger states for near-optimal
  individuals
problem_structure:
  objects: A population of N candidate solution vectors in a D-dimensional bounded
    search space, each with an associated scalar fitness value.
  unknown: The global optimum position vector Xb and its corresponding best fitness
    BF within the bounded domain.
  constraints: All positions must remain within user-defined upper and lower bounds
    (UB, LB); no gradient or differentiability assumptions on the objective function.
  objective: Minimize (or maximize) a black-box objective function to find the globally
    optimal solution vector.
  regime: Finite-population, finite-iteration regime on continuous or constrained
    benchmark problems; no asymptotic convergence guarantee, relying on stochastic
    balance.
  invariants: The best fitness BF and best position Xb are monotonically non-worsening
    across iterations; population size N remains fixed throughout the run.
failed_attempts:
- approach: Animal-inspired swarm metaheuristics with overused metaphors and superficially
    modified components
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior swarm-based methods suffered from structural defects, mediocre
    performance, and apparent similarity in structure with only slightly modified
    components, lacking a principled mechanism to balance exploration and exploitation.
  span: s:007
- approach: Metaheuristic algorithms relying on internet marketing and product bundling
    rather than rigorous performance verification
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Many algorithms exhibited uncertain and immature performance due
    to manipulated marketing, insecure tradeoffs between exploration and exploitation,
    and insufficient attention to complexity, parameter tuning, and CEC competition
    verification.
  span: s:003
- approach: Single-strategy optimizers that either explore too broadly or exploit
    too narrowly
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Algorithms either explored too broadly without converging or exploited
    too narrowly without escaping local optima, and by the no-free-lunch theorem no
    single algorithm could solve all optimization problems as the best method.
  span: s:009
operator_interface:
  requires:
  - A bounded search space with defined upper and lower bounds per dimension
  - A scalar fitness function evaluable per agent (lower or higher is better)
  - A population of agents with initial positions sampled within bounds
  - Trackable best and worst fitness values across the population at each iteration
  produces:
  - A population of updated agent positions with fitness-proportional adaptive search
    radii
  - A best-found position and fitness value upon convergence or iteration budget exhaustion
  conflicts_with:
  - Unbounded or infinite search spaces where UB-LB is undefined
  - Degenerate populations where all fitness values are identical (WF equals BF, causing
    division by zero in hunger computation)
  - Problems where the fitness landscape has no meaningful ordering (non-comparable
    scalar fitness)
operator_card:
  operator_class: evolutionary_or_program_search
  abstract_form: 'A population-based stochastic optimizer where each agent''s search
    behaviour is governed by a fitness-deficit-derived scalar weight (hunger) that
    dynamically modulates the amplitude of three stochastically selected position-update
    rules: self-local random search, cooperative exploitation toward the best agent,
    and cooperative exploration away from the best agent.

    '
  before_state: 'A population of N agents with random positions in a bounded d-dimensional
    search space, each associated with a scalar fitness value; no agent has privileged
    knowledge of the global optimum.

    '
  obstacle: 'Without a principled per-agent mechanism to modulate search breadth,
    a population-based optimizer either explores too broadly (failing to converge)
    or exploits too narrowly (trapping in local optima), and the exploration-exploitation
    tradeoff remains unprincipled and metaphor-driven.

    '
  transformation: 'At each iteration, compute per-agent hunger H_i proportional to
    the normalized fitness deficit (F_i - BF)/(WF - BF) scaled by the search-space
    range and capped at a lower bound LH. Derive hunger weights W1, W2 from H_i. Compute
    an energy parameter E governing stochastic mode selection. Apply one of three
    update rules per agent: (1) self-dependent local random perturbation X(t)*(1+randn),
    (2) cooperative exploitation W1*Xb + R*W2*|Xb - X(t)|, or (3) cooperative exploration
    W1*Xb - R*W2*|Xb - X(t)|, selected by random thresholds r1 < l and r2 vs E.

    '
  invariant_exploited: 'The monotonic relationship between fitness deficit and search
    amplitude: agents farther from the best solution receive larger hunger weights,
    which proportionally expand their cooperative search radius, creating a natural
    fitness-proportional gradient from exploitation (near-optimal agents) to exploration
    (far-from-optimal agents) without external scheduling.

    '
  cost_paid: 'O(N * d) per iteration for population-wide hunger computation and position
    updates; requires tuning of at least three hyperparameters (l for self-vs-cooperative
    switch, E for exploitation-vs-exploration switch, LH for hunger cap); no convergence
    guarantee in general; performance degrades if hunger lower bound LH is poorly
    calibrated relative to the fitness landscape scale.

    '
  preconditions:
  - Bounded search space with finite UB and LB per dimension
  - Scalar fitness function producing a total order on agents (needed to identify
    BF and WF)
  - Population size N >= 2 to avoid degenerate WF = BF case
  - Hunger lower bound LH chosen to be meaningful relative to the fitness range
  failure_modes:
  - Division by zero or undefined hunger when all agents share identical fitness (WF
    equals BF)
  - Premature convergence if hunger weights collapse to near-zero for all agents,
    freezing cooperative search
  - Excessive exploration if LH is set too high, preventing any agent from exploiting
    local improvements
  - Poor scaling to high-dimensional spaces where the range (UB - LB) dominates hunger
    computation, making all agents maximally hungry and indistinguishable
  - Sensitivity to parameters l and E without adaptive scheduling, leading to suboptimal
    mode-switching frequency on different problem classes
sources:
- id: W3134651880
  title: 'Hunger games search: Visions, conception, implementation, deep analysis,
    perspectives, and towards performance shifts'
  url: https://doi.org/10.1016/j.eswa.2021.114864
solves:
- P-hunger-games-search-visions-conception-implementation-de
uses:
- fitness_proportional_hunger_weighting
- stochastic_exploitation_exploration_switching
- population_based_position_update
breaks_obstacle:
- premature_convergence_in_population_metaheuristics
- unprincipled_exploration_exploitation_tradeoff
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e71dd9a14667
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 54.09
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The Hunger Games Search (HGS) algorithm converts the biological motivation hierarchy of hunger into a population-based metaheuristic where each agent's search behaviour is dynamically governed by a hunger-driven weight, enabling adaptive exploration-exploitation balance without metaphor-driven over-engineering [s:003].
- **The Trick:** Three stochastic "game" rules switch between self-dependent random search (Game 1), cooperative exploitation toward the best individual (Game 2), and cooperative exploration away from the best individual (Game 3), with hunger weights W1 and W2 scaling the activity range of each agent based on its fitness deficit relative to the best and worst solutions [s:012][s:014].
- **Counterfactual:** Without the hunger-weight mechanism, the algorithm would collapse into a standard position-update scheme lacking fitness-proportional adaptivity, losing the ability to modulate exploration breadth per individual based on how far each agent is from the current optimum [s:016].

## 1. What Was the Problem?
The optimization community had accumulated a large number of population-based metaheuristic algorithms inspired by animal behaviour, but many suffered from uncertain and immature performance due to manipulated internet marketing, product bundling, and advertising techniques [s:003]. These methods exhibited similar overused metaphors, similar immature exploration and exploitation components, and an insecure tradeoff between exploration and exploitation trends in real-world cases [s:003]. Users were forced to extensively modify and adjust operations based on main evolutionary methods just to reach faster convergence, more stable balance, and high-quality results [s:003]. The core challenge was to design a general-purpose population-based optimizer with a simple structure, special stability features, and competitive performance for both constrained and unconstrained problems [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior swarm-based optimization methods based on animal characters were not studied deeply in their original works, and their mathematical models suffered from structural defects, mediocre performance, problematic verification methods, apparent similarity in structure, and slightly modified components [s:007]. These issues affected reliability in the optimization community without sufficient attention to performance aspects, complexity, parameter tuning, comparison with advanced optimizers, and verification using CEC competition sets [s:007]. The fundamental bottleneck was the lack of a principled mechanism to balance exploration and exploitation: there is no free lunch, and no algorithm can solve all optimization problems as the best method, since each algorithm shows superiority in some specific optimization problems [s:009].

## 3. What Solution Worked
HGS proposes a new metaheuristic inspired by social animals' cooperative behaviour where search activity is proportional to their level of hunger [s:009]. The algorithm uses three game instructions: Game 1 performs self-dependent random search at the current location; Game 2 moves toward the best individual with hunger-weighted cooperation; Game 3 moves away from the best individual for exploration [s:012]. Hunger is computed per individual based on fitness deficit relative to the best fitness, normalized by the feature space range, and capped by a lower bound LH [s:014]. The energy parameter E controls the stochastic switch between exploitation (Game 2) and exploration (Game 3), while parameter l controls the switch between self-dependent and cooperative search modes [s:012][s:016]. The adaptive and time-varying mechanisms allow HGS to handle multi-modality and local optima problems more effectively [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Initialize a population of individuals with random positions in the search space bounded by UB and LB [s:015].
2. Compute hunger for each individual: the best individual gets hunger set to 0; all others accumulate hunger H computed from their fitness deficit TH = (F(i) − BF) / (WF − BF) × r6 × 2 × (UB − LB), capped at LH [s:014].
3. Calculate hunger weights W1 and W2 from the hunger values, which scale the influence of cooperative search [s:015].
4. Compute the energy parameter E which governs the stochastic transition between exploitation and exploration modes [s:015].
5. Update the random vector R within range [−a, a] to modulate search direction [s:015].
6. For each individual, apply one of three game rules based on random thresholds r1 and r2: Game 1 (r1 < l) performs local random search X(t)·(1 + randn(1)); Game 2 (r1 > l, r2 > E) exploits by moving toward Xb with W1·Xb + R·W2·|Xb − X(t)|; Game 3 (r1 > l, r2 < E) explores by moving away with W1·Xb − R·W2·|Xb − X(t)| [s:012].
7. The search directions divide into two categories: self-dependent search on the basis of X(t) (Game 1) and cooperative search on the basis of Xb (Games 2 and 3), where refinement of R, W1, and W2 evolves positions within the feature space [s:013].
8. Iterate until convergence, returning the best fitness BF and best position Xb [s:015].

## 5. Concrete Walkthrough / Core Equation
Consider a 1-D search space with UB = 10, LB = −10, a population of 3 individuals at positions X = [2.0, −5.0, 7.0], with fitness values F = [3.0, 8.0, 1.0] (lower is better). The best fitness BF = 1.0 (individual 3), worst fitness WF = 8.0 (individual 2). For individual 1, TH = (3.0 − 1.0)/(8.0 − 1.0) × r6 × 2 × (10 − (−10)). With r6 = 0.5, TH = (2.0/7.0) × 0.5 × 2 × 20 = 40/7 ≈ 5.714 [d:toy_check]. The hunger weight W1 scales cooperative influence proportionally to hunger. Game 2 update for individual 1 with W1 = 0.4, W2 = 0.6, R = 0.3, Xb = 7.0: new position = 0.4×7.0 + 0.3×0.6×|7.0 − 2.0| = 2.8 + 0.9 = 3.7 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed parameters from HGS core equation (Game 2)
Xb = np.array(7.0)       # best position
X_t = np.array(2.0)      # current individual position
W1 = np.array(0.4)       # hunger weight 1
W2 = np.array(0.6)       # hunger weight 2
R = np.array(0.3)        # random vector in [-a, a]

# Game 2: X(t+1) = W1 * Xb + R * W2 * |Xb - X(t)|
new_pos = W1 * Xb + R * W2 * np.abs(Xb - X_t)

# Verify: 0.4*7.0 + 0.3*0.6*|7.0-2.0| = 2.8 + 0.9 = 3.7
assert np.isclose(new_pos, 3.7), f"Expected 3.7, got {new_pos}"

# Verify hunger computation: TH = (F-BF)/(WF-BF) * r6 * 2 * (UB-LB)
# (3.0-1.0)/(8.0-1.0) * 0.5 * 2 * (10-(-10)) = (2/7)*0.5*2*20 = 40/7
F_i, BF, WF, r6, UB, LB = 3.0, 1.0, 8.0, 0.5, 10.0, -10.0
TH = (F_i - BF) / (WF - BF) * r6 * 2 * (UB - LB)
assert np.isclose(TH, 40.0 / 7.0), f"Expected ~5.714, got {TH}"
```

## 6. Verification & Where It Breaks
HGS was validated on 23 well-known benchmark unimodal and multimodal functions against 15 other methods including both well-established (BBO, PSO, DE, FA, BA, FPA) and recent (SCA, SSA, GWO, MFO, WOA, GOA, DA, ALO, MVO) optimizers [s:020]. On the benchmark suite, HGS achieved an average Friedman rank of 2.17, placing first overall [s:024]. On specific functions, HGS achieved results such as 2.50E-137 on F4, 1.92E+01 on F5, and 7.78E-07 on F6, demonstrating competitive or superior performance [s:022]. On constrained benchmark functions F22 and F23, HGS achieved −1.04E+01 and −1.05E+01 respectively [s:024]. The algorithm's structural qualities include stochastic switching elements, adaptive time-varying mechanisms for multi-modality, hunger ratio consideration for fitness-wise performance change, and parameters l and E that assist in evolving initial positions and search modes [s:016]. The paper notes that the hunger sensation H is limited to a lower bound LH, and in order to make the algorithm get better performance, the upper and lower bounds must be controlled [s:014].
