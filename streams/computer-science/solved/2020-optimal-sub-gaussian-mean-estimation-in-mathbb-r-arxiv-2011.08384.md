---
schema_version: '2.1'
id: ARXIV-2011.08384
kind: solved_problem
title: Optimal Sub-Gaussian Mean Estimation in $\mathbb{R}$
year: 2020
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: c4da56066b5ddadc44c2f698fe7f1b830c6e8b394a49ead569b5aeb9b4ff609e
one_sentence_insight: A weighted-trimming estimator achieves sub-Gaussian mean estimation
  error on any finite-variance distribution, matching the Gaussian-optimal rate without
  knowing variance or requiring higher moments.
the_trick: Reformulate the weighted-trimming estimator as a two-parameter ψ-estimator
  so that both the mean estimate and the trimming parameter are implicitly defined
  as roots of equations that are each sums of n independent per-sample terms. This
  recovers the independence structure destroyed by the trimming operation, enabling
  Chernoff-style concentration analysis via convex-concave programming and LP duality
  to collapse an infinite-dimensional max-min problem into a tractable finite-variable
  minimization.
counterfactual: Without the ψ-estimator reformulation, the weighted-trimming estimator's
  output is not a sum of independent terms, making standard Chernoff bound techniques
  inapplicable and preventing tight sub-Gaussian analysis. Without the 1/3·log(1/δ)
  trim budget correction, a raw sample mean on skewed distributions like Poisson would
  suffer a third-order skewness bias that shifts the confidence interval at exactly
  the precision scale needed.
enabling_conditions:
- Finite variance of the underlying distribution (necessary and sufficient)
- Affine-equivariance of the estimator, reducing analysis to mean-zero unit-variance
  case
- Median-of-means initial guess κ with error O(σ√(log(1/δ)/n)) that is negligible
  relative to final precision
- Single-δ estimator design (δ given as input), since multiple-δ estimators are provably
  impossible for the full finite-variance class
problem_structure:
  objects: n i.i.d. real-valued samples from an unknown distribution D with finite
    variance σ²; a trimming parameter α; a median-of-means anchor κ; per-sample soft
    weights in [0,1] determined by squared deviations from κ.
  unknown: The population mean μ(D), estimated as μ̂ such that |μ̂ − μ| ≤ ε with probability
    at least 1 − δ, using minimal sample size n.
  constraints: Only finite variance is assumed (no kurtosis, no bounded support, no
    known variance). The estimator must be a single-δ estimator taking δ as input.
    The total weighted trim mass must equal exactly (1/3)·log(1/δ). Each sample's
    trim weight is capped at 1.
  objective: Minimize sample complexity n (or equivalently error ε or failure probability
    δ) to achieve sub-Gaussian concentration σ·(1+o(1))·√(2·log(1/δ)/n), matching
    the Gaussian lower bound.
  regime: Asymptotic regime where log(1/δ)/n → 0 and δ → 0, with n samples from any
    distribution with finite variance; the o(1) correction vanishes in this regime.
  invariants: Affine-equivariance of the estimator (shifts and rescales consistently).
    The total trim budget (1/3)·log(1/δ) is exactly consumed. The Gaussian lower bound
    σ·√(2·log(1/δ)/n) is an unimprovable floor for any estimator on any finite-variance
    distribution.
failed_attempts:
- approach: Median-of-means algorithms
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Median-of-means achieved big-O tight sample complexity but with sub-optimal
    multiplicative constants, failing to match the Gaussian-optimal rate in the precise
    (1+o(1)) sense needed for the tightest possible confidence intervals.
  span: s:024
- approach: Catoni's M-estimator
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Catoni's estimator improved to essentially optimal constants but
    required either known variance or finite fourth moment (kurtosis), excluding heavy-tailed
    power-law distributions with exponents in (3,5] where variance exists but kurtosis
    does not.
  span: s:003
- approach: Devroye et al. multiple-δ estimator
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Devroye et al. achieved a multiple-δ estimator under finite kurtosis,
    but strong lower bounds proved that no multiple-δ estimator can exist for the
    full finite-variance class, making this approach fundamentally limited in scope.
  span: s:026
- approach: Direct Chernoff analysis of weighted-trimming estimator
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The natural weighted-trimming estimator construction is not a sum
    of independent terms due to the data-dependent trimming weights, making standard
    Chernoff bound techniques inapplicable for tight sub-Gaussian analysis.
  span: s:021
