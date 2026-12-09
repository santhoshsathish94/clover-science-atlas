---
schema_version: '2.1'
id: PMC-7311549
kind: solved_problem
title: Climate change will affect global water availability through compounding changes
  in seasonal precipitation and evaporation
year: 2020
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6968402e0bdfa89a85e6b5d990e47ff838b14ed9a9c174e853dd13fce888762f
one_sentence_insight: Climate change reshapes global water availability through compounding
  shifts in both seasonal precipitation and evaporation, making seasonally variable
  regimes even more variable.
the_trick: Classify every global land pixel into one of nine hydroclimatic regimes
  by crossing annual mean precipitation (Low / Moderate / High via 30th and 70th percentile
  cuts) with apportionment entropy of monthly precipitation (also Low / Moderate /
  High), then project future changes in both mean and seasonal variation independently
  using Bayesian-model-averaged CMIP5 ensembles and Theil-Sen trend estimation.
counterfactual: Without separating seasonal variation from annual mean, the study's
  central finding—that four regimes show increased precipitation variation while five
  show decreased evaporation variation coupled with increasing mean precipitation
  and evaporation—would be completely missed.
enabling_conditions:
- Non-parametric apportionment entropy captures higher-order seasonal distribution
  statistics that parametric measures like coefficient of variation miss.
- Bayesian model averaging weights CMIP5 models by how well they reproduce observed
  spatial patterns in both totals and apportionment entropy, yielding high R² (0.85–0.94).
- Percentile-based regime classification (30th / 70th) provides a data-driven, reproducible
  partition of global land into nine hydroclimatic classes.
- Theil-Sen robust trend estimation quantifies projected changes in annual totals
  and apportionment entropy with 95% confidence intervals.
problem_structure:
  objects: Monthly precipitation and evaporation time series at 2.5° × 2.5° grid cells
    over global land; annual mean totals; apportionment entropy computed from 12 monthly
    shares of annual total; nine-regime categorical classification; available water
    as precipitation minus evaporation.
  unknown: Future changes (2070–2099 vs. 1971–2000) in annual mean precipitation,
    annual mean evaporation, apportionment entropy of precipitation, and apportionment
    entropy of evaporation, partitioned across nine hydroclimatic regimes.
  constraints: Projections must come from CMIP5 models under three RCP scenarios (2.6,
    4.5, 8.5); model weights are constrained by agreement with observed GPCC precipitation
    (1901–2005) and GLEAM evaporation (1980–2015); regime thresholds are fixed at
    30th and 70th percentiles of the reference period.
  objective: Identify which hydroclimatic regimes experience compounding increases
    or decreases in both mean and seasonal variation of precipitation and evaporation,
    and determine resulting changes in available water across wet and dry seasons.
  regime: Global land surface at coarse spatial resolution (2.5°), late-21st-century
    projections relative to a 1971–2000 baseline, using a 21-model CMIP5 ensemble.
  invariants: Annual total water balance identity (available water = precipitation
    − evaporation) holds at every grid cell and timestep; apportionment entropy is
    bounded between zero and ln(12); regime classification thresholds are fixed to
    the reference period and do not shift with future climate.
failed_attempts:
- approach: Parametric measures of seasonal variation (coefficient of variation, standard
    deviation) applied to precipitation and evaporation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Parametric measures such as coefficient of variation and standard
    deviation do not capture higher-order distributional statistics the way apportionment
    entropy does, so they miss critical features of how evenly or unevenly annual
    water is distributed across months.
  span: s:007
- approach: Global climate classifications that ignored seasonal variation characteristics
    from a non-parametric standpoint
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing global climate classifications rarely considered seasonal
    hydroclimatic patterns from a non-parametric statistical standpoint, leaving the
    compounding interaction between mean shifts and seasonal redistribution unexamined
    across global land regions.
  span: s:004
- approach: Studies examining only annual mean trends or only extreme events in precipitation
    or evaporation, but not both concomitantly
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Few studies examined concomitant changes in both annual mean and
    seasonal variation in precipitation and evaporation together, making it impossible
    to identify whether a region's water availability change is driven by a mean shift,
    a seasonal redistribution, or a compounding of both.
  span: s:004
