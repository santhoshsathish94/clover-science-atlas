---
schema_version: '2.1'
id: PMC-4803474
kind: solved_problem
title: Climate-induced variations in global wildfire danger from 1979 to 2013
year: 2015
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 0d260dcc01dd2de6df52060286da94eaa1e763b78a075406696398db9279cf28
one_sentence_insight: Climate-induced variations in global wildfire danger lengthened
  fire weather seasons across 25.3% of Earth's vegetated surface, raising global mean
  season length by 18.7%.
the_trick: Convert daily weather from three independent reanalysis datasets into three
  normalized fire danger indices, then define fire weather season length as the count
  of days each year when danger exceeds half its value range. Average all nine index–dataset
  combinations into an ensemble mean so no single reanalysis or index dominates the
  trend signal.
counterfactual: Without this climate-only metric, changes in fire weather would be
  confounded with ignition availability, fuel availability, and human suppression,
  which can prevent dangerous weather from becoming realized burned area. A single
  index or dataset would also leave the trend estimate vulnerable to reanalysis-specific
  biases.
enabling_conditions:
- Three sub-daily global meteorological reanalysis datasets (NCEP, NCEP-DOE II, ECMWF
  Interim) providing comparable daily inputs across 35 years
- Three established fire danger indices (US Burning Index, Canadian FWI, Australian
  McArthur FFI) capturing ignitability, spread rate, and control difficulty
- Normalization and resampling pipeline allowing the three indices to be combined
  on a common scale across grids
- Ensemble averaging across nine index–dataset combinations to reduce single-source
  dependence
- Mann–Kendall trend tests with serial autocorrelation correction and Theil–Sen slope
  estimators for robust trend detection
problem_structure:
  objects: Daily sub-daily surface meteorological fields (temperature, humidity, pressure,
    precipitation, snow depth, wind) from three global reanalysis products, mapped
    onto a spatial grid and converted into three normalized fire danger indices per
    grid cell per year.
  unknown: Annual fire weather season length per grid cell and its temporal trend
    over 1979–2013, expressed as days per year above a half-range threshold.
  constraints: Fire danger indices describe ignitability and spread potential, not
    realized burning; actual fire activity may be zero regardless of danger due to
    missing ignitions, unavailable fuel, or human suppression. Reanalysis datasets
    differ in temporal resolution (six-hourly vs three-hourly) and spatial coverage,
    requiring normalization and resampling.
  objective: Identify and quantify climate-driven trends in fire weather season length
    globally, independent of ignition, fuel, and suppression effects, and validate
    the metric against observed burned area and carbon flux.
  regime: Global land surface over 35 years (1979–2013) at coarse spatial resolution,
    using daily-to-sub-daily meteorological reanalysis data; trends assessed via non-parametric
    methods robust to serial autocorrelation.
  invariants: The half-range threshold definition of fire weather season length is
    fixed and applied uniformly across all grid cells and years; the ensemble mean
    across nine index–dataset combinations is the single reported metric per location.
failed_attempts:
- approach: Using landscape-scale fire behaviour models directly to infer climate-driven
    burned area changes
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Landscape-scale fire behaviour depends on local weather, but biome-level
    wildfire potential is better represented by fire danger indices tied to daily
    synoptic weather patterns; direct fire behaviour models conflate weather potential
    with ignition, fuel, and suppression effects.
  span: s:006
- approach: Treating fire danger indices as direct predictors of realized burned area
    without accounting for non-climatic barriers
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Actual fire activity can fail to appear even when weather is dangerous
    because fires may not ignite, fuel may be unavailable, or humans may suppress
    fires, making weather-only metrics insufficient as direct burned-area predictors.
  span: s:022
- approach: Relying on a single reanalysis dataset or single fire danger index for
    global trend estimation
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: A global trend study needed comparable daily inputs across decades,
    and any single reanalysis or index carries dataset-specific biases; the solution
    required three datasets crossed with three indices and ensemble averaging to reduce
    dependence on any single source.
  span: s:007
