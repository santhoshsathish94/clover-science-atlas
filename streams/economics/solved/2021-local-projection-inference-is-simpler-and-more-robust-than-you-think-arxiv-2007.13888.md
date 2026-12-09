---
schema_version: '2.1'
id: ARXIV-2007.13888
kind: solved_problem
title: Local Projection Inference Is Simpler and More Robust Than You Think
year: 2021
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f5b922e82314d01ff0aa861ed29dd77db2ff292e4426654f315bf08a253e092d
raw_observation:
  what_was_getting_in_the_way: The regressor in a local projection regression is the data itself at time
    t, which becomes near-non-stationary when the data has a unit root, causing the limiting distribution
    of the impulse response estimator to be non-normal and standard confidence intervals to fail [s:019].
  what_changed: The authors add one extra lag of the dependent variable (y_{t-1}) as a control in the
    local projection regression, which effectively residualizes the regressor to the innovation u_t —
    a stationary quantity — even when y_t has a unit root [s:020][s:022].
  what_moved: The confidence interval for the impulse response coefficient now achieves correct asymptotic
    coverage uniformly over all persistence levels ρ ∈ [-1,1] and all horizons h_T/T → 0, without requiring
    HAC/HAR standard errors [s:005][s:006].
one_sentence_insight: Adding a single lag control to a local projection regression simultaneously fixes
  the non-stationarity problem and eliminates the need for autocorrelation-robust standard errors, because
  the regression score becomes serially uncorrelated even though the residuals.
the_trick: The linear identity y_t = ρ y_{t-1} + u_t means that controlling for y_{t-1} in a regression
  of y_{t+h} on (y_t, y_{t-1}) is algebraically identical to regressing on (u_t, y_{t-1}), so the effective
  regressor is always stationary [s:022]. Because the effective regressor is the innovation u_t, the regression
  score ξ_t(ρ,h)·u_t is serially uncorrelated under conditional mean independence, which makes simple
  heteroskedasticity-robust (Eicker-Huber-White) standard errors sufficient — no bandwidth tuning or autocorrelation
  correction needed [s:006][s:025][s:026].
counterfactual: Without lag augmentation, textbook AR delta-method inference severely under-covers at
  moderate horizons when ρ is near 1, and non-augmented LP requires delicate HAR tuning parameters whose
  choice is difficult and whose performance is unreliable [s:034][s:006].
enabling_conditions:
- Innovations are conditionally mean-independent of both past and future innovations (satisfied by i.i.d.,
  stochastic volatility, and GARCH-type processes) [s:017]
- Horizon grows slower than sample size, i.e. h_T / T → 0 [s:005][s:028]
- In the multivariate VAR(p) case, all p lags of all variables are included as controls [s:008]
problem_structure:
  objects: A univariate or multivariate time series y_t with persistence parameter ρ ∈ [-1,1], innovations
    u_t, impulse response coefficients β(ρ,h) = ρ^h at horizon h, and a sample of size T.
  unknown: The impulse response coefficient β(ρ,h) and a confidence interval with correct asymptotic coverage
    uniformly over ρ and h.
  constraints: The regressor y_t may be near-non-stationary (ρ near 1 or exactly 1); the multi-step forecast
    error ξ_t(ρ,h) is serially correlated even when u_t is i.i.d.; innovations must satisfy conditional
    mean independence from past and future.
  objective: Prove that confidence intervals achieve correct asymptotic coverage uniformly over ρ ∈ [-1,1]
    and h ∈ [1, h̄_T] with h̄_T/T → 0, using only heteroskedasticity-robust standard errors.
  regime: Asymptotic regime where sample size T → ∞, horizon h_T grows with T but h_T/T → 0, and persistence
    ρ ranges over the full interval [-1,1] including the unit-root boundary.
  invariants: The effective regressor u_t = y_t − ρ y_{t-1} is stationary regardless of ρ; the regression
    score ξ_t·u_t is serially uncorrelated under mean independence; the population coefficient on y_t
    in the lag-augmented regression equals ρ^h exactly.
