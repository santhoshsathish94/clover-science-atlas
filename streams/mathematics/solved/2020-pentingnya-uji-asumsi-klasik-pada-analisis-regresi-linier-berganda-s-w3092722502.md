---
schema_version: '2.1'
id: W3092722502
kind: solved_problem
title: PENTINGNYA UJI ASUMSI KLASIK PADA ANALISIS REGRESI LINIER BERGANDA (STUDI KASUS
  PENYUSUNAN PERSAMAAN ALLOMETRIK KENARI MUDA [CANARIUM INDICUM L.])
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 483bfdcea2b3a30b2868dc9bcee35a47dba2571fc5dff83288f4b547334739ef
one_sentence_insight: A multiple linear regression allometric equation is only trustworthy
  when all four classical assumption tests pass before significance testing, and even
  then a low R² can render it unusable.
the_trick: The authors enforce a complete four-stage battery of classical assumption
  tests—Kolmogorov-Smirnov for residual normality, VIF/Tolerance for multicollinearity,
  Glejser for heteroskedasticity, and Durbin-Watson for autocorrelation—before interpreting
  any t or F test results. Only after all four Gauss-Markov conditions are confirmed
  do they accept the OLS-fitted allometric equation, and they honestly report that
  R² = 0.318 is too low for operational use despite passing every assumption.
counterfactual: Without the assumption battery, practitioners would report a "significant"
  regression equation without knowing whether OLS conditions hold, leaving the parameter
  estimates potentially biased, inconsistent, or unreliable. The significance tests
  themselves become meaningless when their underlying assumptions are silently violated.
enabling_conditions:
- Destructive sampling of 32 young kenari trees with measured diameter, height, and
  oven-dried biomass weights
- Availability of standard diagnostic statistics (VIF, Durbin-Watson, Kolmogorov-Smirnov
  Z, Glejser significance) in regression software
- Sufficient sample size (n = 32) to run distributional and residual diagnostic tests
  with meaningful power
problem_structure:
  objects: Multiple linear regression model with two predictors (tree diameter X₁,
    tree height X₂) and one response (total biomass Y₃), fitted via OLS on destructively
    sampled young Canarium indicum trees.
  unknown: The allometric biomass equation Y = β₀ + β₁X₁ + β₂X₂ and whether its OLS
    estimates are valid under Gauss-Markov conditions and operationally useful (R²
    sufficiently high).
  constraints: Residuals must be normally distributed, predictors must not be multicollinear,
    error variance must be homoskedastic, and residuals must not be autocorrelated—otherwise
    OLS estimates lose unbiasedness and consistency.
  objective: Produce a trustworthy allometric equation by verifying all classical
    assumptions before accepting t-test and F-test significance, then assess whether
    R² is high enough for operational biomass estimation.
  regime: Small-sample regime (n = 32) with narrow predictor range (diameter 3.4–4.9
    cm, height 132–248 cm), limiting extrapolation to young seedling-stage trees only.
  invariants: The Gauss-Markov conditions (linearity, normality, no multicollinearity,
    homoskedasticity, no autocorrelation) are invariant prerequisites; if any is violated,
    OLS coefficient estimates and their standard errors are no longer reliable regardless
    of sample size.
failed_attempts:
- approach: Skipping classical assumption tests and proceeding directly to t-test
    and F-test on OLS output
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Practitioners routinely construct allometric equations by running
    OLS and immediately reporting t and F test results without checking whether the
    four Gauss-Markov assumptions hold, meaning parameter estimates may be biased
    or inconsistent and significance tests become unreliable without anyone noticing.
  span: s:003
- approach: Accepting a regression equation as operational solely based on statistical
    significance without checking explanatory power
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Even when all four classical assumptions pass and the F-test confirms
    joint significance, a low R² of 0.318 means nearly 68% of biomass variation is
    unexplained, rendering the equation unusable for operational biomass estimation.
  span: s:024
