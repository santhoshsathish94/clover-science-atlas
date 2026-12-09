---
schema_version: '2.1'
id: ARXIV-2006.02581
kind: solved_problem
title: Prediction of short and long-term droughts using artificial neural networks and hydro-meteorological
  variables
year: 2020
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 99c89a3465e132703dc4cd1352efc9b19b456c0d7fd263f5bcbae2eaa9f4de80
one_sentence_insight: Feeding two preceding months of SPI plus four hydro-meteorological variables into
  a Levenberg-Marquardt MLP predicts multi-scale drought in Tabriz with accuracy that improves at longer
  SPI scales.
the_trick: The authors discovered that including the SPI index itself (two preceding months) as a predictor
  is the single most important factor—models containing SPI dramatically outperformed those without it—and
  that combining all five predictor types (SPI, precipitation, wind, humidity, sunshine) yields the best
  overall model. The key design constraint was capping each predictor at two preceding months of lag to
  prevent overfitting from excess input neurons.
counterfactual: Without the SPI self-feedback, the model loses the most powerful predictor of future drought
  conditions, degrading forecast accuracy across all time scales. Using more than two preceding months
  of any predictor causes overfitting due to too many input neurons, which degrades rather than improves
  predictions.
enabling_conditions:
- SPI computed via gamma-distribution fit and Abramowitz-Stegun inverse-normal transform at 3, 6, 12,
  24, and 48-month scales
- Levenberg-Marquardt second-order optimization providing fast and stable convergence of the MLP
- Input lag capped at two preceding months per predictor to balance richness against overfitting
- 75/25 train-validation split with tangent-sigmoid activation in both hidden and output layers
problem_structure:
  objects: Monthly precipitation records fitted to a gamma distribution, transformed to SPI Z-scores at
    multiple time scales; hydro-meteorological time series (precipitation, wind velocity, relative humidity,
    sunshine hours); a multi-layer perceptron mapping lagged inputs to future SPI values.
  unknown: The SPI value at future time steps (3, 6, 12, 24, and 48 months ahead) given a vector of lagged
    hydro-meteorological predictors.
  constraints: Each predictor is restricted to two preceding months of lag; SPI depends solely on precipitation
    via a gamma-distribution fit; the mapping from cumulative probability to Z-score uses a fixed rational
    approximation (Abramowitz and Stegun); the network has a single hidden layer with tangent-sigmoid
    activations.
  objective: Minimize RMSE and MAE (and maximize correlation coefficient) between predicted and observed
    SPI values across all five time scales on a held-out validation set.
  regime: 18-year monthly record (1992–2010) from a single synoptic station in a semi-arid continental
    climate; sample size is modest, making overfitting a primary risk that constrains input dimensionality.
  invariants: SPI is by construction a standard normal variable (mean zero, unit variance) at each time
    scale; the gamma-distribution fit and its parameters are fixed once computed from the historical record;
    the Abramowitz-Stegun approximation is deterministic and symmetric (Z(1−p) = −Z(p)).
failed_attempts:
- approach: Linear stochastic models (ARIMA) for drought prediction
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Linear stochastic models cannot capture the nonlinear, multi-variable interactions between
    hydro-meteorological drivers and drought development, limiting their predictive accuracy for SPI at
    multiple time scales.
  span: s:005
- approach: Hybrid ARIMA-ANN models combining linear and neural components
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Using more than two preceding months of hydro-meteorological parameters as inputs increased
    model complexity by adding more input neurons, which caused overfitting during the training phase
    and degraded rather than improved predictions.
  span: s:018
- approach: ANN models using single predictor types or large lag windows without systematic variable-combination
    evaluation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Many prior models relied on single predictor types or did not systematically evaluate
    which combinations of hydro-meteorological variables most improved SPI forecasts across different
    time scales, leaving the dominant role of SPI self-feedback undiscovered.
  span: s:020
