---
schema_version: '2.1'
id: W2059215693
kind: solved_problem
title: Is the Phillips Curve Alive and Well after All? Inflation Expectations and
  the Missing Disinflation
year: 2015
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 663965551d42e0bc9ee284751563b90e0fcf7e7c59f088c6eb20d206a2e4e72e
one_sentence_insight: The missing disinflation of the Great Recession vanishes when
  household inflation expectations replace professional forecasters as the proxy for
  firms' expectations in the Phillips curve.
the_trick: Replace professional forecasters (SPF) with household forecasts from the
  Michigan Survey of Consumers as the proxy for firms' inflation expectations in the
  expectations-augmented Phillips curve. Household expectations rose sharply in 2009–2011
  because they tracked oil price increases with a correlation of 0.74, fully accounting
  for why inflation stayed elevated despite severe unemployment.
counterfactual: Without the household expectations proxy, the standard Phillips curve
  using SPF forecasts predicts significant deflation during 2009–2011, leaving the
  missing disinflation unexplained by any conventional mechanism. The puzzle persists
  as an apparent breakdown of the core macroeconomic relationship between slack and
  inflation.
enabling_conditions:
- Small and medium firms lack professional forecasters and form expectations similar
  to households
- Household inflation forecasts tracked oil prices with correlation 0.74 (2000–2013)
  while SPF forecasts had correlation −0.12 with oil prices
- No direct survey of firm inflation expectations exists, making proxy choice critical
- The oil price rise was driven by rapid recoveries in developing economies like China,
  creating a common global factor
problem_structure:
  objects: Expectations-augmented Phillips curve π_t − E_t π_{t+1} = c + κ·x_t + v_t,
    where x_t is a real activity measure (unemployment or output gap), E_t π_{t+1}
    is the expectations proxy, and v_t is a supply-side shock.
  unknown: The correct proxy for firms' inflation expectations E_t π_{t+1} that makes
    the Phillips curve fit post-2008 data without unexplained residuals.
  constraints: The Phillips curve relationship must hold with a stable slope and intercept;
    the natural rate of unemployment cannot vary implausibly; wage Phillips curves
    show no missing disinflation, ruling out wage-side explanations.
  objective: Identify an expectations proxy that eliminates the systematic positive
    inflation surprises (missing disinflation) observed from Q2 2009 through Q3 2011.
  regime: Post-Great Recession U.S. and advanced-economy data, approximately 2009–2011,
    a period of severe economic slack with historically high unemployment yet unexpectedly
    stable inflation.
  invariants: The Phillips curve slope κ and intercept c estimated from pre-2008 data
    remain stable; the structural relationship between real slack and inflation surprises
    is assumed intact, only the expectations input changes.
failed_attempts:
- approach: Changes in the natural rate of unemployment (NAIRU)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Even using CBO estimates or back-calculating the natural rate needed
    to explain inflation, the required variation was implausibly large and contradicted
    labor market flow evidence showing at most 1–1.5% rise in the natural rate.
  span: s:019
- approach: Declining slope of the Phillips curve (structural break in 1985)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Counterfactual simulations using post-1985 slope estimates raised
    average inflation by approximately 1%, leaving most of the missing disinflation
    unexplained.
  span: s:031
- approach: Unusual wage behavior or marginal cost dynamics
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Wage Phillips curves showed no missing wage disinflation during the
    Great Recession, ruling out the wage channel as an explanation for the inflation
    puzzle.
  span: s:023
