---
schema_version: '2.1'
id: ARXIV-1911.02417
kind: solved_problem
title: Energy Efficient Federated Learning Over Wireless Communication Networks
year: 2020
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-sa
source_sha256: 6ec66c0db5b188934fff9b133a360b978c8171f8d86e02c5a3babd0462b390c5
one_sentence_insight: Jointly optimizing local computation accuracy and wireless transmission
  resources cuts federated learning energy by up to 59.5% versus communication-only
  methods.
the_trick: The key mechanism is deriving the FL convergence rate for arbitrary local
  accuracy η, showing that global iterations scale as 1/(1−η), which creates a quantifiable
  tradeoff between local computation effort and communication rounds. This relationship
  is then embedded into a joint optimization problem that simultaneously tunes time
  allocation, bandwidth, power, computation frequency, and learning accuracy, solved
  via a two-step iterative algorithm with closed-form subproblem solutions.
counterfactual: Without the joint optimization, conventional FL methods that only
  tune wireless transmission resources ignore the accuracy-iteration coupling and
  achieve up to 59.5% higher energy consumption. Prior convergence analyses restricted
  to η=0 could not capture the fundamental tradeoff, leaving the accuracy-latency-energy
  optimization space unexplored.
enabling_conditions:
- Local accuracy η is a tunable parameter that directly controls global iteration
  count via the 1/(1−η) scaling law
- Both computation energy and transmission energy are significant and jointly dependent
  on the accuracy-latency tradeoff
- The joint optimization problem decouples into tractable subproblems admitting closed-form
  solutions at each iteration step
- A feasible initial solution exists (minimum completion time T* does not exceed the
  maximum delay constraint T)
problem_structure:
  objects: K wireless users each running a local FL model, a base station aggregating
    models, time allocation vector t, bandwidth allocation vector b, power control
    vector p, computation frequency vector f, and a scalar local accuracy η.
  unknown: The optimal joint resource allocation (t, b, f, p, η) minimizing total
    energy consumption across all users.
  constraints: Latency constraint (execution and transmission time must not exceed
    maximum completion time T), per-user transmission power limits, total bandwidth
    budget, and non-negativity of all resource variables.
  objective: Minimize total energy consumption, defined as the sum over all users
    of computation energy plus transmission energy, scaled by the number of global
    iterations.
  regime: Finite-user wireless federated learning with heterogeneous computation capabilities,
    operating under a hard latency deadline and limited energy budgets.
  invariants: The objective value of the joint optimization problem is nonincreasing
    across iterations of the two-step algorithm and lower-bounded by zero, guaranteeing
    convergence to a local optimum.
failed_attempts:
- approach: Wireless transmission-only optimization (prior works [30-34])
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior approaches focused exclusively on delay and energy for wireless
    transmission without considering the delay/energy tradeoff between local learning
    computation and transmission, treating the learning accuracy as fixed rather than
    a co-optimizable variable.
  span: s:004
- approach: FL convergence analysis restricted to η=0 (prior work [37, Eq. (9)])
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior convergence analysis only studied the number of iterations
    needed for FL convergence under the special case where local accuracy η equals
    zero, without providing a general convergence rate for FL with arbitrary η, making
    it impossible to optimize the accuracy-iteration-energy tradeoff.
  span: s:025