operator_interface:
  requires:
  - A non-negative, positively-skewed raw time series suitable for gamma distribution fitting
  - A sufficiently long stationary record to estimate distribution parameters reliably
  - A bounded lag window (here ≤2 months) to keep input dimensionality below the overfitting threshold
  produces:
  - A standardized scalar index (zero-mean, unit-variance) comparable across time scales and locations
  - Multi-horizon forecasts of the standardized index with accuracy increasing at longer aggregation scales
  conflicts_with:
  - Non-stationary or trending raw signals where the gamma fit parameters drift over time
  - Regions with high zero-inflation where the gamma distribution is a poor fit for the wet-day process
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'A raw, positively-skewed, scale-dependent time series is mapped through a fitted parametric
    distribution''s cumulative probability and then through an inverse-normal-CDF rational approximation
    into a standardized, zero-mean unit-variance scalar representation; a compact nonlinear regressor
    with a capped lag window then predicts future values of this standardized index at multiple aggregation
    horizons.

    '
  before_state: 'A raw, non-negative, positively-skewed time series with location-dependent scale and
    no natural comparability across aggregation windows, plus auxiliary covariates, each available only
    over a short recent history.

    '
  obstacle: 'Direct regression on raw measurements suffers from (a) scale incomparability across aggregation
    horizons, (b) overfitting when input dimensionality grows with longer lag windows, and (c) non-Gaussian
    marginal distributions that violate implicit assumptions of many predictors.

    '
  transformation: 'Fit a two-parameter gamma distribution to the raw series at each aggregation scale;
    compute the cumulative probability H(x) incorporating the zero-event fraction; apply a rational approximation
    of the inverse standard normal CDF to obtain a standardized Z-score; feed a capped-window (≤2 lags)
    vector of Z-scores and auxiliary variables into a single-hidden-layer MLP trained with second-order
    optimization.

    '
  invariant_exploited: 'The probability integral transform guarantees that any continuous random variable
    mapped through its own CDF yields a uniform(0,1) variate, and the subsequent inverse-normal-CDF mapping
    yields an exactly standard normal variate—making the representation invariant to the original distribution''s
    shape parameters and location-scale family.

    '
  cost_paid: 'Parametric distributional assumption (gamma) introduces fit error when the true distribution
    deviates; the rational approximation of the inverse normal CDF carries truncation error; the hard
    lag cap discards potentially informative longer-range dependencies; single-station calibration limits
    transferability.

    '
  preconditions:
  - Raw series must be non-negative and positively skewed enough for a gamma fit to be meaningful
  - The record must be long enough to estimate distribution parameters at the longest aggregation scale
    (≥4× the longest scale in months)
  - The underlying process must be approximately stationary over the calibration period
  failure_modes:
  - Non-stationary climate trends cause the gamma fit to become stale, degrading the standardized index
    and downstream predictions
  - Extremely high zero-inflation (arid climates) makes the gamma component a poor fit for wet-day amounts,
    biasing the cumulative probability
  - Aggregation scales much longer than the available record produce unstable distribution parameter estimates
  - The hard lag cap may discard long-lead teleconnection signals needed for very long-horizon prediction
sources:
- id: ARXIV-2006.02581
  title: Prediction of short and long-term droughts using artificial neural networks and hydro-meteorological
    variables
  url: https://arxiv.org/abs/2006.02581
solves:
- P-prediction-of-short-and-long-term-droughts-using-artific
uses:
- gamma-distribution-cumulative-fit
- inverse-normal-cdf-rational-approximation
- levenberg-marquardt-second-order-optimization
- lag-window-input-restriction
breaks_obstacle:
- overfitting-from-excessive-input-dimensionality
- raw-signal-scale-incomparability-across-time-scales
depends_on: []
combines_with:
- W2095705004
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 65.03
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A multi-layer perceptron neural network trained with Levenberg-Marquardt backpropagation, fed two preceding months of SPI plus four hydro-meteorological variables (precipitation, wind velocity, relative humidity, sunshine hours), can predict short-term and long-term drought (SPI at 3, 6, 12, 24, and 48-month scales) in Tabriz, Iran with high accuracy, and the model's performance improves as the SPI time scale increases [s:002][s:021].
- **The Trick:** The authors discovered that including the SPI index itself (two preceding months) as a predictor is the single most important factor—models containing SPI dramatically outperformed those without it—and that adding all five predictor types together (SPI, precipitation, wind, humidity, sunshine) yields the best overall model (Model 6) [s:020][s:021].
- **Counterfactual:** Without the SPI self-feedback (using only raw hydro-meteorological variables), the model loses the most powerful predictor of future drought conditions, degrading forecast accuracy across all time scales [s:020].