operator_interface:
  requires:
  - Monthly-resolution time series (>=12 bins per cycle) for each spatial unit
  - Two or more independent variables whose seasonal distributions must be jointly
    classified
  - A multi-model ensemble with sufficient spread to weight via Bayesian averaging
  - A historical reference period with observational data for ensemble calibration
  produces:
  - A discrete regime label per spatial unit encoding both mean level and seasonal
    evenness
  - Projected trend directions (sign and confidence interval) for mean and seasonal
    variation separately
  - A composite available-water signal decomposed into wet-season and dry-season components
  conflicts_with:
  - Spatial units with fewer than one full annual cycle of data
  - Regimes where inter-model spread dominates the projected signal (inconclusive
    trends)
  - Applications requiring sub-monthly or extreme-event resolution
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a heterogeneous domain into discrete regimes by jointly
    thresholding a mean-level statistic and a non-parametric seasonal-evenness statistic
    (apportionment entropy), then project future changes in both dimensions independently
    per regime using a weighted multi-model ensemble.

    '
  before_state: 'A continuous field of spatiotemporal data (monthly values over multiple
    years) across a heterogeneous domain, with no decomposition of mean level versus
    seasonal distribution shape.

    '
  obstacle: 'Annual-mean statistics conflate regions with fundamentally different
    seasonal concentration patterns; parametric dispersion measures (standard deviation,
    coefficient of variation) miss higher-order distributional shape; a single global
    trend statistic obscures regime-specific compounding changes in both mean and
    seasonality.

    '
  transformation: '(1) Compute apportionment entropy of monthly shares within each
    annual cycle to obtain a scalar evenness measure invariant to total magnitude.
    (2) Classify each spatial unit into a discrete regime by crossing percentile thresholds
    on annual mean with percentile thresholds on apportionment entropy (3×3 = 9 regimes).
    (3) Weight each ensemble member by Bayesian model averaging calibrated against
    observed spatial patterns in both mean and entropy. (4) Compute Theil-Sen trends
    in mean and entropy separately per regime for future projections.

    '
  invariant_exploited: 'Apportionment entropy is invariant to the total magnitude
    of the annual sum and depends only on the relative distribution across bins, so
    mean level and seasonal evenness are orthogonal axes for regime classification;
    this orthogonality allows compounding changes in both dimensions to be detected
    independently.

    '
  cost_paid: 'Discretization into 9 regimes loses within-regime continuous variation;
    apportionment entropy requires at least 12 temporal bins per cycle; Bayesian model
    averaging requires a calibration period with reliable observations; Theil-Sen
    trend estimation assumes monotonic trends within the projection window.

    '
  preconditions:
  - At least 12 temporal bins per annual cycle available for entropy computation
  - Multi-model ensemble with a calibration period against observational references
  - Spatial units large enough to yield statistically meaningful monthly aggregates
  - Monotonic or near-monotonic projected trends within the projection window for
    Theil-Sen validity
  failure_modes:
  - Sub-monthly or extreme-event dynamics are invisible to monthly apportionment entropy
  - Regimes with high inter-model spread yield inconclusive trend confidence intervals
  - Regions near regime boundaries may flip classification under small perturbations
    in thresholds
  - Non-stationary seasonal cycles (e.g., shifting monsoon onset) violate the fixed
    12-bin partition assumption
sources:
- id: PMC-7311549
  title: Climate change will affect global water availability through compounding
    changes in seasonal precipitation and evaporation
  url: https://doi.org/10.1038/s41467-020-16757-w
solves:
- P-climate-change-will-affect-global-water-availability-thr
uses:
- apportionment_entropy_seasonal_partitioning
- bayesian_model_averaging_ensemble_weighting
- percentile_threshold_regime_classification
breaks_obstacle:
- seasonal_variation_conflated_with_annual_mean
- heterogeneous_model_projection_reliability
depends_on: []
combines_with:
- W2485420366
provenance:
  memory_snapshot_sha: a6e4c253f4ba
  domain_engineer:
    role: eng-07
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 60.28
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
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
- **One-Sentence Insight:** Climate change will affect global water availability through compounding changes in seasonal precipitation and evaporation, and the dominant pattern is that seasonally variable regimes become more variable [s:001][s:002].
- **The Trick:** Classify global land into nine hydroclimatic regimes using non-parametric apportionment entropy of monthly precipitation and annual precipitation means, then project future changes in both mean and seasonal variation under CMIP5 scenarios [s:007][s:009].
- **Counterfactual:** Without separating seasonal variation from annual mean, the study’s central finding would be missed: four regimes show increased precipitation variation, while five show decreased evaporation variation coupled with increasing mean precipitation and evaporation [s:002].