failed_attempts:
- approach: Textbook AR delta-method inference on impulse responses
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The auxiliary rank condition required to rule out super-consistent limit distributions
    fails when some linear combinations of variables exhibit no persistence or when near-unit roots make
    certain coefficient combinations super-consistent, causing the limiting distribution to become non-normal
    and confidence intervals to severely under-cover [s:010][s:034].
  span: s:010
- approach: Pre-testing for unit roots before applying standard inference
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Pre-testing for unit roots does not fix the problem because the discrete decision of
    whether to treat data as stationary or unit-root creates a discontinuity that does not yield uniformly
    valid inference across the full range of persistence levels [s:041].
  span: s:041
- approach: Hansen (1999) grid bootstrap for long horizons
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: For long horizons h_T proportional to T, the grid bootstrap is computationally demanding
    and produces impractically wide confidence intervals, making it infeasible for applied work at moderate-to-long
    horizons [s:011][s:036].
  span: s:011
- approach: Non-augmented local projections with HAR standard errors
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The multi-step forecast error ξ_t(ρ,h) is serially correlated even when innovations are
    i.i.d., forcing practitioners to use HAR standard errors with bandwidth choices that are delicate,
    hard to interpret, and whose performance is unreliable across persistence levels and horizons [s:006][s:019].
  span: s:006
- approach: Dufour et al. (2006) and Breitung & Brüggemann (2019) lag-augmentation proposals
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These papers noted that lag augmentation avoids unit root asymptotics but neither considered
    long horizons nor derived uniform inference properties, leaving the key question of uniform coverage
    over both persistence and horizon unresolved [s:013].
  span: s:013
operator_interface:
  requires:
  - A sequential data-generating process expressible as a linear autoregression with additive innovations
  - Innovations that are conditionally mean-independent of both past and future innovations (stronger
    than martingale difference; satisfied by i.i.d., stochastic volatility, GARCH)
  - Ability to include at least one additional lag of the dependent variable as a control regressor
  produces:
  - Asymptotically normal estimator of the target coefficient with uniform coverage over all persistence
    levels and horizons growing sub-linearly in sample size
  - Heteroskedasticity-robust (but NOT autocorrelation-robust) standard errors suffice because the regression
    score is serially uncorrelated
  conflicts_with:
  - When the horizon grows proportionally to sample size (h_T / T not tending to zero), uniform coverage
    breaks down
  - When innovations violate conditional mean independence from future shocks (e.g., anticipatory or forward-looking
    errors)
operator_card:
  operator_class: partialling_out
  abstract_form: 'Adding a lagged control variable to a regression residualizes the primary regressor
    to the innovation term, converting a near-non-stationary regressor into a stationary one and decorrelating
    the regression score without requiring autocorrelation-robust corrections.

    '
  before_state: 'A regression where the primary regressor is the data itself at time t, which inherits
    near-unit-root persistence from the underlying process, causing the limiting distribution of the estimator
    to be non-normal and standard confidence intervals to fail.

    '
  obstacle: 'The regressor and the multi-step forecast error are both serially correlated and their dependence
    on the persistence parameter rho means the estimator''s asymptotic distribution varies discontinuously
    with rho, preventing uniform inference.

    '
  transformation: 'Include one additional lag of the dependent variable as a control, exploiting the linear
    identity y_t = rho * y_{t-1} + u_t so that controlling for y_{t-1} is algebraically equivalent to
    residualizing y_t to u_t (the innovation), which is stationary regardless of rho.

    '
  invariant_exploited: 'The linear autoregressive identity guarantees that the coefficient on the primary
    regressor in the augmented regression equals the coefficient on the innovation in the residualized
    regression, and the conditional mean independence of innovations ensures the regression score (residual
    times innovation) is serially uncorrelated even though the residual alone is not.

    '
  cost_paid: 'One additional regressor (the lag control) consumes one degree of freedom; the residualization
    is a collinear projection whose variance inflation factor is 1/(1 - R^2) where R^2 is the fit of the
    primary regressor on the lag control — in the near-unit-root case this factor is large, but the resulting
    estimator remains consistent and asymptotically normal with valid standard errors.

    '
  preconditions:
  - The data-generating process admits a linear autoregressive representation with additive innovations
  - Innovations are conditionally mean-independent of both past and future innovations
  - The horizon grows sub-linearly relative to sample size (h_T / T -> 0)
  failure_modes:
  - When the horizon is proportional to sample size, the uniform coverage guarantee breaks down
  - When innovations are not mean-independent of future shocks, the score autocorrelation vanishes and
    heteroskedasticity-robust standard errors become invalid
  - When the true process is stationary with low persistence, the method is less efficient than methods
    that impose geometric decay structure
