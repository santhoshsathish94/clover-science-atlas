---
schema_version: '2.1'
id: PMC-11446829
kind: solved_problem
title: Climate damage projections beyond annual temperature
year: 2024
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 699affc3f72b14f6d265f0adf67551caf4b8fd6a1d1b7689212246d9d58311bc
raw_observation:
  what_was_getting_in_the_way: Existing top-down climate damage models estimated GDP impacts solely from
    annual mean temperature changes, ignoring precipitation, temperature variability, and extreme events,
    which left a systematic downward bias in damage estimates because the temperature dose–response function
    was estimated while controlling only for annual precipitation, not for the full set of climate indicators
    [s:002][s:005][s:023].
  what_changed: The authors jointly estimated dose–response functions for six climate indicators—annual
    temperature, annual precipitation, day-to-day temperature variability, extreme precipitation, monthly
    precipitation deviation, and number of wet days—using a single regression framework, then projected
    each indicator's GDP impact across 33 CMIP6 models under multiple warming scenarios [s:006][s:008][s:037].
  what_moved: At +3 °C global warming, global GDP losses reach 10% (decile range 5.1–14.9%), and accounting
    for variability and extremes when estimating the temperature dose–response function raises global
    economic losses by nearly two percentage points and exacerbates economic tail risks [s:002][s:014][s:022].
one_sentence_insight: Controlling for temperature variability and extremes in the dose–response function
  reveals that the marginal GDP impact of a +1 °C temperature rise is more than 0.5 percentage points
  higher than previously estimated [s:023].
the_trick: Estimate all six climate indicators' dose–response functions simultaneously in one regression
  so that the temperature coefficient is purged of confounding from variability and extremes, then project
  each indicator independently through bias-corrected CMIP6 model outputs [s:008][s:037]. By combining
  all indicators in a single coherent estimation framework rather than estimating them in isolation, the
  method exploits the strong correlations among the indicators to disentangle their separate contributions
  to GDP growth.
counterfactual: Had the authors stuck with the status quo approach—temperature only, controlling for annual
  precipitation alone—the marginal temperature effect would have been understated, global damage at +3
  °C would have been lower, and the share of the global population facing catastrophic 20% GDP losses
  with 5% probability would have been substantially smaller than the 68% found under the full approach
  [s:022][s:023][s:025].
enabling_conditions:
- Subnational (ADM1) panel data with sufficient spatial and temporal variation to identify separate indicator
  effects
- Bias-corrected CMIP6 daily climate outputs at 0.25° resolution against ERA5 observational data
- Strong but imperfect correlations among the six climate indicators, making joint estimation necessary
  for identification
- Log-additive dose–response structure allowing independent indicator contributions to be summed before
  exponentiation
problem_structure:
  objects: Six climate indicators (annual temperature, annual precipitation, day-to-day temperature variability,
    extreme precipitation, monthly precipitation deviation, number of wet days) as time-varying regressors;
    subnational GDP per capita growth as the dependent variable; 33 CMIP6 climate model projections under
    SSP scenarios as forward-looking inputs.
  unknown: The marginal GDP impact of each climate indicator—specifically the dose–response coefficient
    for annual mean temperature purged of confounding from variability and extremes—and the resulting
    global GDP loss distribution across warming scenarios.
  constraints: Region and time fixed effects absorb unobserved heterogeneity; indicators are strongly
    correlated with each other requiring joint estimation; baseline-dependent indicators (extreme precipitation,
    wet days, monthly precipitation deviation) must be computed relative to a model-specific 41-year window;
    log-additive structure constrains how indicator contributions combine.
  objective: Identify unbiased dose–response coefficients for all six climate indicators simultaneously,
    then project their combined GDP impacts across CMIP6 models and warming scenarios, decomposing variance
    into dose–response uncertainty, climate model uncertainty, and internal variability.
  regime: Subnational panel regression regime with ADM1-level spatial units, historical observational
    period calibrated against ERA5, and forward projections under SSP1-1.9, SSP1-2.6, and SSP3-7.0 warming
    pathways up to +3 °C and beyond.
  invariants: Log-additive composition of indicator contributions to GDP change; baseline period anchored
    at +0.84 °C of global warming; GDP-weighted aggregation from subnational to country to global level;
    no persistence assumption in GDP losses (conservative choice).
