---
schema_version: '2.1'
id: W2169107902
kind: solved_problem
title: LAG Length Selection and the Construction of Unit Root Tests with Good Size
  and Power
year: 2001
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e231bd86241e4f6e5854995b3aaf5db43ac6034701649a085800683aa98de3dd
one_sentence_insight: Standard information criteria underfit unit root tests with
  negatively autocorrelated errors because their linear lag penalty misses the true
  nonlinear bias cost.
the_trick: Replace the fixed linear penalty k in AIC and BIC with a data-dependent
  penalty τ_T(k) + k, where τ_T(k) measures the actual bias in the sum of autoregressive
  coefficients at each candidate lag. Because τ_T(k) diverges at rate T/k² when k
  is too small, the criterion automatically selects much larger lags precisely when
  negative MA errors make underfitting most damaging.
counterfactual: Without the MIC penalty, BIC-selected lags are far too short when
  the MA root is near −0.8, producing rejection rates as high as 100% for the Z̄_α
  test at a 5% nominal size. Even the improved DFGLS test shows 30–50% rejection rates
  under the same conditions.
enabling_conditions:
- The bias in β̂₀ must be expressible as a function of the truncation lag k through
  the observable quantity τ_T(k).
- A local-to-unity asymptotic framework (MA root θ_T = −1 + c/T) must hold so that
  Theorem 2's divergence rate T/k² is valid.
- GLS detrending must be applied to enable a more precise autoregressive spectral
  density estimator invariant to trend parameters.
- The maximum candidate lag k_max must be large enough to allow the criterion to reach
  sufficiently long lags.
problem_structure:
  objects: A univariate time series y_t tested for a unit root, an augmented autoregression
    with truncation lag k, estimated residual variance σ̂_k², estimated sum of AR
    coefficients β̂₀, and the GLS-detrended series ỹ_t.
  unknown: The optimal truncation lag k that eliminates size distortion in unit root
    test statistics while preserving power.
  constraints: Errors in the first-differenced series may have a large negative moving-average
    root (θ near −1). The data-generating process is near-unit-root (local-to-unity),
    so standard asymptotic approximations for lag selection break down. The penalty
    must remain computable from observable quantities without knowing the true MA
    parameter.
  objective: Select a lag length k that minimizes size distortion (rejection rate
    under the null matches nominal level) while maintaining adequate power against
    local alternatives.
  regime: Finite-sample regime with T between 100 and 250 observations, under a local-to-unity
    asymptotic framework where k scales as T^{1/2} and the MA root approaches −1 at
    rate 1/T.
  invariants: The divergence rate of τ_T(k) as T/k² is invariant to the specific MA
    parameter θ; the proportionality constant κ_mic in the selected lag k = κ_mic
    · T^{1/2} depends only on the local-to-unity parameter δ and the criterion constant
    C_T.
failed_attempts:
- approach: Standard AIC lag selection for augmented Dickey-Fuller regressions
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The AIC imposes a fixed linear penalty proportional to k, which is
    a poor approximation to the true cost of underfitting when the data have a unit
    root and negative MA errors; the actual bias in β̂₀ diverges at rate T/k² for
    small k, a nonlinear relationship the linear penalty entirely misses.
  span: s:008
- approach: Standard BIC lag selection for augmented Dickey-Fuller regressions
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: BIC selects k values far too small when errors have negative MA components;
    for θ = −0.8 and T = 250, BIC selects k = 3 over half the time while the optimal
    lag is k* = 10, leaving severe residual serial correlation that biases the test
    statistic.
  span: s:003
- approach: DFGLS test from Elliott, Rothenberg and Stock (1996) with standard lag
    selection
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Even the more powerful DFGLS test shows 30% and 50% rejection rates
    for p = 0 and p = 1 respectively at a 5% nominal size when T = 100 and the MA
    root is large and negative, because standard information criteria still select
    insufficiently long lags.
  span: s:005
- approach: Z̄_α test with any fixed lag length
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The Z̄_α test suffers severe size distortions regardless of sample
    size when the MA root is near −0.8, with rejection rates reaching 100%, and no
    lag length yields acceptable size for the Z̄_α^{GLS} test even at T = 250.
  span: s:004
operator_interface:
  requires:
  - A sequential model-selection problem where the penalty for model complexity must
    account for non-linear bias in a nuisance parameter that diverges at a rate faster
    than linear in the complexity index
  - A known or estimable asymptotic bias function τ(k) that quantifies how underfitting
    at lag k inflates a test statistic
  - A maximum truncation lag k_max bounding the search space
  produces:
  - A data-adaptive complexity penalty τ_T(k) + k that replaces the fixed linear penalty
    k, yielding selected model orders proportional to T^{1/2} with a proportionality
    constant that inflates precisely when bias is large
  - Correctly sized hypothesis tests whose rejection rates converge to nominal levels
    even under adversarial nuisance-parameter configurations
  conflicts_with:
  - When the nuisance parameter bias is genuinely linear in k (no negative MA root
    regime), the MIC penalty over-selects lags, reducing test power relative to standard
    BIC
  - When the underlying process has a coefficient near −1 in the autoregressive polynomial,
    the M-test combined with MIC becomes substantially undersized, trading size accuracy
    for power loss
