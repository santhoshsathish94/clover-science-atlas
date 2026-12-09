---
schema_version: '2.1'
id: W1966268097
kind: solved_problem
title: Expected stock returns and volatility
year: 1987
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 21caedbd5aad2b82fbb5eea710f859c9734daed4e3ff768231922eb228e7a6d7
one_sentence_insight: Expected stock market risk premiums rise with predictable volatility,
  confirmed indirectly by a reliably negative relation between unexpected returns
  and unexpected volatility changes.
the_trick: Decompose estimated monthly volatility into a predictable component (via
  ARIMA or GARCH) and an unpredictable residual, then regress realized risk premiums
  on both components simultaneously. The coefficient on the unpredicted component
  provides indirect evidence about the ex ante risk premium–volatility relation, because
  a positive ex ante effect mechanically induces a negative coefficient on the surprise
  component.
counterfactual: Without separating predictable from unpredictable volatility, the
  two opposing forces—higher expected premiums from ex ante risk and lower realized
  premiums from volatility surprises—cancel in a single regression, making the ex
  ante relation undetectable. Prior work using contemporaneous volatility measures
  conflated these forces and never tested whether the key parameter equals zero.
enabling_conditions:
- Daily S&P composite return data spanning January 1928 through December 1984, enabling
  accurate non-overlapping monthly standard deviation estimates free from nonsynchronous
  trading contamination.
- A univariate ARIMA model (or GARCH(1,1) with moving average term) capable of producing
  reliable conditional forecasts and prediction errors for monthly variance.
- Lognormal correction formulas (equations 4a/4b) that account for prediction error
  variance when constructing conditional forecasts of standard deviation and variance.
- Weighted least squares framework with 1/sigma_hat weights to handle heteroskedasticity
  in the regression of realized premiums on predictable and unpredicted volatility
  components.
problem_structure:
  objects: Monthly standard deviation estimates of S&P composite returns computed
    from daily data; conditional forecasts (predictable component sigma_hat) and prediction
    errors (unpredicted component sigma_hat_u) from ARIMA or GARCH models; realized
    monthly risk premiums (stock market return minus risk-free rate).
  unknown: The coefficient gamma capturing the ex ante relation between expected risk
    premiums and predictable volatility, and whether it is reliably positive (or equivalently,
    whether the coefficient on unpredicted volatility is reliably negative).
  constraints: Realized risk premiums embed both the expected premium (driven by ex
    ante volatility) and the unexpected change in volatility, so any regression using
    contemporaneous volatility conflates two opposing forces. Volatility parameters
    are unstable across subperiods (1928–52 vs 1953–84), as shown by chi-squared tests
    on ARCH model parameters.
  objective: Identify and estimate the sign and magnitude of the intertemporal relation
    between expected market risk premiums and ex ante volatility, using indirect evidence
    from the unpredicted volatility component and direct evidence from GARCH-in-mean
    specifications.
  regime: Monthly and daily U.S. equity return data from 1928–1984 (approximately
    57 years, ~684 monthly observations), with subperiod splits at 1953 and 1962 to
    test parameter stability.
  invariants: The theoretical identity that a positive ex ante risk premium–volatility
    coefficient gamma implies a negative coefficient on the unpredicted volatility
    component in the realized premium regression; the decomposition of realized volatility
    into predictable and unpredictable parts is exhaustive and mutually exclusive.
failed_attempts:
- approach: Merton (1980) contemporaneous volatility regression
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Merton used contemporaneous rather than ex ante measures of volatility,
    so his volatility measures mixed both the predictable component and the unexpected
    change in volatility into a single regressor, and he never tested whether the
    key parameter rho equals zero, leaving the ex ante relation unidentified.
  span: s:005
- approach: Gennette and Marsh (1985) generated-regressor prediction model
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Gennette and Marsh predicted this month's variance as the square
    of last month's risk premium, producing a generated regressor that conflates the
    prediction mechanism with the risk premium itself, making the estimated coefficient
    unreliable despite being more than five standard errors from zero.
  span: s:024