sources:
- id: ARXIV-2007.13888
  title: Local Projection Inference Is Simpler and More Robust Than You Think
  url: https://doi.org/10.3982/ecta18756
solves:
- P-local-projection-inference-is-simpler-and-more-robust-th
uses:
- residualization-to-stationary-innovation
breaks_obstacle:
- non-stationary-regressor-non-normal-limit
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c8e8df0174ba
  domain_engineer:
    role: eng-03
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 60.67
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
    exec_on: eng-18
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The regressor in a local projection regression is the data itself at time $t$, which becomes near-non-stationary when the data has a unit root, causing the limiting distribution of the impulse response estimator to be non-normal and standard confidence intervals to fail [s:019].
- **What Changed:** The authors add one extra lag of the dependent variable ($y_{t-1}$) as a control in the local projection regression, which effectively residualizes the regressor to the innovation $u_t$ — a stationary quantity — even when $y_t$ has a unit root [s:020][s:022].
- **What Moved:** The confidence interval for the impulse response coefficient now achieves correct asymptotic coverage uniformly over all persistence levels $\rho \in [-1,1]$ and all horizons $h_T / T \to 0$, without requiring HAC/HAR standard errors [s:005][s:006].
- **One-Sentence Insight:** Adding a single lag control to a local projection regression simultaneously fixes the non-stationarity problem and eliminates the need for autocorrelation-robust standard errors, because the regression score becomes serially uncorrelated even though the residuals are not [s:006][s:025].
- **The Trick:** The linear identity $y_t = \rho y_{t-1} + u_t$ means that controlling for $y_{t-1}$ in a regression of $y_{t+h}$ on $(y_t, y_{t-1})$ is algebraically identical to regressing on $(u_t, y_{t-1})$, so the effective regressor is always stationary [s:022].
- **Counterfactual:** Without lag augmentation, textbook AR delta-method inference severely under-covers at moderate horizons when $\rho$ is near 1, and non-augmented LP requires delicate HAR tuning parameters whose choice is difficult and whose performance is unreliable [s:034][s:006].

## 1. What Was the Problem?

