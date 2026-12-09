---
schema_version: '2.1'
id: W2694190980
kind: solved_problem
title: 'Volatility estimation for Bitcoin: A comparison of GARCH models'
year: 2017
streams:
- economics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 532dc90d0be9e204dcadcb2d9ed8b362ae79950ac016f1ecfdfc091ad89d01f2
one_sentence_insight: Bitcoin's volatility is best modelled by a CGARCH(1,1) specification
  that separates short-run transitory variance from long-run permanent variance.
the_trick: Decompose the conditional variance into two distinct components—a transitory
  (short-run) deviation and a permanent (long-run) level—each following its own GARCH-type
  dynamic, rather than forcing a single-component model to absorb both types of volatility
  behaviour simultaneously. This two-component architecture lets the model track Bitcoin's
  persistent long-memory fluctuations and its sudden speculative spikes without one
  dynamic distorting the other.
counterfactual: Without the two-component decomposition, any single-component GARCH-type
  model (GARCH, EGARCH, TGARCH, APARCH) must compress both persistent and transitory
  volatility into one equation, yielding lower log-likelihood and worse information-criterion
  scores. The researcher would lack a specification capable of capturing the full
  volatility structure that Bitcoin's market exhibits.
enabling_conditions:
- Daily closing price series long enough (2267 observations) to estimate multi-component
  variance dynamics reliably
- Confirmed presence of conditional heteroskedasticity via ARCH(5) test before model
  fitting
- Stationarity of the return series verified by ADF and PP unit-root tests
- Availability of multiple information criteria (AIC, BIC, HQ) to penalise over-parameterisation
  during model selection
problem_structure:
  objects: Daily log-return series of an asset (Bitcoin) exhibiting conditional heteroskedasticity;
    six competing GARCH-type variance specifications (GARCH, EGARCH, TGARCH, APARCH,
    CGARCH, ACGARCH) each paired with an AR(1) conditional mean equation.
  unknown: The conditional variance process—specifically, which variance decomposition
    (single-component vs. two-component) best describes the time-varying volatility
    of Bitcoin returns over the full sample period.
  constraints: Return series must be stationary (no unit root). Residuals must exhibit
    no remaining ARCH effects and no autocorrelation. All estimated parameters must
    be statistically significant. Model complexity is penalised via information criteria
    to prevent overfitting.
  objective: Identify the GARCH-type variance specification that maximises log-likelihood
    while minimising AIC, BIC, and HQ, subject to passing residual diagnostic tests
    (ARCH(5), Ljung-Box Q(10)).
  regime: Finite-sample daily financial time series (2267 observations, July 2010–October
    2016) in a highly speculative, non-stationary-variance asset market with long-memory
    volatility characteristics.
  invariants: The conditional variance h_t must remain positive at all times. The
    decomposition identity h_t = q_t + s_t must hold exactly, where q_t is the long-run
    component and s_t is the short-run deviation. Total variance explained must be
    non-negative.
failed_attempts:
- approach: Single-component linear GARCH model applied to Bitcoin returns
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A single-component GARCH model forces all volatility dynamics—both
    persistent long-run trends and transitory short-run spikes—into one variance equation,
    which cannot simultaneously capture the two distinct temporal scales present in
    Bitcoin's volatility.
  span: s:005
- approach: Exponential GARCH (EGARCH) model applied to Bitcoin returns
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: EGARCH captures asymmetry (leverage effects) but still relies on
    a single variance component, leaving it unable to represent the long-memory and
    persistent volatility structure that Bitcoin exhibits alongside transitory fluctuations.
  span: s:005
- approach: Threshold GARCH (TGARCH) model applied to Bitcoin returns
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: TGARCH introduces threshold-based asymmetry but remains a single-component
    specification, failing to separate the permanent and transitory variance components
    that Bitcoin's volatility requires.
  span: s:005
- approach: Sub-period splitting of the Bitcoin sample (Bouoiyour and Selmi, 2015,
    2016)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Splitting the sample into sub-periods avoids the question of which
    model best explains Bitcoin volatility over the entire period since its introduction,
    leaving no unified model-selection framework applied to the full dataset.
  span: s:005