## 1. What Was the Problem?
Water availability depends on the spatio-temporal distribution of both precipitation and evaporation, not just annual totals [s:004]. Human and ecosystem sustainability depends on adequate water availability, and future changes in both variables can alter regional water supply [s:003]. Existing global climate studies rarely considered seasonal hydroclimatic patterns from a non-parametric statistical standpoint [s:002]. The missing question was how annual mean precipitation, seasonal precipitation variation, annual mean evaporation, and seasonal evaporation variation combine across global land regions [s:004]. The problem was therefore not only whether water changes, but when it becomes available and whether wet and dry seasons shift together [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior studies had examined trends in annual mean precipitation, seasonal variation, and extreme events, and had also examined corresponding evaporation changes [s:004]. But few studies examined concomitant changes in both annual mean and seasonal variation in precipitation and evaporation [s:004]. Existing global climate classifications often did not consider seasonal variation characteristics from a non-parametric standpoint, even though those characteristics vary across global land regions [s:004]. Parametric measures such as coefficient of variation and standard deviation do not capture higher-order statistics in the way apportionment entropy does [s:007]. Ignoring seasonal variability of precipitation magnitude can misrepresent actual water supply conditions [s:029].

## 3. What Solution Worked
The solution was a nine-regime classification based on annual mean precipitation and seasonal variation measured by apportionment entropy [s:007][s:009]. The reference period was 1971–2000, and global land regions were divided using percentile thresholds: below the 30th percentile as Low, 30–70th as Moderate, and above the 70th as High [s:009]. Future projections came from 21 CMIP5 models under RCP 2.6, RCP 4.5, and RCP 8.5 [s:026]. Bayesian model averaging assigned higher weights to models that better replicated observed spatial patterns in precipitation and evaporation totals and apportionment entropy [s:030]. Theil-Sen estimation then quantified projected trends in totals and seasonality [s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Observed GPCC precipitation data at 2.5 × 2.5° for 1901–2005 and GLEAM evaporation data for 1980–2015 were used as observational references [s:025].  
2. Monthly precipitation and evaporation were aggregated by regime, and apportionment entropy measured how evenly annual totals were distributed across 12 months [s:027].  
3. Higher apportionment entropy implied lower seasonal variation, while lower apportionment entropy implied higher seasonal variation [s:007].  
4. Global land was classified into nine regimes using annual precipitation means and apportionment entropy thresholds [s:009].  
5. Regime HPLAE and MPLAE covered mostly monsoon-influenced regions such as the Indian subcontinent, Northeast Asia, Northern Australia, and parts of Africa, covering about 15% of land area [s:010].  
6. Bayesian model averaging used observed annual precipitation from 1971–2000 and evaporation from 1980–2005 to estimate optimal CMIP5 model weights [s:031].  
7. The BMA ensemble reproduced spatial patterns with R² values of 0.94 for TOTP, 0.92 for TOTE, 0.91 for AEP, and 0.85 for AEE [s:032].  
8. Future changes were computed for 2070–2099 relative to 1971–2000, and available water was estimated as precipitation minus evaporation [s:034].  
9. Wet and dry seasons were defined as 3-month periods of maximum and minimum available water in the historical base period [s:035].

## 5. Concrete Walkthrough / Core Equation
A tiny example uses two 12-month precipitation vectors: one evenly distributed and one concentrated in a wet season [d:toy_check]. Apportionment entropy is computed from monthly shares of annual total, so an even vector has maximum entropy while a concentrated vector has lower entropy [s:027]. The toy check verifies the exact apportionment-entropy formula using fixed arrays, not random simulations [d:toy_check]. It also verifies that the even vector has higher entropy than the concentrated vector, matching the paper’s interpretation that higher AE means lower seasonal variation [s:007]. The available-water identity is checked as monthly precipitation minus monthly evaporation [s:034].

```python
# [d:toy_check]
import numpy as np

def apportionment_entropy(x):
    x = np.asarray(x, dtype=float)
    p = x / x.sum()
    return -np.sum(p * np.log(p))

even = np.ones(12)
wet_season = np.array([1,1,1,1,1,1,1,1,1,1,1,16], dtype=float)

ae_even = apportionment_entropy(even)
ae_wet = apportionment_entropy(wet_season)

assert np.isclose(ae_even, np.log(12))
assert ae_wet < ae_even

p = np.array([10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 20], dtype=float)
e = np.array([4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 8], dtype=float)
wa = p - e
assert np.isclose(wa.sum(), p.sum() - e.sum())
```

## 6. Verification & Where It Breaks
The BMA ensemble was verified against observed spatial patterns, with R² values of 0.94 for TOTP, 0.92 for TOTE, 0.91 for AEP, and 0.85 for AEE [s:032]. Theil-Sen slopes and 95% confidence intervals were used for projected changes in annual totals and apportionment entropy [s:012][s:033]. The main robust signal is increased annual mean precipitation in all land regimes and increased annual mean evaporation in all regimes [s:021]. The method breaks for hydrologic extremes because current coupled climate models have limitations in capturing key drivers of persistent weather extremes [s:023]. Dry-season available-water changes are also inconclusive in some regimes because of large spread among models [s:019].
