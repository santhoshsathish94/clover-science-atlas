---
schema_version: '2.1'
id: W3122460317
kind: solved_problem
title: 'Oil price shocks and real GDP growth: empirical evidence for some OECD countries'
year: 2005
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 77cce21b92585128b654bed33c0f3a938539142d5f9e5df7656cfd257ca888c4
one_sentence_insight: Oil price increases hurt GDP growth far more than oil price declines help, and this
  asymmetry is invisible to linear VAR models.
the_trick: Instead of feeding raw oil price changes into a standard linear VAR, the authors apply three
  non-linear transformations — Mork's asymmetric split, Lee et al.'s AR(4)-GARCH(1,1) scaled specification,
  and Hamilton's net specification — to a seven-variable VAR system. Model selection via AIC/BIC reveals
  the scaled specification dominates in all countries, showing that conditioning on oil price volatility
  matters beyond just the sign of the change.
counterfactual: Without these non-linear transformations, the post-mid-1980s era of oil price declines
  would have appeared to produce symmetrically large GDP boosts, contradicting observed data where declines
  had smaller-than-predicted positive effects. The linear model's failure obscured the real economic mechanism
  by which oil price volatility itself conditions the macroeconomic impact.
enabling_conditions:
- Seven-variable VAR system including GDP, real effective exchange rate, real oil price, real wage, inflation,
  and short- and long-term interest rates
- Oil prices defined in real terms (Brent crude divided by US PPI) to avoid nominal inflation bias
- All variables differenced to stationarity, confirmed by multiple unit root tests (PP, KPSS, DF-GLS,
  ADF)
- GARCH(1,1) conditional variance model estimated on oil price innovations to enable volatility scaling
- AIC and BIC information criteria available for model comparison across specifications
- Cholesky ordering assumption that oil prices are contemporaneously exogenous, with robustness checks
  on alternative orderings
problem_structure:
  objects: 'A seven-variable VAR(p) system in first differences: real GDP growth, real effective exchange
    rate, real oil price, real wage, inflation, short-term interest rate, and long-term interest rate,
    with oil price innovations transformed through three non-linear specifications (asymmetric split,
    GARCH-scaled, net).'
  unknown: The impulse response function and accumulated response of real GDP growth to a one-percent
    oil price shock, and which non-linear oil price specification best fits each country's data.
  constraints: Oil price shocks must be treated as potentially asymmetric (increases vs. decreases may
    have different GDP effects); the Cholesky ordering imposes contemporaneous exogeneity of oil prices;
    coefficient stability must hold across subsamples; stationarity is required for all variables.
  objective: Identify the dominant oil price specification per country via AIC/BIC, estimate impulse responses
    with Monte Carlo error bands, and determine whether oil price shocks significantly reduce GDP growth
    in each OECD economy.
  regime: Post-1970s OECD macroeconomic time series spanning multiple oil price regimes (1970s oil crises,
    1980s price collapse, 1990s fluctuations), with sample periods long enough to estimate VAR(p) and
    GARCH(1,1) but subject to structural breaks around the mid-1980s.
  invariants: The asymmetry direction is invariant — oil price increases hurt GDP more than declines help
    — across all oil-importing countries except Japan; the scaled specification's dominance on information
    criteria is invariant across countries; Granger causality between oil prices and the macro system
    holds in all countries except Norway.
failed_attempts:
- approach: Linear VAR specification treating oil price changes symmetrically
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The linear model assumed a 10% oil price increase and a 10% oil price decrease produce
    equal and opposite GDP effects, which worked until the mid-1980s but then broke down empirically as
    oil price declines produced smaller positive effects than predicted. The linear specification also
    failed the joint significance LR test for oil price coefficients in the US, consistent with the well-documented
    post-1980s failure of linear oil-GDP models.
  span: s:006
- approach: Mork (1989) asymmetric specification splitting positive and negative oil price changes
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Mork's asymmetric specification was only a special case of non-linearity — it captured
    the sign of the oil price change but ignored the role of oil price volatility and the distinction
    between corrections to prior price swings versus genuinely new shocks, making it insufficient to fully
    capture the conditioning effect of volatility on macroeconomic impact.
  span: s:009
- approach: Linear VAR applied uniformly across all OECD countries without country-specific non-linear
    specification selection
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: No prior study had systematically compared all three non-linear approaches across the
    full set of major OECD countries, including oil exporters like the UK and Norway, leaving the dominant
    specification per country unidentified and the transmission mechanism obscured by a one-size-fits-all
    linear assumption.
  span: s:010