## 1. What Was the Problem?

Drought is a sustained, extended deficiency in precipitation that causes a wide spectrum of complex socioeconomic and environmental impacts [s:004]. Globally, droughts have affected approximately 35% of people who suffered from natural disasters and account for 50% of mortalities, with financial damages reaching up to 7% of the global economy [s:004]. Accurate drought prediction is critical for helping policymakers set drought risk management strategies [s:002]. The specific challenge addressed here is predicting the Standardized Precipitation Index (SPI) at multiple time scales—3, 6, 12, 24, and 48 months—for Tabriz city, Iran, using hydro-meteorological variables including precipitation, wind velocity, relative humidity, and sunshine hours over the period 1992–2010 [s:002]. SPI was chosen because it has a simple structure, does not depend on location or any meteorological data except precipitation, and can be calculated for both short-term and long-term drought assessment at different time scales [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous studies had applied various methods to drought prediction, including linear stochastic models (ARIMA), hybrid ARIMA-ANN models, Adaptive Neuro-Fuzzy Inference Systems (ANFIS), and ANN models using different inputs such as Southern Oscillation Index, North Atlantic Oscillation, Palmer Hydrological Drought Index, and sea level pressure grids [s:005]. However, a key bottleneck emerged: using more than two preceding months of hydro-meteorological parameters as inputs increased model complexity by adding more input neurons, which caused overfitting during the training phase [s:018]. This meant that simply throwing more historical data at the network degraded rather than improved predictions. Additionally, many prior models relied on single predictor types or did not systematically evaluate which combinations of hydro-meteorological variables most improved SPI forecasts across different time scales [s:020]. The challenge was finding the right balance between input richness and model parsimony to avoid overfitting while still capturing the multi-variable nature of drought development.

## 3. What Solution Worked

The authors employed a multi-layer perceptron (MLP) neural network with one hidden layer, trained using the second-order Levenberg-Marquardt (LM) backpropagation algorithm [s:014][s:015]. The key design decisions were: (1) limiting inputs to two preceding months of each predictor to avoid overfitting, (2) systematically testing models with single predictors, pairs, and all five predictors combined, and (3) using SPI values from two preceding months as a core input alongside precipitation, wind velocity, relative humidity, and sunshine hours [s:018][s:020]. The best-performing model (Model 6) used all five predictors: SPI, precipitation, wind velocity, humidity, and sunshine hours, each at two preceding months, yielding 10 input neurons [s:022]. The activation functions for both hidden and output layers were tangent sigmoid (tansig), and 75% of the data was used for training with 25% for validation [s:015]. Model performance was evaluated using Correlation Coefficient (CC), Root Mean Square Error (RMSE), and Mean Absolute Error (MAE) [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **SPI computation:** Precipitation data from Tabriz synoptic station (1992–2010) was fitted to a gamma distribution using Thom's approximation for shape and scale parameters, then transformed to standard normal variable Z via the Abramowitz and Stegun analytical approximation, producing SPI values at 3, 6, 12, 24, and 48-month scales [s:006][s:007][s:010][s:011].
2. **Input restriction to two preceding months:** Using more than two preceding months caused overfitting due to too many input neurons, so all models were capped at two months of lag for each predictor [s:018].
3. **Systematic model comparison:** Models with single predictors showed that SPI alone was the strongest predictor; adding hydro-meteorological variables (especially precipitation and humidity) further improved forecasts [s:020][s:023].
4. **Training with LM algorithm:** The Levenberg-Marquardt algorithm combined gradient descent and Gauss-Newton methods, providing fast convergence and stability, minimizing the sum-of-squares error function E(p) [s:014].
5. **Performance improved with longer SPI scales:** As SPI time scales increased from 3 to 48 months, monthly fluctuations in the time series decreased, making the signal smoother and easier for the ANN to predict, so CC increased and RMSE/MAE decreased [s:021].

## 5. Concrete Walkthrough / Core Equation

Let's walk through a tiny toy example of the core SPI-to-Z transformation. The SPI is computed by fitting precipitation to a gamma distribution, computing the cumulative probability H(x) = q + (1−q)G(x) where q is the fraction of zero-precipitation months, then transforming H(x) to a standard normal variable Z [s:010][s:011]. We'll verify that the Abramowitz and Stegun approximation for the inverse normal CDF produces reasonable Z-scores from a given cumulative probability. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def approx_innorm_cdf(p):
    """Abramowitz and Stegun (1965) rational approximation for the inverse
    standard normal CDF, as used to convert SPI cumulative probability H(x)
    to the standard normal variable Z [s:011]."""
    if p <= 0:
        return -10.0
    if p >= 1:
        return 10.0
    c0, c1, c2 = 2.515517, 0.802853, 0.010328
    d1, d2, d3 = 1.432788, 0.189269, 0.001308
    if p < 0.5:
        t = np.sqrt(-2.0 * np.log(p))
    else:
        t = np.sqrt(-2.0 * np.log(1.0 - p))
    num = c0 + c1 * t + c2 * t ** 2
    den = 1.0 + d1 * t + d2 * t ** 2 + d3 * t ** 3
    z = num / den
    return -z if p < 0.5 else z

# --- Verification ---

# p = 0.5 → Z ≈ 0 (median precipitation, no anomaly)
z_median = approx_innorm_cdf(0.5)
assert abs(z_median) < 0.01, f"Median probability should map to Z≈0, got {z_median}"

# p = 0.025 → Z ≈ -1.96 (severe drought threshold)
z_drought = approx_innorm_cdf(0.025)
assert abs(z_drought - (-1.96)) < 0.02, f"2.5% probability should map to Z≈-1.96, got {z_drought}"

# p = 0.975 → Z ≈ +1.96 (extremely wet)
z_wet = approx_innorm_cdf(0.975)
assert abs(z_wet - 1.96) < 0.02, f"97.5% probability should map to Z≈+1.96, got {z_wet}"

# p = 0.15 → Z ≈ -1.04 (moderate drought boundary)
z_moderate = approx_innorm_cdf(0.15)
assert abs(z_moderate - (-1.04)) < 0.05, f"15% probability should map to Z≈-1.04, got {z_moderate}"

# Symmetry check: Z(1-p) = -Z(p)
for p in [0.1, 0.2, 0.3, 0.4]:
    assert abs(approx_innorm_cdf(p) + approx_innorm_cdf(1 - p)) < 0.01, \
        f"Symmetry violated at p={p}"

print("All assertions passed. SPI Z-transform verified.")
```

## 6. Verification & Where It Breaks

The model was validated using three standard metrics—CC, RMSE, and MAE—on a held-out 25% validation split [s:016][s:015]. Results showed that Model 6 (all five predictors) provided high accuracy in identifying drought probabilities across all SPI time scales, with performance improving as the time scale increased from 3 to 48 months [s:021]. However, several limitations are apparent. First, the study covers only one station (Tabriz, Iran) over an 18-year period (1992–2010), which limits generalizability to other climates [s:002][s:023]. Second, the restriction to two preceding months of lag was imposed to avoid overfitting, but this may discard useful long-lead information for very long SPI scales (24 and 48 months) [s:018]. Third, the SPI itself depends solely on precipitation data [s:006], so the gamma distribution fit and the Abramowitz-Stegun approximation introduce their own errors that propagate into the ANN predictions. Fourth, the model does not account for non-stationary climate trends or anthropogenic climate change effects on drought frequency, which could degrade performance over longer horizons. The authors note that precipitation and humidity were superior to wind and sunshine as predictors, suggesting that in other regions with different climatology, the variable importance ranking could shift [s:023].