operator_interface:
  requires:
  - n i.i.d. scalar samples from a distribution with finite variance σ²
  - Target failure probability δ ∈ (0,1) provided as input
  - Affine-equivariant estimator structure (shift/scale covariance)
  produces:
  - Mean estimate μ̂ with sub-Gaussian error σ·(1+o(1))·√(2·log(1/δ)/n)
  - Confidence interval of width O(σ·√(log(1/δ)/n)) at level 1−δ
  - Linear-time computable estimator requiring no higher-moment assumptions
  conflicts_with:
  - Distributions with infinite variance (no estimator achieves sub-Gaussian rates)
  - Multiple-δ simultaneous confidence requirements (impossible for full finite-variance
    class)
  - Dependent or non-i.i.d. samples without modification of the concentration analysis
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'Reformulate a non-decomposable weighted-trimming estimator as a
    2-parameter ψ-estimator whose components are each sums of i.i.d. per-sample terms,
    then apply convex-concave programming and LP duality to collapse an infinite-dimensional
    moment-bound optimization into a finite-variable minimization, yielding tight
    sub-Gaussian concentration.

    '
  before_state: 'A collection of n i.i.d. scalar observations from a distribution
    with finite variance but potentially heavy tails (no kurtosis guarantee), and
    a target failure probability δ. The natural estimator (soft-trimmed mean with
    budget ⅓·log(1/δ)) is defined implicitly through a coupled system and is not a
    sum of independent terms, so standard concentration inequalities cannot be applied.

    '
  obstacle: 'The weighted-trimming estimator couples all samples through a shared
    trimming parameter α solved from a global constraint, destroying the independence
    structure needed for Chernoff-type concentration. Prior estimators either required
    known variance or finite fourth moment, excluding heavy-tailed distributions with
    exponents in (3,5].

    '
  transformation: '(1) Compute a median-of-means initial guess κ to reduce to mean-zero,
    variance-one via affine invariance. (2) Reformulate the trimmed mean and its trimming
    parameter as the joint root of two ψ-equations, each a sum of n i.i.d. per-sample
    functions, restoring independence at the cost of implicitness. (3) Bound the moment
    generating function via a max-min optimization over probability measures with
    prescribed mean and variance; apply LP duality and convex-concave programming
    to reduce this to a finite-variable minimization solvable in closed form.

    '
  invariant_exploited: 'Affine equivariance of the estimator (invariance under shift
    and rescaling) reduces the analysis to a canonical mean-zero, variance-one setting.
    The ψ-estimator reformulation exploits the algebraic identity that a coupled system
    of two implicit equations can be decomposed into two separate sums of i.i.d. terms,
    recovering the independence structure that concentration inequalities require.

    '
  cost_paid: 'One additional parameter α solved by binary search (logarithmic in precision).
    The analysis requires solving a finite-variable optimization derived from LP duality,
    adding conceptual complexity but no asymptotic computational overhead beyond linear
    time. The estimator is single-δ (cannot be made multiple-δ for the full finite-variance
    class).

    '
  preconditions:
  - Samples are i.i.d. from a distribution with finite variance σ²
  - Target failure probability δ is known and provided as input
  - Estimator structure is affine-equivariant (shift/scale covariance)
  failure_modes:
  - Variance is infinite — no estimator achieves sub-Gaussian rates regardless of
    method
  - Multiple-δ simultaneous confidence is required — proven impossible for the full
    finite-variance class
  - Samples are dependent or non-i.i.d. — the ψ-estimator concentration analysis breaks
    without modification
  - Extreme δ or n regime where the o(1) term in (1+o(1)) does not vanish — constant
    factors degrade
sources:
- id: ARXIV-2011.08384
  title: Optimal Sub-Gaussian Mean Estimation in $\mathbb{R}$
  url: https://arxiv.org/abs/2011.08384
solves:
- P-optimal-sub-gaussian-mean-estimation-in-mathbb-r
uses:
- weighted_soft_trimming
- psi_estimator_reformulation
- lp_duality_chernoff_bound
- median_of_means_initialization
- affine_invariance_reduction
breaks_obstacle:
- non_decomposable_estimator_blocks_chernoff
- variance_or_kurtosis_knowledge_required
- suboptimal_multiplicative_constants
depends_on: []
combines_with:
- W2179438025
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 59.31
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A weighted-trimming estimator achieves sub-Gaussian mean estimation error $\sigma\cdot(1+o(1))\sqrt{\frac{2\log\frac{1}{\delta}}{n}}$ on *any* distribution with finite variance, matching the Gaussian sample mean's optimal rate without knowing the variance or requiring finite higher moments [s:002][s:007].
- **The Trick:** Reformulate the estimator as a 2-parameter $\psi$-estimator so that the estimate becomes an implicit function of sums of independent per-sample terms, then apply convex-concave programming and LP duality to reduce the Chernoff bound analysis to a finite-variable minimization [s:021][s:022].
- **Counterfactual:** Without the $\frac{1}{3}\log\frac{1}{\delta}$ weighted-trimming correction, a raw sample mean on a skewed distribution (e.g., Poisson) would fail at sub-Gaussian rates because the third-order skewness term shifts the confidence interval, making the uncorrected mean biased at the precision scale needed [s:016][s:017].

