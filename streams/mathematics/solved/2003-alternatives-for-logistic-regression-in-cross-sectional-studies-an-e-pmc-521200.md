---
schema_version: '2.1'
id: PMC-521200
kind: solved_problem
title: 'Alternatives for logistic regression in cross-sectional studies: an empirical comparison of models
  that directly estimate the prevalence ratio'
year: 2003
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 539b95c4d4d7bad0f3b32f72367f9da49998000e57febf88ca1f7cef7559cc2a
one_sentence_insight: Logistic regression odds ratios strongly overestimate prevalence ratios for common
  outcomes, and confounding adjusted on the odds-ratio scale does not transfer to the prevalence-ratio
  scale.
the_trick: Fit a generalized linear model with a logarithmic link and binomial error distribution (log-binomial
  regression), or equivalently use Cox/Poisson regression with robust sandwich variance estimators, both
  of which directly estimate the prevalence ratio. The robust variance corrects the Poisson-to-binomial
  variance mismatch without requiring distributional assumptions, yielding confidence intervals that closely
  match the Mantel-Haenszel reference across prevalence levels.
counterfactual: Without the direct prevalence-ratio models, researchers would report odds ratios that
  overestimate the true prevalence ratio for common outcomes (prevalences of 31% and 52%), and any confounding
  adjustment would be calibrated to the wrong effect measure entirely.
enabling_conditions:
- Binary outcome measured in a cross-sectional study design
- Availability of Mantel-Haenszel pooled prevalence ratio as a gold-standard stratified reference
- Robust (sandwich) variance estimators that correct Poisson variance overestimation without distributional
  assumptions
- Outcome prevalence spanning a wide range (4% to 54%) to stress-test each model
problem_structure:
  objects: Binary outcome variable from cross-sectional epidemiological data, stratified covariate sets,
    and multiple regression models (logistic, log-binomial, Cox, Poisson) each producing a point estimate
    and confidence interval for an effect measure.
  unknown: The prevalence ratio (risk ratio) and its confidence interval, correctly adjusted for confounders,
    as a direct alternative to the odds ratio.
  constraints: Outcome follows a binomial distribution with variance p(1−p) bounded by 0.25, not Poisson;
    predicted probabilities must remain in [0,1]; confounding and interaction depend on the chosen effect-measure
    scale.
  objective: Identify which regression model produces point and interval estimates closest to the Mantel-Haenszel
    pooled prevalence ratio across all outcome-prevalence regimes.
  regime: Finite-sample cross-sectional regime with outcome prevalence ranging from rare (4%) to very
    common (54%), where the odds-ratio-to-prevalence-ratio divergence becomes severe.
  invariants: The Mantel-Haenszel pooled prevalence ratio is invariant to the choice of regression model
    and serves as the fixed reference; stratum-specific risk ratios are invariant to the weighting scheme
    used to pool them.
failed_attempts:
- approach: Cox or Poisson regression without robust variance (assuming Poisson distribution for binomial
    data)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The Poisson variance grows with the intensity of the process while the true binomial
    variance is bounded by 0.25, so for common outcomes the model overestimates variance and produces
    confidence intervals that are too wide, especially as prevalence increases.
  span: s:014
- approach: Log-binomial regression (log link with binomial error)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The Newton-Raphson estimation process fails to converge when predicted probabilities
    approach the boundary of [0,1], which occurs with continuous covariates, multiple polychotomous covariates,
    or high outcome prevalence, making the model unusable in some practical situations.
  span: s:019
- approach: Poisson regression with scale parameter adjusted by deviance
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The deviance-based scale adjustment produced confidence intervals approximately 50% narrower
    than the Mantel-Haenszel reference, systematically underestimating true variability in the prevalence
    ratio estimate.
  span: s:034
- approach: Poisson regression with scale parameter adjusted by chi-squared statistic
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The chi-squared scale adjustment gave variable performance depending on outcome prevalence,
    providing no consistent guarantee of correct interval coverage across the full range of prevalences
    encountered in practice.
  span: s:003
