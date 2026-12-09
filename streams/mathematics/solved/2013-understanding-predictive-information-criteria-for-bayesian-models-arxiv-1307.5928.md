---
schema_version: '2.1'
id: ARXIV-1307.5928
kind: solved_problem
title: Understanding predictive information criteria for Bayesian models
year: 2013
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 68c6c6f242e2af7874ae7d8196c8acb0892e4a36dcbd86cb92a2cb03060f80a4
one_sentence_insight: AIC, DIC, and WAIC all approximate cross-validation by computing
  within-sample predictive density and subtracting a penalty that corrects for overfitting
  optimism.
the_trick: 'Rather than deriving each criterion from scratch, view them uniformly
  through Bayesian predictive accuracy: compute the log pointwise predictive density
  (lppd) from posterior draws, then subtract a penalty term—whether a fixed parameter
  count or a data-driven effective number of parameters—to correct the optimism bias
  from evaluating a model on its own training data. This unified framing reveals that
  all three criteria are approximations to different versions of cross-validation,
  each trading computational simplicity against accuracy in different model classes.'
counterfactual: Without this unified predictive framing, practitioners face a bewildering
  array of criteria with no principled way to choose among them, and the lack of a
  perceived panacea has impeded practical advances in model evaluation.
enabling_conditions:
- Posterior draws from the fitted model are available (e.g., via MCMC or variational
  methods)
- The log predictive density is a proper scoring rule (connects to Kullback-Leibler
  divergence)
- The model is evaluated on the same scale (elpd) so criteria are comparable across
  models
- The effective number of parameters can be estimated either as a fixed count or data-driven
  quantity
problem_structure:
  objects: A Bayesian model with parameters θ, observed data y₁…yₙ, posterior distribution
    p(θ|y), and a predictive density p(y|θ) for new observations.
  unknown: The expected log predictive density (elpd) for new, unseen data drawn from
    the true distribution f—the out-of-sample predictive accuracy of the model.
  constraints: Only a single model fit is available (no repeated refits on held-out
    subsets); the true data-generating distribution f is unknown; the evaluation must
    work across a general class of models including hierarchical, mixture, and singular
    structures.
  objective: Estimate elpd_loo (expected log pointwise predictive density for new
    data) as accurately as possible while keeping computation close to the cost of
    a single model fit.
  regime: Finite-sample regime where asymptotic normality of the posterior may or
    may not hold; breaks down for singular models where the Fisher information matrix
    is not positive definite and the deviance does not converge to a χ² distribution.
  invariants: The lppd computed from posterior draws is always an overestimate of
    true out-of-sample predictive accuracy; the penalty term must always be non-negative
    to correct this optimism; the elpd scale is additive across independent data points.
failed_attempts:
- approach: Naive within-sample log predictive density (no bias correction)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Using within-sample log predictive density systematically overestimates
    future performance because the model has already been tuned to the observed data,
    making the estimate optimistically biased with no correction for the degrees of
    freedom consumed during fitting.
  span: s:035
- approach: DIC (Deviance Information Criterion) as implemented in BUGS software
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: DIC has known difficulties documented in multiple studies including
    instability and failure to behave correctly for hierarchical and mixture models,
    yet no consensus replacement was adopted despite its widespread use due to BUGS
    software incorporation.
  span: s:005
- approach: AIC with fixed penalty −2k for general Bayesian models
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: AIC's fixed penalty of k works only for linear models with flat priors;
    once informative priors or hierarchical structure are added, the effective number
    of parameters becomes data-dependent and harder to compute, and extensions with
    effective parameter adjustments suffer from stability problems and computational
    difficulties.
  span: s:042
- approach: Leave-one-out cross-validation (LOO-CV) as a direct solution
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Cross-validation solves the bias problem by holding out data, but
    it requires repeated model fits and becomes computationally expensive, especially
    for leave-one-out cross-validation which needs n separate fits, making it impractical
    for large datasets or expensive models.
  span: s:037