operator_interface:
  requires:
  - A predictive model whose output depends on an unobservable latent expectation
    variable
  - At least two candidate observable proxies for the latent variable, with differential
    correlation to a common exogenous driver
  - A structural relationship (e.g., regression) where substituting one proxy for
    another changes model fit
  produces:
  - A corrected model prediction that resolves a systematic out-of-sample bias by
    swapping in a better proxy for the latent variable
  - Diagnostic evidence (nested regression coefficients) identifying which proxy dominates
  conflicts_with:
  - When the latent variable is directly observable (no proxy needed)
  - When all candidate proxies are equally correlated with the latent variable (no
    discriminating power)
  - When the exogenous driver common to the better proxy is itself endogenous to the
    model being corrected
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Replace a poorly-correlated proxy for an unobservable latent variable
    with a better-correlated observable proxy, using a nested regression to identify
    which proxy carries the causal signal, thereby resolving a systematic model misprediction.

    '
  before_state: 'A structural model depends on an unobservable latent variable Z;
    a proxy proxy_A is used but is weakly correlated with Z, causing systematic out-of-sample
    prediction bias (residuals cluster in one direction over a sub-period).

    '
  obstacle: 'The latent variable Z is unobservable; the available proxy proxy_A has
    low correlation with Z during a critical sub-period, producing a persistent prediction
    gap that cannot be closed by adjusting other model parameters (slope, intercept,
    or latent-rate changes all fail).

    '
  transformation: '(1) Identify a candidate proxy proxy_B that is strongly correlated
    with an exogenous driver X that also influences Z. (2) Estimate a nested model
    regressing the outcome on both proxy_A and proxy_B simultaneously. (3) If the
    coefficient on proxy_B dominates (≈1) and proxy_A''s coefficient vanishes (≈0),
    substitute proxy_B for proxy_A in the structural model. (4) Verify that the systematic
    residual bias disappears.

    '
  invariant_exploited: 'Differential correlation structure: proxy_B shares a high
    correlation with the exogenous driver X that moves Z, while proxy_A does not;
    this differential loading acts as an identifying restriction that reveals which
    proxy tracks the latent variable.

    '
  cost_paid: 'Reliance on an exogenous driver X whose movement is treated as quasi-external;
    if X is endogenous to the system or its correlation with Z is regime-dependent,
    the proxy substitution loses validity. Additionally, the better proxy may itself
    be noisy, introducing measurement error into the structural equation.

    '
  preconditions:
  - An unobservable latent variable enters the structural model and drives systematic
    prediction errors
  - At least two observable proxies exist with differential correlation to a common
    exogenous driver
  - The exogenous driver's influence on the latent variable is stable over the estimation
    window
  - A nested regression framework allows simultaneous comparison of competing proxies
  failure_modes:
  - The exogenous driver X becomes endogenous or its correlation with Z reverses sign
    in a different regime
  - Both proxies are equally (un)correlated with Z, yielding no discriminating power
    in the nested regression
  - The latent variable Z is directly observable in a different context, making the
    proxy substitution unnecessary
  - The better proxy proxy_B itself contains forward-looking or rational-expectations
    components that introduce new biases outside the tested sub-period
sources:
- id: W2059215693
  title: Is the Phillips Curve Alive and Well after All? Inflation Expectations and
    the Missing Disinflation
  url: https://doi.org/10.1257/mac.20130306
solves:
- P-is-the-phillips-curve-alive-and-well-after-all-inflation
uses:
- generalized-forecast-error-variance-decomposition
breaks_obstacle:
- missing-disinflation-prediction-failure
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: ad2631adaddb
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 58.25
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The "missing disinflation" of the Great Recession is fully explained if firms' inflation expectations track those of households rather than professional forecasters, because household expectations rose sharply in 2009–2011 due to oil price increases [s:002].
- **The Trick:** Replace professional forecasters (SPF) with household forecasts (Michigan Survey of Consumers) as the proxy for firms' inflation expectations in the Phillips curve; the rise in household expectations between 2009 and 2011 accounts for inflation staying above what historical slack-inflation relationships would predict [s:002][s:037].
- **Counterfactual:** Had household inflation expectations not risen with oil prices in 2009–2011, the standard Phillips curve with observed unemployment would have predicted significant disinflation or deflation during the Great Recession [s:007][s:010].

## 1. What Was the Problem?

