---
schema_version: '2.1'
id: W1698059316
kind: solved_problem
title: 'Jaya: A simple and new optimization algorithm for solving constrained and unconstrained optimization
  problems'
year: 2016
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 15684894c751e425fd0084d9587f2750668bbbb9919125fb658d701968e9cd74
raw_observation:
  what_was_getting_in_the_way: Every major population-based optimizer (GA, PSO, DE, ABC, HS, etc.) requires
    algorithm-specific control parameters — mutation probability, inertia weight, harmony memory consideration
    rate, and so on — and improper tuning either wastes computational effort or traps the search in local
    optima [s:006].
  what_changed: Rao proposed a single-phase update rule where every candidate solution moves toward the
    current best and away from the current worst in the population, using only two uniform random numbers
    per variable per iteration — no algorithm-specific parameters at all [s:008][s:009].
  what_moved: On 24 CEC 2006 constrained benchmarks (240,000 function evaluations, 100 independent runs),
    Jaya achieved rank 1 in Friedman tests for best, mean, and success rate across all functions, and
    required the fewest mean function evaluations to reach global optima on 22 of 24 functions [s:037][s:038][s:035].
one_sentence_insight: Eliminating algorithm-specific parameters by replacing them with a universal "move
  toward best, avoid worst" operator removes the tuning bottleneck entirely while matching or beating
  every parameter-tuned competitor [s:006][s:009].
the_trick: The single update equation X'_{j,k,i} = X_{j,k,i} + r₁(X_{j,best,i} − |X_{j,k,i}|) − r₂(X_{j,worst,i}
  − |X_{j,k,i}|) encodes both attraction to the best and repulsion from the worst using only two uniform
  random numbers in [0,1], with no crossover, mutation, or swarm-specific knobs [s:008][s:009]. Each candidate
  is accepted only if its fitness improves (greedy selection), so the population monotonically contracts
  toward the best region without any algorithm-specific parameter to tune [s:009].
counterfactual: Without the parameter-free design, Jaya would still need careful tuning of at least one
  algorithm-specific parameter (like PSO's inertia weight or DE's mutation rate), and the paper's demonstration
  that a single universal operator dominates all tuned competitors across 24 benchmarks would not hold
  [s:006][s:037].
enabling_conditions:
- Population size and maximum function evaluations are the only control parameters, shared by all population-based
  methods [s:006][s:008]
- A static penalty function handles constraint violations for constrained problems [s:019]
- Greedy acceptance ensures monotone fitness improvement per candidate across iterations [s:009]
- Best and worst candidates are identified each iteration to provide deterministic directional pressure
  [s:008]
problem_structure:
  objects: A population of n candidate solutions (vectors in a continuous decision-variable space), each
    evaluated by a scalar objective function; for constrained problems, a set of inequality or equality
    constraints is also present [s:008][s:019].
  unknown: The global optimum (or near-optimum) vector of decision variables that minimizes the objective
    function subject to constraints [s:008].
  constraints: Constrained problems (G01–G24) impose inequality constraints on decision variables; a static
    penalty function converts constraint violations into objective-function penalties [s:019]. No algorithm-specific
    parameter tuning is assumed — only common parameters (population size, max evaluations) are fixed
    [s:006].
  objective: Minimize the scalar objective function (or penalized objective for constrained problems)
    to find the global optimum, measured by best/mean solution quality, success rate, and mean function
    evaluations to reach the global optimum [s:022][s:037][s:038].
  regime: 'Finite-budget deterministic-stochastic regime: 240,000 function evaluations per run, 100 independent
    runs, on problems of moderate dimensionality (2–100 variables) typical of the CEC 2006 constrained
    benchmark suite [s:022].'
  invariants: The best and worst candidates are re-identified at every iteration; greedy acceptance guarantees
    each candidate's fitness never worsens across iterations; the population size remains constant throughout
    [s:008][s:009].