operator_interface:
  requires:
  - A time-series input whose response to positive and negative shocks may differ in magnitude or significance
  - A conditional volatility estimator (e.g., GARCH) or a sign-splitting rule for the shock variable
  - A multivariate system (VAR or equivalent) with a chosen contemporaneous causal ordering
  - Stationarity of all input variables (achieved via differencing or cointegration)
  produces:
  - Asymmetric impulse response functions distinguishing positive-shock from negative-shock transmission
  - Volatility-conditioned shock measures that normalize innovations by conditional standard deviation
  - Model-selection evidence (AIC/BIC) identifying the dominant non-linear specification
  conflicts_with:
  - Systems where the true response is genuinely symmetric (non-linear transforms add noise without signal)
  - Settings where conditional volatility estimation is unstable or the GARCH model is misspecified
  - Very short time series where splitting into asymmetric components exhausts degrees of freedom
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: conditional_volatility_scaled_asymmetric_decomposition
  abstract_form: 'A scalar shock variable is decomposed into sign-separated components, each normalized
    by a conditionally estimated volatility measure, then fed into a multivariate linear system whose
    model fit is compared against the untransformed and alternative non-linear specifications via information
    criteria.

    '
  before_state: 'A multivariate linear system (e.g., VAR) in which a single exogenous shock variable enters
    symmetrically — a unit increase and a unit decrease in the shock produce equal-and-opposite predicted
    responses in all endogenous variables.

    '
  obstacle: 'The empirical response to positive and negative realizations of the shock variable is asymmetric
    in magnitude and/or statistical significance, but the linear symmetric specification forces mirror-image
    coefficients, producing systematically over-predicted responses to negative shocks and failing joint-significance
    tests in post-sample periods.

    '
  transformation: 'Three non-linear reparameterizations of the shock variable are constructed: (1) sign-split
    — the shock is partitioned into its positive and negative parts as two separate regressors; (2) volatility-scaled
    sign-split — each part is divided by the conditional standard deviation from a fitted GARCH(p,q) model,
    yielding SOPI_t = max(0, ε_t/σ_t) and SOPD_t = min(0, ε_t/σ_t) with the identity SOPI + SOPD = ε_t/σ_t;
    (3) net-lag specification — a linear combination of lagged shock levels replaces the first difference.
    Each transformed variable replaces the original in the multivariate system, and AIC/BIC selects the
    dominant specification.

    '
  invariant_exploited: 'The algebraic identity that for any innovation ε_t, exactly one of the sign-split
    components is zero and the other equals ε_t, so their sum reconstructs the original innovation — guaranteeing
    no information loss from the decomposition. The GARCH normalization additionally exploits the clustering-of-volatility
    property: large-|ε_t| regimes carry proportionally larger σ_t, so the scaled shock measures the innovation
    relative to its local uncertainty context rather than in absolute units.

    '
  cost_paid: 'Each non-linear specification adds at least one extra parameter (the sign-split adds one;
    the scaled version adds GARCH parameters plus two regressors), reducing degrees of freedom. The GARCH
    model must be separately estimated and its parameters treated as fixed (not jointly estimated with
    the VAR), introducing a two-step estimation cost. Model selection via AIC/BIC is asymptotic and may
    be unreliable in small samples.

    '
  preconditions:
  - The shock variable exhibits empirically asymmetric transmission (positive vs. negative shocks have
    different economic effects)
  - Conditional volatility of the shock variable is time-varying and can be consistently estimated (e.g.,
    via GARCH)
  - The multivariate system is correctly specified in all other variables (linearity in non-shock channels
    is sufficient)
  - Sufficient time-series length to estimate additional parameters without severe finite-sample bias
  failure_modes:
  - If the true response is genuinely symmetric, the extra parameters absorb noise and degrade forecast
    accuracy without improving fit
  - If the GARCH model is misspecified (e.g., wrong lag order, structural break in volatility), the scaled
    specification inherits and amplifies the misspecification
  - In very small samples, splitting the shock into two components plus estimating GARCH parameters can
    exhaust degrees of freedom, making coefficient estimates unstable
  - The Cholesky causal ordering remains an identifying assumption; if the ordering is wrong, the asymmetric
    decomposition does not fix the endogeneity bias
sources:
- id: W3122460317
  title: 'Oil price shocks and real GDP growth: empirical evidence for some OECD countries'
  url: https://doi.org/10.1080/0003684042000281561
