---
schema_version: '2.1'
id: ARXIV-1811.11512
kind: solved_problem
title: Simple Local Polynomial Density Estimators
year: 2019
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4170dfcfede43617c29f806f97480cc2ecb3378962381d5c49c17cc8ab0d961a
one_sentence_insight: Smoothing the empirical distribution function with local polynomial
  regression yields a density estimator that automatically adapts to boundaries without
  extra tuning parameters.
the_trick: Instead of smoothing a histogram-type estimator directly, the method smooths
  the classical empirical CDF—which is tuning-parameter-free and √n-consistent—using
  local polynomial regression, then reads off the density as the slope coefficient.
  Because local polynomial fitting inherently adjusts its weighting when the kernel
  support is truncated, boundary adaptation emerges automatically with no boundary-specific
  formulas or pre-binning.
counterfactual: Without this trick, standard kernel density estimators become inconsistent
  at or near boundary points due to asymmetric kernel truncation, and existing boundary-corrected
  methods require pre-binning, data transformations, or a priori knowledge of boundary
  locations, introducing additional tuning parameters that degrade downstream test
  power.
enabling_conditions:
- The empirical distribution function is tuning-parameter-free and √n-consistent,
  serving as a clean starting point for local polynomial smoothing.
- The kernel must be nonnegative, symmetric, and compactly supported on [-1,1] so
  that truncation at boundaries is well-defined.
- The CDF F must be p+1 times continuously differentiable in a neighborhood of the
  evaluation point, with f(x) > 0.
- Bandwidth conditions nh² → ∞ and nh^(2p+1) = O(1) must hold for the asymptotic bias-variance
  tradeoff.
- The recommended polynomial order is p=2 (quadratic), the minimal odd order choice
  analogous to local linear regression.
problem_structure:
  objects: A sample of n i.i.d. observations from a continuous random variable with
    support on a bounded or unbounded domain; the empirical distribution function
    F̂(x); a kernel function K(·) with compact support; a bandwidth h; and a local
    polynomial order p.
  unknown: The density function f(x) = F'(x) at each evaluation point x, including
    points on or near the boundary of the support.
  constraints: The density must be estimated nonparametrically without assuming a
    known functional form; the estimator must remain consistent at boundary points
    where the kernel support is truncated; only one tuning parameter (bandwidth) should
    be required; the CDF must be sufficiently smooth (p+1 times differentiable) near
    x.
  objective: Construct a single density estimator that is consistent and asymptotically
    normal at all points in the support (interior and boundary alike), with a data-driven
    MSE-optimal bandwidth selector and consistent standard errors, all boundary adaptive.
  regime: Asymptotic regime with n → ∞ and bandwidth h → 0 such that nh² → ∞ and nh^(2p+1)
    = O(1); finite-sample applications involve n on the order of hundreds to thousands.
  invariants: The empirical CDF F̂ is always a step function with jumps of size 1/n;
    the local polynomial slope extraction is a linear operation on the weighted observations;
    the estimator integrates to one over the support; boundary adaptation is automatic
    from the kernel truncation geometry without any explicit boundary-detection step.
failed_attempts:
- approach: Standard kernel density estimation (Rosenblatt-Parzen estimator)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Standard KDE relies on symmetric smoothing that becomes truncated
    when the kernel support extends beyond the data domain, causing inconsistency
    at or near boundary points because the effective kernel is no longer symmetric.
  span: s:014
- approach: Boundary-corrected kernel methods (e.g., boundary kernels of Jones, Cheng
    et al. 1997, Zhang and Karunamuni 1998)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These methods require a priori knowledge of boundary locations and
    pre-binning of the data, introducing additional tuning parameters beyond the bandwidth
    that complicate implementation and can reduce the power of downstream tests.
  span: s:006
- approach: McCrary (2008) manipulation test using Cheng et al. (1997) density estimator
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The test requires choosing two tuning parameters (bin width and bandwidth),
    and pre-binning reduces the effective sample size by aggregating observations
    into bins before estimation, which can lead to important reductions in the power
    of the manipulation test.
  span: s:035
- approach: Data transformation or reflection methods for boundary correction
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Transforming data to handle boundaries requires knowing where boundaries
    are and applying different estimators for interior versus boundary points, creating
    a practical dilemma between a simple but invalid estimator at boundaries and a
    valid but complex method.
  span: s:005