operator_interface:
  requires:
  - Posterior draws or MLE parameter estimates from a fitted model on observed data
  - A well-defined pointwise log predictive density function evaluable at each observation
  - A notion of effective model complexity (parameter count or data-driven variance
    measure)
  produces:
  - A bias-corrected scalar estimate of expected out-of-sample log predictive density
    on a common scale for model comparison
  - A penalty term quantifying the optimism gap between in-sample fit and true predictive
    accuracy
  conflicts_with:
  - Singular models where the Fisher information matrix is degenerate and the regular-model
    asymptotics underlying the penalty derivation do not hold
  - Hierarchical models where the definition of a data point is ambiguous (group-level
    vs observation-level prediction targets)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Unify multiple ad-hoc model-evaluation criteria into a single two-term
    decomposition: a within-sample predictive accuracy measure minus a complexity
    penalty that corrects for the optimism bias of evaluating on training data.

    '
  before_state: 'A fitted model evaluated on its own training data yields a within-sample
    predictive score that systematically overestimates true out-of-sample performance;
    multiple competing correction formulas exist with no principled way to choose
    among them.

    '
  obstacle: 'The true data-generating distribution is unknown, so out-of-sample predictive
    accuracy cannot be computed directly; naive in-sample scores are upward-biased
    by an amount that depends on model complexity, and the bias correction is non-trivial
    when the model is not a simple parametric family with flat priors.

    '
  transformation: 'Decompose the evaluation target into (1) a log pointwise predictive
    density computed from posterior draws or MLE, and (2) an effective-complexity
    penalty (fixed parameter count, data-driven variance of group-level parameters,
    or pointwise variance of log-likelihood), then subtract the penalty from the accuracy
    term to obtain a bias-corrected estimate of expected predictive density.

    '
  invariant_exploited: 'The expected optimism of the in-sample predictive density
    equals the effective number of parameters times a known constant under regular-model
    asymptotics; this links the bias correction to a computable quantity (trace of
    the covariance of the log-likelihood or the Fisher information) without requiring
    additional data splits.

    '
  cost_paid: 'The penalty is an approximation valid only in expectation and only under
    regularity conditions (positive-definite Fisher information, posterior approximately
    Gaussian); for singular or overparameterized models the correction is asymptotically
    wrong and the approximation error is unquantified.

    '
  preconditions:
  - A well-defined pointwise log predictive density that is a proper local scoring
    rule
  - Posterior draws or MLE available from a single model fit (no repeated refitting
    required)
  - Model complexity is finite and the effective parameter count is computable (or
    bounded)
  failure_modes:
  - Singular models (mixture models, neural networks, overparameterized hierarchies)
    where multiple parameter values map to the same distribution and the deviance
    does not converge to a chi-squared distribution
  - Hierarchical models where the choice of prediction target (new observation within
    existing group vs entirely new group) changes the effective parameter count and
    the penalty is ambiguous
  - Very small sample sizes where asymptotic approximations to the optimism bias break
    down and the correction is unreliable
sources:
- id: ARXIV-1307.5928
  title: Understanding predictive information criteria for Bayesian models
  url: https://doi.org/10.1007/s11222-013-9416-2
solves:
- P-understanding-predictive-information-criteria-for-bayesi
uses:
- bayesian-posterior-predictive-density
- optimism-bias-correction
breaks_obstacle:
- overfitting-blind-in-sample-evaluation
- cross-validation-combinatorial-cost
depends_on: []
combines_with:
- ARXIV-2301.09633
provenance:
  memory_snapshot_sha: bee6463f877f
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 61.26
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** AIC, DIC, and WAIC are all approximations to cross-validation that estimate expected out-of-sample prediction error by starting with within-sample log predictive density and subtracting a bias correction for overfitting [s:004][s:036].
- **The Trick:** Rather than deriving each criterion from first principles, view them uniformly through the lens of Bayesian predictive accuracy: compute the log pointwise predictive density (lppd) from posterior draws, then apply a penalty term—whether a fixed parameter count $k$ (AIC) or a data-driven effective number of parameters (DIC, WAIC)—to correct the optimism bias inherent in evaluating a model on its own training data [s:036][s:039][s:042].
- **Counterfactual:** Without this unified predictive framing, practitioners face a bewildering array of criteria with no principled way to choose among them, and the lack of a perceived panacea has impeded practical advances in model evaluation [s:006].