operator_interface:
  requires:
  - A time-series exhibiting conditional heteroskedasticity (ARCH effects confirmed
    by test)
  - A stationary return series (unit-root tests reject non-stationarity)
  - A candidate set of variance specifications spanning single- and multi-component
    families
  produces:
  - A selected variance model with validated residual diagnostics (no remaining ARCH
    effects, no autocorrelation)
  - Decomposed long-run and short-run variance components with distinct dynamic parameters
  conflicts_with:
  - Non-stationary input series (unit root not rejected)
  - Series with no conditional heteroskedasticity (ARCH test fails to reject)
  - Regimes requiring higher-order or non-GARCH nonlinear variance dynamics beyond
    first-order specifications
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a single noisy aggregate signal into additive long-run
    (persistent) and short-run (transitory) sub-components, each governed by its own
    dynamic process, then select the best decomposition from a candidate set via penalised
    information criteria.

    '
  before_state: 'A single-component model must simultaneously capture both persistent
    and transitory dynamics of a heteroskedastic variance process, leading to systematic
    misfit and inferior information criteria.

    '
  obstacle: 'A univariate variance specification lacks sufficient degrees of freedom
    to separately track slow-moving structural variance and fast-mean-reverting fluctuations,
    causing all single-component candidates to underfit relative to the data''s true
    multi-scale structure.

    '
  transformation: 'Split the conditional variance h_t into q_t (long-run, slowly varying)
    and s_t = h_t - q_t (short-run, transitory), assign independent autoregressive-type
    dynamics to each component, and select among candidate decompositions by minimising
    AIC/BIC/HQ over the full sample.

    '
  invariant_exploited: 'Additive variance decomposition identity h_t = q_t + s_t,
    which is exact and lossless; the two components evolve on distinct temporal scales,
    so their superposition reconstructs the full variance without information loss.

    '
  cost_paid: 'Additional model parameters (two sets of GARCH coefficients instead
    of one), increasing estimation variance and requiring longer time series for reliable
    fitting; risk of overfitting if sample is short relative to parameter count.

    '
  preconditions:
  - Input series is stationary (confirmed by unit-root tests)
  - Conditional heteroskedasticity is present (ARCH test rejects homoskedasticity)
  - Candidate model set includes at least one multi-component variance specification
  - Sample length is sufficient relative to total parameter count across all candidates
  failure_modes:
  - If the true variance process has only one temporal scale, the extra parameters
    of the two-component model add noise without improving fit, and information criteria
    may still favour it due to sample-specific fluctuations.
  - If heteroskedasticity is driven by higher-order nonlinearities (e.g., regime switches,
    jumps) not captured by any first-order GARCH-type component, the decomposition
    improves fit marginally but fails diagnostic checks.
  - Out-of-sample regime changes (structural breaks) invalidate the estimated long-run
    component, causing the decomposition to misattribute regime-shift variance to
    the short-run component.
sources:
- id: W2694190980
  title: 'Volatility estimation for Bitcoin: A comparison of GARCH models'
  url: https://doi.org/10.1016/j.econlet.2017.06.023
solves:
- P-volatility-estimation-for-bitcoin-a-comparison-of-garch-
uses:
- information-criterion-model-selection
- variance-decomposition-identity
- residual-diagnostic-validation
breaks_obstacle:
- single-component-variance-model-insufficiency
- subperiod-fragmented-comparison
depends_on: []
combines_with:
- ARXIV-2307.07672
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 69.76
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The optimal conditional heteroskedasticity model for Bitcoin price volatility over the entire period since its introduction is the AR(1)-CGARCH(1,1) model, which uniquely captures both a short-run and a long-run component of the conditional variance [s:002][s:014].
- **The Trick:** Decompose the conditional variance into a transitory (short-run) and a permanent (long-run) component simultaneously, rather than forcing a single-component GARCH specification to absorb both types of volatility dynamics at once [s:013][s:014].
- **Counterfactual:** Without the two-component decomposition, a researcher would be restricted to single-component GARCH-type models (GARCH, EGARCH, TGARCH, APARCH), each of which fails to capture the full volatility structure that the CGARCH model explains, as evidenced by lower log-likelihood and worse information criteria values [s:012][s:005].

## 1. What Was the Problem?