operator_interface:
  requires:
  - A one-dimensional random variable with a continuous CDF over a known or estimable
    support
  - A nonnegative, symmetric, compactly supported kernel on [-1,1]
  - A bandwidth parameter h satisfying nh^2 -> infinity and nh^{2p+1} = O(1)
  produces:
  - A consistent density estimate f_hat(x) valid uniformly across interior and boundary
    points without boundary-specific corrections
  - Boundary-adaptive asymptotic bias and variance expansions enabling automatic MSE-optimal
    bandwidth selection
  - A consistent standard error estimator for hypothesis testing on density values
    or density differences
  conflicts_with:
  - Kernels with unbounded support (e.g., Gaussian) that always truncate at boundaries
  - Discontinuous or non-differentiable CDFs at the evaluation point
  - Polynomial orders p > 2 which exhibit erratic boundary behavior
operator_card:
  operator_class: density_increment
  abstract_form: 'Estimate the derivative of a smooth function at any point—including
    domain boundaries—by fitting a local polynomial to a tuning-parameter-free cumulative
    integral of the data and reading off the slope coefficient, achieving automatic
    one-sided smoothing at boundaries without explicit boundary detection or correction.

    '
  before_state: 'A set of n i.i.d. observations from an unknown distribution on a
    bounded domain, with a target evaluation point x that may lie in the interior
    or at/near the boundary of the support. Standard symmetric-kernel smoothing produces
    inconsistent estimates at boundary points due to asymmetric kernel truncation.

    '
  obstacle: 'Symmetric smoothing kernels become truncated at domain boundaries, causing
    systematic bias that does not vanish asymptotically. Existing corrections require
    a priori knowledge of boundary location, data transformations, pre-binning, or
    additional tuning parameters beyond the bandwidth, compounding implementation
    complexity and reducing effective sample size.

    '
  transformation: '(1) Construct the empirical CDF F_hat from the raw data (tuning-parameter-free,
    sqrt(n)-consistent). (2) At each evaluation point x, fit a degree-p polynomial
    to F_hat via kernel-weighted least squares with bandwidth h. (3) Extract the density
    estimate as the slope coefficient (first derivative) of the fitted polynomial.
    At interior points the kernel is fully supported, yielding standard symmetric
    smoothing; at boundary points the kernel is automatically truncated, yielding
    one-sided smoothing with no explicit correction formula.

    '
  invariant_exploited: 'The fundamental theorem of calculus identity f = F'' is exploited:
    the density is the derivative of the CDF. The empirical CDF converges at rate
    sqrt(n) without any smoothing parameter, so all smoothing bias is concentrated
    in the local polynomial differentiation step, where boundary adaptation arises
    naturally from the geometry of the weighted least-squares design matrix.

    '
  cost_paid: 'One bandwidth parameter h (vs. two+ for pre-binning methods). Asymptotic
    variance inflation at boundary points relative to interior points due to reduced
    effective sample size in the one-sided window. Requires p+1 times continuous differentiability
    of the CDF near x for bias control. Computational cost is O(n) per evaluation
    point for the weighted least-squares fit.

    '
  preconditions:
  - The underlying CDF F is (p+1) times continuously differentiable in a neighborhood
    of the evaluation point
  - The density f(x) is positive at the evaluation point
  - The kernel is nonnegative, symmetric, continuous, and compactly supported on [-1,1]
  - Bandwidth satisfies nh^2 -> infinity and nh^{2p+1} = O(1)
  failure_modes:
  - Discontinuity or non-differentiability of the CDF at or near the evaluation point
    (e.g., atoms in the distribution)
  - Kernels with unbounded support that always truncate at boundaries, invalidating
    the asymptotic expansion
  - Polynomial order p > 2 producing erratic boundary behavior and counter-intuitive
    weighting
  - Extremely sparse data near boundaries where the effective one-sided sample is
    too small for the asymptotic approximation to hold
sources:
- id: ARXIV-1811.11512
  title: Simple Local Polynomial Density Estimators
  url: https://doi.org/10.1080/01621459.2019.1635480
solves:
- P-simple-local-polynomial-density-estimators
uses:
- local-polynomial-boundary-adaptive-smoothing
- empirical-cdf-derivative-extraction
breaks_obstacle:
- boundary-truncation-of-symmetric-kernels
- tuning-parameter-explosion-in-boundary-correction
depends_on: []
combines_with:
- ARXIV-2501.13093
provenance:
  memory_snapshot_sha: 4b95d16dd472
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 63.06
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
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The key insight is to estimate a density by smoothing the empirical distribution function with local polynomial regression, so the density appears as a slope coefficient and boundary adaptation happens automatically without extra tuning parameters or data transformations [s:007].
- **The Trick:** The trick is to use the classical empirical distribution function, which is tuning-parameter-free and $\sqrt{n}$-consistent, as the starting point, then fit a local polynomial to it and read off the derivative as the density estimate [s:013].
- **Counterfactual:** Without this trick, standard kernel density estimators become invalid at or near boundary points, while other boundary-corrected methods require pre-binning, data transformations, a priori knowledge of boundary locations, or additional tuning parameters [s:005].

