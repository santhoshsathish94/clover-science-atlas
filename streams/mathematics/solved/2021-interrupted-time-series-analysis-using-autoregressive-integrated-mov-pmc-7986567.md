---
schema_version: '2.1'
id: PMC-7986567
kind: solved_problem
title: 'Interrupted time series analysis using autoregressive integrated moving average (ARIMA) models:
  a guide for evaluating large-scale health interventions'
year: 2021
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 133a5608107dce42471e6e83fd0f828674e994b985a14aeb347d4c4843436512
raw_observation:
  what_was_getting_in_the_way: Standard segmented regression assumes residuals are independent, but real
    health time series data exhibits autocorrelation, seasonality, and non-stationarity, violating this
    assumption and biasing results [s:006][s:007].
  what_changed: The authors applied ARIMA models, which regress the outcome on its own past values and
    errors rather than on time itself, using differencing to induce stationarity [s:007][s:017].
  what_moved: The analysis successfully isolated the intervention effect (step change and ramp) from underlying
    trends and seasonal patterns in quetiapine dispensing data, which standard regression could not reliably
    achieve [s:038][s:042].
one_sentence_insight: ARIMA models handle the complex temporal dependencies—autocorrelation, seasonality,
  and non-stationarity—that break standard segmented regression in interrupted time series analysis [s:007][s:008].
the_trick: Use differencing (first-order and seasonal) to strip away trends and periodic patterns, then
  model the remaining autocorrelation structure with autoregressive and moving-average terms, allowing
  the intervention effect to be estimated cleanly via transfer functions [s:015][s:032]. The key insight
  is that by regressing the outcome on its own lagged values and errors rather than on time itself, the
  model absorbs the background temporal structure so the intervention signal is no longer confounded [s:007].
counterfactual: Without ARIMA, the pre-existing trend and seasonal variation in quetiapine dispensing
  would confound the estimated policy impact, making it impossible to distinguish the intervention effect
  from background patterns [s:004][s:037]. Standard regression would produce underestimated standard errors
  and spurious significance, leading to biased conclusions about the intervention [s:007].
enabling_conditions:
- Sufficient time points before and after the intervention (at least ~50 observations often cited) [s:034]
- Seasonal data must have enough observations to account for seasonal differencing losing the first seasonal
  cycle [s:013][s:040]
- Outcome must be continuous or approximately Gaussian; small counts requiring Poisson distributions need
  generalized linear models with serial correlation instead [s:016]
- The intervention effect shape (step, pulse, ramp) must be correctly specified; misspecification biases
  the estimate [s:021]
- No unmeasured co-interventions unless a control series is included [s:033]
problem_structure:
  objects: A univariate time series of population-level health outcome measurements (e.g., monthly quetiapine
    dispensing counts) observed at regular intervals before and after a policy intervention point.
  unknown: The causal effect of the intervention, decomposed into an immediate level change (step) and
    a subsequent slope change (ramp), net of pre-existing trends and seasonal patterns.
  constraints: Residuals must be white noise (no remaining autocorrelation); the series must be made stationary
    via differencing; seasonal periodicity must be accounted for; the effect shape must be correctly specified.
  objective: Unbiased estimation of the intervention's step and ramp parameters by correctly modeling
    the temporal dependence structure so that the intervention signal is separable from background dynamics.
  regime: Moderate-to-long time series (≥50 observations) with clear seasonal cycles (e.g., monthly data
    with 12-month periodicity) and non-stationary trends.
  invariants: The intervention point is a known, fixed timestamp; the seasonal period is fixed and known;
    the underlying autocorrelation structure of the pre-intervention series persists unless altered by
    the intervention.
failed_attempts:
- approach: Standard segmented regression (ordinary least squares with time as predictor)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Segmented regression models time as a predictor and assumes residuals are independent
    and uncorrelated, but real-world health data exhibits autocorrelation where observations correlate
    with previous time points, leading to underestimated standard errors and spurious significance [s:006][s:007].
  span: s:006
- approach: Simple before-after comparison without trend or seasonal adjustment
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without modeling the pre-existing increasing trend and yearly seasonality, the intervention
    effect is confounded with background patterns, making it impossible to distinguish the policy impact
    from natural variation [s:004][s:037].
  span: s:004
operator_interface:
  requires:
  - A univariate time series with sufficient observations (≥50) to estimate lag structure and seasonal
    differencing
  - A known or hypothesised intervention time-point at which the transfer-function step/ramp is inserted
  - Residual stationarity achievable via finite-order differencing (no unit-root explosion beyond available
    differencing order)
  produces:
  - A white-noise residual series with isolated intervention effect (step change and/or ramp) disentangled
    from autocorrelation, trend, and seasonality
  - Unbiased point estimates and correctly calibrated standard errors for the intervention parameters
  conflicts_with:
  - Outcome variable is a small count following a Poisson or similar discrete distribution (requires GLM
    with serial correlation instead)
  - Intervention effect shape (step vs pulse vs ramp) is misspecified relative to the true causal response
  - Co-interventions occur at or near the intervention time-point without a control series to disentangle
    them