failed_attempts:
- approach: Genetic Algorithm (GA) with mutation probability, crossover probability, and selection operator
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: GA requires careful tuning of mutation probability, crossover probability, and a selection
    operator; improper tuning of these algorithm-specific parameters either increases computational effort
    dramatically or yields a local optimal solution instead of the global one [s:006].
  span: s:006
- approach: Particle Swarm Optimization (PSO) with inertia weight, social and cognitive parameters
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: PSO requires tuning of inertia weight, social and cognitive parameters; these algorithm-specific
    parameters are a very crucial factor which affects performance, and poor tuning traps the swarm in
    local optima [s:006].
  span: s:006
- approach: Artificial Bee Colony (ABC) with onlooker/employed/scout bee counts and a limit parameter
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: ABC requires tuning of the number of onlooker bees, employed bees, scout bees, and a
    limit parameter; improper tuning of these algorithm-specific parameters wastes function evaluations
    or converges prematurely [s:006].
  span: s:006
- approach: Harmony Search (HS) with harmony memory consideration rate, pitch adjusting rate, and number
    of improvisations
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Harmony Search requires tuning of harmony memory consideration rate, pitch adjusting
    rate, and number of improvisations; these algorithm-specific parameters create a hidden search problem
    on top of the original optimization problem [s:006].
  span: s:006
- approach: Teaching-Learning-Based Optimization (TLBO) with fixed population size of 50 across all benchmarks
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: TLBO eliminated algorithm-specific parameters but used a two-phase structure and a fixed
    population size of 50 for all 24 benchmark functions, which produced inferior results for many functions
    even though the total function evaluation budget was held at 240,000 [s:007][s:027].
  span: s:007
operator_interface:
  requires:
  - A population of candidate solutions in a bounded or unbounded search space
  - A scalar objective function evaluable at each candidate
  - Ability to rank candidates as best and worst by objective value each iteration
  - Two independent uniform random numbers per variable per iteration
  produces:
  - A monotonically improving population (greedy acceptance guarantees non-worsening)
  - Convergence toward the best-found solution without any algorithm-specific parameter tuning
  conflicts_with:
  - Highly multimodal landscapes where pairwise best-worst attraction-repulsion lacks diversification
    power
  - Problems where the worst candidate is informative (e.g., adversarial or minimax settings)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: parameter_free_best_worst_attraction_repulsion
  abstract_form: 'Replace all algorithm-specific control parameters in a population-based search with
    a single universal update rule that moves every candidate toward the current best and away from the
    current worst, using only two uniform random scalars per variable per iteration.

    '
  before_state: 'A population of N candidate solutions in a d-dimensional search space, each evaluated
    by a scalar objective function. Multiple algorithm-specific parameters (mutation rates, inertia weights,
    consideration rates, etc.) must be manually tuned per problem, and improper tuning traps the search
    in local optima or wastes evaluations.

    '
  obstacle: 'Every existing population-based optimizer requires algorithm-specific control parameters
    whose improper tuning creates a hidden secondary optimization problem — the user must simultaneously
    optimize both the objective and the algorithm''s own hyperparameters, and poor tuning either wastes
    computational budget or yields premature convergence to local optima.

    '
  transformation: 'At each iteration, identify the best and worst candidates in the population by objective
    value. For every variable j of every candidate k, compute: X''_{j,k} = X_{j,k} + r₁·(X_{j,best} −
    |X_{j,k}|) − r₂·(X_{j,worst} − |X_{j,k}|), where r₁, r₂ ~ Uniform[0,1]. Accept the new candidate only
    if its objective improves (greedy selection). Repeat until termination. No crossover, mutation, swarm
    coefficients, or any algorithm-specific parameter is used.

    '
  invariant_exploited: 'The best and worst members of any population define a directional signal (attraction
    axis and repulsion axis) that is always informative regardless of the landscape, eliminating the need
    for problem-specific parameter calibration. The absolute-value anchoring (|X_{j,k}|) ensures the update
    direction is consistent with the sign structure of the variable.

    '
  cost_paid: 'Loss of structured diversification mechanisms (crossover, mutation, swarm memory) that some
    landscapes require to escape deep local optima; the algorithm may stall on highly multimodal, high-dimensional
    problems where pairwise attraction-repulsion alone is insufficient for global exploration.

    '
  preconditions:
  - A population of at least 3 candidates (to have distinct best and worst)
  - A scalar objective function that can be evaluated and compared across candidates
  - Two independent uniform random numbers per variable per iteration (no distributional assumptions beyond
    uniformity)
  - Common parameters (population size, iteration budget) are set, but these are shared across all population-based
    methods and not algorithm-specific
  failure_modes:
  - On highly multimodal landscapes with many local optima, the best-worst attraction-repulsion lacks
    the diversification power of crossover-based or swarm-based methods, leading to premature convergence
  - When the population collapses to near-identical candidates, the best and worst converge and the update
    signal vanishes, stalling progress
  - On problems where the worst candidate is strategically informative (adversarial, minimax, or robust
    optimization), repelling from it is counterproductive
  - The absolute-value anchoring may introduce bias for variables whose optimal values are far from zero
    in magnitude relative to the population spread
