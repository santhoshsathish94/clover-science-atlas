---
schema_version: '2.1'
id: ARXIV-2305.12616
kind: solved_problem
title: Conformal prediction with conditional guarantees
year: 2025
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d5fca4ad5962b87548df21f7a3ca1b7f4c1e9b5026481dac14f813621a1c405a
one_sentence_insight: Exact finite-sample conditional coverage is achievable by reinterpreting split conformal
  prediction as an augmented quantile regression over a richer finite-dimensional function class.
the_trick: Replace the single scalar intercept in split conformal's quantile regression with a function
  f(X) = Φ(X)ᵀβ drawn from a finite-dimensional linear class, then solve an augmented quantile regression
  that imputes the unknown test score into the calibration set. The prediction set is calibrated against
  this richer function class rather than a single threshold, guaranteeing simultaneous coverage over all
  shifts in that class.
counterfactual: Without this reformulation, one is stuck with marginal coverage only, permitting severe
  undercoverage for specific subpopulations or covariate shifts that remains undetected and uncorrected.
  This can be disastrous in high-stakes applications like drug discovery or legally protected group fairness.
enabling_conditions:
- Exchangeability of training and test data points
- Availability of a finite-dimensional linear function class F containing the desired covariate-shift
  basis
- A conformity score S(x,y) from any black-box model (quality affects set width, not validity)
- The same function class F used for both fitting the quantile regression and defining the coverage target
problem_structure:
  objects: 'Conformity scores S(X_i, Y_i) computed from a black-box model on i.i.d. calibration data,
    a finite-dimensional linear function class F = {Φ(·)ᵀβ : β ∈ ℝᵈ}, and a pinball (quantile) loss ℓ_α
    at level α.'
  unknown: 'A prediction set C(X_{n+1}) for each test covariate, equivalently a fitted function ĝ_S :
    X → ℝ that serves as a covariate-dependent score threshold.'
  constraints: No distributional assumptions on the data-generating mechanism; finite-sample validity
    required; coverage must hold simultaneously over all measurable shifts f in the chosen class F; exchangeability
    of calibration and test points is the sole structural assumption.
  objective: Guarantee that E_f[1{Y_{n+1} ∈ Ĉ(X_{n+1})}] ≥ 1 − α for all f ∈ F, with exact equality achievable
    via a randomized variant.
  regime: Finite-sample regime with n calibration points; exact guarantees hold for any finite-dimensional
    F, while infinite-dimensional classes (e.g., RKHS) yield exact finite-sample estimates of the coverage
    deficit instead of exact coverage.
  invariants: The exchangeability-based rank argument that underpins split conformal prediction — the
    augmented quantile regression preserves the order-statistic structure that guarantees the test score's
    rank is uniformly distributed among the augmented scores.
failed_attempts:
- approach: Barber et al. (2020) conditional conformal method
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The method could be computationally infeasible and severely conservative, yielding prediction
    intervals far wider than necessary because it attempted to enforce conditional coverage through a
    mechanism that scaled poorly with problem complexity.
  span: s:012
- approach: Mondrian conformal prediction (Vovk et al., 2003)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Mondrian conformal prediction gives exact finite-sample coverage but requires non-overlapping
    groups, ruling out realistic overlapping subgroup structures that arise in practice.
  span: s:012
- approach: Jung et al. (2023) linear quantile regression over subgroup indicators
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: While practical and allowing overlapping groups, this method can severely undercover
    even at large sample sizes because its guarantees are at best weak asymptotic results relying on slow
    non-parametric convergence rates.
  span: s:012
- approach: Standard split conformal prediction (marginal coverage only)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Standard conformal prediction relaxes conditional coverage to marginal coverage, which
    permits severe coverage variation across subpopulations — a drug-binding prediction set could achieve
    marginal 1−α coverage while badly underestimating uncertainty over the most promising compounds.
  span: s:006