operator_card:
  operator_class: amortized_neural_inference
  proposed_operator_class: autoregressive_residual_modelling
  abstract_form: 'Apply repeated differencing to a non-stationary series to induce stationarity, then
    model the residual autocorrelation structure via autoregressive and moving-average terms on the series''
    own lags, embedding an external intervention signal as a transfer function so that the intervention
    effect is estimated orthogonal to the endogenous temporal dynamics.

    '
  before_state: 'A univariate time series exhibiting trend, seasonality, and autocorrelation, with an
    intervention at an unknown-effect time-point; a naive regression on time treats residuals as independent
    and yields biased effect estimates.

    '
  obstacle: 'Residual autocorrelation violates the independence assumption of standard segmented regression,
    inflating significance and confounding the intervention estimate with background temporal structure.

    '
  transformation: '(1) First-order and seasonal differencing remove trend and periodicity, producing a
    stationary series. (2) ACF/PACF inspection or automated information-criterion search selects AR(p)
    and MA(q) orders on the differenced series. (3) Transfer-function terms encoding the intervention
    shape (step, ramp) are appended to the ARIMA model, so the intervention coefficient is estimated conditional
    on the full autocorrelation structure.

    '
  invariant_exploited: 'The Wold decomposition guarantees that any covariance-stationary process admits
    an ARMA(∞) representation; finite-order ARMA approximation captures the dominant autocorrelation structure,
    leaving residuals that are approximately white noise and thus valid for inference on the intervention
    parameter.

    '
  cost_paid: 'Each order of differencing loses one (or one full seasonal period) observation at the series
    start; model-order selection via AIC/BIC introduces a selection bias that is small but nonzero; sufficient
    data length (≥50 points, more for seasonal periods) is required to avoid overfitting the lag structure.

    '
  preconditions:
  - The series must be at least approximately covariance-stationary after finite differencing (no explosive
    unit roots beyond available differencing order)
  - The intervention time-point must be known a priori
  - The functional form of the intervention effect (step, pulse, ramp) must be correctly specified
  failure_modes:
  - Misspecification of the intervention effect shape biases the estimated level and slope changes
  - Small-count or bounded outcomes violate the Gaussian-error assumption of standard ARIMA; Poisson or
    binomial ARIMA variants are needed
  - Co-interventions coinciding with the intervention time-point are absorbed into the transfer-function
    coefficient, producing confounded causal attribution
  - Insufficient observations relative to seasonal period lead to loss of too many data points and unstable
    parameter estimates
sources:
- id: PMC-7986567
  title: 'Interrupted time series analysis using autoregressive integrated moving average (ARIMA) models:
    a guide for evaluating large-scale health interventions'
  url: https://doi.org/10.1186/s12874-021-01235-8
solves:
- P-interrupted-time-series-analysis-using-autoregressive-in
uses:
- autoregressive-differencing-stationarisation
- segmented-regression-transfer-function
breaks_obstacle:
- segmented-regression-assumes-iid-residuals
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b73710700fd5
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 61.31
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Standard segmented regression assumes residuals are independent, but time series data in health interventions typically exhibits autocorrelation, seasonality, and non-stationarity, violating this assumption and biasing results [s:006][s:007].
- **What Changed:** The authors applied Autoregressive Integrated Moving Average (ARIMA) models, which regress the outcome on its own past values and errors rather than on time itself, using differencing to induce stationarity [s:007][s:017].
- **What Moved:** The analysis successfully isolated the intervention effect (step change and ramp) from underlying trends and seasonal patterns in quetiapine dispensing data, which standard regression could not reliably achieve [s:038][s:042].
- **One-Sentence Insight:** ARIMA models handle the complex temporal dependencies (autocorrelation, seasonality) that break standard segmented regression in interrupted time series analysis [s:007][s:008].
- **The Trick:** Use differencing (first-order and seasonal) to remove trends and seasonality, then model the remaining autocorrelation structure with AR and MA terms, allowing the intervention effect to be estimated via transfer functions [s:015][s:032].
- **Counterfactual:** Without ARIMA, the pre-existing trend and seasonal variation in quetiapine dispensing would confound the estimated policy impact, making it impossible to distinguish the intervention effect from background patterns [s:004][s:037].

