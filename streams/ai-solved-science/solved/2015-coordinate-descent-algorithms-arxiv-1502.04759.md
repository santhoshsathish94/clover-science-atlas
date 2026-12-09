---
schema_version: '2.1'
id: ARXIV-1502.04759
kind: solved_problem
title: Coordinate descent algorithms
year: 2015
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4ca20cd37fbb59f7218311ab6c0517b518ff1628161fb3ec2ad93cfd0c6845a3
one_sentence_insight: Coordinate descent solves high-dimensional optimization by minimizing
  one coordinate at a time, reducing each step to a cheap scalar subproblem with closed-form
  updates.
the_trick: When the nonsmooth regularizer is separable across coordinates (e.g., the
  ℓ₁-norm), each scalar subproblem admits a closed-form soft-threshold (shrink) solution,
  eliminating any need for line search or iterative inner solvers. Combined with randomized
  coordinate selection and steplengths tied to per-coordinate Lipschitz constants,
  this yields provable linear convergence for strongly convex objectives while keeping
  per-iteration cost near O(1).
counterfactual: Without separable-regularizer structure, every coordinate update requires
  an explicit one-dimensional search, making per-iteration cost high enough that full-gradient
  or quasi-Newton methods dominate for large-scale problems. Without randomized selection,
  cyclic coordinate descent can fail to converge to a stationary point even in three
  dimensions, as Powell's cycling example demonstrates.
enabling_conditions:
- The objective decomposes as a smooth part plus a separable (or block-separable)
  nonsmooth regularizer, so each coordinate subproblem is independently solvable in
  closed form.
- The smooth component has uniformly Lipschitz-continuous gradients with known or
  estimable per-coordinate constants L_i, enabling principled steplength selection.
- Only a single gradient component needs to be evaluated per iteration, which is cheap
  for structured problems like linear models or empirical risk minimization.
- The feasible region or level set is bounded, ensuring the minimum is attained and
  the descent sequence remains well-defined.
problem_structure:
  objects: 'A smooth convex (or strongly convex) objective f: R^n → R, a separable
    nonsmooth regularizer Ω(x) = Σ Ω_i(x_i), and a vector of coordinates x ∈ R^n representing
    model parameters or signal coefficients.'
  unknown: The minimizer x* of F(x) = f(x) + λΩ(x), or equivalently a sequence of
    iterates whose expected suboptimality converges to zero at a provable rate.
  constraints: The regularizer must be separable across coordinates (or block-separable)
    so that fixing all coordinates except one yields a scalar subproblem with a closed-form
    solution; the smooth part must have Lipschitz-continuous partial derivatives.
  objective: Minimize the composite objective F(x) = f(x) + λΩ(x), achieving expected
    suboptimality E[f(x^k)] − f* that contracts geometrically at rate (1 − μ/(nL_max))^k
    for strongly convex f with modulus μ.
  regime: High-dimensional (n large) settings where computing a single gradient component
    is cheap and only modest solution accuracy is needed, typical of large-scale regularized
    empirical risk minimization in statistics and machine learning.
  invariants: Each coordinate update guarantees monotone descent of the objective
    (the update never increases F), and at convergence the variance of gradient estimates
    shrinks to zero, distinguishing coordinate descent from general stochastic gradient
    methods.
failed_attempts:
- approach: Full-gradient and quasi-Newton methods applied to the full n-dimensional
    problem
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: These methods compute or approximate the full gradient (or Hessian)
    at every iteration, costing O(n) or more per step, which is wasteful when only
    a single coordinate needs updating and only modest accuracy is required; researchers
    preferred these sophisticated alternatives rather than studying coordinate descent
    carefully.
  span: s:004
- approach: Cyclic coordinate descent on nonconvex objectives (deterministic cycling)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Powell's example in R³ shows that cyclic coordinate descent can cycle
    indefinitely around six non-optimal vertices of the unit cube without converging
    to a stationary point, demonstrating that deterministic cyclic selection provides
    no convergence guarantee for nonconvex objectives.
  span: s:032