operator_interface:
  requires:
  - A time-series observable whose realized value is the sum of a predictable component
    (estimable from past history) and an unpredictable innovation
  - A theoretical prediction that the predictable component and the unpredictable
    innovation enter the target variable with the same coefficient but opposite effective
    signs, enabling indirect inference
  - Sufficient temporal resolution to compute non-overlapping sub-period variance
    estimates from higher-frequency data
  produces:
  - A reliably signed coefficient on the unpredicted component providing indirect
    evidence of the ex ante relation between the predictable component and the target
  - A direct positive coefficient on the predictable component when embedded in a
    conditional-mean model (GARCH-in-mean)
  conflicts_with:
  - When the predictable/unpredictable decomposition parameters are unstable across
    sub-periods (structural break), the decomposition loses validity
  - When the predictable component has near-zero variance relative to the unpredictable
    component, the indirect inference channel is dominated by noise
operator_card:
  operator_class: partialling_out
  abstract_form: 'Decompose a noisy composite signal into a predictable component
    and an unpredictable innovation via a fitted time-series model, then regress the
    target on both components simultaneously so that the coefficient on the innovation
    provides indirect evidence about the ex ante effect of the predictable component,
    while a conditional-mean embedding provides direct evidence.

    '
  before_state: 'A target variable (realized outcome) whose contemporaneous measure
    conflates a predictable driver and an unpredictable shock, making the ex ante
    relation between the predictable driver and the target unidentifiable from a single
    contemporaneous regression.

    '
  obstacle: 'The realized target embeds both the expected effect of the predictable
    component and the unexpected effect of the unpredictable innovation; regressing
    on the contemporaneous composite mixes two opposing forces, attenuating or reversing
    the true ex ante coefficient toward zero.

    '
  transformation: '(1) Fit a univariate ARIMA model to the log of the composite signal
    to produce conditional forecasts (predictable component) and prediction errors
    (unpredicted component). (2) Regress the target on both components jointly via
    weighted least squares; the coefficient on the unpredicted component captures
    the indirect sign of the ex ante relation. (3) Alternatively, embed the predicted
    conditional variance directly into the conditional mean equation (GARCH-in-mean)
    to obtain a direct positive coefficient on the predictable component.

    '
  invariant_exploited: 'Additive decomposition identity: the realized outcome equals
    the predictable component plus the unpredictable innovation, so the coefficient
    on the innovation must equal the negative of the ex ante coefficient on the predictable
    component when the same parameter governs both channels—this sign-flip identity
    is the identifying restriction.

    '
  cost_paid: 'The ARIMA decomposition introduces model-dependence (choice of lag order,
    stationarity assumptions); the joint regression does not achieve full statistical
    power on the predictable-component coefficient (it is within one SE of zero in
    the original application), so inference relies on the indirect channel; the GARCH-in-mean
    approach requires correct specification of the conditional variance dynamics and
    is sensitive to sub-period parameter instability.

    '
  preconditions:
  - The composite signal must be decomposable into a conditionally predictable part
    and a zero-mean unpredictable innovation via a stationary or difference-stationary
    model
  - The theoretical model must predict that the same parameter governs both the ex
    ante effect and the surprise effect (sign-flip restriction)
  - Sub-period variance estimates must be computed from sufficiently high-frequency
    data to reduce measurement error and avoid nonsynchronous contamination
  failure_modes:
  - Structural break in the decomposition parameters across sub-periods invalidates
    the ARIMA forecasts and the sign-flip identity
  - If the predictable component has negligible variance relative to the unpredictable
    innovation, the indirect inference channel lacks power
  - If the theoretical sign-flip restriction does not hold (different parameters govern
    ex ante and surprise effects), the indirect inference is invalid
  - GARCH-in-mean specification is sensitive to the choice of conditional variance
    dynamics (e.g., missing a moving-average term for microstructure effects)
sources:
- id: W1966268097
  title: Expected stock returns and volatility
  url: https://doi.org/10.1016/0304-405x(87)90026-2