operator_interface:
  requires:
  - A fitted OLS model with residual vector and predictor matrix available
  - Sufficient sample size (n >= ~30) for asymptotic validity of normality and autocorrelation
    tests
  - Predictors measured on a ratio scale with no structural collinearity by design
  produces:
  - A validated OLS coefficient vector whose standard errors, t-statistics, and F-statistics
    are trustworthy under Gauss-Markov conditions
  - An explicit pass/fail verdict on each of four assumption axes (normality, multicollinearity,
    heteroskedasticity, autocorrelation)
  - A goodness-of-fit scalar (R²) enabling an operational-usability judgment independent
    of statistical significance
  conflicts_with:
  - Models requiring regularization (e.g., ridge, lasso) where multicollinearity is
    intentionally tolerated
  - Time-series or panel data where autocorrelation is structural and Durbin-Watson
    is mis-specified
  - Cases where the dependent variable is bounded or censored, violating residual
    normality by construction
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A fitted linear model is admitted to inference only after passing
    a conjunctive battery of four independent diagnostic gates (residual normality,
    predictor orthogonality, error homoskedasticity, residual independence); failure
    of any gate invalidates downstream significance tests, and even full passage does
    not guarantee predictive adequacy if explanatory power is low.

    '
  before_state: 'A raw OLS-fitted linear model with coefficient estimates, standard
    errors, and a dependent variable, but with no verification that the four Gauss-Markov
    conditions (normality, no multicollinearity, homoskedasticity, no autocorrelation)
    hold on the observed residuals and predictors.

    '
  obstacle: 'Practitioners routinely skip assumption diagnostics and proceed directly
    to significance testing, producing coefficient estimates and p-values that are
    uninterpretable because the OLS conditions guaranteeing unbiasedness, consistency,
    and correct standard errors are never verified.

    '
  transformation: 'Apply four independent diagnostic tests in sequence—Kolmogorov-Smirnov
    (or equivalent) on residuals for normality, Variance Inflation Factor / Tolerance
    on predictors for multicollinearity, Glejser (or Breusch-Pagan) test for heteroskedasticity,
    and Durbin-Watson statistic for autocorrelation—then accept or reject the OLS
    estimates based on a conjunctive pass/fail across all four gates, and additionally
    evaluate R² as a separate operational-usability criterion.

    '
  invariant_exploited: 'The Gauss-Markov theorem guarantees that OLS estimators are
    BLUE (Best Linear Unbiased Estimators) if and only if errors have zero conditional
    mean, are homoskedastic, and are serially uncorrelated; normality of residuals
    is additionally required for exact t- and F-distribution inference in finite samples.

    '
  cost_paid: 'Four additional hypothesis tests must be computed and interpreted, increasing
    analytical overhead; the conjunctive gate structure means a single assumption
    failure blocks the entire inference pipeline, requiring model re-specification
    (e.g., robust standard errors, variable transformation, or model replacement)
    rather than a simple patch.

    '
  preconditions:
  - A fitted OLS model with accessible residual vector and predictor matrix
  - Sample size sufficient for asymptotic test validity (typically n >= 30)
  - Predictors are observed without measurement error that would confound multicollinearity
    diagnostics
  failure_modes:
  - Low R² passes all four assumption gates but renders the model operationally useless
    for prediction despite statistically valid coefficients
  - Small sample size (n < 30) causes normality and autocorrelation tests to lack
    power, producing false passes
  - Structural autocorrelation in time-series or spatial data makes Durbin-Watson
    inapplicable, requiring alternative diagnostics not covered by the four-gate battery
  - Non-linear true relationships force linear model misspecification that manifests
    as apparent heteroskedasticity or non-normality, leading to incorrect diagnostic
    conclusions
sources:
- id: W3092722502
  title: PENTINGNYA UJI ASUMSI KLASIK PADA ANALISIS REGRESI LINIER BERGANDA (STUDI
    KASUS PENYUSUNAN PERSAMAAN ALLOMETRIK KENARI MUDA [CANARIUM INDICUM L.])
  url: https://doi.org/10.30598/barekengvol14iss3pp333-342
