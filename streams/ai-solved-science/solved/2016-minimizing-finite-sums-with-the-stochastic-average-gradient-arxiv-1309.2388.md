---
schema_version: '2.1'
id: ARXIV-1309.2388
kind: solved_problem
title: Minimizing finite sums with the stochastic average gradient
year: 2016
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 3b8001577311eaa08984dcb58d84207cd6ab33af2afa7dfe4a7531b966a19077
one_sentence_insight: Storing one recent gradient per component function and averaging
  them gives stochastic-gradient methods the fast convergence rates of full-gradient
  methods at constant per-step cost.
the_trick: SAG maintains a memory bank of the most recently computed exact gradient
  for each individual function in the finite sum, updating only the entry for the
  randomly chosen index at each iteration. The update direction is the average of
  all stored gradients, which approximates a full gradient without recomputing every
  component. This decouples iteration cost from dataset size while preserving the
  variance-reduction properties needed for fast convergence.
counterfactual: Without the per-component gradient memory, standard stochastic gradient
  methods remain stuck at O(1/√k) convergence for convex problems because each step
  relies on a single noisy unbiased estimate. Full-gradient methods achieve faster
  rates but cost O(n) per iteration, making them impractical for large-scale problems.
enabling_conditions:
- Each component function has a cheaply computable exact gradient (O(1) per component).
- The objective is a finite sum of smooth functions with known or estimable Lipschitz
  constant L.
- Memory of O(n·p) gradient vectors is feasible, or structured gradients reduce storage
  to O(n).
- Random (not cyclic) index selection is used, enabling a larger constant step size
  than cyclic variants.
problem_structure:
  objects: A finite sum F(x) = (1/n) Σᵢ fᵢ(x) of smooth convex (or strongly convex)
    component functions, each indexed by a data point, operating in ℝᵖ.
  unknown: The minimizer x* of F, approached iteratively through gradient-based updates
    with provable convergence rates.
  constraints: Each component fᵢ must be smooth with Lipschitz-continuous gradient
    (constant L). Convexity (or strong convexity with parameter μ) of each fᵢ is required.
    Storage of n gradient vectors of dimension p is a hard resource constraint.
  objective: Minimize the average objective F(x) = (1/n) Σᵢ fᵢ(x) at O(1) iteration
    cost per step, achieving O(1/k) for convex and linear O(ρᵏ) for strongly convex
    objectives.
  regime: Large-n finite-sum regime where n is very large (millions of data points)
    and per-iteration cost must be independent of n; the method targets the regime
    where full-gradient cost is prohibitive but stochastic-gradient convergence is
    too slow.
  invariants: The memory bank y always contains exactly one exact gradient per component
    function, evaluated at the most recent iterate at which that component was selected.
    The average of y serves as a progressively improving estimate of the full gradient.
failed_attempts:
- approach: Standard Stochastic Gradient (SG) methods
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Standard SG methods rely on unbiased single-sample gradient estimates,
    which theoretically caps their convergence rate at O(1/√k) for convex problems
    regardless of step-size strategy, and they require decreasing step sizes that
    prevent the linear convergence achievable with constant step sizes in the strongly-convex
    case.
  span: s:002
- approach: Momentum and Gradient Averaging (sample average of all previous gradients)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Momentum and gradient-averaging techniques improve practical performance
    or constants but do not improve the sublinear O(1/√k) convergence rates of standard
    SG methods, because the fundamental variance from single-sample gradients remains
    unaddressed.
  span: s:016
- approach: Iterate Averaging schemes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Iterate averaging schemes are robust but do not surpass the O(1/√k)
    and O(1/k) rates of standard SG methods, as they average noisy iterates rather
    than reducing the gradient variance at its source.
  span: s:018
- approach: Incremental Aggregated Gradient (IAG) with cyclic sampling
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The cyclic IAG method, structurally similar to SAG, suffers from
    numerical instability and requires a step size of approximately 1/(nL) to converge,
    making it much slower and less robust than the randomized SAG approach which allows
    a constant step size of 1/(16L).
  span: s:023