Bitcoin is the most popular cryptocurrency, representing about 66.8% of total estimated cryptocurrency capitalisation, and is mainly used as an asset rather than a currency [s:003][s:004]. Because Bitcoin is primarily an investment vehicle, its market is highly speculative and susceptible to speculative bubbles, making volatility estimation crucial for portfolio management and risk assessment [s:004]. The Bitcoin price exhibits recent fluctuations that have resulted in periods of high volatility, and the presence of long memory and persistent volatility justifies the application of GARCH-type models [s:004]. The core problem was identifying which conditional heteroskedasticity model can best describe Bitcoin price volatility over the whole period since its introduction, a question that remained unanswered because prior studies either used a single model or split the sample into sub-periods [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Earlier studies employed various GARCH-type models individually: linear GARCH, Threshold GARCH (TGARCH), Exponential GARCH (EGARCH), and Component with Multiple Threshold-GARCH (CMT-GARCH) [s:005]. However, most previous studies used only a single conditional heteroskedasticity model, leaving the question of which model better explains Bitcoin data unanswered [s:005]. The only studies that considered comparing GARCH-type models were those of Bouoiyour and Selmi (2015, 2016), but their sample was split into sub-periods without examining volatility estimation throughout the whole interval since the introduction of Bitcoin [s:005]. This sub-period splitting meant that no single comprehensive comparison over the full Bitcoin history existed, and the real bottleneck was the lack of a unified model-selection framework applied to the entire dataset from 18th July 2010 to 1st October 2016 (2267 observations) [s:006].

## 3. What Solution Worked

The solution was to systematically compare six GARCH-type models—GARCH, EGARCH, TGARCH, APARCH, CGARCH, and ACGARCH—each combined with an AR(1) conditional mean, using three information criteria (AIC, BIC, and HQ) that reward better fitting and penalise increased parameter counts [s:007][s:008]. The AR(1)-CGARCH(1,1) model emerged as optimal: it maximised the log-likelihood value, achieved the minimum values across all three information criteria, and had all parameter estimates statistically significant [s:012]. Diagnostic tests (ARCH(5) and Ljung-Box Q(10)) applied to the residuals of the selected model confirmed no remaining ARCH effects and no autocorrelation, validating its appropriateness for Bitcoin price returns [s:012]. The key finding is the importance of including both a short-run and a long-run component of the conditional variance [s:002][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data preparation:** Daily closing prices for the Bitcoin Coindesk Index from 18th July 2010 to 1st October 2016 (2267 observations) were converted to returns by taking the natural logarithm of the ratio of two consecutive prices [s:006].
2. **Stationarity verification:** Both ADF and PP unit-root tests rejected the null hypothesis of a unit root, guaranteeing stationarity of the returns series (ADF = −45.90099, PP = −46.55311, both significant at 1%) [s:010][s:011].
3. **ARCH effects confirmation:** The ARCH(5) test (statistic = 54.36935, significant at 1%) confirmed conditional heteroskedasticity, justifying expansion of the mean model to include a GARCH-type variance model [s:010][s:011].
4. **Model estimation:** Six GARCH-type variance specifications were estimated alongside an AR(1) mean equation, with the CGARCH model decomposing conditional variance into short-run and long-run components [s:007].
5. **Model selection via information criteria:** AIC, BIC, and HQ all selected the AR(1)-CGARCH(1,1) model as optimal, with the log-likelihood maximised under this specification [s:008][s:012].
6. **Diagnostic validation:** ARCH(5) and Q(10) tests on the residuals of AR(1)-CGARCH(1,1) confirmed no remaining ARCH effects and no autocorrelation, while the Jarque-Bera statistic decreased considerably compared to the raw returns [s:012][s:013].

## 5. Concrete Walkthrough / Core Equation

The CGARCH model decomposes the conditional variance into a long-run (permanent) component and a short-run (transitory) component [d:toy_check]. The long-run variance $q_t$ follows its own GARCH-type process, while the short-run deviation $(h_t - q_t)$ follows a separate GARCH-type process. Below is a deterministic verification of the CGARCH variance decomposition identity: the total conditional variance $h_t$ equals the sum of the long-run component $q_t$ and the short-run deviation $s_t = h_t - q_t$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy CGARCH decomposition: h_t = q_t + s_t
# where q_t is the long-run variance component
# and s_t = h_t - q_t is the short-run (transitory) deviation

# Simulate deterministic toy values for three consecutive days
q = np.array([0.04, 0.05, 0.045])   # long-run variance components
s = np.array([0.02, -0.01, 0.005])  # short-run deviations (h_t - q_t)

# Reconstruct total conditional variance
h = q + s  # h_t = q_t + s_t

# Verify the decomposition identity holds exactly
assert np.allclose(h, q + s), "Decomposition identity h_t = q_t + s_t failed"

# Verify that short-run deviation is recoverable
s_recovered = h - q
assert np.allclose(s_recovered, s), "Short-run deviation recovery failed"

# Verify long-run component is distinct from short-run
assert not np.allclose(q, s), "Long-run and short-run components should differ"

print("CGARCH decomposition identity verified: h_t = q_t + s_t")
print(f"Day 1: h={h[0]:.4f} = q={q[0]:.4f} + s={s[0]:.4f}")
print(f"Day 2: h={h[1]:.4f} = q={q[1]:.4f} + s={s[1]:.4f}")
print(f"Day 3: h={h[2]:.4f} = q={q[2]:.4f} + s={s[2]:.4f}")
```

The CGARCH model's advantage lies in allowing these two components to evolve according to different dynamics, which is critical for Bitcoin whose volatility exhibits both persistent (long-memory) and transitory fluctuations [s:004][s:014].

## 6. Verification & Where It Breaks

The AR(1)-CGARCH(1,1) model passes diagnostic checks: ARCH(5) and Q(10) tests on squared residuals and squared standardised residuals confirm no remaining ARCH effects and no autocorrelation [s:012]. The Jarque-Bera statistic decreased considerably compared to the raw returns, though residuals still depart from normality [s:013]. The finding is consistent with Bouoiyour and Selmi (2016), who showed the optimal model for December 2010–December 2014 was the CMT-GARCH model, which also consists of both a transitory and a permanent component [s:013]. However, the model's reliance on the Coindesk Bitcoin Index starting from 18th July 2010 limits applicability to earlier periods [s:006]. The sample ends at 1st October 2016, so the model's out-of-sample predictive power for subsequent Bitcoin market regimes remains untested within this study [s:006]. Additionally, the use of only first-order GARCH-type models, while justified for simplicity, may not capture higher-order nonlinearities in the conditional variance [s:007].