operator_interface:
  requires:
  - A distributed optimization problem with at least two coupled resource dimensions
    (e.g., local computation and communication) whose costs are jointly determined
    by a shared accuracy or quality parameter
  - A convergence rate expressible as a function of the shared quality parameter (e.g.,
    iteration count scaling as g(η))
  - A latency or deadline constraint bounding total execution time
  - Per-node resource budgets (energy, bandwidth, compute capacity) that are finite
    and coupled to the quality parameter
  produces:
  - A feasible resource allocation (time, bandwidth, power, frequency, accuracy) minimizing
    total energy under latency constraints
  - A provable convergence guarantee for the distributed optimization at the allocated
    accuracy level
  - A closed-form or low-complexity iterative solution scaling linearly with the number
    of participating nodes
  conflicts_with:
  - When the latency constraint is so tight that no feasible allocation exists (minimum
    completion time exceeds deadline)
  - When the convergence rate function g(η) is non-monotone or non-convex in the quality
    parameter, breaking the alternating-block structure
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Jointly minimize a sum of per-node cost functions (each depending
    on a shared quality parameter and node-specific resource allocations) subject
    to a global deadline constraint, by alternating between optimizing the shared
    quality parameter and per-node resource variables in closed-form blocks.

    '
  before_state: 'A distributed optimization system with K nodes, each performing local
    computation and communicating results to a central aggregator, where both computation
    cost and communication cost are coupled through a single accuracy/quality parameter
    η, and no prior method accounts for the tradeoff between local accuracy and global
    iteration count.

    '
  obstacle: 'The number of global iterations needed for convergence scales as 1/(1−η)
    with local accuracy η, creating a fundamental tradeoff: higher local accuracy
    reduces global iterations but increases per-iteration computation time. Prior
    approaches optimized only communication resources, ignoring this accuracy-latency-energy
    coupling, leaving the joint optimization problem unsolved.

    '
  transformation: '(1) Derive the convergence rate as a/(1−η) for arbitrary local
    accuracy η, establishing the accuracy-iteration-count relationship. (2) Formulate
    a joint constrained optimization minimizing total energy (computation + communication)
    over time allocation, bandwidth, power, computation frequency, and accuracy. (3)
    Apply alternating-block minimization: fix resource variables and optimize (time,
    accuracy) via a first-order condition; fix (time, accuracy) and optimize (bandwidth,
    power, frequency) via decoupled closed-form subproblems. (4) Resolve feasibility
    via bisection on the minimum completion time.

    '
  invariant_exploited: 'Monotone coupling structure: the convergence rate a/(1−η)
    is a strictly increasing function of η, and each node''s computation and communication
    costs are monotone in their respective resource variables, enabling the alternating-block
    decomposition to converge (objective is nonincreasing and lower-bounded by zero
    at each step).

    '
  cost_paid: 'Iterative algorithm complexity O(L_it · S · K) where S involves logarithmic
    factors of target accuracies; the alternating-block approach converges to a local
    (not global) optimum; requires an initial feasible solution obtained by solving
    a completion-time minimization subproblem via bisection; the parameter ξ controlling
    step size must be tuned adaptively (start large, halve when loss plateaus).

    '
  preconditions:
  - Convergence rate of the distributed optimization is expressible as a/(1−η) for
    some constant a determined by problem parameters (smoothness, strong convexity,
    target accuracy)
  - Per-node computation cost is a monotone function of local accuracy η and computation
    frequency
  - Per-node communication cost is a monotone function of bandwidth and transmit power
  - A global latency/deadline constraint exists that couples all nodes
  - The problem is feasible (minimum completion time does not exceed the deadline)
  failure_modes:
  - Infeasibility when the minimum completion time T* exceeds the maximum allowed
    latency T, requiring problem re-parameterization or deadline relaxation
  - Convergence to a local rather than global optimum due to the non-convex joint
    problem structure
  - Degradation when the convergence rate function deviates from the assumed a/(1−η)
    form (e.g., non-convex loss landscapes where the theoretical rate does not hold)
  - Numerical instability when the accuracy parameter η approaches 1, causing the
    iteration count a/(1−η) to diverge
sources:
- id: ARXIV-1911.02417
  title: Energy Efficient Federated Learning Over Wireless Communication Networks
  url: https://doi.org/10.1109/twc.2020.3037554
solves:
- P-energy-efficient-federated-learning-over-wireless-commun
uses:
- convergence-rate-accuracy-tradeoff
- alternating-block-minimization
- constrained-resource-allocation
breaks_obstacle:
- accuracy-latency-energy-tradeoff-blindness
depends_on: []
combines_with:
- ARXIV-2202.06105
provenance:
  memory_snapshot_sha: eae981812348
  domain_engineer:
    role: eng-02
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 55.94
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Energy-efficient federated learning over wireless networks requires jointly optimizing local computation accuracy and wireless transmission resources, because both computation and communication latencies are determined by the learning accuracy level [s:002].
- **The Trick:** The key insight is that the number of global iterations needed for FL convergence scales as $1/(1-\eta)$ where $\eta$ is local accuracy, creating a fundamental tradeoff: higher local accuracy reduces global iterations but increases local computation time [s:025].
- **Counterfactual:** Without this joint optimization, conventional FL methods that only consider wireless transmission energy achieve up to 59.5% higher energy consumption compared to the proposed scheme [s:007].

## 1. What Was the Problem?
The problem is energy-efficient transmission and computation resource allocation for federated learning over wireless communication networks, where each user trains a local FL model with limited computational resources and sends it to a base station for aggregation [s:002]. Both computation and communication latencies are determined by the learning accuracy level, and wireless users have limited energy budgets requiring consideration of both local computation energy and transmission energy [s:002]. The joint learning and communication problem is formulated as minimizing total energy consumption under a latency constraint [s:002].

