---
schema_version: '2.1'
id: W2038702827
kind: solved_problem
title: Asymptotic and resampling strategies for assessing and comparing indirect effects
  in multiple mediator models
year: 2008
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: cfd648575c03a3e3fb8e95f60ced73fe8368971a5017e47139a2ddfe2f35d760
one_sentence_insight: In multiple-mediator models, indirect effects are products of
  path coefficients whose sampling distributions are skewed, so valid confidence intervals
  require bootstrapping rather than normal-theory formulas.
the_trick: Resample the data with replacement many times, recompute every product
  a_j·b_j in each resample, and read confidence limits directly off the sorted empirical
  distribution of those products—no closed-form standard error for a product is ever
  needed. Pairwise contrasts between specific indirect effects are bootstrapped the
  same way by recomputing the difference in each resample.
counterfactual: Without bootstrapping, the researcher must derive a multivariate delta-method
  standard error for each product, which assumes normality of the sampling distribution
  and yields misleading confidence intervals in small or moderate samples. Constraining
  mediator residual covariances to zero to simplify the variance formula can introduce
  substantial bias in those standard errors.
enabling_conditions:
- Linear regression or SEM framework where path coefficients a_j and b_j are estimated
  simultaneously
- Continuous mediator and outcome variables so the identity c = c' + Σa_j·b_j holds
- Sufficient sample size to draw meaningful resamples with replacement (e.g., k ≥
  5000 bootstrap draws)
- Ability to re-estimate the full mediation model in each bootstrap resample computationally
problem_structure:
  objects: A predictor X, multiple mediators M_1 through M_J, and an outcome Y, connected
    by path coefficients a_j (X→M_j) and b_j (M_j→Y controlling for X and other mediators).
    Specific indirect effects are the products a_j·b_j; the total indirect effect
    is their sum.
  unknown: Confidence intervals for each specific indirect effect a_j·b_j, the total
    indirect effect Σa_j·b_j, and pairwise contrasts a_j·b_j − a_k·b_k between specific
    indirect effects.
  constraints: Mediators may be correlated with one another; residual covariances
    among mediators may or may not be zero; the sampling distribution of a product
    of two estimated coefficients is generally non-normal and skewed in finite samples.
  objective: Determine whether each specific indirect effect is significantly different
    from zero, whether the total indirect effect is nonzero, and whether any two specific
    indirect effects differ significantly from each other.
  regime: Finite-sample regime typical of behavioral science studies where sample
    sizes are moderate and the normal approximation for products of coefficients is
    unreliable; the method is designed for practical use with observed data rather
    than asymptotic theory.
  invariants: The point estimates of path coefficients a_j and b_j are invariant to
    whether mediator residual covariances are freed or constrained to zero; the bootstrap
    CI is likewise invariant to this choice, unlike normal-theory SEs.
failed_attempts:
- approach: Causal steps strategy (Baron & Kenny, 1986)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The causal steps strategy requires estimating paths via OLS or SEM
    and assessing significance through a sequence of significance tests, which is
    not well suited to multiple mediator models because it cannot cleanly isolate
    which specific mediator carries a unique indirect effect when several mediators
    are present simultaneously.
  span: s:006
- approach: Product-of-coefficients with normal-theory Z-test (ab/SE referenced to
    standard normal)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The sampling distribution of the product ab is normal only in large
    samples; in finite samples the distribution is skewed, so referencing ab/SE to
    a standard normal distribution produces misleading p-values and confidence intervals.
  span: s:007
- approach: Distribution-of-the-product approach (exact distribution of product of
    two normals)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: While this approach acknowledges the skew of the product distribution,
    it requires a complex mathematical derivation of the distribution of the product
    of two normal variables, which becomes intractable when extended to multiple mediators
    and their covariances.
  span: s:007
- approach: Multivariate delta-method SE with mediator residual covariances constrained
    to zero
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Constraining mediator residual covariances to zero simplifies the
    delta-method variance formula but can introduce substantial bias in the standard
    errors of the b paths and therefore in tests of indirect effects, because the
    constraint is often wrong in practice.
  span: s:014