failed_attempts:
- approach: Temperature-only dose–response function controlling for annual precipitation alone
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: When the temperature dose–response function was estimated controlling only for annual
    precipitation, the temperature coefficient absorbed effects that actually belonged to temperature
    variability and other omitted indicators, making the marginal GDP impact of a +1 °C temperature rise
    systematically underestimated because the regression could not disentangle the negative effects of
    mean temperature increases from the potential benefits of reduced variability in some regions [s:023].
  span: s:023
- approach: Estimating relationships between income and individual climate indicators in isolation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Recent studies had estimated relationships between macro-level income and a wider range
    of climatic indicators such as total precipitation, temperature variability, and extremes, but these
    studies did not investigate how much the inclusion of these indicators alters previous economic assessments,
    and because variability and extremes correlate strongly with annual temperature and total precipitation,
    estimating them in isolation left confounding unaddressed [s:005][s:008].
  span: s:005
operator_interface:
  requires:
  - A set of correlated covariates where at least one target covariate is confounded by omitted correlated
    covariates in the baseline specification
  - Joint measurability of all covariates on a common observational unit with sufficient cross-sectional
    or panel variation
  - A log-additive (multiplicative) aggregation structure allowing separate covariate contributions to
    be summed in log space before exponentiation
  produces:
  - Deconfounded marginal dose–response coefficient for the target covariate, purged of variance attributable
    to omitted correlated covariates
  - Quantified upward bias correction magnitude attributable to each omitted covariate channel
  - Decomposed variance attribution across covariate channels and model sources
  conflicts_with:
  - When covariates are near-collinear (low sin²θ), variance inflation makes individual coefficients unstable
    and the deconfounding gain is offset by estimation noise
  - When the true data-generating process is non-additive in log space (e.g., threshold or interaction
    effects dominate), the log-additive aggregation identity fails
operator_card:
  operator_class: partialling_out
  abstract_form: 'Jointly estimate a multivariate dose–response function over a set of correlated covariates
    so that each coefficient is purged of confounding variance from omitted correlated covariates, then
    project each covariate''s deconfounded response independently through an external forward model and
    aggregate in log space.

    '
  before_state: 'A single-covariate dose–response function estimated while controlling only for one correlated
    covariate, leaving the target coefficient contaminated by omitted correlated covariates whose effects
    are absorbed into the target''s marginal effect.

    '
  obstacle: 'The target covariate is correlated with multiple omitted covariates that also affect the
    outcome; estimating the target in isolation (or with only one proxy control) produces a biased marginal
    coefficient because the regression cannot disentangle the target''s effect from the effects of the
    omitted correlated covariates.

    '
  transformation: 'Expand the control set to include all correlated covariates in a single joint regression,
    so that the target coefficient is identified by partialling out the shared variance with every omitted
    covariate simultaneously (Frisch–Waugh–Lovell logic applied to a multi-covariate expansion). Then
    project each covariate''s deconfounded response through an external forward model and aggregate contributions
    additively in log space before exponentiation.

    '
  invariant_exploited: 'Log-additive separability of covariate contributions: the total log-scale outcome
    change equals the sum of individual covariate contributions, so expm1(Σᵢ βᵢ Δxᵢ) decomposes the aggregate
    impact into per-covariate channels without interaction terms.

    '
  cost_paid: 'Frisch–Waugh–Lovell variance inflation: each covariate''s coefficient variance is inflated
    by 1/(1 − R²ⱼ) relative to the single-covariate case, where R²ⱼ is the R-squared of covariate j regressed
    on all others; the number of free parameters grows linearly with the number of covariates, reducing
    degrees of freedom and requiring larger samples or stronger panel structure.

    '
  preconditions:
  - All correlated covariates must be jointly observable on the same observational unit with sufficient
    within-unit temporal or cross-sectional variation
  - The dose–response relationship must be approximately additive in log space (no dominant interaction
    or threshold effects across covariates)
  - The external forward model must produce bias-corrected projections of each covariate on a common grid
    and baseline period
  failure_modes:
  - Near-collinearity among covariates (high R²ⱼ for the target) causes severe variance inflation, making
    deconfounded coefficients unstable and confidence intervals uninformative
  - If a critical covariate remains omitted (e.g., a covariate not measured or not modeled by the forward
    model), the target coefficient remains biased despite the expanded control set
  - Log-additive separability breaks down when covariate interactions are strong (e.g., temperature ×
    precipitation interaction), causing the independent projection and aggregation step to misattribute
    joint effects