solves:
- P-expected-stock-returns-and-volatility
uses:
- arima-decomposition-of-volatility-into-predictable-and-unpredicted-components
- joint-regression-on-decomposed-components-for-indirect-inference
- garch-in-mean-direct-linkage-of-conditional-variance-to-conditional-mean
breaks_obstacle:
- contemporaneous-measure-conflation-of-ex-ante-and-surprise-components
- endogenous-generated-regressor-circularity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d3c65c2dc70c
  domain_engineer:
    role: eng-03
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 55.15
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The expected market risk premium is positively related to the predictable volatility of stock returns, and this positive relation is confirmed indirectly by a reliably negative relation between unexpected stock returns and the unexpected change in volatility [s:002].
- **The Trick:** Decompose estimated monthly volatility into predictable and unpredictable components via an ARIMA model, then regress realized risk premiums on both components simultaneously—the coefficient on the unpredicted component provides indirect evidence about the effect of predictable volatility on ex ante risk premiums [s:024].
- **Counterfactual:** Without this decomposition, combining ex ante volatility with the unexpected change in volatility obscures the ex ante relation, making it impossible to detect whether expected risk premiums track predictable volatility [s:005].

## 1. What Was the Problem?

Many studies documented cross-sectional relations between risk and expected returns by measuring a stock's risk as the covariance between its return and market or macroeconomic variables [s:003]. However, the intertemporal relation between risk and expected returns remained untested: specifically, whether the expected market risk premium—the expected return on a stock market portfolio minus the risk-free interest rate—is positively related to the volatility of the stock market [s:003]. The core identification problem was that realized risk premiums embed both the expected premium (driven by ex ante volatility) and the unexpected change in volatility, so a direct regression of realized premiums on contemporaneous volatility conflates two opposing forces [s:005]. The authors needed a statistical approach that could separate the predictable component of volatility from the unpredictable component to isolate the ex ante relation [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Merton (1980) estimated the relation between the market risk premium and volatility using a model similar to the authors' framework, but he used contemporaneous rather than ex ante measures of volatility, so his measures included both ex ante volatility and the unexpected change in volatility, and he did not test whether the key parameter ρ equals zero [s:005]. The authors argue that a positive relation between expected risk premiums and ex ante volatility induces a negative relation between the unexpected premium and the unexpected change in volatility, so combining the two components obscures the ex ante relation entirely [s:005]. Additionally, Gennette and Marsh (1985) estimated a model where the prediction of this month's variance is the square of last month's risk premium, producing an estimate of γ more than five standard errors from zero, but this approach used a generated regressor that conflates the prediction mechanism with the risk premium itself [s:024]. The bottleneck was thus twofold: contemporaneous volatility measures mixed predictable and unpredictable components, and prior decompositions used endogenous predictors [s:005][s:024].

## 3. What Solution Worked