solves:
- P-oil-price-shocks-and-real-gdp-growth-empirical-evidence-
uses:
- var-impulse-response-analysis
- information-criterion-model-selection
- cholesky-orthogonalization
breaks_obstacle:
- linear-symmetry-assumption-in-shock-transmission
depends_on: []
combines_with:
- W3125147766
provenance:
  memory_snapshot_sha: 822ab3afe417
  domain_engineer:
    role: eng-03
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 64.6
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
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
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Oil price increases hurt GDP growth far more than oil price declines help it, and this asymmetry is invisible to linear VAR models — it only emerges when oil price changes are transformed through asymmetric, scaled, or net specifications [s:005].
- **The Trick:** Instead of feeding raw oil price changes into a standard VAR, the authors apply three non-linear transformations — Mork's asymmetric split (positive vs. negative changes as separate variables), Lee et al.'s AR(4)-GARCH(1,1) scaled specification, and Hamilton's net specification — to a seven-variable VAR system, then compare model fit via AIC/BIC to identify the dominant specification per country [s:014][s:015][s:020].
- **Counterfactual:** Without these non-linear transformations, the post-mid-1980s era of oil price declines would have appeared to produce symmetrically large GDP boosts, contradicting observed data where declines had smaller-than-predicted positive effects [s:006].

## 1. What Was the Problem?