operator_interface:
  requires:
  - A linear or SEM path model where the total effect decomposes additively into direct
    and indirect products (c = c' + Σ a_j b_j)
  - Continuous mediator and outcome variables (or a link function that preserves the
    additive decomposition)
  - Sufficient sample size to permit resampling with replacement (n ≥ ~20 for stable
    bootstrap CIs)
  produces:
  - Point estimates of specific indirect effects (a_j b_j) and total indirect effect
    (Σ a_j b_j)
  - Bootstrap percentile or bias-corrected confidence intervals for each indirect
    effect and for pairwise contrasts
  - A significance verdict (CI excludes zero) for each specific and total indirect
    effect
  conflicts_with:
  - Binary or categorical dependent variables where the additive decomposition c =
    c' + Σ a_j b_j fails
  - Models with very few observations where resampling with replacement is unstable
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a multi-path inference problem—where the target quantity
    is a sum of products of estimated coefficients—into a unified resampling pipeline
    that bypasses analytical variance derivation by empirically reconstructing the
    sampling distribution of each product and its contrasts.

    '
  before_state: 'A path model with one predictor, multiple mediators, and one outcome,
    where the researcher must assess whether each mediator carries a unique indirect
    effect and whether any two such effects differ, but the sampling distribution
    of each product a_j b_j is unknown and skewed in finite samples.

    '
  obstacle: 'The sampling distribution of a product of two estimated coefficients
    is non-normal (skewed) in finite samples, so normal-theory confidence intervals
    are misleading; deriving the exact distribution requires complex multivariate
    delta-method formulas with covariance terms, and constraining mediator residual
    covariances to simplify the formula introduces bias when the constraint is wrong.

    '
  transformation: '(1) Estimate all path coefficients in a single simultaneous model
    to avoid omitted-variable bias. (2) Form each specific indirect effect as a product
    a_j b_j and the total as their sum. (3) Draw k bootstrap resamples with replacement,
    recompute every product in each resample, sort the empirical distribution, and
    read percentile (or bias-corrected) confidence limits directly. (4) Form pairwise
    contrasts as differences of products and bootstrap or delta-test them.

    '
  invariant_exploited: 'The additive decomposition of total effect into direct and
    indirect paths (c = c'' + Σ a_j b_j) in linear models, which allows each indirect
    effect to be isolated as a product of two estimable coefficients; the bootstrap
    exploits the fact that the empirical distribution of a statistic converges to
    its true sampling distribution without requiring a parametric form.

    '
  cost_paid: 'Computational cost of k resamples (typically k = 5,000–10,000), each
    requiring a full re-estimation of the path model; no analytical formula for the
    standard error of a product is needed, but the bootstrap CI is approximate and
    depends on the resample count.

    '
  preconditions:
  - The path model must be linear (or generalized-linear with an additive decomposition)
    so that indirect effects are products of path coefficients.
  - Mediators and outcome must be continuous (or the additive identity must hold under
    the chosen link function).
  - Sample size must be large enough for resampling with replacement to yield a stable
    empirical distribution.
  failure_modes:
  - When the dependent variable is binary, the additive decomposition c = c' + Σ a_j
    b_j fails, invalidating the product-of-coefficients interpretation.
  - When mediators are highly correlated, a pairwise contrast of specific indirect
    effects does not cleanly compare the mediators' overall mediating roles.
  - In very small samples, the bootstrap distribution of a product may still be poorly
    estimated, yielding unreliable CIs.
sources:
- id: W2038702827
  title: Asymptotic and resampling strategies for assessing and comparing indirect
    effects in multiple mediator models
  url: https://doi.org/10.3758/brm.40.3.879
solves:
- P-asymptotic-and-resampling-strategies-for-assessing-and-c
uses:
- bootstrap_resampling
- product_of_path_coefficients
- multivariate_delta_method
- pairwise_contrast_of_products
breaks_obstacle:
- skewed_sampling_distribution_of_product_of_coefficients
- omitted_variable_bias_from_separate_mediator_tests
- complex_se_derivation_for_product_of_normals
depends_on: []
combines_with:
- PMC-4402510
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 58.08
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In a multiple-mediator model the indirect effect through each mediator is the product $a_j b_j$, the total indirect effect is the sum $\sum_j a_j b_j$, and valid inference on any of these products requires bootstrapping rather than normal-theory tests, because the sampling distribution of a product is skewed in finite samples [s:006][s:016].
- **The Trick:** Resample the data with replacement $k$ times, recompute every $a_j b_j$ product in each resample, and read confidence limits directly off the sorted empirical distribution of those products—no formula for the standard error of a product is ever needed [s:015][s:016].
- **Counterfactual:** Without bootstrapping, the researcher must rely on the multivariate delta method to derive an SE for each product, which assumes normality of the sampling distribution and can yield misleading CIs in small samples [s:007][s:013].

## 1. What Was the Problem?
Hypotheses involving mediation—where a predictor $X$ affects an outcome $Y$ indirectly through one or more intervening variables $M$—are common in the behavioral sciences [s:002]. Yet methods for assessing mediation involving *multiple simultaneous* mediators had received little attention in the methodological literature despite a clear need [s:002]. The core challenge is that a researcher who entertains several putative mediators must (1) decide whether the *set* of mediators transmits the effect of $X$ to $Y$, (2) determine which *individual* mediators carry unique indirect effects conditional on the others, and (3) compare the magnitudes of those specific indirect effects against one another [s:009][s:011]. Testing each simple mediation hypothesis in a separate model risks omitted-variable bias, because mediators left out of one model may be correlated with those included in another [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The most commonly used method, the causal steps strategy of Baron and Kenny (1986), requires estimating paths via OLS or SEM and assessing significance through a sequence of tests [s:006]. This strategy is not well suited to multiple mediator models [s:018]. The product-of-coefficients approach computes the ratio $ab / \text{SE}$ and references a standard normal distribution, but the sampling distribution of $ab$ is normal only in large samples [s:007]. The distribution-of-the-product approach acknowledges skew but requires a complex mathematical derivation of the distribution of the product of two normal variables [s:007]. For multiple mediators, the delta-method SE for the total indirect effect involves a long variance formula (Equation 1) with covariance terms among the $a$ paths [s:012][s:s:013]. Constraining mediator residual covariances to zero simplifies the formula but can introduce substantial bias in SEs if the constraint is wrong [s:014].

## 3. What Solution Worked
The authors propose three complementary approaches for multiple mediator models [s:004]. First, the **product-of-coefficients** method with a multivariate delta-method SE for the total indirect effect $\sum_j a_j b_j$ and for each specific indirect effect $a_j b_j$ [s:012]. Second, **bootstrapping**: draw $k$ resamples with replacement, recompute every $a_j b_j$ product, sort the resulting values, and read percentile (or bias-corrected) confidence limits directly from the sorted distribution [s:015]. Third, **pairwise contrasts** of specific indirect effects, computed as differences such as $a_1 b_1 - a_2 b_2$, tested either with a delta-method SE or by bootstrapping the contrast itself [s:017][s:018]. The authors provide SAS, SPSS, Mplus, and LISREL macros so practitioners can apply all three without deriving formulas by hand [s:002][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Estimate the $a$ and $b$ paths.** Regress each mediator $M_j$ on $X$ to obtain $a_j$, then regress $Y$ on $X$ and all $M_j$ simultaneously to obtain $b_j$ and the direct effect $c'$ [s:006][s:011].
2. **Compute specific indirect effects.** Each specific indirect effect is the product $a_j b_j$; the total indirect effect is $\sum_j a_j b_j$ [s:006][s:012].
3. **Delta-method SE (normal theory).** Apply the multivariate delta method to obtain $\text{var}[\sum a_j b_j]$, which includes covariance terms among the $a$ paths when mediator residuals are free to covary [s:012][s:013].
4. **Bootstrap.** Draw $k$ resamples (e.g., $k = 5{,}000$), recompute $a_j^* b_j^*$ in each, sort, and extract the $\alpha/2$ and $1 - \alpha/2$ percentiles as the CI bounds [s:015].
5. **Contrasts.** For any pair of mediators, form the contrast $\psi = a_1 b_1 - a_2 b_2$, compute its delta-method variance (Equation 5) or bootstrap the contrast directly [s:017][s:018].
6. **Interpret.** A CI that excludes zero supports a nonzero indirect effect; a CI for a contrast that excludes zero indicates the two specific indirect effects differ significantly [s:027][s:028].

## 5. Concrete Walkthrough / Core Equation
Consider a toy three-mediator model with $X$, mediators $M_1, M_2, M_3$, and outcome $Y$ [d:toy_check]. Suppose the estimated path coefficients are $a_1 = 0.5,\; b_1 = 0.4$, $a_2 = 0.3,\; b_2 = 0.6$, $a_3 = 0.2,\; b_3 = 0.1$ [d:toy_check]. The specific indirect effects are $a_1 b_1 = 0.20$, $a_2 b_2 = 0.18$, $a_3 b_3 = 0.02$, and the total indirect effect is $0.20 + 0.18 + 0.02 = 0.40$ [d:toy_check]. The contrast between mediators 1 and 2 is $0.20 - 0.18 = 0.02$ [d:toy_check]. We verify these arithmetic relations deterministically:

```python
# [d:toy_check]
import numpy as np

# Path coefficients for a three-mediator toy model
a = np.array([0.5, 0.3, 0.2])
b = np.array([0.4, 0.6, 0.1])

# Specific indirect effects
specific = a * b  # [0.20, 0.18, 0.02]

# Total indirect effect
total = specific.sum()  # 0.40

# Pairwise contrast between mediator 1 and mediator 2
contrast_12 = specific[0] - specific[1]  # 0.02

# Verify core relations
assert np.isclose(specific[0], 0.20), f"Expected 0.20, got {specific[0]}"
assert np.isclose(specific[1], 0.18), f"Expected 0.18, got {specific[1]}"
assert np.isclose(specific[2], 0.02), f"Expected 0.02, got {specific[2]}"
assert np.isclose(total, 0.40), f"Expected 0.40, got {total}"
assert np.isclose(contrast_12, 0.02), f"Expected 0.02, got {contrast_12}"
print("All assertions passed.")
```

## 6. Verification & Where It Breaks
The bootstrap CI does not depend on whether mediator residual covariances are freed or constrained to zero, because point estimates of path coefficients are unaffected by that choice [s:016]. In contrast, normal-theory SEs *do* depend on this choice: constraining residual covariances to zero when they are nonzero introduces substantial bias in SEs of the $b$ paths and therefore in tests of indirect effects [s:014]. The identity $c = c' + ab$ holds in regression and SEM with continuous $M$ and $Y$, but fails when one or more dependent variables are binary, requiring logistic or probit regression instead [s:006]. Contrasts compare *specific* indirect effects, not the overall mediating ability of each mediator; when mediators are correlated, a contrast does not cleanly compare the mediators themselves [s:021][s:029]. The authors recommend bootstrapping over normal-theory methods because the sampling distribution of a product is skewed, especially in small samples [s:016][s:028].