operator_interface:
  requires:
  - Binary outcome variable observed in a cross-sectional or stratified design
  - A reference stratified estimator (e.g., Mantel-Haenszel) or known outcome prevalence to validate against
  - Sufficient sample size per stratum for robust variance estimation to be asymptotically valid
  produces:
  - Direct prevalence-ratio point estimates with confidence intervals calibrated to a binomial-variance
    reference
  - Correct effect-measure scale for confounding and interaction assessment
  conflicts_with:
  - Outcome prevalence near 0 or 1 with continuous or polychotomous covariates (log-binomial convergence
    failure)
  - Very small samples where robust (sandwich) variance underestimates true variability
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: link_function_swap_with_robust_variance_correction
  abstract_form: 'Replace a canonical link function whose natural parameterization induces a multiplicative
    bias at the boundary of the parameter space with an alternative link function that directly targets
    the desired effect measure, then apply a model-agnostic sandwich variance estimator to correct the
    variance misspecification introduced by the distributional mismatch.

    '
  before_state: 'A generalized linear model with a canonical link (logit) whose natural parameter (log-odds)
    systematically overestimates the target ratio-of-proportions when the outcome is common, and whose
    confounding-adjustment semantics are calibrated to the wrong effect scale.

    '
  obstacle: 'The canonical link''s parameterization creates a non-linear distortion between the estimated
    parameter and the target estimand that grows with outcome prevalence; alternative links that directly
    target the estimand suffer convergence failures when predicted probabilities approach the boundary
    of the valid parameter space under iterative estimation.

    '
  transformation: '(1) Swap the link function from logit to log (or equivalently reparameterize via a
    survival model with constant risk time so the hazard ratio collapses to the cumulative-incidence ratio).
    (2) Retain the working model''s point-estimate structure but replace the model-based variance with
    a robust sandwich variance estimator that does not assume the working distributional form, thereby
    correcting the Poisson-vs-binomial variance mismatch without requiring a change to the mean model.

    '
  invariant_exploited: 'The algebraic identity that under constant risk time the Cox partial likelihood
    hazard ratio reduces exactly to the cumulative-incidence ratio (baseline hazard cancels), and the
    Huber–Lin–Wei sandwich variance consistency under arbitrary true variance structure given correct
    mean specification.

    '
  cost_paid: 'Robust variance estimators tend to underestimate true variability in moderately sized samples
    (anti-conservative confidence intervals); log-binomial link requires iterative reparameterization
    or boundary-search heuristics that may fail to converge; neither approach eliminates the need to verify
    against a stratified reference estimator.

    '
  preconditions:
  - Binary outcome with known or estimable prevalence (not rare-disease assumption required)
  - Mean model correctly specified (robust variance corrects only the variance, not the mean)
  - Sufficient per-stratum sample size for asymptotic sandwich-variance validity
  failure_modes:
  - Log-binomial Newton-Raphson fails to converge when predicted probabilities approach 0 or 1 (high prevalence
    with interaction terms)
  - Robust variance underestimates true sampling variability in small samples, producing anti-conservative
    confidence intervals
  - If the mean model is misspecified, the sandwich variance does not repair the bias in point estimates
sources:
- id: PMC-521200
  title: 'Alternatives for logistic regression in cross-sectional studies: an empirical comparison of
    models that directly estimate the prevalence ratio'
  url: https://doi.org/10.1186/1471-2288-3-21
solves:
- P-alternatives-for-logistic-regression-in-cross-sectional-
uses:
- delta-method-variance-estimation
breaks_obstacle:
- odds-ratio-to-prevalence-ratio-overestimation
- log-binomial-convergence-boundary-failure
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e8ca41766bc7
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 61.46
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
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
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** When a cross-sectional study reports an odds ratio from logistic regression as if it were a prevalence ratio, the estimate can strongly overestimate the true prevalence ratio, and confounding controlled for the odds ratio is not the same as confounding controlled for the prevalence ratio [s:007][s:008].
- **The Trick:** Fit a generalized linear model with a logarithmic link function and binomial error distribution (log-binomial regression), or equivalently use Cox or Poisson regression with robust (sandwich) variance estimators, both of which directly estimate the prevalence ratio and produce confidence intervals that closely match the Mantel-Haenszel reference [s:004][s:036].
- **Counterfactual:** Had the authors relied on standard logistic regression, they would have reported odds ratios that overestimate the prevalence ratio for common outcomes (prevalences of 31% and 52%), and any confounding adjustment would have been calibrated to the wrong effect measure [s:007][s:008].

## 1. What Was the Problem?