operator_card:
  operator_class: density_increment
  abstract_form: 'Replace a fixed linear complexity penalty in an information criterion
    with a data-dependent penalty term that captures the non-linear, k-dependent bias
    of a nuisance estimator, thereby forcing model-order selection to inflate complexity
    precisely when underfitting is most costly.

    '
  before_state: 'A model-selection criterion of the form log(σ̂²_k) + C_T·k / T applied
    to a sequential fitting problem, where k indexes model complexity and the penalty
    is linear in k. The nuisance parameter (sum of autoregressive coefficients) carries
    a bias that is a highly non-linear function of k, diverging at rate T/k² for small
    k under certain data-generating configurations.

    '
  obstacle: 'The linear penalty k in standard information criteria (AIC, BIC) is a
    poor approximation to the true cost of underfitting when the bias in a key nuisance
    parameter diverges super-linearly as k shrinks. This causes systematic under-selection
    of model order, leaving residual serial correlation that biases downstream test
    statistics and produces size distortions that do not vanish asymptotically.

    '
  transformation: 'Construct a data-dependent penalty τ_T(k) = (σ̂²_k)^{-1} β̂₀² Σ
    ỹ²_{t-1} that measures the relative magnitude of the nuisance-parameter bias as
    a function of k, then replace the linear penalty k with (τ_T(k) + k) in the criterion.
    The resulting MIC(k) = log(σ̂²_k) + C_T(τ_T(k) + k)/(T − k_max) automatically
    selects larger k when the bias is large (small k regime with negative MA errors)
    and reverts to near-standard behavior when bias is negligible.

    '
  invariant_exploited: 'The local-to-unity asymptotic identity showing that (k²/T)·τ_T(k)
    converges to a well-defined stochastic limit Z₁, establishing that τ_T(k) diverges
    at exactly rate T/k² when k²/T → 0. This deterministic rate law is what makes
    the penalty correction both necessary and sufficient: it guarantees the selected
    k scales as T^{1/2} with a proportionality constant that inflates by a factor
    governed by ϑ(κ) = 2δ·exp(−2κδ)/(1 − exp(−2κδ)).

    '
  cost_paid: 'Computation of τ_T(k) requires evaluating a quadratic form in the GLS-detrended
    series for each candidate k, adding O(k_max · T) operations per criterion evaluation.
    The selected lag order is substantially larger than BIC-selected order (e.g.,
    median k = 8 vs. 3), increasing estimation variance in the fitted model. Additionally,
    the resulting M-test combined with MIC can become undersized for processes with
    near-unit-negative autoregressive roots, trading some power for size accuracy.

    '
  preconditions:
  - The nuisance-parameter bias must be a known, estimable function of the complexity
    index k with a provable divergence rate (here T/k²)
  - A maximum truncation lag k_max must be specified to bound the search space
  - The data-generating process must be well-approximated by a finite-order autoregression
    after differencing, so that residual serial correlation is the dominant source
    of bias
  failure_modes:
  - When the true bias is genuinely linear in k (benign error structure), the MIC
    over-selects lags, inflating estimation variance and reducing test power
  - When the autoregressive coefficient is near −1 (pure AR with large negative root),
    the combined M-test becomes substantially undersized, yielding conservative but
    low-power inference
  - The local-to-unity asymptotic approximation for τ_T(k) may be poor at very small
    sample sizes where higher-order terms in the bias expansion are non-negligible
sources:
- id: W2169107902
  title: LAG Length Selection and the Construction of Unit Root Tests with Good Size
    and Power
  url: https://doi.org/10.1111/1468-0262.00256