The authors deploy two complementary statistical approaches. First, they use daily S&P composite returns to compute non-overlapping monthly standard deviation estimates from January 1928 through December 1984, then decompose these into predictable and unpredictable components using a univariate ARIMA model (equation 3) [s:006][s:005]. They regress realized monthly risk premiums on the predictable component σ̂ and the unpredicted component σ̂ᵘ in a weighted least squares framework (equation 7) [s:020]. Second, they estimate GARCH-in-mean models (equations 8a and 8b) using daily risk premiums, where the conditional mean return is a direct function of the predicted conditional variance σ²ₜ from a GARCH(1,1) process [s:026][s:030]. The GARCH-in-mean approach yields a reliably positive coefficient on predicted volatility, while the ARIMA regression approach yields a reliably negative coefficient on unpredicted volatility changes—both consistent with a positive ex ante risk premium–volatility relation [s:025][s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Estimate monthly standard deviations of S&P composite returns from daily data using non-overlapping samples, which increases accuracy over rolling 12-month estimators and avoids contamination from nonsynchronous trading [s:006].
2. Fit an ARIMA model (1 − L)³ ln σ²ₘₜ = θ₀ + (1 − θ₁L − θ₂L² − θ₃L³)uₘₜ to the log of monthly variance estimates, producing conditional forecasts σ̂ₘₜ and prediction errors σ̂ᵘₘₜ [s:009][s:012].
3. Construct conditional forecasts of standard deviation and variance using lognormal correction formulas (equations 4a and 4b) that account for prediction error variance V(uₜ) [s:012].
4. Regress realized monthly risk premiums on σ̂ₘₜ (predictable) and σ̂ᵘₘₜ (unpredicted) using weighted least squares with 1/σ̂ₘₜ weights, so the coefficient γ on σ̂ᵘ captures indirect evidence of the ex ante relation [s:020][s:024].
5. The coefficient γ on unpredicted standard deviation ranges from −1.01 to −1.04 with t-statistics between −6.88 and −10.98, confirming the predicted negative sign [s:025].
6. Estimate GARCH-in-mean models where the daily risk premium mean depends on predicted conditional variance σ²ₜ from a GARCH(1,1) process with a moving average term to capture nonsynchronous trading effects [s:013][s:026].
7. The GARCH-in-mean coefficient δ for 1928–84 is .077 with standard error .022 in the standard deviation specification, and 2.521 with standard error .917 in the variance specification, both reliably positive [s:030].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example where the expected risk premium is proportional to the predictable standard deviation: E[Rₚ] = α + γ·σ̂. When an unexpected shock raises actual volatility above the forecast, the discount rate increases, reducing the present value of future cash flows and thus the current stock price, producing a negative realized premium [s:025]. The key identity is that the realized risk premium decomposes as Rₚ = α + γ·σ̂ + γ·σ̂ᵘ + ε, so regressing Rₚ on both σ̂ and σ̂ᵘ should yield the same γ with opposite signs in the two specifications [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters: true alpha and gamma (gamma matches Table 5 std dev spec [s:030])
alpha_true = 0.005
gamma_true = 0.077

# Fixed predictable and unpredicted volatility components
sigma_hat = np.array([0.04, 0.05, 0.06, 0.03, 0.07])
sigma_hat_u = np.array([0.01, -0.02, 0.005, -0.01, 0.015])

# Construct realized risk premium using the model identity:
# R_p = alpha + gamma * sigma_hat + gamma * sigma_hat_u + epsilon
# where epsilon = gamma * (sigma_hat + sigma_hat_u) so that
# R_p = alpha + 2*gamma*(sigma_hat + sigma_hat_u)
epsilon = gamma_true * (sigma_hat + sigma_hat_u)
R_p = alpha_true + gamma_true * sigma_hat + gamma_true * sigma_hat_u + epsilon

# OLS of R_p on [1, sigma_hat, sigma_hat_u] must recover (alpha, 2*gamma, 2*gamma)
X = np.column_stack([np.ones(5), sigma_hat, sigma_hat_u])
beta = np.linalg.lstsq(X, R_p, rcond=None)[0]

assert np.allclose(beta[0], alpha_true, atol=1e-10), f"alpha mismatch: {beta[0]}"
assert np.allclose(beta[1], 2 * gamma_true, atol=1e-10), f"gamma_hat mismatch: {beta[1]}"
assert np.allclose(beta[2], 2 * gamma_true, atol=1e-10), f"gamma_u mismatch: {beta[2]}"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The ARIMA regression approach (equation 7) provides little direct evidence of a relation between expected risk premiums and predictable volatility—the 1928–84 estimate of γ is .02 with a standard error of .12 in the standard deviation specification and .34 with a standard error of .94 in the variance specification, all within one standard error of zero [s:023]. The indirect evidence from the unpredicted component is strong: coefficients range from −1.01 to −1.04 with t-statistics between −6.88 and −10.98 [s:025]. The GARCH-in-mean models provide more direct positive evidence, with δ = .077 (SE .022) for the standard deviation specification and δ = 2.521 (SE .917) for the variance specification over 1928–84 [s:030]. However, the evidence does not strongly favor one specification over the other: residual variances S(ε) are smaller for the standard deviation specification and R² statistics are larger except for 1928–52, but these differences are not large [s:026]. The approach breaks down when volatility parameters are unstable across subperiods—the χ² test in Table 2 implies ARCH model parameters are not equal in 1928–52 and 1953–84, and the standard deviation of prediction errors is about one-third larger in the earlier subperiod [s:014][s:012].
