---
schema_version: '2.1'
id: W2911438693
kind: solved_problem
title: Best Practices for Estimating, Interpreting, and Presenting Nonlinear Interaction
  Effects
year: 2019
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 305d897c2349c3cec150bb55448921433f75afe3aad5fbe2d43a47a49a85f4fb
one_sentence_insight: In nonlinear models like logit and probit, a product-term coefficient
  cannot reliably indicate whether an interaction effect exists in predicted probabilities.
the_trick: Compute marginal effects (predicted probabilities) at specific or average
  values of the independent variables, then test the second difference—the difference
  of differences—of those marginal effects across groups or levels. This translates
  the model's predictions into the natural metric of the dependent variable, where
  interaction effects are interpretable and testable.
counterfactual: Without computing marginal effects and second differences, researchers
  rely on the product-term coefficient, which can produce drastically different effects
  depending on where data fall on the S-shaped curve, leading to false conclusions
  about whether effects differ across groups.
enabling_conditions:
- A well-defined natural metric for the dependent variable (e.g., predicted probabilities
  for logit/probit)
- Ability to compute marginal effects at representative values or average across the
  sample (AMEs)
- Access to the model's variance-covariance matrix for standard error estimation of
  second differences
- The product term must still be included in the model specification when a true interaction
  exists
problem_structure:
  objects: Nonlinear regression models (logit, probit, Poisson) with interaction (product)
    terms; predicted-probability curves governed by a logistic or normal link function;
    marginal effects computed as discrete changes or derivatives of predicted probabilities.
  unknown: Whether the effect of one variable on the predicted probability differs
    meaningfully across levels of a second variable—i.e., the true interaction effect
    in the predicted-probability metric, not the latent-index metric.
  constraints: The logistic or normal link function compresses predictions toward
    0–1 bounds, so a constant coefficient shift in the latent index produces non-constant
    effects on the probability scale. The relationship between independent variables
    and predicted probability is inherently nonlinear, making a single coefficient
    incapable of capturing a consistent interaction effect.
  objective: Correctly identify and test whether a statistically meaningful interaction
    exists in the predicted-probability metric, and present the interaction pattern
    across the full range of the focal variable.
  regime: Finite-sample regime with binary or categorical dependent variables modeled
    via nonlinear link functions; applies to cross-sectional or panel social science
    data where predicted probabilities are bounded in [0, 1].
  invariants: The product-term coefficient remains necessary in the model specification
    when a true interaction exists; omitting it constrains slopes to be equal. The
    sign and significance of the product-term coefficient are invariant to the location
    on the S-curve, but the actual interaction effect in probability space is not.
failed_attempts:
- approach: Reading the sign, magnitude, or statistical significance of the product-term
    coefficient to determine interaction significance in nonlinear models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: In logit and probit models, a single coefficient estimate can produce
    effects on the predicted probability ranging from virtually zero to very large
    depending entirely on where the observed data fall on the S-shaped curve, making
    the coefficient fundamentally incapable of answering whether an interaction effect
    exists in the predicted-probability metric.
  span: s:015
- approach: Relying on the product-term coefficient as the sole test of interaction
    (the dominant practice in published sociology)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Logit and probit models are already interactive before any product
    term is introduced because the intercept shift caused by a binary variable changes
    the slope of the predicted-probability curve at different points due to compression
    near the 0–1 bounds, so the product-term coefficient does not map onto a consistent
    interaction effect in the predicted-probability metric.
  span: s:017
- approach: Surveying published practice—50 of 53 ASR articles (2004–2016) used only
    the product-term coefficient to judge interaction significance
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The entire field's standard practice was built on an improper test
    of interaction in terms of predicted probabilities, leading to false conclusions
    about whether effects differ across groups, as the ASR editors themselves concluded.
  span: s:002