## 1. What Was the Problem?
Interrupted time series analysis evaluates population-level health interventions by comparing outcomes before and after implementation, but standard segmented regression fails when time series data contains autocorrelation, seasonality, or non-stationarity [s:004][s:007]. The quetiapine prescribing data exhibited yearly seasonality due to Australian Pharmaceutical Benefits Scheme safety net thresholds, creating predictable spikes at year-end [s:037]. Additionally, the series showed an increasing trend prior to the intervention [s:038]. Segmented regression assumes independent residuals, but these temporal patterns violate that assumption, leading to biased estimates of the intervention effect [s:006]. The challenge was to isolate the true policy impact from these confounding temporal structures [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Segmented regression models time as a predictor variable and assumes residuals are independent and uncorrelated [s:006]. This assumption breaks down with real-world health data that exhibits autocorrelation, where observations correlate with previous time points [s:010]. The quetiapine series showed significant autocorrelation that gradually died off at lag 6, and clear seasonal patterns at lag 12 [s:040]. Standard regression cannot account for these dependencies, leading to underestimated standard errors and spurious significance [s:007]. While segmented regression works for simple linear trends with independent residuals, it fails when patterns are unclear or when seasonality and autocorrelation are present [s:007]. The bottleneck was the inability of simple regression to model the complex temporal structure without biasing the intervention estimate [s:006][s:007].

## 3. What Solution Worked
ARIMA models address these issues by regressing the outcome on its own lagged values and errors rather than on time [s:007]. The authors used differencing to remove the trend and seasonality: first-order differencing (d=1) eliminated the increasing trend, and seasonal differencing (D=1) removed the yearly pattern [s:040]. After differencing, they identified the autocorrelation structure using ACF and PACF plots, then applied an automated algorithm to select the best AR and MA terms [s:041]. The final model was ARIMA(2,1,0)×(0,1,1)₁₂, incorporating autoregressive terms at lags 1-2, first-order differencing, and seasonal moving average at lag 12 [s:042]. Transfer functions modeled both a step change (immediate drop) and a ramp (change in slope) to capture the intervention's impact [s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Plot and inspect the data:** Visualize the time series to identify trends, seasonality, and outliers [s:024]. The quetiapine data showed clear year-end spikes and an increasing trend [s:038].
2. **Transform if needed:** Apply log transformation if variance changes over time; here variance was stable, so no transformation was needed [s:024][s:038].
3. **Difference to induce stationarity:** Apply first-order differencing (d=1) to remove the trend and seasonal differencing (D=1) to remove yearly patterns [s:025][s:040]. This eliminated the trend and seasonality, making the series stationary [s:040].
4. **Identify AR/MA orders:** Plot ACF and PACF of the differenced series to identify remaining autocorrelation [s:026]. The plots did not clearly match standard patterns, so an automated algorithm (auto.arima) was used [s:041].
5. **Select model using information criteria:** The algorithm selected ARIMA(2,1,0)×(0,1,1)₁₂ based on lowest AIC/BIC [s:042]. This model had autoregressive terms at lags 1-2 and a seasonal moving average term at lag 12 [s:042].
6. **Check residuals:** Verify residuals are white noise using residual plots and Ljung-Box test [s:028]. The final model's residuals passed these checks [s:042].
7. **Estimate intervention effect:** Include transfer functions for step change and ramp in the model to estimate the policy's impact [s:038]. The model isolated the intervention effect from the underlying temporal patterns [s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a simple ARIMA(1,1,0) model with first-order differencing and one autoregressive term [d:toy_check]. Let Yₜ be the original series. After first-order differencing, we get ΔYₜ = Yₜ - Yₜ₋₁. The AR(1) model on the differenced series is: ΔYₜ = φΔYₜ₋₁ + εₜ. For φ = 0.5, if ΔYₜ₋₁ = 2 and εₜ = 0.3, then ΔYₜ = 0.5(2) + 0.3 = 1.3. This demonstrates how the current change depends on the previous change plus a random error [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Original series Y
Y = np.array([10, 12, 15, 14, 18, 20])

# First-order differencing: ΔYₜ = Yₜ - Yₜ₋₁
delta_Y = np.diff(Y)  # [2, 3, -1, 4, 2]

# AR(1) model: ΔYₜ = φΔYₜ₋₁ + εₜ
phi = 0.5
epsilon = 0.3

# Predict ΔY₄ (index 4) using ΔY₃ (index 3)
delta_Y_prev = delta_Y[3]  # = 4
delta_Y_pred = phi * delta_Y_prev + epsilon  # = 0.5*4 + 0.3 = 2.3

# Verify the calculation
assert abs(delta_Y_pred - 2.3) < 1e-10, "AR(1) prediction failed"
```

## 6. Verification & Where It Breaks
The ARIMA approach was verified by checking that residuals were white noise using residual plots and the Ljung-Box test [s:028]. The selected model ARIMA(2,1,0)×(0,1,1)₁₂ had the lowest AIC/BIC among candidate models [s:042]. However, the method has limitations. ARIMA requires sufficient time points—at least 50 are often cited, though this lacks empirical basis [s:034]. Seasonal data needs enough points to account for seasonal differencing, which loses the first 12 observations for monthly data [s:013][s:040]. ARIMA cannot handle small counts following Poisson distributions; for such data, generalized linear models with serial correlation are needed [s:016]. The method also assumes the intervention effect shape (step, pulse, ramp) is correctly specified; misspecifying this shape biases the estimate [s:021]. Finally, while ARIMA improves causal inference over simple before-after studies, it cannot exclude co-interventions unless a control series is included [s:033].