operator_interface:
  requires:
  - Daily scalar time-series from multiple independent measurement sources over a
    common spatial grid
  - A bounded quantity whose range can be meaningfully normalized to a common scale
  - Sufficient temporal coverage (multi-decade) for trend detection after autocorrelation
    correction
  produces:
  - A single ensemble-mean annual duration metric per spatial cell, normalized and
    comparable across sources
  - Trend slopes and significance estimates robust to serial autocorrelation
  conflicts_with:
  - When the measured quantity's occurrence depends on factors outside the measured
    domain (e.g., ignition, suppression, availability), the duration metric decouples
    from realized outcomes
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a multi-factor, multi-source, multi-index system into a single
    comparable scalar duration metric by normalizing heterogeneous daily signals to
    a common scale, applying a uniform half-range threshold-crossing rule per cycle,
    and ensemble-averaging across all source–index combinations.

    '
  before_state: 'Multiple heterogeneous daily time-series from distinct measurement
    sources, each producing a different scale and distribution of a latent danger/risk
    signal, with no common unit or comparable threshold.

    '
  obstacle: 'The target quantity (climate-driven potential) is confounded by factors
    outside the measurement domain (ignition availability, resource state, active
    suppression), and no single source or index provides a reliable global trend signal
    over decades.

    '
  transformation: '(1) Normalize each daily signal to a common [0,1] scale per spatial
    cell. (2) For each year, compute the half-range threshold and count days exceeding
    it, yielding an annual duration. (3) Average all source–index duration estimates
    into a single ensemble mean per cell per year. (4) Apply autocorrelation-corrected
    non-parametric trend tests on the ensemble series.

    '
  invariant_exploited: 'The half-range threshold is invariant to monotone rescaling
    of the normalized signal, so the duration count is preserved under any consistent
    linear normalization, enabling cross-source comparability without requiring physical
    unit alignment.

    '
  cost_paid: 'Loss of within-season severity information (only duration is retained,
    not intensity distribution); ensemble averaging dilutes source-specific signal;
    the metric cannot capture realized outcomes when the underlying process requires
    factors outside the measured domain.

    '
  preconditions:
  - Each source provides daily-resolution scalar measurements over a shared spatial
    grid for the full study period
  - The latent signal is bounded and its range is estimable from the observed data
  - Serial autocorrelation in the trend statistic can be mitigated by a known correction
    procedure
  failure_modes:
  - When the latent process requires an external trigger (e.g., ignition) that is
    absent regardless of signal magnitude, the duration metric overestimates realized
    outcomes
  - When within-season intensity variation carries the dominant signal, duration-only
    aggregation loses critical information
  - When sources disagree systematically (not just stochastically), ensemble averaging
    masks structural disagreement rather than resolving it
sources:
- id: PMC-4803474
  title: Climate-induced variations in global wildfire danger from 1979 to 2013
  url: https://doi.org/10.1038/ncomms8537
solves:
- P-climate-induced-variations-in-global-wildfire-danger-fro
uses:
- multi-source-ensemble-averaging
- threshold-crossing-season-length
breaks_obstacle:
- confounded-signal-isolation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d4363b11ec4e
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 52.22
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Climate-induced variations in global wildfire danger from 1979 to 2013 lengthened fire weather seasons across 29.6 million km² (25.3%) of Earth’s vegetated surface, raising global mean fire weather season length by 18.7% [s:002].
- **The Trick:** Convert daily weather from three reanalysis datasets into three normalized fire danger indices, then define fire weather season length as the number of days each year when fire danger is above half its value range [s:007].
- **Counterfactual:** Without this climate-only metric, changes in fire weather would be mixed with ignition availability, fuel availability, and human suppression, which can prevent fire weather changes from becoming realized burned area [s:022].