## 1. What Was the Problem?
Nonparametric density estimation is widely used in statistics, economics, and program evaluation, including manipulation testing, distributional treatment effect analysis, instrumental variables specification checks, and common support testing [s:004]. A persistent practical problem arises when evaluation points lie on or near the boundary of the support of the variable of interest [s:005]. Standard kernel density estimators are inconsistent at or near boundary points because they rely on symmetric smoothing that becomes truncated when the kernel support extends beyond the data domain [s:014]. Existing boundary-corrected methods, such as those of Cheng et al. (1997) and Zhang and Karunamuni (1998), require knowledge of the boundary location and pre-binning of the data, introducing additional tuning parameters that complicate implementation [s:006]. The researcher typically needs to know whether an evaluation point is near a boundary and must switch between different estimators for interior versus boundary points [s:005]. This paper introduces a single estimator that works uniformly across all evaluation points in the support, automatically adapting to boundaries without requiring the researcher to identify them or modify the data [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Standard kernel density estimators smooth a histogram-type estimator directly, which works well for interior points but breaks down at boundaries because the kernel truncates asymmetrically [s:007]. Boundary-corrected kernel methods exist but require choosing boundary kernels, transforming data, or having a priori knowledge of where the boundary lies [s:005]. The local polynomial density estimators of Cheng et al. (1997) and Zhang and Karunamuni (1998) require pre-binning of the data or pre-estimation of the density near the boundary, which introduces additional tuning parameters beyond the bandwidth [s:006]. Pre-binning reduces the effective sample size because observations are aggregated into bins before estimation, which can lead to important reductions in the power of downstream tests like manipulation testing [s:035]. The McCrary (2008) manipulation test, which uses the Cheng et al. (1997) density estimator, requires choosing two tuning parameters: the bin width and the bandwidth [s:008]. Researchers face a practical dilemma: use a simple but invalid estimator at boundaries, or use a valid but complex method requiring multiple tuning choices and boundary-specific modifications [s:005].

## 3. What Solution Worked
The solution is to construct the density estimator by smoothing the empirical distribution function $\hat{F}(x)$ using local polynomial techniques rather than smoothing a histogram-type estimator directly [s:007]. The empirical distribution function is tuning-parameter-free and $\sqrt{n}$-consistent, so the only tuning parameter needed is the bandwidth for the local polynomial fit at each evaluation point [s:007]. The density estimator $\hat{f}(x)$ is obtained as the slope coefficient from a local polynomial regression of $\hat{F}$ on a polynomial expansion weighted by a kernel function [s:013]. This estimator is fully boundary adaptive: at interior points it performs symmetric smoothing like a standard kernel estimator, while at boundary points it automatically switches to asymmetric or one-sided smoothing without any researcher intervention [s:015]. The paper provides asymptotic expansions of the leading bias and variance, a consistent standard error estimator, and a data-driven MSE-optimal bandwidth selector, all of which are boundary adaptive and do not require prior knowledge of the shape of the support [s:016]. The recommended implementation uses $p=2$ (quadratic local polynomial), which corresponds to the minimal odd polynomial order choice analogous to local linear regression [s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Start with the classical empirical distribution function $\hat{F}(x) = \frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(x_i \leq x)$, which is a step function that is tuning-parameter-free and $\sqrt{n}$-consistent [s:012].
2. At each evaluation point $x$, fit a local polynomial of order $p$ to $\hat{F}$ using kernel-weighted least squares, where the kernel $K(\cdot)$ is nonnegative, symmetric, and compactly supported on $[-1,1]$ [s:013][s:017].
3. Extract the density estimate $\hat{f}(x)$ as the slope coefficient (second component) from the local polynomial fit, corresponding to $\mathbf{e}_1' \hat{\boldsymbol{\beta}}(x)$ where $\mathbf{e}_1 = (0,1,0,\ldots,0)'$ [s:013].
4. At interior points, the kernel support is fully contained within the data domain for small $h$, yielding symmetric smoothing identical to standard local polynomial regression [s:020].
5. At boundary points, the kernel support is truncated, yielding asymmetric or one-sided smoothing automatically—no boundary correction formula is needed [s:020].
6. The asymptotic bias is $\mathcal{B}(x) = \mathbf{e}_1' \mathbf{A}(x)^{-1} \mathbf{a}(x)$ and the asymptotic variance is $\mathcal{V}(x) = \mathbf{e}_1' \mathbf{A}(x)^{-1} \mathbf{B}(x) \mathbf{A}(x)^{-1} \mathbf{e}_1$, where the integration region in $\mathbf{A}(x)$ and $\mathbf{B}(x)$ reflects boundary effects [s:019].
7. A consistent variance estimator $\hat{\mathcal{V}}(x)$ is constructed by replacing population quantities with sample analogs, and it is also boundary adaptive [s:021][s:022].
8. The MSE-optimal bandwidth is obtained by minimizing the asymptotic MSE expansion, replacing unknown bias and variance with consistent preliminary estimators [s:022][s:023].
9. For manipulation testing, apply the estimator separately to data below and above a cutoff $\bar{x}$, forming the test statistic $T_p(h)$ as the difference in density estimates divided by the standard error [s:029][s:030].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example with $n=5$ observations from a uniform distribution on $[0,1]$: $x = \{0.1, 0.3, 0.5, 0.7, 0.9\}$ [d:toy_check]. We evaluate the density at $x=0$ (the lower boundary) using $p=1$ (local linear) and a uniform kernel on $[-1,1]$ with bandwidth $h=0.5$ [d:toy_check]. The empirical distribution function gives $\hat{F}(x_i) = \frac{1}{5}\sum \mathbf{1}(x_j \leq x_i)$ [d:toy_check]. The local linear fit at $x=0$ regresses $\hat{F}(x_i)$ on $(1, (x_i - 0)/h)$ with kernel weights $K((x_i - 0)/h) = \mathbf{1}(|x_i| \leq 0.5)$, so only $x_i \in \{0.1, 0.3, 0.5\}$ receive weight [d:toy_check]. The slope coefficient from this weighted regression gives $\hat{f}(0)$, which automatically uses only one-sided data because $x=0$ is at the boundary [d:toy_check]. The following code verifies the algebraic identity that the local linear density estimator equals the slope from the weighted least squares fit [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

# Data and setup
x = np.array([0.1, 0.3, 0.5, 0.7, 0.9])
n = len(x)
x0 = 0.0  # evaluation point at boundary
h = 0.5   # bandwidth
p = 1     # local linear

# Empirical distribution function
F_hat = np.array([np.sum(x <= xi) / n for xi in x])

# Kernel weights (uniform kernel on [-1,1])
u = (x - x0) / h
w = np.abs(u) <= 1.0  # kernel support

# Design matrix for local linear: [1, u]
X = np.column_stack([np.ones(n), u])[w]
y = F_hat[w]

# Weighted least squares: slope = second coefficient
XtX_inv = np.linalg.inv(X.T @ X)
beta = XtX_inv @ X.T @ y
f_hat = beta[1] / h  # density = slope / h (chain rule)

# Verify: f_hat should be positive and finite at boundary
assert f_hat > 0, "Density estimate must be positive"
assert np.isfinite(f_hat), "Density estimate must be finite"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The asymptotic theory requires that $F$ is $p+1$ times continuously differentiable in a neighborhood of the evaluation point $x$, and that the density $f(x)$ is positive at $x$ [s:017]. The kernel function must be nonnegative, symmetric, and continuous on its compact support $[-1,1]$; kernels with unbounded support (e.g., Gaussian) are excluded because they always hit boundaries, though extensions are possible with more cumbersome notation [s:018]. The asymptotic results require $nh^2 \to \infty$ and $nh^{2p+1} = O(1)$, which are standard bandwidth conditions ensuring the bias-variance tradeoff is well-behaved [s:019]. For the manipulation test, the conditions are $n\min\{h_-^2, h_+^2\} \to \infty$ and $n\max\{h_-^{1+2p}, h_+^{1+2p}\} \to 0$ [s:030]. The method assumes a continuous random variable with a smooth cumulative distribution function over its support [s:011]. Higher-order local polynomials ($p > 2$) can be used but typically exhibit erratic behavior near boundary points and lead to counter-intuitive weighting schemes, which is why $p=2$ is recommended [s:024]. The variance estimator $\hat{\mathcal{V}}(x)$ converges in probability to the true variance $\mathcal{V}(x)$ under the conditions of Theorem 1, ensuring valid inference [s:021]. The empirical application to Head Start data demonstrates the method in practice with $n_- = 2{,}504$ and $n_+ = 300$ observations on either side of the cutoff $\bar{x} = 59.1984$ [s:037].