- approach: Isolated convergence results from Luo–Tseng, Tseng, and Bertsekas–Tsitsiklis
    without a unified framework
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Key convergence contributions from the 1980s–1990s existed as isolated
    results rather than a unified theory, leaving the relationship between coordinate
    descent and stochastic gradient methods unclear and preventing systematic understanding
    of when and why CD converges under various assumptions on f.
  span: s:004
operator_interface:
  requires:
  - Objective decomposes as smooth part plus separable (or block-separable) nonsmooth
    part
  - Component-wise or global Lipschitz constant of the gradient is available or estimable
  - Coordinate-wise gradient evaluation is cheap (O(1) or O(d/n) for block CD)
  produces:
  - Expected-suboptimality contraction bound for convex or strongly convex objectives
  - Sparse or structured solution when separable nonsmooth regularizer admits closed-form
    proximal step
  conflicts_with:
  - Nonsmooth part is non-separable (no closed-form scalar subproblem)
  - Objective is nonconvex and selection is purely cyclic (cycling failure possible)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a high-dimensional minimization into a sequence of low-dimensional
    (ideally scalar) subproblems by fixing all but one coordinate block, solve each
    subproblem exactly or approximately, and cycle or randomly sample through coordinates
    to recover a global solution.

    '
  before_state: 'A single coupled optimization problem over R^n with a smooth objective
    plus a separable nonsmooth regularizer, where joint minimization is expensive
    or blocked by nonsmoothness.

    '
  obstacle: 'The nonsmooth regularizer prevents a single joint gradient step, and
    the high dimensionality makes full-gradient or quasi-Newton methods cost-prohibitive
    per iteration; prior convergence theory for nonconvex cyclic CD was absent or
    fragmented.

    '
  transformation: 'At each iteration, select one coordinate (or block), compute only
    its gradient component, and apply either a scalar gradient step or a closed-form
    proximal (shrink) operator S_beta(v) = sign(v) max(|v| - beta, 0) when the regularizer
    is separable, thereby reducing the n-dimensional problem to a sequence of trivially
    solvable scalar subproblems.

    '
  invariant_exploited: 'Separability of the regularizer across coordinates ensures
    that fixing all coordinates except one decouples the subproblem, and the component-wise
    Lipschitz constant L_i provides a tight per-coordinate steplength that yields
    a contraction factor (1 - mu/(n L_max)) in expectation under random selection.

    '
  cost_paid: 'Convergence rate degrades by a factor of n in the exponent (dimension
    penalty), and each iteration uses only partial gradient information, requiring
    more iterations than a full-gradient method of comparable accuracy; for nonconvex
    objectives with cyclic selection, convergence to a stationary point is not guaranteed.

    '
  preconditions:
  - Smooth part f is convex (or strongly convex with modulus sigma > 0) and has uniformly
    Lipschitz-continuous gradient
  - Nonsmooth regularizer Omega is separable across coordinates (Omega(x) = sum_i
    Omega_i(x_i))
  - Level set of f is bounded (or strong convexity ensures coercivity)
  - Coordinate-wise gradient component can be evaluated in O(1) or low cost
  failure_modes:
  - Non-separable regularizer eliminates the closed-form scalar subproblem, forcing
    an explicit inner solver per coordinate
  - Purely cyclic selection on a nonconvex objective can cycle indefinitely among
    non-stationary points (Powell's counterexample in R^3)
  - Highly non-uniform coordinate Lipschitz constants (large ratio L / L_max) slow
    randomized CD relative to coordinate-specific steplengths
sources:
- id: ARXIV-1502.04759
  title: Coordinate descent algorithms
  url: https://doi.org/10.1007/s10107-015-0892-3
solves:
- P-coordinate-descent-algorithms
uses:
- separable-regularizer-decomposition
- closed-form-scalar-subproblem
- randomized-coordinate-selection
breaks_obstacle:
- high-dimensional-joint-optimization-cost
- nonsmooth-regularizer-blocks-gradient-step
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c65e85c3d209
  domain_engineer:
    role: eng-02
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 60.27
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Coordinate descent algorithms solve high-dimensional optimization by successively performing approximate minimization along individual coordinate directions or coordinate hyperplanes, reducing each step to a lower-dimensional (even scalar) subproblem that is far cheaper than the full problem [s:002][s:003].
- **The Trick:** For problems with separable or block-separable regularizers (like the $\ell_1$-norm), the scalar subproblem admits a closed-form "shrink" solution $S_\beta$, eliminating any need for line search or iterative inner solvers at each coordinate update [s:015][s:016].
- **Counterfactual:** Without the separable-regularizer structure and the closed-form shrink step, each coordinate update would require an explicit one-dimensional search, making the per-iteration cost high enough that full-gradient or quasi-Newton methods would dominate in practice for large-scale problems [s:005][s:015].

## 1. What Was the Problem?
The core problem is unconstrained (or regularized) minimization of a smooth objective $f: \mathbb{R}^n \to \mathbb{R}$, often with a separable nonsmooth regularizer $\Omega$, arising in data analysis, machine learning, compressed sensing, and statistical variable selection [s:002][s:008][s:009]. The structured formulation $F(x) = f(x) + \lambda\,\Omega(x)$ with separable $\Omega$ captures problems like lasso, logistic regression, SVM, and empirical risk minimization [s:009][s:010][s:011]. In many of these applications, computing a single component of the gradient is cheap, and only modest solution accuracy is needed, making full-gradient methods wasteful [s:005]. The challenge is to design an iterative method that exploits the low per-coordinate cost while still guaranteeing convergence, and to understand under what conditions on $f$ (convex, strongly convex, nonconvex) the method converges and at what rate [s:034][s:038].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Coordinate descent is ancient — dating to the foundation of optimization — yet it was paradoxically unpopular among optimization researchers because of its "apparent lack of sophistication" [s:004]. Researchers preferred to propose alternative approaches (full-gradient, quasi-Newton, etc.) rather than study CD carefully [s:004]. Convergence theory was sparse: only Ortega and Rheinboldt (1970) gave a comprehensive treatment, and key contributions from Luo–Tseng, Tseng, and Bertsekas–Tsitsiklis in the 1980s–1990s were isolated rather than unified [s:004]. For nonconvex objectives, cyclic CD can even fail to converge to a stationary point, as Powell's example in $\mathbb{R}^3$ demonstrates — cycling around six non-optimal vertices of the unit cube [s:032][s:033]. Without randomized selection or additional structural assumptions, there was no general convergence guarantee for nonconvex problems, and the relationship between CD and stochastic gradient methods remained unclear [s:018][s:019].

## 3. What Solution Worked
The paper unifies and extends CD under a clean framework: cyclic and randomized coordinate selection, with explicit steplength rules tied to component-wise Lipschitz constants $L_i$ and the coordinate Lipschitz constant $L_{\max}$ [s:013][s:014][s:035]. For separable regularizers, Algorithm 2 gives a closed-form update via the shrink operator $S_{\lambda\alpha_k}$, avoiding any inner search [s:015][s:016]. Randomized CD (Algorithm 3) achieves provable convergence: for convex $f$ with $\alpha_k = 1/L_{\max}$, the expected suboptimality satisfies $E[f(x^k)] - f^* \leq (1 - \mu/(nL_{\max}))^k \cdot (f(x^0) - f^*)$, and for strongly convex $f$ with modulus $\sigma > 0$, linear convergence $E[f(x^k)] - f^* \leq (1 - \sigma/(nL_{\max}))^k \cdot (f(x^0) - f^*)$ holds [s:039][s:041]. Crucially, CD guarantees descent at every iteration and the gradient-estimate variance shrinks to zero at convergence — unlike general stochastic gradient methods [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Decompose the problem:** Fix all coordinates except one, reducing the $n$-dimensional minimization to a scalar subproblem that is trivially solvable [s:003].
2. **Select a coordinate:** Choose index $i_k$ cyclically ($i_k = k \bmod n$), essentially cyclically, or uniformly at random from $\{1,\dots,n\}$ [s:013][s:014].
3. **Compute the gradient component:** Evaluate only $[\nabla f(x^k)]_{i_k}$, which costs $O(1)$ for many structured problems (e.g., linear models) [s:013][s:005].
4. **Take the coordinate update:** For unregularized $f$, update $x^k_{i_k} \leftarrow x^k_{i_k} - \alpha_k [\nabla f(x^k)]_{i_k}$; for separable regularizers, apply the closed-form shrink $z^k_{i_k} \leftarrow S_{\lambda\alpha_k}(x^k_{i_k} - \alpha_k [\nabla f(x^k)]_{i_k})$ [s:015][s:016].
5. **Set the steplength:** Use $\alpha_k = 1/L_{i_k}$ (coordinate-specific) or $\alpha_k = 1/L_{\max}$ (uniform), both yielding the same convergence bounds [s:042].
6. **Prove convergence via expectation:** For randomized CD, take $E_{i_k}$ of the Taylor expansion bound, use uniform sampling to average over $L_i$, and apply convexity or strong convexity to derive the recursive contraction inequality [s:039][s:040][s:041].
7. **Connect to known methods:** The Kaczmarz algorithm for $Aw = b$ is CD on the dual; Gauss-Seidel is CD with exact line search on normal equations; SMO for SVM is block-CD on the dual with a greedy pair selection [s:017][s:021][s:028].

## 5. Concrete Walkthrough / Core Equation
Consider minimizing $f(x_1, x_2) = \frac{1}{2}(x_1^2 + x_2^2) + x_1 x_2$ with $\ell_1$ regularization $\lambda = 0.1$. The Hessian is $\begin{pmatrix}1 & 1\\1 & 1\end{pmatrix}$, so $L_1 = L_2 = 2$ and $L_{\max} = 2$. Starting from $x = (1, 0)$, one CD step on coordinate 1 with $\alpha = 1/L_{\max} = 0.5$ gives the pre-shrink value $1 - 0.5 \cdot (1 + 0) = 0.5$, then the shrink $S_{0.05}(0.5) = \max(0, 0.5 - 0.05) = 0.45$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# f(x1,x2) = 0.5*(x1^2 + x2^2) + x1*x2 + lambda*|x1|
# Hessian = [[1,1],[1,1]], L_max = max eigenvalue = 2
x = np.array([1.0, 0.0])
lam = 0.1
alpha = 0.5  # 1/L_max

# Gradient component for coordinate 1
grad_1 = x[0] + x[1]  # d/dx1 of smooth part = x1 + x2

# Pre-shrink update
pre_shrink = x[0] - alpha * grad_1  # 1.0 - 0.5*1.0 = 0.5

# Soft-threshold (shrink) operator S_beta(v) = sign(v)*max(|v|-beta, 0)
beta = lam * alpha  # 0.1 * 0.5 = 0.05
post_shrink = np.sign(pre_shrink) * max(abs(pre_shrink) - beta, 0.0)

# Verify: pre_shrink = 0.5, post_shrink = 0.45
assert np.isclose(pre_shrink, 0.5), f"Expected 0.5, got {pre_shrink}"
assert np.isclose(post_shrink, 0.45), f"Expected 0.45, got {post_shrink}"
```
The shrink operator $S_\beta(v) = \text{sign}(v)\max(|v| - \beta, 0)$ is the closed-form solution to the scalar subproblem in Algorithm 2, confirming that no line search is needed when $\Omega_i(\cdot) = |\cdot|$ [s:015][s:016][d:toy_check].

## 6. Verification & Where It Breaks
The convergence guarantees hold under Assumption 1: $f$ is convex, uniformly Lipschitz continuously differentiable, and attains its minimum on a bounded level set [s:038]. The rate $(1 - \mu/(nL_{\max}))^k$ degrades with dimension $n$ — the factor $n$ in the denominator means high-dimensional problems converge more slowly per iteration, though each iteration is also cheaper [s:039]. For nonconvex $f$, cyclic CD can fail entirely: Powell's example in $\mathbb{R}^3$ cycles around six non-optimal vertices of the unit cube, though randomized CD would escape with high probability [s:032][s:033]. The ratio $\Lambda = L / L_{\max}$ (bounded between 1 and $n$) governs how much faster asynchronous parallel CD can be relative to synchronous — when the Hessian is diagonally dominant, $\Lambda \leq 2$, enabling near-linear speedup [s:036][s:037]. The method breaks down when the regularizer is not separable or block-separable, since the closed-form shrink step no longer applies and each coordinate subproblem requires an explicit solver [s:009][s:015].