operator_interface:
  requires:
  - Objective decomposable as a finite sum of n smooth component functions
  - Each component function has a Lipschitz-continuous gradient with known constant
    L
  - Random uniform sampling over component indices is feasible
  - Memory of O(n·p) available to store one gradient vector per component
  produces:
  - O(1/k) convergence rate for general convex objectives (matching full-gradient
    methods)
  - Linear O(ρ^k) convergence rate for strongly-convex objectives with constant step
    size
  - O(1) per-iteration computational cost independent of n
  conflicts_with:
  - Memory budget insufficient for O(n·p) gradient storage
  - Component functions are non-smooth or lack finite Lipschitz constant
  - Objective is non-convex (convergence guarantees do not hold)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: amortized_gradient_memory_aggregation
  abstract_form: 'Maintain a memory bank of per-component gradient evaluations, refresh
    exactly one entry per iteration via stochastic index sampling, and use the running
    average of all stored entries as the update direction—achieving the variance-reduction
    of full-gradient aggregation at the per-step cost of a single stochastic gradient.

    '
  before_state: 'A finite-sum objective F(x) = (1/n) Σ f_i(x) with n component functions,
    each with Lipschitz gradient, to be minimized over a parameter vector x ∈ R^p.

    '
  obstacle: 'Stochastic-gradient methods achieve only O(1/√k) convergence for convex
    objectives because each update relies on a single noisy gradient with no variance
    reduction; full-gradient methods converge at O(1/k) but incur O(n) cost per iteration,
    which is prohibitive when n is large.

    '
  transformation: 'At each iteration k, sample a random index i_k uniformly from {1,…,n},
    compute the exact gradient ∇f_{i_k}(x^k), overwrite the stored memory entry y_{i_k}
    ← ∇f_{i_k}(x^k), then set the update direction d = (1/n) Σ_{i=1}^n y_i and step
    x^{k+1} = x^k − α d with constant α = 1/(16L).

    '
  invariant_exploited: 'The running average of stored gradients is an unbiased estimator
    of the full gradient whose variance decreases monotonically as more entries are
    refreshed; the stochastic refresh schedule ensures every component''s gradient
    is eventually updated, so the aggregate direction converges to the true full gradient
    at a rate sufficient to recover deterministic convergence guarantees.

    '
  cost_paid: 'O(n·p) additional memory to store n gradient vectors of dimension p;
    for very large p this storage can be prohibitive unless structural sparsity or
    low-rank structure in the gradients is exploited to reduce storage to O(n).

    '
  preconditions:
  - Each component function f_i has a Lipschitz-continuous gradient with known or
    estimable constant L
  - The overall objective is convex (for O(1/k) rate) or strongly convex (for linear
    rate)
  - Uniform random sampling over component indices is available
  - Memory of size O(n·p) is available to store the gradient bank
  failure_modes:
  - Memory blow-up when n·p is very large and no gradient structure can be exploited
  - Convergence guarantees do not extend to non-convex objectives
  - If the Lipschitz constant L is unknown or severely underestimated, the fixed step
    size α = 1/(16L) may diverge
  - Cyclic (non-randomized) sampling of the same memory structure requires step size
    ≈ 1/(nL), degrading convergence speed and robustness compared to the randomized
    variant
sources:
- id: ARXIV-1309.2388
  title: Minimizing finite sums with the stochastic average gradient
  url: https://doi.org/10.1007/s10107-016-1030-6