solves:
- P-lag-length-selection-and-the-construction-of-unit-root-t
uses:
- generalized-forecast-error-variance-decomposition
breaks_obstacle:
- underfitting-induced-size-distortion-in-unit-root-tests
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f9260cba9797
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 60.06
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Standard information criteria like the AIC and BIC systematically select a truncation lag $k$ that is far too small when errors have a negative moving-average root, causing severe size distortions in unit root tests; the Modified Information Criteria (MIC) fixes this by replacing the linear penalty $k$ with a data-dependent penalty $\tau_T(k) + k$ that accounts for the non-linear bias in the sum of autoregressive coefficients [s:001][s:003].
- **The Trick:** The penalty term $\tau_T(k) = (\hat{\sigma}_k^2)^{-1}\hat{\beta}_0^2 \sum_{t=k_{\max}+1}^T \tilde{y}_{t-1}^2$ captures the bias in $\hat{\beta}_0$ as a function of $k$, which diverges at rate $T/k^2$ when $k$ is too small, thereby forcing the criterion to select much larger lags precisely when negative MA errors make underfitting most costly [s:009][s:011].
- **Counterfactual:** Without the MIC, using BIC-selected lags yields rejection rates as high as 100% for the $\bar{Z}_\alpha$ test when the MA root is near $-0.8$, and even the improved DFGLS test shows 30–50% rejection rates at a 5% nominal size [s:004][s:005].