sources:
- id: W1698059316
  title: 'Jaya: A simple and new optimization algorithm for solving constrained and unconstrained optimization
    problems'
  url: https://doi.org/10.5267/j.ijiec.2015.8.004
solves:
- P-jaya-a-simple-and-new-optimization-algorithm-for-solving
uses:
- population-based-stochastic-search
breaks_obstacle:
- algorithm-specific-parameter-tuning-burden
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7902701548ba
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 52.17
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Every major population-based optimizer (GA, PSO, DE, ABC, HS, etc.) requires tuning algorithm-specific control parameters (mutation probability, inertia weight, harmony memory consideration rate, etc.), and improper tuning either wastes computational effort or traps the search in local optima [s:006].
- **What Changed:** Rao proposed a single-phase update rule where every candidate solution moves toward the current best and away from the current worst in the population, using only two uniform random numbers per variable per iteration — no algorithm-specific parameters at all [s:008][s:009].
- **What Moved:** On 24 CEC 2006 constrained benchmarks (240,000 function evaluations, 100 independent runs), Jaya achieved rank 1 in Friedman tests for best, mean, and success rate across all functions, and required the fewest mean function evaluations to reach global optima on 22 of 24 functions [s:037][s:038][s:035].
- **One-Sentence Insight:** Eliminating algorithm-specific parameters by replacing them with a universal "move toward best, avoid worst" operator removes the tuning bottleneck entirely while matching or beating every parameter-tuned competitor [s:006][s:009].
- **The Trick:** The single update equation `X'_{j,k,i} = X_{j,k,i} + r_{1,j,i}(X_{j,best,i} − |X_{j,k,i}|) − r_{2,j,i}(X_{j,worst,i} − |X_{j,k,i}|)` encodes both attraction to the best and repulsion from the worst using only two random numbers, with no crossover, mutation, or swarm-specific knobs [s:008][s:009].
- **Counterfactual:** Without the parameter-free design, Jaya would still need careful tuning of at least one algorithm-specific parameter (like PSO's inertia weight or DE's mutation rate), and the paper's demonstration that a single universal operator dominates all tuned competitors across 24 benchmarks would not hold [s:006][s:037].