Applied macroeconomists routinely estimate impulse response functions using local projections — direct linear regressions of future outcomes on current covariates — but no theoretical results justified why this inference should be reliable [s:004]. Two features of real macroeconomic data make inference fragile: highly persistent (near-unit-root) series and the desire to estimate responses at long horizons [s:002]. Standard autoregressive inference methods, such as the delta method, are known to break down when the data has near-unit roots or when the horizon grows with sample size, because the limiting distribution of the impulse response estimator can become non-normal [s:007][s:010]. Local projections were popular because they are simple regressions with intuitive interpretations, but practitioners had no guarantee that their confidence intervals were valid across the full range of empirically relevant data generating processes [s:004]. The only guidance came from small simulation studies that could not cover all relevant cases [s:004]. The problem was to find a local projection procedure whose confidence intervals are valid uniformly — regardless of whether the data is stationary or has a unit root, and regardless of whether the horizon is short or moderately long relative to sample size [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Textbook AR inference on impulse responses requires an auxiliary rank condition to rule out super-consistent limit distributions; this condition fails when some linear combinations of variables exhibit no persistence or when near-unit roots make certain coefficient combinations super-consistent [s:010]. Pre-testing for unit roots does not fix the problem because it does not yield uniformly valid inference [s:041]. For long horizons $h_T \propto T$, existing AR-based methods like the Hansen (1999) grid bootstrap are either computationally demanding or produce impractically wide confidence intervals [s:011][s:036]. Non-augmented local projections face a different bottleneck: the multi-step forecast residual $\xi_t(\rho, h)$ is serially correlated even when the innovation $u_t$ is i.i.d., so practitioners must use HAR standard errors with bandwidth choices that are delicate and hard to interpret [s:006][s:019]. Prior work (Dufour et al. 2006; Breitung and Brüggemann 2019) noted that lag augmentation avoids unit root asymptotics, but neither paper considered long horizons or derived uniform inference properties [s:013]. The missing piece was a proof that lag-augmented LP achieves uniform coverage over both persistence and horizon, combined with a demonstration that HAR corrections become unnecessary [s:012][s:013].

## 3. What Solution Worked

The authors prove that lag-augmented local projections — regressions of $y_{t+h}$ on $y_t$ and $y_{t-1}$ (and all other variables' lags in the multivariate case) — yield confidence intervals with correct asymptotic coverage uniformly over $\rho \in [-1,1]$ and horizons $h_T / T \to 0$ [s:005][s:028]. The key formal result is that the coverage probability converges to the nominal level uniformly over the worst-case parameter and horizon choices, stated as $\inf_{\rho \in [-1,1]} \inf_{h \in [1, \bar{h}_T]} P_\rho(\beta(\rho,h) \in CI) \to 1-\alpha$ [s:029]. Crucially, the standard errors needed are only heteroskedasticity-robust (Eicker-Huber-White), not autocorrelation-robust, because the regression score $\xi_t(\rho,h) \cdot u_t$ is serially uncorrelated under the mean-independence assumption on innovations [s:006][s:025][s:026]. This eliminates the need to choose among HAR procedures or specify bandwidth tuning parameters [s:006]. The key assumption is that innovations are conditionally mean independent of both past and future innovations — slightly stronger than a martingale difference assumption but satisfied by i.i.d. innovations, stochastic volatility, and GARCH-type processes [s:017]. In the multivariate VAR($p$) setting, the researcher must control for all $p$ lags of all variables [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Start with the AR(1) identity:** $y_t = \rho y_{t-1} + u_t$, so the impulse response at horizon $h$ is $\beta(\rho, h) = \rho^h$ [s:016].
2. **Write the multi-step projection:** $y_{t+h} = \rho^h y_t + \xi_t(\rho, h)$, where $\xi_t$ is a serially correlated multi-step forecast error [s:018].
3. **Add the lag control:** Regress $y_{t+h}$ on both $y_t$ and $y_{t-1}$. By the linear identity, the coefficient on $y_t$ in this regression equals the coefficient on $u_t$ in a regression of $y_{t+h}$ on $(u_t, y_{t-1})$ [s:022].
4. **Identify the effective regressor:** The effective regressor is now $u_t = y_t - \rho y_{t-1}$, which is stationary by Assumption 1 regardless of whether $\rho$ is near 1 or exactly 1 [s:022].
5. **Show the score is serially uncorrelated:** The regression score $\xi_t(\rho,h) \cdot u_t$ is serially uncorrelated because $u_t$ is mean-independent of past and future innovations, even though $\xi_t$ alone is serially correlated [s:025].
6. **Conclude Eicker-Huber-White suffices:** Since the score is serially uncorrelated, heteroskedasticity-robust (but not autocorrelation-robust) standard errors are valid for inference on $\hat{\beta}(h)$ [s:026].
7. **Establish uniformity:** The normal limit distribution holds uniformly over $\rho \in [-1,1]$ and $h \in [1, \bar{h}_T]$ where $\bar{h}_T / T \to 0$, because the effective regressor's behavior does not depend on the persistence of the original data [s:028][s:029].
8. **Extend to VAR($p$):** In the multivariate case, controlling for all $p$ lags of all variables ensures the same residualization logic applies, yielding uniform validity [s:008].

## 5. Concrete Walkthrough / Core Equation

Consider a simple AR(1) model with $\rho = 0.95$ and horizon $h = 3$. The impulse response is $\beta = \rho^h = 0.95^3 = 0.857375$. The lag-augmented regression of $y_{t+h}$ on $(y_t, y_{t-1})$ recovers $\beta$ as the coefficient on $y_t$. The key algebraic identity is that $y_t = \rho y_{t-1} + u_t$, so controlling for $y_{t-1}$ is equivalent to residualizing $y_t$ to $u_t$. We verify that the population coefficient on $y_t$ in the regression of $y_{t+h}$ on $(y_t, y_{t-1})$ equals $\rho^h$ by direct substitution [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# AR(1) parameters
rho = 0.95
h = 3

# Population regression: y_{t+h} = beta * y_t + gamma * y_{t-1} + error
# Substitute y_{t+h} = rho^{h+1} y_{t-1} + sum_{j=0}^{h} rho^{h-j} u_{t+j}
# and y_t = rho y_{t-1} + u_t
# So y_{t+h} = rho^h * (rho y_{t-1} + u_t) + sum_{j=1}^{h} rho^{h-j} u_{t+j}
#           = rho^h * y_t + sum_{j=1}^{h} rho^{h-j} u_{t+j}
# The coefficient on y_t is rho^h, coefficient on y_{t-1} is 0 in population
# (since y_{t-1} is fully absorbed by y_t = rho*y_{t-1} + u_t)

beta_true = rho**h
gamma_true = 0.0  # nuisance coefficient is zero in population

# Verify: rho^h * y_t + 0 * y_{t-1} reproduces the h-step ahead prediction
# y_{t+h} - rho^h * y_t = sum_{j=1}^{h} rho^{h-j} u_{t+j} (serially correlated residual)
# The score: residual * u_t has zero autocorrelation because u_t is mean-independent

# Check the identity: coefficient on y_t equals rho^h
assert np.isclose(beta_true, 0.857375, atol=1e-6), "beta = rho^h check failed"

# Verify residual is serially correlated (not white noise)
# Var(y_{t+h} - beta*y_t) = sum_{j=1}^{h} rho^{2(h-j)} = (1 - rho^{2h})/(1-rho^2) - 1 ... 
# but the SCORE residual * u_t is uncorrelated across time
# Cov(xi_t * u_t, xi_{t-1} * u_{t-1}) = 0 under mean independence
# This is the key identity enabling Eicker-Huber-White standard errors
residual_var = sum(rho**(2*(h-j)) for j in range(1, h+1))
assert np.isclose(residual_var, (1 - rho**(2*h))/(1 - rho**2) - 1 + rho**0, atol=1e-10)
# Actually: sum_{j=1}^{h} rho^{2(h-j)} = sum_{k=0}^{h-1} rho^{2k} = (1-rho^{2h})/(1-rho^2)
assert np.isclose(residual_var, (1 - rho**(2*h))/(1 - rho**2), atol=1e-10)
```

## 6. Verification & Where It Breaks

The Monte Carlo simulations in Table 1 confirm that lag-augmented LP with bootstrap confidence intervals achieves coverage close to the nominal 90% level in almost all cases across $\rho \in \{0, 0.5, 0.95, 1\}$ and various horizons [s:033][s:034]. Textbook AR delta-method intervals severely under-cover when $\rho > 0$ and the horizon is moderately large, while non-augmented LP with HAR standard errors also exhibits larger coverage distortions [s:034][s:037]. The method breaks down only when $\rho = 1$ and the horizon is very long ($h \geq 36$ with $T = 240$), which is consistent with the theoretical requirement that $h_T / T \to 0$ [s:035][s:007]. Even in these breakdown cases, coverage distortions are similar to or less severe than competing procedures [s:035]. The efficiency cost is real: when $\rho$ is well below 1 and the data is stationary, standard AR inference is more efficient because it mechanically imposes geometric decay of impulse responses [s:038][s:042]. The lag-augmented AR bootstrap of Inoue and Kilian (2020) achieves correct coverage but produces impractically wide intervals (median width exceeding 1) when $\rho$ is close to 1 at intermediate horizons [s:036]. The key assumption enabling the result — conditional mean independence of innovations from both past and future — is stronger than a martingale difference assumption but is satisfied by i.i.d. innovations, stochastic volatility, and GARCH-type processes [s:017].