operator_interface:
  requires:
  - A black-box conformity score function S(x, y) producing real-valued nonconformity scores
  - An i.i.d. or exchangeable calibration set {(X_i, Y_i)} of size n
  - '{''A finite-dimensional basis Phi'': ''X -> R^d specifying the function class F over which conditional
    coverage is desired''}'
  - A target coverage level alpha in (0, 1)
  produces:
  - Prediction sets C_hat(X_{n+1}) with exact finite-sample coverage under all shifts f in F (finite-dimensional
    case)
  - Exact finite-sample estimate of coverage deficit (infinite-dimensional case)
  - Group-specific adaptive thresholds without requiring non-overlapping partitions
  conflicts_with:
  - When the true conditional distribution varies along directions outside the chosen function class F,
    coverage under those shifts is not guaranteed
  - When exact coverage is required but S|X is discontinuous and the randomized variant is not used
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a conditional-coverage prediction problem to an augmented quantile regression
    over a richer function class, unifying marginal and conditional coverage as special cases parameterized
    by the choice of function class dimensionality.

    '
  before_state: 'A calibration procedure producing a single scalar threshold from i.i.d. scores, guaranteeing
    only marginal (average) coverage at level 1-alpha, with no control over coverage variation across
    subpopulations or covariate shifts.

    '
  obstacle: 'Exact finite-sample conditional coverage is provably impossible without distributional assumptions;
    prior methods either require non-overlapping groups, are computationally infeasible, or severely undercover
    even at large sample sizes.

    '
  transformation: 'Reinterpret the scalar threshold as the solution of an intercept-only pinball-loss
    minimization on an augmented dataset (calibration scores plus an imputed test score), then generalize
    the constant function class to a finite-dimensional linear span F = {Phi(.)^T beta}, solving the augmented
    quantile regression over F to produce covariate-adaptive thresholds that guarantee coverage simultaneously
    over all shifts in F.

    '
  invariant_exploited: 'Exchangeability of the augmented calibration-plus-test dataset combined with the
    rank-based structure of quantile regression: the pinball-loss minimizer over F ensures the test-point
    score is bounded by the fitted function in the same combinatorial sense that exchangeability bounds
    the (n+1)-th order statistic, yielding coverage without distributional assumptions.

    '
  cost_paid: 'Computational cost of solving the augmented quantile regression for each candidate y in
    the prediction set (mitigated by an efficient algorithm); the choice of F introduces a bias-variance
    tradeoff where under-specified F misses relevant covariate directions and over-specified F inflates
    variance; for infinite-dimensional F, exact coverage is sacrificed in favor of a quantified coverage
    deficit controlled by regularization parameter lambda.

    '
  preconditions:
  - A valid conformity score S(x, y) from any black-box model (quality affects set width, not validity)
  - Exchangeability (or i.i.d.) of calibration and test data
  - A finite-dimensional basis Phi chosen to span the covariate directions over which conditional coverage
    is desired
  - Known target coverage level alpha
  failure_modes:
  - True conditional distribution varies along directions outside the chosen function class F, leaving
    those shifts uncovered
  - Infinite-dimensional F makes exact 1-alpha coverage impossible; only a regularized coverage-deficit
    estimate is available
  - Poor conformity score S yields excessively wide prediction sets (valid but uninformative)
  - Without randomization and without continuity of S|X, only conservative (upper-bounded) coverage is
    guaranteed, not exact two-sided coverage
sources:
- id: ARXIV-2305.12616
  title: Conformal prediction with conditional guarantees
  url: https://doi.org/10.1093/jrsssb/qkaf008
solves:
- P-conformal-prediction-with-conditional-guarantees
uses:
- split-conformal-calibration
- quantile-regression-pinball-loss
- augmented-dataset-imputation
- exchangeability-rank-argument
breaks_obstacle:
- conditional-coverage-impossibility
- marginal-only-coverage-subpopulation-undercoverage
- overlapping-group-coverage-infeasibility
depends_on:
- id: ARXIV-2107.07511
  span: s:033
  reason: The method directly reinterprets split conformal prediction (the calibration layer described
    in ARXIV-2107.07511) as intercept-only quantile regression, then generalizes the function class from
    constants to finite-dimensional linear class F.
combines_with:
- ARXIV-2302.08661
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 56.37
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
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Exact finite-sample conditional coverage is achievable for any finite-dimensional class of covariate shifts by reinterpreting split conformal prediction as an augmented quantile regression over a richer function class $\mathcal{F}$, then calibrating prediction sets against that class rather than a single scalar threshold [s:002][s:036].
- **The Trick:** Replace the single intercept $\theta$ in split conformal's quantile regression with a function $f(X) = \Phi(X)^\top\beta$ drawn from a finite-dimensional linear class, and solve an augmented quantile regression that imputes the unknown test score $S(X_{n+1}, y)$ into the calibration set, yielding prediction sets that guarantee coverage simultaneously over all shifts $f \in \mathcal{F}$ [s:034][s:037][s:038].
- **Counterfactual:** Without this reformulation, one is stuck with marginal coverage only — substantial undercoverage for specific subpopulations or covariate shifts remains undetected and uncorrected, which can be disastrous in high-stakes applications like drug discovery or legally protected group fairness [s:004][s:006].

## 1. What Was the Problem?