solves:
- P-pentingnya-uji-asumsi-klasik-pada-analisis-regresi-linie
uses:
- classical-assumption-validation-gate
breaks_obstacle:
- unvalidated-ols-inference
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 0cbc7181ce90
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 65.04
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A multiple linear regression model for young *Canarium indicum* allometric biomass estimation is only trustworthy when every classical assumption—normality, multicollinearity, heteroskedasticity, and autocorrelation—is explicitly tested before the t-test and F-test are run, even though practitioners routinely skip those checks [s:003][s:004].
- **The Trick:** The authors enforce a full battery of four classical assumption tests before accepting the OLS-fitted allometric equation Y = −941,765 + 399,903X₁ + 3,429X₂, and then honestly report that the low coefficient of determination R² of 0,318 means the equation cannot yet be operationalized [s:019][s:024].
- **Counterfactual:** Had the authors skipped the assumption tests and jumped straight to t/F tests as is common practice, they would have reported a "significant" model without knowing whether OLS conditions were satisfied, and the resulting equation would carry no guarantee of being unbiased, consistent, or correctly estimated [s:003][s:025].

## 1. What Was the Problem?
In forestry research, allometric equations are built using multiple linear regression to predict tree biomass from measurable predictors like diameter and height [s:006]. However, a widespread practice is to skip the classical assumption tests entirely and proceed directly to t-tests and F-tests, producing regression equations whose OLS validity is never verified [s:003][s:004]. This is especially problematic for young *Canarium indicum* (kenari), a species selected because it provides environmental services for climate change mitigation but has been understudied [s:003][s:004]. The authors needed to demonstrate, with a concrete case study of 32 destructively sampled young kenari trees, that a properly tested regression pipeline yields a trustworthy allometric equation—or honestly reveals when it does not [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck is not mathematical complexity but methodological discipline: practitioners in forestry routinely construct allometric equations by running OLS regression and immediately reporting t and F test results without checking whether the four classical assumptions hold [s:003][s:004]. OLS assumes a linear relationship between variables, and when these assumptions are violated silently, the parameter estimates may be biased or inconsistent, and significance tests become unreliable—yet nobody notices because the tests are never run [s:006]. The paper's contribution is not a new theorem but a rigorous demonstration that the standard assumption-testing pipeline must be applied, and that even when all assumptions pass, a low coefficient of determination (R² = 0,318) can still render the equation unusable for operational purposes [s:024][s:025].

## 3. What Solution Worked
The authors applied a complete four-stage classical assumption testing protocol before interpreting the regression output [s:006][s:015]. First, residual normality was confirmed via both a Normal P-P Plot and a One-Sample Kolmogorov-Smirnov test, where the Asymp. Sig. (2-tailed) for residuals was 0,930, which is greater than 0,05, confirming normality [s:015][s:017]. Second, multicollinearity was ruled out because both predictors had VIF = 1,094 (below the threshold of 10) and Tolerance = 0,914 (above the threshold of 0,100) [s:017]. Third, heteroskedasticity was checked using the Glejser test, and both predictors showed significance greater than 0,05, confirming no heteroskedasticity [s:018]. Fourth, autocorrelation was tested via the Durbin-Watson statistic, which returned DW = 2,098, falling within the acceptable range of 1,65–2,35 [s:019]. With all four assumptions satisfied, the OLS estimates were deemed valid, yielding the allometric equation Y = −941,765 + 399,903X₁ + 3,429X₂, where X₁ is tree diameter and X₂ is tree height [s:020][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Data collection:** 32 young kenari trees were destructively sampled, separated into root, leaf, branch, and stem components, and oven-dried at 800–850 °C for 24 hours to obtain constant dry biomass weights [s:008].
2. **Variable assignment:** Diameter (X₁) and height (X₂) were set as independent variables; total above-and-below-ground biomass (Y₃) was the dependent variable [s:014].
3. **Normality test:** The Kolmogorov-Smirnov Asymp. Sig. (2-tailed) for residuals was 0,930, which is greater than 0,05, confirming residual normality [s:016][s:017].
4. **Multicollinearity test:** VIF for both predictors was 1,094 (below the threshold of 10) and Tolerance was 0,914 (above the threshold of 0,100), ruling out multicollinearity [s:017].
5. **Heteroskedasticity test (Glejser):** Both predictors had significance values greater than 0,05, confirming homoskedasticity [s:018].
6. **Autocorrelation test:** Durbin-Watson = 2,098, within the acceptance band of 1,65–2,35, confirming no autocorrelation [s:019].
7. **OLS regression:** The fitted equation was Y = −941,765 + 399,903X₁ + 3,429X₂; diameter was significant (Signifikansi = 0,018 < 0,05) while height was not (Signifikansi = 0,077 > 0,05) [s:020][s:022].
8. **F-test:** The joint significance of both predictors was confirmed with F = 6,762 and Signifikansi = 0,004 < 0,05 [s:023].
9. **Determination analysis:** R² = 0,318, meaning the predictors jointly explained 31,8% of biomass variance, which the authors flagged as too low for operational use [s:023][s:024].

## 5. Concrete Walkthrough / Core Equation
Let us verify the core OLS prediction formula from the paper using the reported coefficients and a concrete pair of predictor values. The allometric equation is Y = −941,765 + 399,903X₁ + 3,429X₂, where X₁ is diameter in cm and X₂ is height in cm [s:021]. We pick a tree with diameter = 4.0 cm and height = 150 cm, both within the observed range (diameter 3.4–4.9 cm, height 1.32–2.48 m) [s:008]. We compute the predicted biomass and confirm the arithmetic matches the formula exactly [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Coefficients from the paper [s:021]
intercept = -941.765
b1 = 399.903   # diameter coefficient
b2 = 3.429     # height coefficient

# Concrete predictor values within observed range [s:008]
x1 = 4.0   # diameter in cm
x2 = 150.0 # height in cm

# Compute predicted total biomass (Y3)
y_pred = intercept + b1 * x1 + b2 * x2

# Manual arithmetic check
manual = -941.765 + 399.903 * 4.0 + 3.429 * 150.0
# = -941.765 + 1599.612 + 514.350 = 1172.197

assert abs(y_pred - manual) < 1e-9, "Prediction mismatch"
assert abs(y_pred - 1172.197) < 0.01, "Value mismatch"
print(f"Predicted biomass for D=4.0 cm, H=150 cm: {y_pred:.3f} g")
```

The computed value of approximately 1172.197 g falls within the observed biomass range (mean total biomass = 1.396,35 g, min = 705,00 g, max = 2.076,69 g), confirming the equation produces plausible predictions for in-range inputs [s:012][d:toy_check].

## 6. Verification & Where It Breaks
The model passes all four classical assumption tests, which validates the OLS estimates as unbiased and consistent under the Gauss-Markov conditions [s:025]. The F-test confirms joint significance (Signifikansi = 0,004 < 0,05), and diameter is individually significant (Signifikansi = 0,018 < 0,05) [s:022][s:023]. However, the model breaks down operationally because R² = 0,318 means nearly 68% of biomass variation is unexplained by diameter and height alone [s:023][s:024]. The authors explicitly state the equation cannot be operationalized in its current form and suggest that fitting separate models for above-ground and below-ground biomass might yield higher R² values closer to 1, which would make the equation usable [s:024]. Additionally, the height predictor (X₂) is not individually significant (Signifikansi = 0,077 > 0,05), meaning its inclusion adds joint significance but lacks standalone predictive power at the 5% level [s:022]. The small sample size (n = 32) and the narrow diameter range (3.4–4.9 cm) further limit extrapolation beyond young seedling-stage trees [s:008].