Prior work focused on delay/energy for wireless transmission without considering the delay/energy tradeoff between learning and transmission [s:004]. The challenge is that FL involves exchanging learning models between users and the base station, making both computation and communication resources critical optimization variables [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches got stuck because they focused only on wireless transmission optimization without considering the fundamental tradeoff between local computation accuracy and global iteration count [s:004]. The works in [30-34] focused on delay/energy for wireless transmission without considering the delay/energy tradeoff between learning and transmission [s:004].

The real bottleneck is that FL convergence depends on local accuracy $\eta$: the number of global iterations $n$ increases with local accuracy at the rate of $1/(1-\eta)$ [s:025]. Prior work in [37, Eq. (9)] only studied the number of iterations needed for FL convergence under the special case where $\eta=0$, without providing a general convergence rate for FL with arbitrary $\eta$ [s:025]. This meant prior approaches could not optimize the fundamental accuracy-latency-energy tradeoff.

## 3. What Solution Worked
The solution is a novel energy-efficient computation and transmission resource allocation scheme that jointly optimizes time allocation, bandwidth allocation, power control, computation frequency, and learning accuracy [s:006]. The key contributions include deriving the FL convergence rate with arbitrary local accuracy $\eta$ and formulating a joint computation and transmission optimization problem [s:005].

The proposed iterative algorithm has two steps at each iteration: first optimize $(\bm{t},\eta)$ with fixed $(\bm{b},\bm{f},\bm{p})$, then update $(\bm{b},\bm{f},\bm{p})$ based on the obtained $(\bm{t},\eta)$ [s:031]. The algorithm achieves closed-form solutions at each step with low complexity $\mathcal{O}(L_{\text{it}}SK)$, growing linearly with the number of users $K$ [s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Derive FL convergence rate:** Theorem 1 shows that with $a=\frac{2L^{2}}{\gamma^{2}\xi}\ln\frac{1}{\epsilon_{0}}$ iterations and local accuracy $\eta$, the global iterations needed is $\frac{a}{1-\eta}$ [s:024]. This establishes the fundamental relationship between local accuracy and global iteration count [s:025].

2. **Formulate joint optimization:** Problem (19) minimizes total energy $\sum_{k=1}^{K} I_0(E_k^{\text{C}} + E_k^{\text{T}})$ subject to latency constraint (19a), transmission constraint (19b), and bandwidth constraint (19c) [s:030]. The constraint captures that execution time and transmission time should not exceed maximum completion time [s:030].

3. **Two-step iterative algorithm:** Step 1 optimizes $(\bm{t},\eta)$ using Theorem 2, which shows it's optimal to transmit with minimum time for each user [s:032]. Step 2 optimizes $(\bm{b},\bm{f},\bm{p})$ by decoupling into subproblems (27) and (28) [s:033].

4. **Closed-form solutions:** For computation frequency, it's always efficient to utilize minimum computation capacity $f_k$, with optimal $f_k^*$ obtained from constraint (27a) [s:034]. For bandwidth and power, Theorem 3 provides optimal solutions $(\bm{b}^*,\bm{p}^*)$ [s:034].

5. **Feasibility via bisection:** The completion time minimization problem (35) is solved using bisection method, where Theorem 4 shows optimal FL accuracy $\eta^*$ meets first-order condition $\sum_{k=1}^{K}u_k'(v_k(\eta^*))v_k'(\eta^*)=0$ [s:042].

## 5. Concrete Walkthrough / Core Equation
Let's verify the convergence rate formula from Theorem 1 with a concrete example. Consider $L=2$, $\gamma=1$, $\xi=0.5$, $\epsilon_0=0.01$, and local accuracy $\eta=0.9$. We compute $a=\frac{2L^{2}}{\gamma^{2}\xi}\ln\frac{1}{\epsilon_{0}}$ and verify that global iterations scale as $\frac{a}{1-\eta}$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters from Theorem 1
L = 2.0
gamma = 1.0
xi = 0.5
epsilon_0 = 0.01
eta = 0.9

# Compute 'a' from Theorem 1
a = (2 * L**2) / (gamma**2 * xi) * np.log(1 / epsilon_0)

# Verify global iterations formula
global_iterations = a / (1 - eta)

# Test with different eta values to verify 1/(1-eta) scaling
eta_values = [0.5, 0.7, 0.9, 0.95]
iterations = [a / (1 - e) for e in eta_values]

# Verify scaling property: iterations should increase as eta approaches 1
assert iterations[0] < iterations[1] < iterations[2] < iterations[3], "Iterations should increase with eta"
assert abs(iterations[2] / iterations[0] - (1 - eta_values[0]) / (1 - eta_values[2])) < 1e-10, "Scaling should follow 1/(1-eta)"
```

The formula shows that as local accuracy $\eta$ increases from 0.5 to 0.95, global iterations increase from $2a$ to $20a$, demonstrating the $1/(1-\eta)$ scaling relationship [d:toy_check].

## 6. Verification & Where It Breaks
The proposed scheme achieves up to 59.5% energy reduction compared to conventional FL methods in simulation results [s:007]. The algorithm always converges to a local optimal solution because the objective value of problem (19) is nonincreasing in each step and lower bounded by zero [s:034].

The approach breaks down when the problem becomes infeasible, i.e., when the minimum completion time $T^*$ exceeds the maximum delay constraint $T$ [s:038]. The algorithm requires an initial feasible solution, obtained by solving the completion time minimization problem (35) using bisection [s:038].

The computational complexity is $\mathcal{O}(L_{\text{it}}SK)$ where $S=\log 2(1/\epsilon_1)+\log 2(1/\epsilon_2)\log 2(1/\epsilon_3)$, growing linearly with users $K$, compared to SCA method complexity $O(L_{\text{sca}}K^3)$ [s:035][s:036]. The parameter $\xi$ should be chosen carefully: a very small value makes iteration time pretty large, so the algorithm starts with large $\xi$ and decreases to $\xi/2$ when loss doesn't decrease [s:026].