During the Great Recession (2008–2009), advanced economies experienced severe economic downturns yet saw almost no decline in inflation, contradicting the fundamental Phillips curve relationship linking economic slack to falling prices [s:005]. The U.S. had unemployment rise dramatically, yet inflation remained well above what historical patterns predicted given the severity of the downturn [s:010]. This "missing disinflation" puzzle persisted almost continuously from Q2 2009 through Q3 2011, a period of approximately two years when inflation surprises were systematically larger than expected [s:010]. The standard expectations-augmented Phillips curve, π_t − E_t π_{t+1} = c + κ·x_t + v_t, should have generated significant negative inflation surprises given the observed unemployment levels, but instead inflation stayed elevated [s:009][s:010]. This challenged a core tenet of macroeconomic theory that economists of all schools had taken as an axiom [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Three conventional explanations failed quantitatively. First, changes in the natural rate of unemployment could not account for the missing disinflation: even using CBO estimates or back-calculating the natural rate needed to explain inflation, the required variation was implausibly large and contradicted labor market flow evidence showing at most 1–1.5% rise in the natural rate [s:019]. Second, a declining slope of the Phillips curve could explain only a fraction of the puzzle: counterfactual simulations using post-1985 slope estimates raised average inflation by approximately 1%, leaving most of the missing disinflation unexplained [s:031][s:032]. Third, unusual wage behavior or marginal cost dynamics did not work: wage Phillips curves showed no missing wage disinflation during the Great Recession [s:023]. The real bottleneck was the assumption that professional forecasters (SPF) adequately proxy firms' inflation expectations, when in fact no direct survey of firm expectations exists [s:033].

## 3. What Solution Worked

The solution is to recognize that firms—especially small and medium enterprises without professional forecasters on staff—likely form inflation expectations similar to households rather than professional forecasters [s:006][s:036]. When household forecasts from the Michigan Survey of Consumers replace SPF forecasts in the Phillips curve, the missing disinflation disappears entirely: household inflation expectations rose sharply between 2009 and 2011, tracking oil price increases with a correlation of 0.74 from January 2000 to March 2013 [s:002][s:042]. This rise in household expectations fully accounts for why inflation stayed elevated despite high unemployment [s:037]. The explanation is consistent with the absence of strong deflationary pressures across a wide range of advanced economies, supporting explanations based on common factors such as oil price movements [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Document the puzzle:** Estimate a Phillips curve using pre-Great Recession data showing a statistically significant relationship (R² = 0.13) between unemployment and inflation surprises, then show that 2009–2011 observations fall systematically above the regression line [s:010].
2. **Rule out natural rate changes:** Use CBO natural rate estimates and back-calculated natural rates; both show implausibly large required variation inconsistent with labor market evidence [s:017][s:019].
3. **Rule out slope changes:** Estimate Phillips curve with structural break in 1985Q1; counterfactual simulations show post-1985 slope explains only ~1% of the missing disinflation [s:026][s:031].
4. **Test alternative expectations proxies:** Compare household forecasts (Michigan Survey) vs. professional forecasts (SPF) in the Phillips curve; household forecasts better predict actual inflation during 2009–2011 [s:036][s:037].
5. **Validate household proxy:** Estimate nested Phillips curve π_t = β₁·E_t^{MSC}π_{t+h} + β₂·E_t^{SPF}π_{t+h} + κ·x_t; results show β₁ ≈ 1, β₂ ≈ 0, indicating firms' forecasts are better proxied by household forecasts [s:038][s:039].
6. **Explain household expectation rise:** Show household inflation forecasts tracked oil prices with correlation 0.74 (2000–2013), while SPF forecasts had correlation −0.12 with oil prices [s:042].
7. **Confirm with firm survey:** New Zealand trial survey of 60 firms shows firm inflation forecasts have higher mean and dispersion similar to households, not professionals [s:039][s:041].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified Phillips curve: π_t − E_t π_{t+1} = c + κ·u_t, where u_t is unemployment. Pre-2008 data gives c = 0.5, κ = −0.3. During 2010Q2, unemployment u = 9.5%. Using professional forecasts E_t π_{t+1} = 1.5%, predicted inflation is π = 0.5 + (−0.3)(9.5) + 1.5 = −0.85%. Using household forecasts E_t π_{t+1} = 3.2%, predicted inflation is π = 0.5 + (−0.3)(9.5) + 3.2 = 0.85%. Actual inflation was approximately 2.0%. The household-based prediction (0.85%) is much closer to actual than the professional-based prediction (−0.85%), explaining the "missing disinflation." [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Phillips curve parameters from pre-2008 data
c = 0.5
kappa = -0.3

# 2010Q2 data
u_2010q2 = 9.5
E_prof = 1.5  # Professional forecasters (SPF)
E_house = 3.2  # Household forecasts (Michigan)
actual_inflation = 2.0

# Predictions
pred_prof = c + kappa * u_2010q2 + E_prof
pred_house = c + kappa * u_2010q2 + E_house

# Verify household prediction is closer to actual
error_prof = abs(pred_prof - actual_inflation)
error_house = abs(pred_house - actual_inflation)

assert error_house < error_prof, "Household forecast should be closer"
assert pred_prof < 0, "Professional forecast predicts deflation"
assert pred_house > 0, "Household forecast predicts inflation"
print(f"Professional prediction: {pred_prof:.2f}%")
print(f"Household prediction: {pred_house:.2f}%")
print(f"Actual: {actual_inflation:.2f}%")
```

## 6. Verification & Where It Breaks

The explanation works because household inflation expectations rose sharply in 2009–2011 due to oil price increases, with correlation 0.74 between household forecasts and oil prices from 2000–2013 [s:042]. This rise fully accounts for the missing disinflation when household forecasts replace professional forecasts in the Phillips curve [s:037]. The nested Phillips curve regression confirms firms' forecasts are better proxied by household forecasts (β₁ ≈ 1, β₂ ≈ 0) [s:038][s:039]. New Zealand firm survey data shows firm forecasts have higher mean and dispersion similar to households, not professionals [s:041]. However, this explanation relies on a unique set of factors—rapid recoveries in developing economies like China spurred global commodity demand, creating the oil price rise that boosted household inflation expectations [s:007]. Policymakers should not expect this mechanism to repeat in future crises, and the rise in oil prices may have been "a lucky break" that prevented pernicious deflationary dynamics [s:007]. The explanation also assumes firms lack professional forecasters, which may not hold for large corporations [s:006][s:036].