## 1. What Was the Problem?
Wildfires sit at the intersection of dry weather, available fuel, and ignition sources, so climate alone does not directly equal burned area [s:005]. Weather is the most variable and largest driver of regional burned area, and temperature, relative humidity, precipitation, and wind speed independently influence spread rates and intensities [s:005]. The problem was to measure climate-driven fire danger globally over 35 years without confusing weather potential with actual ignitions, fuel state, or suppression [s:006]. The paper therefore targeted a repeatable annual metric that could be mapped across space and time using daily meteorological data [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was that landscape-scale fire behaviour depends on local weather, while biome-level wildfire potential is better represented by fire danger indices tied to daily synoptic weather patterns [s:006]. Fire danger indices capture changes in live and dead plant material moisture, but they still describe ignitability, spread rate, and control difficulty rather than realized burning [s:006]. Actual fire activity can fail to appear even when weather is dangerous because fires may not ignite, fuel may be unavailable, or humans may suppress fires [s:022]. A global trend study also needed comparable daily inputs across decades, which motivated the use of three sub-daily global meteorological reanalysis datasets [s:007].

## 3. What Solution Worked
The solution used three daily global climate datasets: NCEP Reanalysis, NCEP-DOE Reanalysis II, and ECMWF Interim Reanalysis [s:007]. From those data, the study calculated the US Burning Index, the Canadian Fire Weather Index, and the Australian or McArthur Forest Fire Danger Index [s:007]. Daily fire danger indices were normalized to a common scale and resampled to a common resolution, then converted into annual fire weather season length for each grid cell [s:007]. All nine fire weather season lengths for each location were averaged into an ensemble mean, reducing dependence on any single reanalysis or index [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Extract sub-daily surface meteorological fields from NCEP and ECMWF reanalysis products, including temperature, humidity-related variables, pressure, precipitation, snow depth, and wind components [s:023].
2. Summarize six-hourly NCEP fields to daily values and use ECMWF three-hourly fields at higher spatial and temporal resolution [s:023].
3. Calculate daily fire danger indices from weather variables related to ignitability, spread rate, and control difficulty of an initiating wildland fire [s:006].
4. Normalize and resample the three daily fire danger indices so they can be combined consistently across grids and datasets [s:007].
5. Define fire weather season length as the number of days each year when fire danger is above half its value range [s:007].
6. Average the nine resulting season-length estimates into an ensemble mean for each location [s:007].
7. Test trends with Mann–Kendall trend tests after a four-step process to reduce serial autocorrelation effects, and estimate slopes with Theil–Sen non-parametric trend slope estimators [s:025].
8. Compare the metric with reported burned area and global net land carbon flux to check whether climate-driven fire weather variation tracks observed fire-relevant outcomes [s:012].

## 5. Concrete Walkthrough / Core Equation
A tiny example shows the season-length rule without adding any external fire model [d:toy_check]. Suppose a normalized daily fire danger series has values `[0.2, 0.7, 0.9, 0.4, 0.8]`; its range is `0.9 − 0.2 = 0.7`, so the half-range threshold is `0.2 + 0.5 × 0.7 = 0.55` [d:toy_check]. The days above that threshold are the second, third, and fifth values, giving a season length of 3 days [d:toy_check]. The same rule is applied to each grid cell and year, then ensemble-averaged across the three index–dataset combinations [s:007].

```python
# [d:toy_check]
import numpy as np

danger = np.array([0.2, 0.7, 0.9, 0.4, 0.8], dtype=float)

lo = danger.min()
hi = danger.max()
rng = hi - lo
threshold = lo + 0.5 * rng

season_length = int((danger > threshold).sum())

assert np.isclose(rng, 0.7)
assert np.isclose(threshold, 0.55)
assert season_length == 3
```

## 6. Verification & Where It Breaks
Verification used observed burned-area and carbon-flux comparisons plus trend significance tests [s:012]. US fire weather season length correlated with annual burned area at `ρ=0.679` and `ρ=0.683` for the full series and 1992–2013 period, while long fire weather season affected area correlated at `ρ=0.663` and `ρ=0.715` [s:012]. Fire weather season length and long fire weather season affected area were significantly correlated with global net land carbon flux, with MODIS-period correlations reaching `ρ=−0.797` and `ρ=−0.825` [s:014]. The metric breaks as a direct burned-area predictor when fires are not ignited, fuel is unavailable, or suppression prevents spread [s:022]. It also does not account for inter-annual variations in within-season fire weather severity, so future work should combine season length with severity measures [s:018].