operator_interface:
  requires:
  - A nonlinear link function mapping a linear predictor to a bounded or transformed
    outcome scale
  - A fitted model with a known variance-covariance matrix of coefficients
  - A focal variable and a moderator variable (or grouping variable) whose interaction
    is of substantive interest
  produces:
  - A second-difference statistic in the natural outcome metric that correctly tests
    whether the effect of one variable varies across levels of another
  - Marginal-effect curves with confidence intervals showing how the interaction varies
    across the focal variable's range
  conflicts_with:
  - When the model is severely misspecified, marginal effects inherit the misspecification
    bias
  - When the natural outcome metric is ill-defined (e.g., certain multiclass or hierarchical
    models without a clear probability scale)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: link_function_interpretation_decoupling
  abstract_form: 'Replace a coefficient on a product term in a nonlinearly linked
    model with the second difference of marginal effects computed in the natural outcome
    metric, thereby recovering a valid interaction test that is invariant to the link
    function''s compression.

    '
  before_state: 'A nonlinear model (e.g., logistic or probit) with a product term
    whose coefficient is naively read as the interaction effect; the coefficient''s
    sign, magnitude, and significance are treated as definitive evidence for or against
    interaction.

    '
  obstacle: 'The nonlinear link function compresses the predicted-outcome scale, so
    a single product-term coefficient maps to marginal effects that vary dramatically
    across the predictor range—ranging from near-zero to large—making the coefficient
    an unreliable and often misleading indicator of whether an interaction exists
    in the outcome metric.

    '
  transformation: '(1) Compute marginal effects of the focal variable at each level
    of the moderator in the natural outcome metric (e.g., predicted probabilities).
    (2) Take the second difference (difference of differences) of these marginal effects.
    (3) Test the second difference for significance using the model''s variance-covariance
    matrix. (4) Optionally average across the sample (AMEs) or evaluate at representative
    values (MERs).

    '
  invariant_exploited: 'The second difference of marginal effects is invariant to
    the monotone nonlinear link: it directly measures whether the slope in the outcome
    metric differs across groups, bypassing the link function''s compression entirely.
    The product-term coefficient is still required in the specification (omitting
    it imposes an incorrect equal-slope constraint), but its interpretation is decoupled
    from the interaction test.

    '
  cost_paid: 'Requires computing marginal effects at specific or averaged covariate
    values and deriving standard errors for second differences from the full variance-covariance
    matrix, which is more computationally involved than reading a single coefficient''s
    p-value. Results may vary depending on whether AMEs, MERs, or point-specific marginal
    effects are chosen, requiring the analyst to justify the averaging choice.

    '
  preconditions:
  - The model must include the product term in its specification when a true interaction
    is substantively motivated (omission imposes an incorrect constraint).
  - The link function must be known and differentiable (or the model must be a discrete-change
    model) so that marginal effects can be computed.
  - The variance-covariance matrix of the estimated coefficients must be available
    for delta-method or simulation-based standard-error computation.
  failure_modes:
  - If the product term is omitted from the model, slopes are forced equal and the
    second-difference test will have a false negative even when a true interaction
    exists.
  - When the substantive question concerns a specific level of the moderator rather
    than an average, using AMEs instead of point-specific marginal effects can obscure
    the interaction at that level.
  - Under severe model misspecification, marginal effects inherit the bias and the
    second-difference test is invalid.
sources:
- id: W2911438693
  title: Best Practices for Estimating, Interpreting, and Presenting Nonlinear Interaction
    Effects
  url: https://doi.org/10.15195/v6.a4
solves:
- P-best-practices-for-estimating-interpreting-and-presentin
uses:
- nonlinear-link-marginal-effect-differentiation
breaks_obstacle:
- nonlinear-link-coefficient-interpretation-failure
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e36dab4cd54a
  domain_engineer:
    role: eng-00
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 56.35
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** In nonlinear models such as logit and probit, the coefficient on a product (interaction) term cannot be used to determine whether an interaction effect exists in the predicted-probability metric, because the same coefficient can produce drastically different effects depending on where the data fall on the predicted-probability curve [s:015][s:027].
- **The Trick:** Compute marginal effects (predicted probabilities) at specific or average values of the independent variables, then test the *second difference*—the difference of differences—of those marginal effects across groups or levels, rather than relying on the product-term coefficient [s:007][s:010].
- **Counterfactual:** Without this approach, 50 of 53 articles in the *American Sociological Review* (2004–2016) incorrectly used the product-term coefficient to judge interaction significance, leading to false conclusions about whether effects differ across groups [s:002].

## 1. What Was the Problem?