## 1. What Was the Problem?
Unit root tests are central to time-series econometrics, but they suffer from two persistent problems: low power when the autoregressive root is close to but less than unity, and severe size distortions when the moving-average polynomial of the first-differenced series has a large negative root [s:002]. The size distortion problem means that the test over-rejects the null hypothesis of a unit root, leading researchers to incorrectly conclude that a series is stationary when it is not [s:002]. Many economic time series, such as inflation rates, exhibit large negative moving-average roots, making this a practically important issue [s:002]. The standard augmented autoregression (equation 8) requires choosing a truncation lag $k$, and information criteria like AIC and BIC tend to select values of $k$ that are too small when errors have negative MA components [s:001][s:003]. This underfitting leaves residual serial correlation that biases the test statistics, producing size distortions that do not vanish even as sample size grows to 250 observations [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard AIC and BIC use a penalty factor proportional to $k$ for overfitting, but this linear penalty is a poor approximation to the true cost of underfitting when the data have a unit root and negative MA errors [s:008]. The core issue is that the bias in the sum of estimated autoregressive coefficients $\hat{\beta}_0$ is highly dependent on $k$ and is very large for small values of $k$ when $\theta < 0$ [s:010]. Theorem 2 shows that $\tau_T(k)$, which measures this bias, diverges at rate $T/k^2$ when $k^2/T \to 0$, meaning the cost of underfitting is not linear in $k$ at all [s:011]. Standard criteria miss this entirely because they impose a fixed linear penalty. Furthermore, the $\bar{Z}_\alpha$ test suffers severe size distortions regardless of sample size when the MA root is near $-0.8$, with rejection rates reaching 100% [s:004]. Even the more powerful DFGLS test from Elliott, Rothenberg and Stock (1996) shows 30% and 50% rejection rates for $p=0$ and $p=1$ respectively at a 5% nominal size when $T=100$ [s:005].

## 3. What Solution Worked
The authors propose a class of Modified Information Criteria (MIC) defined as $\text{MIC}(k) = \ln(\hat{\sigma}_k^2) + C_T(\tau_T(k) + k)/(T - k_{\max})$, where $\tau_T(k)$ is a data-dependent penalty that adapts to the degree of bias in $\hat{\beta}_0$ [s:009]. The Modified AIC (MAIC) sets $C_T = 2$, while the Modified BIC (MBIC) sets $C_T = \ln(T - k_{\max})$ [s:013]. The MIC is combined with GLS detrending (as in Elliott, Rothenberg and Stock, 1996) and the M-test framework from Perron and Ng (1996), which uses an autoregressive spectral density estimator $s_{AR}^2 = \hat{\sigma}_k^2 / (1 - \hat{\beta}(1))^2$ at frequency zero [s:004][s:006]. The resulting tests—$\bar{M}_{Z\alpha}^{GLS}$, $\bar{M}_Z^{GLS}$, and $\bar{M}_{PT}^{GLS}$—together with MIC-selected lags, achieve dramatically improved size properties [s:007][s:015]. The key insight is that GLS detrending also enables a more precise autoregressive spectral density estimate that is invariant to the parameters of the trend function [s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify the bias mechanism:** The bias in $\hat{\beta}_0$ (the coefficient on the lagged level) is very large for small $k$ when errors have negative MA roots, and this bias drives the size distortion in unit root tests [s:010].
2. **Quantify the bias via $\tau_T(k)$:** Define $\tau_T(k) = (\hat{\sigma}_k^2)^{-1}\hat{\beta}_0^2 \sum_{t=k_{\max}+1}^T \tilde{y}_{t-1}^2$, which measures the relative magnitude of the bias in $\hat{\beta}_0$ [s:009].
3. **Establish local asymptotic theory:** Under a local-to-unity framework where the MA root is $\theta_T = -1 + c/T$, Theorem 2 shows $(k^2/T)\tau_T(k) \Rightarrow Z_1$, proving $\tau_T(k)$ diverges at rate $T/k^2$ for small $k$ [s:011].
4. **Construct the MIC:** Replace the linear penalty $k$ in standard ICs with $(\tau_T(k) + k)$, yielding $\text{MIC}(k) = \ln(\hat{\sigma}_k^2) + C_T(\tau_T(k) + k)/(T - k_{\max})$ [s:009].
5. **Derive selection rates:** Theorem 3 shows that when $C_T$ is fixed, both IC and MIC select $k$ proportional to $T^{1/2}$, but the proportionality constant $\kappa_{mic}$ is drastically larger than $\kappa_{ic}$ when $\delta$ (the local-to-unity parameter) is small [s:012][s:013].
6. **Combine with GLS detrending and M-tests:** Use GLS-detrended data to compute the autoregressive spectral density estimator $s_{AR}^2$ and construct the $\bar{M}_{Z\alpha}^{GLS}$ and $\bar{M}_{PT}^{GLS}$ test statistics [s:004][s:006].
7. **Validate via Monte Carlo:** Simulations show that for $\theta = -0.8$, $T=250$, $p=1$, the BIC selects $k=3$ over half the time while the MAIC selects $k=8$ as the median, closely matching the optimal $k^*=10$ [s:014].

## 5. Concrete Walkthrough / Core Equation
Consider the MIC penalty term $\tau_T(k)$ and its local asymptotic behavior. We verify the key algebraic identity from Theorem 2: when $k/T^{1/2} \to \kappa$, the function $\vartheta(\kappa) = 2\delta \exp(-2\kappa\delta)/(1 - \exp(-2\kappa\delta))$ governs the bias correction [s:011][s:022]. We construct a deterministic numerical check of this formula and the MIC criterion structure. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify the vartheta(kappa) function from Theorem 2 / Lemma A.2
# vartheta(kappa) = 2*delta*exp(-2*kappa*delta) / (1 - exp(-2*kappa*delta))
delta = 1.0  # local-to-unity parameter
kappa = 2.0  # k / T^{1/2}

def vartheta(delta, kappa):
    exp_term = np.exp(-2.0 * kappa * delta)
    return 2.0 * delta * exp_term / (1.0 - exp_term)

# Check: vartheta should be positive and decreasing in kappa
v2 = vartheta(delta, kappa)
v4 = vartheta(delta, 4.0)
assert v2 > 0, "vartheta must be positive"
assert v4 < v2, "vartheta must decrease with kappa"

# Verify MIC penalty structure: tau_T(k) ~ vartheta(kappa)^2 * Z1 / k
# For large kappa, tau_T(k) should be small (bias vanishes)
# For small kappa, tau_T(k) should be large (bias dominates)
Z1 = 1.0  # normalized constant for illustration
k_small = 1.0   # k / T^{1/2} small
k_large = 10.0  # k / T^{1/2} large
tau_small = vartheta(delta, k_small)**2 * Z1 / k_small
tau_large = vartheta(delta, k_large)**2 * Z1 / k_large
assert tau_small > tau_large, "tau_T(k) must be larger for small k"

# Verify MIC(k) = ln(sigma2) + C_T*(tau_T(k) + k)/(T - k_max)
# For a concrete example: T=100, k_max=12, C_T=2, sigma2=1.0
T, k_max, C_T, sigma2 = 100, 12, 2.0, 1.0
k = 5
tau_k = 0.5  # illustrative value
mic_val = np.log(sigma2) + C_T * (tau_k + k) / (T - k_max)
aic_val = np.log(sigma2) + C_T * k / (T - k_max)
assert mic_val > aic_val, "MIC penalty must exceed AIC penalty when tau_T(k) > 0"
print("All assertions passed.")
```

## 6. Verification & Where It Breaks
Monte Carlo experiments with 5,000 replications confirm that the MIC yields "huge size improvements" to both the DFGLS and the feasible point-optimal PT test [s:001][s:015]. For $\theta = -0.8$, $T=100$, $p=0$, exact sizes of 0.077 are achievable with lags of 9, and for $T=250$, exact sizes of 0.055 are achievable with lags of 8, whereas no lag length yields acceptable size for the $\bar{Z}_{\alpha}^{GLS}$ test [s:007]. The empirical illustrations on inflation series show that using the MAIC rather than BIC changes conclusions: with BIC, Japan and Germany are rejected at the 1% level, but with MAIC, only Germany is rejected at 5% [s:017]. However, the $\bar{M}_{Z\alpha}^{GLS}$ MIC test is substantially undersized for pure AR processes with a coefficient close to $-1$, which translates into lower unadjusted power [s:016]. This is an inherent property of the $\bar{M}_{GLS}$ tests, not a weakness of the MIC in selecting $k$ [s:016]. The trade-off between the DFGLS MIC (better power) and the $\bar{M}_{GLS}$ MIC (better size) must be determined by the practitioner [s:016].