The central problem was quantifying how oil price shocks transmit to real GDP growth across major OECD economies, distinguishing net oil importers from net oil exporters [s:006]. Prior to the mid-1980s, linear VAR models linking oil prices to real activity worked reasonably well, but they began losing predictive power as oil prices fell sharply in the late 1980s — the declines produced smaller positive GDP effects than linear models predicted [s:006]. The transmission channels themselves are multi-dimensional: supply-side cost-push effects (crude oil as a basic production input), demand-side effects on consumption via disposable income, and adverse investment impacts [s:008]. The authors also needed to account for the real effective exchange rate channel, labour market effects via real wages, and monetary policy responses through short- and long-term interest rates [s:012]. The scope was unusually broad — individual G-7 countries, Norway, and the euro area — rather than the US-centric focus that dominated earlier literature [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was the assumption of symmetry embedded in linear VAR specifications. A linear model treats a 10% oil price increase and a 10% oil price decrease as mirror-image events with equal and opposite GDP effects [s:019]. This worked until the mid-1980s, but then broke down empirically: oil price declines in the second half of the 1980s produced smaller positive effects on economic activity than linear models predicted [s:006]. Mork (1989) had already shown that for the US, oil price increases and decreases had different effects, with decreases statistically insignificant [s:009]. But Mork's asymmetric specification was only a special case of non-linearity — it ignored the role of oil price volatility and the distinction between corrections to prior price swings versus genuinely new shocks [s:009]. Lee et al. (1995) and Hamilton (1996) developed more sophisticated transformations, but no prior study had systematically compared all three non-linear approaches across the full set of major OECD countries, including oil exporters like the UK and Norway [s:010]. The linear model's failure was not just statistical — it obscured the real economic mechanism by which oil price volatility itself conditions the macroeconomic impact [s:020].

## 3. What Solution Worked

The authors estimated a seven-variable VAR(p) system — real GDP, real effective exchange rate, real oil price, real wage, inflation, short-term interest rate, and long-term interest rate — in first differences, using both linear and three non-linear oil price specifications [s:011][s:013]. The three non-linear transformations were: (1) the asymmetric specification splitting positive and negative oil price changes into separate variables, (2) the scaled specification using an AR(4)-GARCH(1,1) model to normalize oil price changes by their conditional volatility, and (3) the net specification following Hamilton (1996) [s:014][s:015]. Model selection was done via AIC and BIC criteria, and the scaled specification dominated in all countries [s:020]. The key finding was that oil price increases have a significantly negative impact on GDP growth in all oil-importing countries except Japan, and the asymmetry is robust: oil price declines are statistically insignificant in most cases [s:005][s:007]. The US showed the largest accumulated GDP loss — 3.2% after a 100% oil price shock under the linear model — partly because the US is the only oil importer where the shock triggers a real exchange rate appreciation [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Variable construction:** Oil prices are defined in real terms as the ratio of UK Brent crude in USD to the US Producer Price Index, avoiding the bias that nominal oil prices introduce due to persistent positive inflation [s:012]. All seven variables are differenced to achieve stationarity, confirmed by PP, KPSS, DF-GLS, and ADF unit root tests [s:013].
2. **VAR estimation with Cholesky ordering:** The baseline VAR orders variables so that oil prices are contemporaneously exogenous, with a robustness check using an alternative ordering placing interest rates first to allow contemporaneous financial feedback [s:013][s:014].
3. **Non-linear oil price transformations:** The asymmetric model splits oil price changes into positive and negative components; the scaled model uses AR(4)-GARCH(1,1) to divide oil price innovations by their conditional standard deviation; the net model follows Hamilton (1996) [s:014][s:015].
4. **Model comparison via AIC/BIC:** The scaled specification wins in all countries on both information criteria, indicating that conditioning on oil price volatility matters beyond just the sign of the change [s:020].
5. **Impulse response and accumulated response analysis:** The VAR is converted to its MA representation, and impulse responses are computed with Monte Carlo error bands; accumulated responses are normalized to a 1% current oil price shock [s:013][s:019].
6. **Variance decomposition:** Oil price shocks are, together with monetary shocks, the largest source of GDP variation (other than GDP's own innovations) for most countries [s:011].
7. **Stability testing:** Coefficient stability in the GDP equation is checked; instability is found only in the linear specification for the euro area, not in any non-linear model [s:011].

## 5. Concrete Walkthrough / Core Equation

Let's verify the core algebraic identity of the **scaled oil price specification** from Lee et al. (1995) as described in the paper [s:015]. The GARCH(1,1) conditional variance is $\hat{\sigma}_t^2 = \alpha_0 + \alpha_1 \varepsilon_{t-1}^2 + \alpha_2 \sigma_{t-1}^2$, and the scaled increases and decreases are $\text{SOPI}_t = \max(0, \hat{\varepsilon}_t / \sqrt{\hat{\sigma}_t^2})$ and $\text{SOPD}_t = \min(0, \hat{\varepsilon}_t / \sqrt{\hat{\sigma}_t^2})$ [s:015]. The key identity is that for any innovation $\varepsilon_t$, exactly one of SOPI or SOPD is zero and the other equals $\varepsilon_t / \sqrt{\sigma_t^2}$, so their sum equals $\varepsilon_t / \sqrt{\sigma_t^2}$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed GARCH(1,1) parameters and a fixed innovation
alpha0, alpha1, alpha2 = 0.05, 0.10, 0.80
eps_prev = 2.0          # previous innovation
sigma2_prev = 1.5       # previous conditional variance
eps_t = -1.2            # current innovation (a price decrease)

# Compute conditional variance at time t
sigma2_t = alpha0 + alpha1 * eps_prev**2 + alpha2 * sigma2_prev
# sigma2_t = 0.05 + 0.10*4.0 + 0.80*1.5 = 0.05 + 0.40 + 1.20 = 1.65

scaled_eps = eps_t / np.sqrt(sigma2_t)

# Scaled oil price increase and decrease
SOPI_t = max(0.0, scaled_eps)
SOPD_t = min(0.0, scaled_eps)

# Identity: SOPI + SOPD == scaled_eps for any eps_t
assert np.isclose(SOPI_t + SOPD_t, scaled_eps), "Sum identity failed"
# With eps_t = -1.2: SOPI=0, SOPD=scaled_eps, sum=scaled_eps ✓
assert SOPI_t == 0.0, "Negative innovation should yield zero SOPI"
assert np.isclose(SOPD_t, -1.2 / np.sqrt(1.65)), "SOPD mismatch"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The paper validates its findings through several robustness checks. First, Granger causality tests confirm a significant relationship between oil prices and the macroeconomic system in all countries except Norway, with bi-directional causality in most cases [s:018]. Second, coefficient stability tests show that the oil price coefficients in the GDP equation are stable across all non-linear specifications, with instability appearing only in the linear model for the euro area [s:011]. Third, an alternative Cholesky ordering (placing interest rates before oil prices) is used as a robustness check, and the qualitative results hold [s:014]. However, the Japan result — no significant negative GDP impact from oil price increases — is explicitly flagged as **not robust** to changes in the VAR lag order [s:022]. The authors attribute this to structural factors in the Japanese economy during the sample period [s:022]. The linear specification breaks down most visibly for the US, where it fails the joint significance LR test for oil price coefficients — consistent with the well-documented post-1980s failure of linear oil-GDP models [s:017]. The scaled specification's dominance is not universal across all impulse response precision measures: for the UK, the linear model actually produces more precise impulse responses [s:020].