sources:
- id: PMC-11446829
  title: Climate damage projections beyond annual temperature
  url: https://doi.org/10.1038/s41558-024-01990-8
solves:
- P-climate-damage-projections-beyond-annual-temperature
uses:
- distributed-lag-nonlinear-exposure-response
breaks_obstacle:
- omitted-correlated-covariate-bias
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7c0e3b3dbf5b
  domain_engineer:
    role: eng-03
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 60.52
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
    exec_on: eng-06
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Existing top-down climate damage models estimated GDP impacts solely from annual mean temperature changes, ignoring precipitation, temperature variability, and extreme events, which left a systematic downward bias in damage estimates because the temperature dose–response function was estimated while controlling only for annual precipitation, not for the full set of climate indicators [s:002][s:005][s:023].
- **What Changed:** The authors jointly estimated dose–response functions for six climate indicators—annual temperature, annual precipitation, day-to-day temperature variability, extreme precipitation, monthly precipitation deviation, and number of wet days—using a single regression framework, then projected each indicator's GDP impact across 33 CMIP6 models under multiple warming scenarios [s:006][s:008][s:037].
- **What Moved:** At +3 °C global warming, global GDP losses reach 10% (decile range 5.1–14.9%), and accounting for variability and extremes when estimating the temperature dose–response function raises global economic losses by nearly two percentage points and exacerbates economic tail risks [s:002][s:014][s:022].
- **One-Sentence Insight:** Controlling for temperature variability and extremes in the dose–response function reveals that the marginal GDP impact of a +1 °C temperature rise is more than 0.5 percentage points higher than previously estimated, meaning prior work systematically underestimated temperature damage by conflating variability benefits with mean-temperature effects [s:023].
- **The Trick:** Estimate all six climate indicators' dose–response functions simultaneously in one regression so that the temperature coefficient is purged of confounding from variability and extremes, then project each indicator independently through bias-corrected CMIP6 model outputs [s:008][s:037].
- **Counterfactual:** Had the authors stuck with the status quo approach—temperature only, controlling for annual precipitation alone—the marginal temperature effect would have been understated, global damage at +3 °C would have been lower, and the share of the global population facing catastrophic 20% GDP losses with 5% probability would have been substantially smaller than the 68% found under the full approach [s:022][s:023][s:025].

## 1. What Was the Problem?