## 1. What Was the Problem?
The fundamental challenge is estimating how well a Bayesian model will predict new, unseen data when we only have the data used to fit the model in the first place [s:003]. Out-of-sample predictive accuracy is the gold standard for model evaluation, but we cannot directly compute it because the true data-generating distribution $f$ is unknown [s:020][s:034]. The naive approach—using within-sample log predictive density—systematically overestimates future performance because the model has already been tuned to the observed data [s:035]. Cross-validation solves this by holding out data, but it requires repeated model fits and becomes computationally expensive, especially for leave-one-out cross-validation which needs $n$ separate fits [s:004][s:037]. Researchers have therefore long sought simpler bias-corrected alternatives that approximate out-of-sample performance using only the single model fit already performed [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
All proposed measures attempt an impossible task: obtaining an unbiased, accurate measure of out-of-sample prediction error that works across a general class of models while requiring minimal computation beyond the original model fit [s:006]. No such ideal method exists, yet the lack of a perfect solution has left applied users confused by competing criteria [s:006]. DIC, the most widely used Bayesian criterion due to its incorporation in BUGS software, has known difficulties documented in multiple studies but no consensus replacement [s:005]. The core bottleneck is that simple corrections like AIC's $-2k$ penalty work only for linear models with flat priors; once you add informative priors or hierarchical structure, the effective number of parameters becomes data-dependent and harder to compute [s:040][s:041]. Extensions of AIC with effective parameter adjustments exist but suffer from stability problems and computational difficulties [s:042].

## 3. What Solution Worked
The solution is to view all information criteria through a unified Bayesian predictive framework: start with the log pointwise predictive density (lppd), computed by averaging $\log p(y_i|\theta^s)$ over posterior draws $\theta^s$, then subtract a penalty that estimates how much the model overfits [s:024][s:025][s:036]. AIC uses a fixed penalty of $k$ (the number of parameters), derived from asymptotic normal theory [s:039]. DIC replaces the maximum likelihood estimate with the posterior mean and replaces $k$ with a data-based effective number of parameters [s:042]. WAIC, grounded in singular learning theory, handles models where the Fisher information matrix is not positive definite—such as mixture models and overparameterized structures—where traditional asymptotics fail [s:019]. All three are approximations to different versions of cross-validation, and each trades off computational simplicity against accuracy in different model classes [s:004][s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define predictive accuracy using the log predictive density $\log p(y|\theta)$, which connects to Kullback-Leibler information and is the unique proper local scoring rule for probabilistic prediction [s:012][s:014].
2. Compute the log pointwise predictive density (lppd) by evaluating $\sum_{i=1}^n \log \left(\frac{1}{S}\sum_{s=1}^S p(y_i|\theta^s)\right)$ using $S$ posterior draws, which gives a biased estimate of expected out-of-sample performance [s:024][s:025][s:035].
3. Recognize that lppd overestimates true predictive accuracy because it is evaluated on the same data used to fit the model, so a bias correction is needed [s:031][s:035].
4. Apply a penalty term: AIC subtracts $k$ (number of parameters), DIC uses a data-based effective parameter count, and WAIC uses a pointwise effective parameter calculation [s:036][s:039][s:042].
5. For hierarchical models, the effective number of parameters depends on the variance of group-level parameters and falls between the number of groups and 1, reflecting partial pooling [s:041].
6. The final criterion (lppd minus penalty) approximates the expected log predictive density for new data, enabling model comparison on a common scale even across different parameterizations [s:032][s:036].

## 5. Concrete Walkthrough / Core Equation
Consider a simple normal model $y_1, \ldots, y_n \sim N(\mu, \sigma^2)$ with known variance $\sigma^2 = 1$ and flat prior on $\mu$. The maximum likelihood estimate is $\hat{\mu} = \bar{y}$. The log predictive density at the MLE is $\log p(y|\hat{\mu}) = -\frac{n}{2}\log(2\pi) - \frac{1}{2}\sum_{i=1}^n (y_i - \bar{y})^2$. AIC's bias correction subtracts $k = 1$ (one parameter), giving $\text{elpd}_{\text{AIC}} = \log p(y|\hat{\mu}) - 1$. This correction arises because fitting one parameter to the data increases apparent accuracy by approximately $\frac{k}{2}$ in log-density units, which becomes $k$ when multiplied by 2 for the deviance scale [s:018][s:039].

```python
# [d:toy_check]
import numpy as np

# Simple normal model with known variance
n = 10
y = np.array([1.2, 1.5, 0.8, 1.1, 1.3, 0.9, 1.4, 1.0, 1.2, 1.1])
sigma_sq = 1.0

# MLE for mean
mu_hat = np.mean(y)

# Log predictive density at MLE
log_p_y_given_mu = -0.5 * n * np.log(2 * np.pi) - 0.5 * np.sum((y - mu_hat)**2) / sigma_sq

# AIC penalty (k = 1 parameter)
k = 1
elpd_aic = log_p_y_given_mu - k

# Verify AIC formula: -2*log_p + 2*k
aic_value = -2 * log_p_y_given_mu + 2 * k

# Check that elpd_aic = log_p - k is consistent with AIC/(-2)
assert np.isclose(elpd_aic, -aic_value / 2), "AIC formula mismatch"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The lppd-based approach with bias correction works well for regular models where the posterior approaches a normal distribution and the Fisher information matrix is positive definite [s:017][s:019]. However, for singular models—such as mixture models, overparameterized hierarchical structures, or neural networks—multiple parameter values can map to the same data distribution, the deviance does not converge to a $\chi^2$ distribution, and plug-in estimates are not representative of the posterior [s:019]. In these cases, AIC's fixed $k$ penalty is inappropriate, and even DIC's data-based correction can fail [s:005][s:040]. The methods are also sensitive to the choice of what constitutes a "data point" in hierarchical models and whether predictions are for new observations within existing groups or entirely new groups [s:026][s:027]. Cross-validation remains more reliable but at higher computational cost, and no method is universally correct—each is an approximation that can be correct only in expectation, not in any given case [s:034][s:036][s:037].