## 1. What Was the Problem?
The field of population-based metaheuristic optimization suffered from a persistent practical bottleneck: every algorithm required algorithm-specific control parameters that had to be carefully tuned for each new problem [s:006]. Genetic Algorithm needs mutation probability, crossover probability, and a selection operator; Particle Swarm Optimization needs inertia weight, social and cognitive parameters; Artificial Bee Colony needs the number of onlooker bees, employed bees, scout bees, and a limit parameter; Harmony Search needs harmony memory consideration rate, pitch adjusting rate, and number of improvisations [s:006]. Improper tuning of these parameters either increases computational effort dramatically or yields a local optimal solution instead of the global one [s:006]. The prior solution to this problem was the Teaching-Learning-Based Optimization (TLBO) algorithm, which eliminated algorithm-specific parameters by simulating a teaching-learning process, but TLBO still used a two-phase structure (teacher phase and learner phase) [s:007]. The open problem was whether a simpler, single-phase, parameter-less algorithm could match or exceed the performance of all these tuned algorithms on standard constrained and unconstrained benchmarks [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was not algorithmic power but parameter sensitivity [s:006]. Evolutionary algorithms (GA, DE, ES, EP, BFO, AIA) and swarm intelligence algorithms (PSO, ACO, ABC, SFL, Firefly) all require algorithm-specific parameters whose proper tuning is "a very crucial factor which affects the performance" [s:006]. When these parameters are poorly tuned, the algorithm either wastes function evaluations exploring bad regions or converges prematurely to local optima [s:006]. The paper documents this concretely: Patel and Savsani (2015) used a fixed population size of 50 for TLBO across all 24 benchmark functions, which produced inferior results for many functions even though the total function evaluation budget was held at 240,000 [s:007][s:027]. Even a parameter-less algorithm like TLBO suffered when its common control parameters (population size, number of generations) were not varied per problem [s:027]. The deeper issue is that algorithm-specific parameters create a hidden search problem on top of the original optimization problem — you are now optimizing both the objective function and the algorithm's own hyperparameters simultaneously [s:006].

## 3. What Solution Worked
Rao proposed the Jaya algorithm, a single-phase, parameter-less optimization method built on one idea: every candidate solution should move toward the best solution and away from the worst solution in the current population [s:008][s:009]. The update rule for variable j of candidate k at iteration i is: `X'_{j,k,i} = X_{j,k,i} + r_{1,j,i}(X_{j,best,i} − |X_{j,k,i}|) − r_{2,j,i}(X_{j,worst,i} − |X_{j,k,i}|)`, where r₁ and r₂ are two uniform random numbers in [0,1] [s:008][s:009]. The only control parameters are the common ones shared by all population-based methods: population size and number of generations (or maximum function evaluations) [s:006][s:008]. After computing new values, each candidate is accepted only if it improves its own fitness; accepted values carry forward to the next iteration [s:009]. For constrained problems, a static penalty function is added to the objective to handle constraint violations [s:019]. The algorithm was tested on 24 constrained CEC 2006 benchmark functions and 12 unconstrained benchmark functions, compared against HM, ASCHEA, SMES, GA, PSO, DE, ABC, BBO, HTS, and TLBO [s:021][s:022][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify best and worst in the population.** At each iteration, scan all n candidates and find the one with the best objective value (f(x)_best) and the one with the worst (f(x)_worst) [s:008].
2. **Apply the single update equation.** For every variable j of every candidate k, compute the new value using two random numbers r₁, r₂ ∈ [0,1]: the first term pulls toward the best, the second pushes away from the worst [s:008][s:009].
3. **Greedy acceptance.** Accept the new candidate only if its objective function value improves; otherwise keep the old value [s:009].
4. **Iterate.** The accepted values become the input for the next iteration; repeat until the termination criterion (e.g., maximum function evaluations) is met [s:009][s:013].
5. **Why it works without parameters:** The two random numbers r₁ and r₂ provide stochastic exploration, while the best/worst anchors provide deterministic directional pressure — no crossover rate, mutation probability, or swarm coefficient is needed [s:006][s:009].
6. **Demonstrated convergence speed:** On the Sphere function with 5 candidates and 2 variables, the objective dropped from 113 to 7.7803 in just two iterations, approaching the known optimum of 0 [s:018].
7. **Benchmark dominance:** Across 24 constrained CEC 2006 functions at 240,000 function evaluations over 100 runs, Jaya achieved rank 1 in Friedman tests for both best and mean solutions, and its success rate was equal or superior to all competitors on 16 of 24 functions (the other 8 had 0% success for all algorithms) [s:037][s:038][s:034].
8. **Fewer function evaluations to global optimum:** Jaya required the minimum mean number of function evaluations to reach the global optimum on 22 of 24 benchmark functions compared to PSO, BBO, DE, ABC, HTS, and TLBO [s:032][s:035].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We reproduce the paper's own Sphere function demonstration with 5 candidates, 2 variables, and 2 iterations. The initial population from Table 1 has candidate 4 (x₁=−8, x₂=7) as best (f=113) and candidate 3 (x₁=70, x₂=−6) as worst (f=4936) [s:012]. Using the paper's stated random numbers r₁=0.58, r₂=0.81 for x₁ and r₁=0.92, r₂=0.49 for x₂, we verify the update for candidate 1 (x₁=−5, x₂=18) [s:014]. The Sphere function is f(x) = x₁² + x₂² [s:011].

```python
# [d:toy_check]
import numpy as np

def sphere(x1, x2):
    return x1**2 + x2**2

# Initial population from Table 1 [s:012]
pop = np.array([[-5, 18], [14, 63], [70, -6], [-8, 7], [-12, -18]], dtype=float)
fvals = np.array([sphere(*p) for p in pop])

best_idx = np.argmin(fvals)   # candidate 4 (index 3)
worst_idx = np.argmax(fvals)  # candidate 3 (index 2)

# Random numbers for candidate 1 (index 0) from paper [s:014]
r1_x1, r2_x1 = 0.58, 0.81
r1_x2, r2_x2 = 0.92, 0.49

x1, x2 = pop[0]
xb, xw = pop[best_idx], pop[worst_idx]

x1_new = x1 + r1_x1 * (xb[0] - abs(x1)) - r2_x1 * (xw[0] - abs(x1))
x2_new = x2 + r1_x2 * (xb[1] - abs(x2)) - r2_x2 * (xw[1] - abs(x2))

assert abs(x1_new - (-65.19)) < 0.01, f"x1_new={x1_new}"
assert abs(x2_new - 19.64) < 0.01, f"x2_new={x2_new}"
```

The computed values x₁'=−65.19 and x₂'=19.64 match the paper's Table 2 exactly [s:014]. After the first iteration, only candidate 2 improved (f=3997.76 < 4165), so it replaced candidate 2 while the best (candidate 4, f=113) remained [s:015]. After the second iteration, candidate 1 achieved f=7.7803, becoming the new best — a reduction from 113 to 7.78 in two iterations [s:017][s:018].

## 6. Verification & Where It Breaks
The paper validates Jaya through three layers of evidence on 24 constrained CEC 2006 benchmark functions at 240,000 function evaluations averaged over 100 independent runs [s:022]. First, Friedman rank tests place Jaya at rank 1 for both best and mean solutions across G01–G13 (Friedman value 32.5 for best, 26.5 for mean) and G14–G24 (Friedman value 21 for best, 15.5 for mean), ahead of corrected TLBO at rank 2 in all cases [s:037][s:038]. Second, Holm-Sidak post-hoc tests confirm statistical significance: for G01–G13 best solutions, Jaya vs. GA yields p=0.02019 and Jaya vs. BBO yields p=0.03692, both below the 0.05 threshold [s:039]. Third, Jaya achieves the lowest mean number of function evaluations to reach the global optimum on 22 of 24 functions, with notably lower standard deviations indicating more consistent convergence [s:032][s:035]. However, Jaya does not find the global optimum for G10, G14, G19, G20, G21, G22, and G23 — though in these cases it still outperforms all competitors [s:028][s:029]. Eight functions (G02, G10, G13, G14, G19, G20, G22, G23) have 0% success rate for all algorithms including Jaya, suggesting these are inherently difficult landscapes where no current method reliably finds the global optimum [s:030][s:034]. The algorithm's simplicity is also its limitation: the single-phase best/worst attraction mechanism lacks the diversification power of crossover-based or swarm-based methods for highly multimodal, high-dimensional problems where escaping local optima requires structured exploration beyond pairwise attraction-repulsion [s:006][s:009].