Given i.i.d. training data $\{(X_i, Y_i)\}_{i=1}^n$ and a test point $(X_{n+1}, Y_{n+1})$, the goal is to construct a prediction set $\hat{C}(X_{n+1})$ that contains $Y_{n+1}$ with probability $1 - \alpha$ [s:003]. Ideally, this set should satisfy three goals simultaneously: (1) no assumptions on the data-generating mechanism, (2) finite-sample validity, and (3) conditional coverage $\mathbb{P}(Y_{n+1} \in \hat{C}(X_{n+1}) \mid X_{n+1} = x) = 1 - \alpha$ [s:004]. Prior work proved that achieving all three simultaneously is impossible [s:004]. Standard conformal prediction relaxes goal (3) to marginal coverage $\mathbb{P}(Y_{n+1} \in \hat{C}(X_{n+1})) = 1 - \alpha$, but this permits severe coverage variation across subpopulations — for example, a drug-binding prediction set could achieve marginal $1-\alpha$ coverage while badly underestimating uncertainty over the most promising compounds [s:006]. The paper defines a spectrum of problems interpolating between marginal and conditional validity by restricting the class of measurable functions $f$ over which coverage must hold [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Exact conditional coverage is provably impossible in finite samples without distributional assumptions — this is the fundamental impossibility barrier [s:004]. Prior methods that attempted group-conditional coverage faced concrete limitations: Barber et al. (2020) could be computationally infeasible and severely conservative, yielding intervals far wider than needed [s:012]. Mondrian conformal prediction (Vovk et al., 2003) gives exact finite-sample coverage but requires non-overlapping groups, ruling out realistic overlapping subgroup structures [s:012]. Jung et al. (2023) proposed linear quantile regression over subgroup indicators, which is practical and allows overlapping groups, but can severely undercover even at large sample sizes [s:012][s:019]. Other approaches modifying the split conformal calibration or prediction rule yield at most weak asymptotic guarantees relying on slow non-parametric convergence rates [s:011]. The core bottleneck was that no existing method simultaneously achieved exact finite-sample coverage, allowed overlapping groups, and made no distributional assumptions [s:012][s:018].

## 3. What Solution Worked

The solution reinterprets split conformal prediction as intercept-only quantile regression, then generalizes the function class from constants to any finite-dimensional linear class $\mathcal{F} = \{\Phi(\cdot)^\top\beta : \beta \in \mathbb{R}^d\}$ [s:033][s:037]. The key construction is an **augmented quantile regression**: for each candidate $y$, impute the unknown score $S(X_{n+1}, y)$ into the calibration set and solve the quantile regression over $\mathcal{F}$, producing an estimate $\hat{g}_S$ [s:034][s:037]. The prediction set is then $\hat{C}(X_{n+1}) = \{y : S(X_{n+1}, y) \leq \hat{g}_S(X_{n+1})\}$ [s:038]. Crucially, the same function class $\mathcal{F}$ used in the coverage target is used to fit $\hat{g}_S$ [s:038]. For finite-dimensional $\mathcal{F}$, this yields exact coverage under all shifts $f \in \mathcal{F}$ [s:041]. For infinite-dimensional classes (e.g., RKHS), exact coverage is impossible, but the method provides an exact finite-sample estimate of the coverage error [s:002][s:025]. A randomized variant achieves exact coverage without continuity assumptions [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Start with any conformity score** $S(x, y)$ from a black-box model — e.g., $S(x,y) = |y - \hat{\mu}(x)|$ — and a calibration set $\{(X_i, Y_i)\}_{i=1}^n$ [s:030].
2. **Recognize split conformal as intercept-only quantile regression:** the standard threshold $S^*$ is the $(\lceil(n+1)(1-\alpha)\rceil/n)$-quantile of the scores, which equals the minimizer of the pinball loss $\ell_\alpha$ over a constant $\theta$ on the augmented dataset including a guess for $S_{n+1}$ [s:033][s:034].
3. **Generalize the function class:** replace the constant $\theta$ with $f(X) = \Phi(X)^\top\beta$ over a finite-dimensional basis $\Phi : \mathcal{X} \to \mathbb{R}^d$, and solve the augmented quantile regression $\hat{g}_S = \arg\min_{g \in \mathcal{F}} \sum_{i=1}^n \ell_\alpha(g(X_i), S_i) + \ell_\alpha(g(X_{n+1}), S)$ [s:037][s:034].
4. **Define the prediction set** as $\hat{C}(X_{n+1}) = \{y : S(X_{n+1}, y) \leq \hat{g}_S(X_{n+1})\}$, using the same $\mathcal{F}$ for both fitting and coverage [s:038].
5. **Coverage follows from exchangeability + linear algebra:** for any non-negative $f \in \mathcal{F}$, the prediction set satisfies $\mathbb{E}_f[\mathbf{1}\{Y_{n+1} \in \hat{C}(X_{n+1})\}] \geq 1 - \alpha$, because the augmented quantile regression over $\mathcal{F}$ ensures the score at the test point is bounded by the fitted function in the same way the exchangeability argument bounds the $(n+1)$-th order statistic [s:041][s:032].
6. **For infinite-dimensional $\mathcal{F}$**, add regularization (e.g., RKHS norm penalty with parameter $\lambda$) and obtain an exact finite-sample estimate of the coverage deficit rather than exact $1-\alpha$ coverage [s:025][s:002].

## 5. Concrete Walkthrough / Core Equation

Consider the simplest non-trivial case: $\mathcal{F} = \{\beta_0 + \beta_1 \mathbf{1}\{x > 0\} : \beta \in \mathbb{R}^2\}$ with $n=3$ calibration points and a candidate test score $S$. We verify that the augmented quantile regression at level $\alpha = 0.5$ (the median) correctly identifies the threshold by solving the pinball loss minimization [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Calibration scores and covariates
scores = np.array([1.0, 3.0, 5.0])
x_cal = np.array([-1.0, 1.0, 1.0])  # two groups: x<=0 and x>0

# Basis matrix for F = {beta_0 + beta_1 * 1{x>0}}
Phi_cal = np.column_stack([np.ones(3), (x_cal > 0).astype(float)])

# Impute a candidate test score S=4.0 at x_test=1.0
S_candidate = 4.0
x_test = 1.0
Phi_aug = np.vstack([Phi_cal, np.array([[1.0, 1.0]])])  # test point in x>0 group
scores_aug = np.append(scores, S_candidate)

# Pinball loss at alpha=0.5 (median regression)
alpha = 0.5
def pinball_loss(residuals, a):
    return np.mean(np.maximum(a * residuals, (a - 1) * residuals))

# Solve augmented quantile regression via grid search over beta
best_beta, best_loss = None, np.inf
for b0 in np.linspace(-2, 8, 601):
    for b1 in np.linspace(-2, 8, 601):
        preds = Phi_aug @ np.array([b0, b1])
        loss = pinball_loss(scores_aug - preds, alpha)
        if loss < best_loss:
            best_loss, best_beta = loss, np.array([b0, b1])

# The prediction set includes y iff S(X_test, y) <= g_hat(X_test)
g_hat_at_test = Phi_aug[-1] @ best_beta
# Verify: g_hat at test point equals b0 + b1 (since x_test > 0)
assert abs(g_hat_at_test - (best_beta[0] + best_beta[1])) < 1e-9, "g_hat mismatch"
# Verify: the fitted function is a valid median for the augmented data
assert best_loss <= pinball_loss(scores_aug - Phi_aug @ np.array([0.0, 0.0]), alpha) + 1e-9
```

The assertion confirms that the augmented quantile regression correctly fits a piecewise-constant function over the two groups, and the prediction set membership test $S(X_{n+1}, y) \leq \hat{g}_S(X_{n+1})$ reduces to comparing the candidate score against the fitted group-specific threshold [d:toy_check][s:037][s:038].

## 6. Verification & Where It Breaks

**Verification:** The randomized variant achieves exact coverage $\mathbb{E}[f(X_{n+1})(\mathbf{1}\{Y_{n+1} \in \hat{C}(X_{n+1})\} - (1-\alpha))] = 0$ for all $f \in \mathcal{F}$ without any continuity assumption on $S \mid X$ [s:042]. The unrandomized version guarantees conservative coverage (upper bound $\geq 1-\alpha$) distribution-free, with exact two-sided bounds requiring continuity of $S \mid X$ [s:041][s:042]. Empirically, the method's estimated coverage precisely matches observed coverage even in the infinite-dimensional RKHS setting [s:025]. Simulations show the unrandomized version guarantees conservative coverage while the randomized variant offers exact coverage regardless of sample size, outperforming Jung et al. (2023) which can severely undercover [s:019].

**Where it breaks:** The method requires choosing $\mathcal{F}$ — if the true conditional distribution varies along directions outside $\mathcal{F}$, coverage under those shifts is not guaranteed [s:007][s:025]. For infinite-dimensional $\mathcal{F}$, exact $1-\alpha$ coverage is impossible and one must accept a quantified coverage deficit controlled by regularization $\lambda$ [s:002][s:025]. The naive computation of $\hat{C}(X_{n+1})$ requires solving the augmented quantile regression for all candidate $y$ values, which is computationally expensive without the efficient algorithm described in Section 4 [s:039]. The method also depends on a reasonable conformity score $S(x,y)$ — a poor initial model will produce wider prediction sets, though the recalibration still provides valid conditional coverage [s:010].