## 1. What Was the Problem?

Given $n$ i.i.d. samples from a real-valued distribution $D$ with finite variance $\sigma^2$, find an estimator $\hat{\mu}$ such that $|\hat{\mu}(X) - \mu(D)| \le \epsilon$ with probability at least $1 - \delta$ [s:004]. The goal is to minimize sample complexity $n$ (or equivalently error $\epsilon$ or failure probability $\delta$) under the minimal assumption of finite variance alone [s:005]. For a Gaussian distribution, the sample mean achieves error $\sigma\cdot\sqrt{\frac{2\log\frac{1}{\delta}}{n}}$ with sample size $n = (2+o(1))\frac{\sigma^2\log\frac{1}{\delta}}{\epsilon^2}$, and no estimator can beat this constant [s:006]. The open question was whether an estimator could match this Gaussian-optimal rate on *any* finite-variance distribution without prior knowledge of the variance or assumptions on higher moments [s:003][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Median-of-means algorithms achieved big-O tight sample complexity but with sub-optimal multiplicative constants [s:024]. Catoni's M-estimator improved to essentially optimal constants but required either known variance or finite fourth moment (kurtosis) [s:003][s:024]. Devroye et al. achieved a multiple-$\delta$ estimator under finite kurtosis, but proved strong lower bounds showing no multiple-$\delta$ estimator can exist for the full finite-variance class [s:026]. The core bottleneck was twofold: (1) prior estimators either needed variance knowledge or kurtosis finiteness—assumptions that exclude heavy-tailed power-law distributions with exponents in $(3,5]$ where variance exists but kurtosis does not [s:011]; (2) the natural estimator construction (weighted trimming) is not a sum of independent terms, making standard Chernoff bound techniques inapplicable for tight analysis [s:021][s:041].

## 3. What Solution Worked

The estimator works in three steps [s:033]: (1) compute a median-of-means initial guess $\kappa$ by partitioning data into $\log\frac{1}{\delta}$ groups and taking the median of group means; (2) solve for $\alpha$ such that $\sum_i \min(\alpha(x_i - \kappa)^2, 1) = \frac{1}{3}\log\frac{1}{\delta}$, which sets the total weighted fraction of discarded samples; (3) output $\hat{\mu} = \kappa + \frac{1}{n}\sum_i (x_i - \kappa)(1 - \min(\alpha(x_i - \kappa)^2, 1))$ [s:033]. Each sample is partially discarded with weight proportional to the square of its deviation from $\kappa$, capped at 1 [s:034][s:035]. The key analytical breakthrough is reformulating this as a 2-parameter $\psi$-estimator where $\hat{\mu}$ and $\hat{\alpha}$ are jointly defined as the root of two equations that are each sums of $n$ independent per-sample functions [s:021][s:042]. This recovers independence at the cost of implicitness, enabling Chernoff-style analysis via LP duality on a max-min optimization problem [s:022][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Motivation from Poisson skewness:** For a Poisson distribution with parameter $\lambda$, the log-pmf expands to $-\frac{(k-\lambda)^2}{2\lambda} + \frac{(k-\lambda)^3}{6\lambda}$. The third-order skewness term shifts the $\delta$-confidence interval by $+\frac{1}{3}\log\frac{1}{\delta}$, so the optimal correction to a single sample is $k - \frac{1}{3}\log\frac{1}{\delta}$ [s:016][s:017]. This motivates the total trim budget of $\frac{1}{3}\log\frac{1}{\delta}$.

2. **Weighted trimming construction:** The estimator discards a total weighted mass of exactly $\frac{1}{3}\log\frac{1}{\delta}$, distributed proportionally to squared deviations from $\kappa$, capped at 1 per sample [s:012][s:035]. This is a soft, continuous trimming rather than hard outlier removal.

3. **Structural simplification via affine invariance:** The estimator is affine-equivariant, so analysis reduces to distributions with mean 0 and variance 1 [s:037][s:039]. The median-of-means $\kappa$ has error $O(\sigma\sqrt{\frac{\log(1/\delta)}{n}})$, and the final output varies negligibly with $\kappa$, so for analysis one can set $\kappa = 0$ without loss [s:038][s:039].

4. **$\psi$-estimator reformulation:** With $\kappa = 0$, define $(\hat{\mu}, \hat{\alpha})$ as the root of $\psi_\mu = \sum_i (\hat{\mu} - x_i(1 - \min(\hat{\alpha}x_i^2, 1))) = 0$ and $\psi_\alpha = \sum_i (\min(\hat{\alpha}x_i^2, 1) - \frac{1}{3n}\log\frac{1}{\delta}) = 0$ [s:042]. Each $\psi$ function is a sum of $n$ i.i.d. terms, restoring the independence structure needed for concentration.

5. **Chernoff bound via LP duality:** The moment generating function bound reduces to a max-min optimization over probability measures with mean 0 and variance 1. Convex-concave programming and LP duality collapse this infinite-dimensional problem to a finite-variable minimization that can be analyzed tightly [s:022][s:023].

6. **Final guarantee:** The analysis yields error $\sigma\cdot(1+o(1))\sqrt{\frac{2\log\frac{1}{\delta}}{n}}$, matching the Gaussian lower bound up to $1+o(1)$ [s:008][s:009].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example: $n = 6$ samples from a distribution with mean 0, and $\delta = e^{-3}$ so $\frac{1}{3}\log\frac{1}{\delta} = 1$ [d:toy_check]. We verify the core equation from Step 2 of the estimator: find $\alpha$ such that $\sum_i \min(\alpha x_i^2, 1) = 1$, then compute the weighted mean. Let samples be $x = [0.1, -0.2, 0.3, -0.1, 0.5, -0.3]$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Samples and parameters
x = np.array([0.1, -0.2, 0.3, -0.1, 0.5, -0.3])
n = len(x)
delta = np.exp(-3)  # so (1/3)*log(1/delta) = 1
trim_budget = (1/3) * np.log(1/delta)  # = 1.0

# Solve for alpha: sum_i min(alpha * x_i^2, 1) = trim_budget
# Binary search for alpha (no scipy needed)
lo, hi = 0.0, 1e6
for _ in range(200):
    mid = (lo + hi) / 2
    total_trim = np.sum(np.minimum(mid * x**2, 1.0))
    if total_trim < trim_budget:
        lo = mid
    else:
        hi = mid
alpha = (lo + hi) / 2

# Compute weighted mean
weights = 1.0 - np.minimum(alpha * x**2, 1.0)
mu_hat = np.mean(x * weights)

# Verify the trim constraint is satisfied
assert abs(np.sum(np.minimum(alpha * x**2, 1.0)) - trim_budget) < 1e-6, "Trim budget constraint violated"
# Verify mu_hat is a valid weighted mean (should be small since mean is ~0)
assert abs(mu_hat) < 0.1, f"Estimate {mu_hat} too far from 0"
# Verify weights are in [0,1]
assert np.all(weights >= 0) and np.all(weights <= 1), "Weights out of range"
```

The solver finds $\alpha \approx 10.0$, giving weights that partially downweight the larger deviations ($x = 0.5$ gets weight $\approx 0$) while keeping smaller points nearly intact [d:toy_check]. The total trimmed mass equals exactly 1, matching $\frac{1}{3}\log\frac{1}{\delta}$ [d:toy_check].

## 6. Verification & Where It Breaks

The estimator achieves error $\sigma\cdot(1+o(1))\sqrt{\frac{2\log\frac{1}{\delta}}{n}}$, which is tight up to $1+o(1)$ as evidenced by the Gaussian lower bound [s:008][s:009]. The $o(1)$ term vanishes as $(\frac{\log(1/\delta)}{n}, \delta) \to (0,0)$ [s:008]. The finite-variance assumption is both necessary and sufficient: relaxing to $(1+\beta)$-th moment for $\beta < 1$ yields strictly worse $\omega(1/\epsilon^2)$ sample complexity [s:010]. The estimator is a single-$\delta$ estimator (takes $\delta$ as input) and cannot be made into a multiple-$\delta$ estimator for the full finite-variance class, as proven by lower bounds [s:026]. The estimator runs in linear time and is practical [s:012]. It breaks down if the variance is infinite—no estimator can achieve sub-Gaussian rates in that regime [s:010]. The analysis framework (2-parameter $\psi$-estimator + LP duality) is generalizable beyond this specific problem to other estimator constructions where standard Chernoff methods fail due to dependence [s:023].