solves:
- P-minimizing-finite-sums-with-the-stochastic-average-gradi
uses:
- stochastic-index-sampling
- gradient-memory-bank
- aggregated-gradient-direction
breaks_obstacle:
- sg-convex-rate-barrier
- fg-linear-cost-scaling
- iag-step-size-instability
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b946bc99a34a
  domain_engineer:
    role: eng-02
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 56.49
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By maintaining a memory of the most recent gradient for each individual function in a finite sum, the Stochastic Average Gradient (SAG) method achieves the $O(1/k)$ convergence rate of Full Gradient (FG) methods for convex objectives while retaining the $O(1)$ iteration cost of Stochastic Gradient (SG) methods [s:002].
- **The Trick:** The method replaces the single noisy gradient of SG with an average of stored gradients $y_i$, where only the gradient for the randomly selected index $i_k$ is updated at each step, effectively creating a "just-in-time" full gradient approximation [s:010][s:040].
- **Counterfactual:** Without this specific memory structure, standard SG methods are limited to $O(1/\sqrt{k})$ convergence for convex problems, and standard FG methods would incur a computational cost scaling linearly with $n$, making them unappealing for large datasets [s:002][s:007].

## 1. What Was the Problem?
The problem is minimizing a finite sum of smooth convex functions, typically expressed as an empirical risk minimization problem in machine learning where $n$ is the number of data points [s:003]. In modern applications, $n$ can be extremely large, creating a challenge where the iteration cost of standard deterministic Full Gradient (FG) methods scales linearly with $n$, which is computationally unappealing [s:004][s:007]. Conversely, Stochastic Gradient (SG) methods have an iteration cost independent of $n$ but suffer from slower convergence rates, specifically $O(1/\sqrt{k})$ for convex objectives and sub-linear $O(1/k)$ for strongly-convex objectives [s:002][s:008]. The core difficulty lies in the fact that while SG methods are efficient per iteration, they require decreasing step sizes to converge, whereas FG methods can use constant step sizes to achieve faster linear convergence rates for strongly-convex problems [s:008][s:020]. The goal is to achieve the fast convergence rates of FG methods (linear for strongly-convex, $O(1/k)$ for convex) without sacrificing the low iteration cost of SG methods [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches failed to bridge the gap between the efficiency of SG and the convergence speed of FG due to specific limitations in how they handled gradient information [s:013]. Standard SG methods rely on unbiased gradient measurements, which theoretically limits their convergence rate to $O(1/\sqrt{k})$ for convex problems, regardless of the step size strategy [s:009]. Techniques like "Momentum" or "Gradient Averaging" (using the sample average of all previous gradients) improve practical performance or constants but do not improve the sublinear convergence rates of SG methods [s:016][s:017]. Furthermore, "Iterate Averaging" schemes, while robust, do not surpass the $O(1/\sqrt{k})$ and $O(1/k)$ rates of standard SG methods [s:018]. The Incremental Aggregated Gradient (IAG) method, which is structurally similar to SAG but uses cyclic sampling, was shown to have numerical instability and required a step size of approximately $1/nL$ to converge, making it much slower and less robust than the randomized SAG approach [s:023][s:033].

## 3. What Solution Worked
The solution is the Stochastic Average Gradient (SAG) method, a randomized variant of the Incremental Aggregated Gradient (IAG) method [s:010]. The SAG iteration updates the current point $x$ using a step size $\alpha$ and a direction $d$, which is the average of stored gradient values $y_i$ for all $i=1 \dots n$ [s:010]. At each iteration $k$, a random index $i_k$ is selected, and the stored gradient $y_{i_k}$ is updated to the exact gradient $f'_{i_k}(x^k)$ of the selected function at the current point [s:010]. This mechanism ensures that the direction $d$ incorporates a gradient with respect to each function, similar to FG, but only computes one gradient per iteration, similar to SG [s:011]. The method allows for a constant step size $\alpha_k = 1/16L$ (where $L$ is the Lipschitz constant), which is crucial for achieving the linear convergence rate in the strongly-convex case [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Memory Initialization:** The algorithm initializes a memory bank of gradients $y_i^0$ for all $i=1 \dots n$, which can be set to zero or the centered gradient at the initial point $x^0$ [s:026].
2. **Stochastic Selection:** At each iteration $k$, the algorithm samples a random index $i_k$ uniformly from the set $\{1, \dots, n\}$ [s:008].
3. **Gradient Update:** The algorithm computes the exact gradient for the selected index, $f'_{i_k}(x^k)$, and updates the memory: $y_{i_k} \leftarrow f'_{i_k}(x^k)$ [s:010].
4. **Aggregated Step:** The update direction $d$ is computed as the average of all stored gradients: $d = \frac{1}{n} \sum_{i=1}^n y_i$ [s:010].
5. **Iterate Update:** The parameters are updated using a constant step size: $x^{k+1} = x^k - \alpha d$ [s:010].
6. **Convergence Mechanism:** By maintaining the memory of previous gradients, the variance of the gradient estimate decreases over time, allowing the method to achieve $O(1/k)$ convergence for convex problems and linear convergence $O(\rho^k)$ for strongly-convex problems, unlike standard SG [s:011][s:028].
7. **Just-in-Time Implementation:** For sparse problems, the update of $x$ can be performed efficiently by tracking non-zero elements, reducing the iteration cost to be proportional to the number of non-zeros in the data [s:040].

## 5. Concrete Walkthrough / Core Equation
We verify the core update mechanism of SAG: the aggregation of stored gradients $y$ into the update direction $d$ [d:toy_check]. Consider a problem with $n=3$ functions and $p=2$ dimensions [d:toy_check]. At iteration $k$, we select index $i_k = 1$, compute the new gradient for this index, update $y[1]$, then compute $d$ as the mean of $y$ and update $x$ using step size $\alpha$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Setup: 3 functions, 2 dimensions
n = 3
p = 2
alpha = 0.1

# Initial state
x = np.array([1.0, 1.0])
# Memory y initialized to some values (e.g., gradients from previous steps)
y = np.array([[1.0, 0.0],
              [0.0, 1.0],
              [1.0, 1.0]])

# Iteration k:
# 1. Randomly select index i_k (deterministic for this check: index 1)
i_k = 1

# 2. Compute new gradient for i_k (Mock gradient calculation)
# Suppose f_1(x) = 0.5 * ||x - [2, 2]||^2 -> grad = x - [2, 2]
target = np.array([2.0, 2.0])
new_grad = x - target

# 3. Update memory y[i_k]
y[i_k] = new_grad

# 4. Compute direction d (Average of y)
d = np.mean(y, axis=0)

# 5. Update x
x_new = x - alpha * d

# Verification:
# Expected y:
# y[0] = [1.0, 0.0]
# y[1] = [1.0-2.0, 1.0-2.0] = [-1.0, -1.0]
# y[2] = [1.0, 1.0]
expected_y = np.array([[1.0, 0.0], [-1.0, -1.0], [1.0, 1.0]])
assert np.allclose(y, expected_y), "Memory update failed"

# Expected d:
# Sum = [1-1+1, 0-1+1] = [1, 0]
# Mean = [1/3, 0]
expected_d = np.array([1/3, 0.0])
assert np.allclose(d, expected_d), "Direction calculation failed"

# Expected x_new:
# x - 0.1 * [1/3, 0] = [1 - 0.0333..., 1.0]
expected_x = np.array([1.0 - 0.1/3, 1.0])
assert np.allclose(x_new, expected_x), "Iterate update failed"
```

## 6. Verification & Where It Breaks
The SAG method is verified to achieve an $O(1/k)$ convergence rate for general convex objectives and a linear convergence rate of $O(\rho^k)$ for strongly-convex objectives [s:002][s:028]. This is a significant improvement over the $O(1/\sqrt{k})$ rate of standard SG methods [s:002]. The method is particularly effective for ill-conditioned problems where $n \leqslant 2L/\mu$, as it can achieve a rate nearly $n$ times faster than the standard gradient method [s:034]. However, the method requires storing $n$ gradient vectors, leading to a storage cost of $O(np)$, which can be prohibitive for very large $p$ unless structured gradients (like in linear models) are used to reduce this to $O(n)$ [s:039]. Additionally, while the cyclic IAG method is similar, it requires a much smaller step size ($\approx 1/nL$) to converge, whereas SAG allows a step size of $1/16L$, making SAG more robust and faster in practice [s:033].