Cross-sectional studies with binary outcomes are extremely common in epidemiology, and logistic regression is the default analytical tool, which means the odds ratio is routinely reported even when the prevalence ratio is the measure of choice [s:005]. A survey of 221 original articles in two major journals found that 110 (50%) were based on cross-sectional designs, and logistic regression was used in 34% of those, meaning a large proportion of studies end up reporting odds ratios rather than prevalence or incidence ratios [s:006]. The core problem is twofold: first, for frequent outcomes the odds ratio can strongly overestimate the prevalence ratio, and authors frequently "forget" what their measure of association is and interpret the odds ratio as a relative risk [s:007]. Second, confounding and interaction depend on the measure of effect, so controlling for confounding on the odds-ratio scale is not equivalent to controlling for it on the prevalence-ratio scale [s:008]. The authors needed a practical comparison of alternative regression models that directly estimate the prevalence ratio, evaluated against a gold-standard Mantel-Haenszel reference across three real datasets with outcome prevalences of 4%, 31%, and 52% [s:003][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Several alternatives to logistic regression had been proposed in the literature—Cox regression with constant time at risk, log-binomial regression, Poisson regression, and the complementary log-log model—but no consensus existed on which was best, and only three prior publications had attempted any comparison [s:009][s:010]. Each alternative carried its own bottleneck. Cox and Poisson regression both assume a Poisson distribution for the response, but cross-sectional prevalence data follow a binomial distribution; this mismatch causes the variance to be overestimated, producing confidence intervals that are too wide, especially as outcome prevalence increases [s:014]. Log-binomial regression, while theoretically ideal, suffers from convergence failures in the Newton-Raphson estimation process when predicted probabilities approach the boundary of [0,1], which happens with continuous covariates, multiple polychotomous covariates, or high outcome prevalence [s:019]. Poisson regression with a scale parameter adjusted by deviance produced confidence intervals approximately 50% narrower than the reference, while adjustment by χ² gave variable performance depending on outcome prevalence [s:003][s:034]. The literature had not yet proposed a strategy that produced both acceptable point and interval estimates across all prevalence levels [s:042].

## 3. What Solution Worked

The authors compared five approaches—unadjusted Cox/Poisson regression, Poisson regression with scale parameter adjusted by deviance or χ², Cox/Poisson regression with robust variance, and log-binomial regression—against Mantel-Haenszel pooled prevalence ratios across six scenarios (three original and three modified datasets) [s:011][s:021]. The two clear winners were Cox or Poisson regression with robust variance and log-binomial regression, which consistently produced confidence intervals with amplitude closest to the Mantel-Haenszel reference [s:036]. In situation 1 (prevalence 4.1%), point estimates from all three models were very close to the MHPR, and confidence intervals differed by less than 5% [s:034]. In situation 2 (prevalence 31.2%), unadjusted Cox/Poisson models strongly overestimated confidence intervals, but robust-variance and log-binomial models remained accurate [s:034]. In situation 3 (prevalence 51.4%, with significant interaction), only the Cox/Poisson models with robust variance presented differences less than 5% for both original and modified data; the log-binomial model failed to converge in the modified situation [s:035]. The overall conclusion is that Cox or Poisson regression with robust variance and log-binomial regression provide correct estimates and are a better alternative than logistic regression for cross-sectional studies with binary outcomes [s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Assign constant risk time to all subjects.** By giving every individual the same follow-up time, the Cox hazard ratio reduces to the cumulative incidence ratio (or prevalence ratio in cross-sectional studies), because the baseline hazard cancels out [s:012][s:014].
2. **Recognize the variance mismatch.** The Cox/Poisson model assumes a Poisson distribution, but cross-sectional data are binomial; the Poisson variance λ grows with the intensity of the process, while the binomial variance p(1−p) is bounded by 0.25, so for common outcomes the Poisson variance overestimates the true variability [s:014].
3. **Apply robust (sandwich) variance estimators.** Lin & Wei's robust variance estimates (similar to Huber's sandwich estimator) correct the overestimated Poisson variance without requiring distributional assumptions, yielding confidence intervals that match the binomial-based reference [s:015][s:017].
4. **Alternatively, fit a log-binomial GLM.** This model uses a logarithmic link function with binomial error distribution, directly estimating the prevalence ratio; the relative risk for a given covariate is e^β [s:018].
5. **Handle convergence issues in log-binomial regression.** When estimates fall on the boundary of the valid parameter space, Newton-Raphson may fail; using the "search" option to find better starting values can resolve this, though convergence problems persist in some situations such as high-prevalence outcomes with interaction terms [s:019][s:035].
6. **Validate against Mantel-Haenszel reference.** The MH pooled prevalence ratio and its confidence interval serve as the gold standard for simple stratified designs, and the regression models are compared to it in terms of both point and interval estimates [s:020][s:034].

## 5. Concrete Walkthrough / Core Equation

Consider a two-stratum stratified analysis where we compute the Mantel-Haenszel pooled prevalence ratio and compare it to the crude prevalence ratio, verifying the algebraic identity for the MH estimator. We use the data from situation 1 (original): stratum 1 (normal birth weight) has 8/171 exposed with underweight and 14/718 unexposed; stratum 2 (low birth weight) has 16/119 exposed and 14/264 unexposed [s:027]. The MH prevalence ratio is a weighted average of stratum-specific risk ratios, where the weight for each stratum is n₁ᵢ·n₀ᵢ / nᵢ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Stratum 1: Normal birth weight [s:027]
a1, b1 = 8, 163   # exposed: underweight, not underweight
c1, d1 = 14, 704  # unexposed: underweight, not underweight
n1 = a1 + b1 + c1 + d1  # 889

# Stratum 2: Low birth weight [s:027]
a2, b2 = 16, 103
c2, d2 = 14, 250
n2 = a2 + b2 + c2 + d2  # 383

# Stratum-specific risk ratios
RR1 = (a1 / (a1 + b1)) / (c1 / (c1 + d1))  # ~2.40
RR2 = (a2 / (a2 + b2)) / (c2 / (c2 + d2))  # ~2.54

# Mantel-Haenszel weights (exposed_total * unexposed_total / n_i)
w1 = (a1 + b1) * (c1 + d1) / n1
w2 = (a2 + b2) * (c2 + d2) / n2

# MH pooled prevalence ratio: weighted average of stratum-specific RRs
MH_PR = (w1 * RR1 + w2 * RR2) / (w1 + w2)

# Verify stratum-specific RRs match reported values [s:027]
assert abs(RR1 - 2.40) < 0.01, f"RR1={RR1:.4f}, expected ~2.40"
assert abs(RR2 - 2.54) < 0.01, f"RR2={RR2:.4f}, expected ~2.54"

# Verify MH weighted-average PR is between the two stratum RRs [s:027]
assert min(RR1, RR2) < MH_PR < max(RR1, RR2), f"MH_PR={MH_PR:.4f} outside stratum range"

# Verify MH_PR is close to the weighted average (not the crude PR of 2.90)
assert MH_PR < 2.90, f"MH_PR={MH_PR:.4f} should be below crude PR=2.90 due to negative confounding"
```

The MH estimator weights each stratum by the harmonic-mean-like quantity n₁·n₀/n, which gives more weight to larger strata, and the pooled ratio is the ratio of the sum of expected-to-observed numerators and denominators [d:toy_check].

## 6. Verification & Where It Breaks

The authors validated their findings by comparing all model estimates against Mantel-Haenszel pooled prevalence ratios across six carefully constructed scenarios spanning outcome prevalences from 4.1% to 54.3% and confounding levels from −14% to +25% [s:025][s:037]. In the low-prevalence scenario (4.1%), all models performed well, with confidence intervals within 5% of the reference, except Poisson regression scaled by deviance, which produced intervals approximately 50% narrower than the reference [s:034]. At moderate prevalence (31.2%), unadjusted Cox/Poisson models strongly overestimated confidence intervals, while robust-variance and log-binomial models remained accurate [s:034]. The critical breakdown occurs at high prevalence with interaction: in situation 3 modified (prevalence 54.3%, confounding 24.6%), the log-binomial model failed to converge entirely, while the robust Poisson model successfully reproduced stratum-specific estimates [s:035]. This convergence failure is a known limitation of log-binomial regression when predicted probabilities approach the boundary of [0,1] [s:019]. The authors also note that Poisson regression with robust variance tends to underestimate true variability in moderately sized samples, while scale-parameter adjustment tends to overestimate it [s:017]. The overall recommendation is to use Cox or Poisson regression with robust variance as the most reliable default, with log-binomial regression as a strong alternative when convergence is achievable [s:004][s:036].