Estimates of global economic damage from climate change had focused almost exclusively on how projected changes in annual mean temperatures affect GDP, leaving out the roles of precipitation shifts, temperature variability, and extreme weather events [s:002][s:004]. Recent years had seen widespread losses from flooding and drought, suggesting that precipitation variability and extremes are similarly important channels [s:004]. Anthropogenic forcing is increasing the frequency and intensity of precipitation extremes and altering daily temperature patterns, and continued warming is expected to exacerbate these trends with uneven impacts across regions [s:004]. Without incorporating these additional climate indicators, damage projections risked being incomplete and potentially biased, which matters for evaluating climate mitigation benefits, identifying effects on vulnerable communities, and informing adaptation and loss-and-damage financing [s:004]. The core question was how much the inclusion of variability and extremes indicators actually alters previous economic assessments of climate change, which is highly relevant for policy-making [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Top-down approaches to climate damage assessment usually neglected climatic shifts beyond annual temperature changes [s:005]. While recent studies had estimated relationships between macro-level income and a wider range of climatic indicators—such as total precipitation, temperature variability, and extremes—these studies did not investigate how much the inclusion of these indicators alters previous economic assessments [s:005]. The critical bottleneck was econometric: when the temperature dose–response function was estimated controlling only for annual precipitation (the status quo approach), the temperature coefficient absorbed effects that actually belonged to temperature variability and other indicators [s:023]. This meant the marginal GDP impact of a +1 °C temperature rise was underestimated because the regression could not disentangle the negative effects of mean temperature increases from the potential benefits of reduced variability in some regions [s:023]. Additionally, variability and extremes correlate strongly with annual temperature, total precipitation, and each other, making it crucial to combine all indicators in one coherent estimation framework rather than estimating them in isolation [s:008].

## 3. What Solution Worked

The authors drew upon recent advances in estimating dose–response functions that relate shifts in six climate indicators to GDP changes, combining these functions with projections from 33 CMIP6 models including two large ensembles (MPI-ESM1-2-LR with 30 realizations and CESM2-LE with 100 realizations) under SSP1-1.9, SSP1-2.6, and SSP3-7.0 scenarios [s:006][s:030]. The dose–response functions were taken from a joint regression estimating the impact of all six indicators on income per capita growth at the subnational (ADM1) level, with region and time fixed effects [s:037]. Climate indicators were bias-corrected using the change factor method against ERA5 observational data, with a reference period of 1950–1990 (+0.38 °C warming) [s:035]. GDP impacts were calculated by comparing each year's indicator values against a model-specific 41-year baseline period corresponding to +0.84 °C of global warming, converting logarithmic changes to percentage of GDP by exponentiating and subtracting one [s:038]. Impacts were aggregated from subnational to country level using GDP weighting, and then to global level using each country's share in global GDP under the respective SSP [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Joint dose–response estimation:** A single regression simultaneously estimates the effect of all six climate indicators (annual temperature, annual precipitation, day-to-day temperature variability, extreme precipitation, monthly precipitation deviation, number of wet days) on subnational income per capita growth, with region and time fixed effects, ensuring the temperature coefficient is not confounded by omitted variability or extremes [s:008][s:037].
2. **Bias-corrected climate projections:** Daily temperature and precipitation outputs from 33 CMIP6 models are converted to annual indicators, bias-corrected using the change factor method against ERA5 data, and regridded to 0.25° resolution, with baseline-dependent indicators (extreme precipitation, wet days, monthly precipitation deviation) computed relative to a model-specific 41-year window matching +0.84 °C of global warming [s:030][s:031][s:034][s:035].
3. **Impact calculation per year and model:** For each model-realization-scenario pairing, annual GDP impacts are computed by plugging projected indicator values into the dose–response functions, exponentiating log changes, and comparing against the baseline period average, following a cumulative approach for temperature that implicitly includes persistent inter-annual variability effects [s:038][s:039].
4. **Aggregation and variance decomposition:** Subnational impacts are aggregated to country and global levels using GDP weights; variance in GDP impacts is decomposed into dose–response function uncertainty, climate model uncertainty, and internal variability, revealing that temperature damage uncertainty is primarily driven by the dose–response function while variability and extremes impacts are dominated by internal variability [s:016][s:042].
5. **Status quo comparison:** The authors re-estimate the temperature dose–response function controlling only for annual precipitation (the status quo approach) and show that the marginal GDP impact of +1 °C increases by more than 0.5 percentage points when all indicators are included as controls, with most of the effect driven by including temperature variability [s:022][s:023].
6. **Tail risk analysis:** The authors compute the share of the global population living in countries with at least a 5% probability of exceeding various GDP damage thresholds, finding that including variability and extremes raises the population facing 15% damage from 54% to 68% at +3 °C [s:025].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified two-region, two-indicator toy example to verify the core identity: when we exponentiate log-scale dose–response contributions and subtract one, the resulting GDP impact percentage is additive across indicators in log space before exponentiation. The paper's equation (8) computes total GDP impact as the exponentiated sum of individual indicator contributions minus one, averaged over years relative to a baseline [s:038]. We verify this algebraic identity with fixed numbers. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy: two indicators (temperature, extreme precip), two years, baseline = year 0
# Log-scale contributions per indicator per year (from dose-response functions)
log_contrib_temp = np.array([0.0, -0.08, -0.12])   # year 0 (baseline), year 1, year 2
log_contrib_extreme = np.array([0.0, -0.02, -0.03]) # year 0 (baseline), year 1, year 2

# Step 1: Sum log contributions across indicators for each year
log_total = log_contrib_temp + log_contrib_extreme

# Step 2: Exponentiate and subtract 1 to get % GDP change per year
gdp_pct = np.expm1(log_total)

# Step 3: Average over years (excluding baseline year 0)
mean_impact = np.mean(gdp_pct[1:])

# Verify: expm1(a+b) != expm1(a) + expm1(b) in general (log-additive, not linear-additive)
# But the sum of logs equals the log of the product of (1+impact) terms
assert np.allclose(np.log1p(gdp_pct), log_total), "Log-additive identity must hold"

# Verify baseline year has zero impact
assert gdp_pct[0] == 0.0, "Baseline year impact must be zero"

# Verify mean impact is negative (damage)
assert mean_impact < 0, "Combined damage must be negative"

# Verify exact value: mean of expm1(-0.10) and expm1(-0.15)
expected = np.mean([np.expm1(-0.10), np.expm1(-0.15)])
assert np.allclose(mean_impact, expected), "Mean impact matches manual calculation"
```

The key identity verified is that GDP percentage impacts are computed by summing log-scale dose–response contributions across indicators, then exponentiating and subtracting one—exactly as described in the paper's methodology where impacts of different indicators and years are added and averaged in log scale before converting to percentage of GDP [s:038].

## 6. Verification & Where It Breaks

The authors validated their approach through extensive robustness checks: bias-correcting daily values instead of annual indicators left conclusions unchanged (Supplementary Fig. 4), and the underlying regression was subjected to alternative datasets, variable definitions, region-specific time trends, and seasonal heterogeneity checks [s:036][s:037]. The variance decomposition confirmed that temperature damage uncertainty is primarily driven by the dose–response function, while variability and extremes impacts are dominated by internal variability, with climate model disagreement playing a comparable or larger role for day-to-day temperature variability and wet days [s:016]. However, the authors explicitly flag several limitations: the dose–response functions do not explicitly cover important climate extremes such as droughts; the analysis assumes no persistence in GDP losses (a conservative choice given ongoing empirical debate about whether climate shifts alter long-run growth trajectories); and aggregation across time and space likely reduces signals for precipitation patterns due to their lower spatial and temporal correlation compared to annual mean temperature [s:028]. The approach also rests on the implicit assumption that future adaptation outcomes mirror historical ones, and the extreme precipitation dose–response function holds the temperature interaction constant at baseline levels to avoid assuming that warming increases resilience to extreme rainfall [s:040][s:041]. For low-income countries, which are expected to suffer the most, the largest uncertainties remain, and the signal clarity is highest for extreme precipitation, making it the most suitable indicator for inclusion in climate–economy calculations such as the social cost of carbon [s:026][s:027].