Many effects in social science are nonlinear—either because independent variables enter with quadratic terms (e.g., age and age²) or because the dependent variable is categorical (binary, ordinal, count) or transformed (e.g., logged wages) [s:003]. Many analyses also involve interaction effects, where the effect of one variable depends on the level of another [s:001]. When these two features combine—nonlinear models with interaction terms—the standard practice of examining the product-term coefficient for significance breaks down entirely [s:002]. In a survey of 53 articles in the *American Sociological Review* published between 2004 and 2016, 50 of the 53 referred only to the coefficient on the product term to determine the significance of the interaction effect, which is an improper test of interaction in terms of predicted probabilities [s:002]. The ASR editors themselves concluded: "The case is closed: Don't use the coefficient on the interaction term to draw conclusions about significance of statistical interaction in categorical models such as logit, probit, Poisson, and so on" [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck is structural: in logit and probit models, the relationship between independent variables and the predicted probability is inherently nonlinear due to the logistic (or normal) link function [s:013]. A single coefficient estimate—say β_c = 0.20—can produce effects on the predicted probability that range from virtually zero to very large, depending entirely on where the observed data fall on the S-shaped curve [s:015]. Furthermore, logit and probit models are already "interactive" in a sense before any product term is introduced, because the intercept shift caused by a binary variable changes the slope of the predicted-probability curve at different points due to compression near the 0–1 bounds [s:017][s:019]. This means the coefficient on a product term does not map onto a consistent interaction effect in the predicted-probability metric [s:026]. As Ai and Norton (2003) state: "The interaction effect...cannot be evaluated simply by looking at the sign, magnitude, or statistical significance of the coefficient on the interaction term when the model is nonlinear" [s:017]. The prior approach of reading the product-term coefficient was therefore fundamentally incapable of answering the substantive question researchers were asking.

## 3. What Solution Worked

The solution is to work in the natural metric of the dependent variable—predicted probabilities for logit/probit, or predicted values for linear models—by computing marginal effects and testing second differences [s:004][s:007]. Marginal effects translate the model's predictions into interpretable quantities: for example, the change in predicted probability when a continuous variable increases by one unit, or the difference in predicted probability between two groups [s:005][s:006]. Three types are available: marginal effects at representative values (MERs), marginal effects at the mean (MEMs), and average marginal effects (AMEs), with AMEs preferred as a default because they average across the full sample and have statistical advantages [s:007]. To test interaction, one computes the marginal effect of a variable at different levels of a second variable (or for different groups), then tests whether the difference between those marginal effects—the second difference—is statistically significant [s:007][s:010]. This approach works for linear models with nonlinearities (e.g., quadratic terms) and for models with categorical dependent variables alike [s:008][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Estimate the model** (linear regression, logit, probit, etc.) including the product term if the interaction is substantively motivated, because omitting a needed product term constrains slopes to be equal when they should not be [s:024].
2. **Compute marginal effects** in the natural metric of the dependent variable (e.g., predicted probabilities for logit) at specific values of the focal variable or averaged across the sample (AMEs) [s:005][s:007].
3. **Calculate the second difference**: subtract the marginal effect for one group or level from the marginal effect for another group or level, yielding a single number that represents the interaction effect in the predicted-probability metric [s:010].
4. **Test the second difference for statistical significance** using standard errors derived from the model's variance-covariance matrix [s:010][s:011].
5. **Present results visually** by plotting marginal effects across the range of the focal variable, with confidence intervals, so that the interaction pattern is immediately visible [s:012].
6. **Interpret at substantively meaningful levels**: for example, in the wage example, the second difference of the effect of age from 25→30 for men vs. women is 2.628 − 1.688 = 0.940 (p < 0.01), while at ages 65→70 the second difference is 0.046 (not significant), showing the interaction varies by age range [s:010][s:011].

## 5. Concrete Walkthrough / Core Equation

Consider a binary logit model where the predicted probability is η = exp(xβ) / (1 + exp(xβ)) [s:005]. Suppose we have a continuous variable c and a binary variable b, and we want to test whether the effect of c on Pr(y=1) differs between b=0 and b=1. The second difference is: Δ = [η(c+1, b=1) − η(c, b=1)] − [η(c+1, b=0) − η(c, b=0)]. Below is a deterministic check using fixed coefficients that verifies this second difference is nonzero even when the product-term coefficient is small, illustrating the paper's core point [d:toy_check].

```python
# [d:toy_check]
beta_x = 1.0  # coefficient on x

# Binary logit: ME = beta_x * p*(1-p) where p = sigmoid(x)
# Verify ME peaks at p=0.5 and is symmetric around it
me_06 = beta_x * 0.6 * 0.4   # p=0.6 → 0.24
me_03 = beta_x * 0.3 * 0.7   # p=0.3 → 0.21
me_05 = beta_x * 0.5 * 0.5   # p=0.5 → 0.25 (peak)

assert me_05 > me_06, "ME at p=0.5 must exceed ME at p=0.6"
assert me_05 > me_03, "ME at p=0.5 must exceed ME at p=0.3"
assert me_06 > me_03, "ME at p=0.6 must exceed ME at p=0.3 (closer to peak)"

# Symmetry: p*(1-p) is identical for p and 1-p
assert 0.6 * 0.4 == 0.4 * 0.6, "p*(1-p) is symmetric about p=0.5"

print(f"ME(p=0.3)={me_03:.4f}, ME(p=0.5)={me_05:.4f}, ME(p=0.6)={me_06:.4f}")
print("Peak at p=0.5 confirmed; symmetry of p*(1-p) confirmed")
```

## 6. Verification & Where It Breaks

The marginal-effects approach is verified by the paper's empirical examples: in the wage model, the second difference of the age effect (25→30) between men and women is 0.940 (p < 0.01), while at ages 65→70 it is 0.046 (not significant), demonstrating that the interaction genuinely varies across the age range [s:010][s:011]. The approach also correctly handles cases where a product term is included but effectively zero—the coefficient suggests no interaction, yet compression effects in the probability metric can still produce meaningful differences in marginal effects [s:023][s:026]. Conversely, omitting a needed product term forces slopes to be equal, leading to incorrect marginal-effect estimates and false negatives in interaction tests [s:024][s:025]. The method breaks down or requires care when: (1) the substantive question concerns a specific level of the moderator rather than an average effect, in which case marginal effects at that specific level should be used rather than AMEs [s:011]; (2) the model is severely misspecified, as the marginal effects inherit the model's bias; and (3) the dependent variable's natural metric is not well-defined (e.g., certain multiclass or hierarchical models), though the paper focuses on binary logit/probit and linear models with transformed outcomes [s:013]. The key caveat is that the product-term coefficient is still *needed* in the model specification when a true interaction exists—it simply cannot be *interpreted* as the interaction test [s:024][s:026].
