---
schema_version: '2.1'
id: PMC-6691109
kind: solved_problem
title: Recent pace of change in human impact on the world’s ocean
year: 2019
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: aa06cab0c815073a83ab1d325b2a09bb6d81f8b954a5d976a01c904785e15042
raw_observation:
  what_was_getting_in_the_way: Prior work could only produce static snapshots of cumulative human impact
    on the ocean at a single point in time, leaving a fundamental gap in understanding how fast cumulative
    impacts are actually changing — the pace, direction, and drivers of change across ocean space were
    invisible [s:002].
  what_changed: The authors computed annual cumulative human impact (CHI) for every 1 km² raster cell
    across 11 consecutive years (2003–2013), then applied a per-cell linear regression to extract statistically
    significant slopes, turning a static map into a dynamic trend map [s:004].
  what_moved: 59% of the global ocean was found to be experiencing significantly increasing cumulative
    impact (slope > 0, p < 0.05), with the median global CHI nearly doubling from 0.59 in 2003 to 1.0
    in 2013 [s:006].
one_sentence_insight: A snapshot of ocean impact gives a false sense of condition because the vast majority
  of the ocean is on a steep upward trajectory that a static map cannot reveal.
the_trick: By holding the methodology constant across all 11 years — same stressor definitions, same vulnerability
  matrix, same rescaling — the authors isolated genuine temporal change from methodological artifacts,
  making the trend slopes robust to model parameters [s:018]. Each year's stressor rasters were rescaled
  identically (divided by the 99.99th quantile, log-transformed where skewed), so any detected slope reflected
  real change in stressor intensity rather than shifting baselines or definitional drift.
counterfactual: Without annual resolution, the doubling of median global impact over a single decade would
  have been invisible, and regions like the Black Sea already at risk of ecosystem collapse would not
  have been flagged as accelerating fastest [s:006][s:009]. Without a constant methodology across years,
  apparent trends could be artifacts of changing definitions or rescaling rather than real ecological
  change.
enabling_conditions:
- Annual stressor intensity rasters available at ~1 km resolution for all 14 included stressors across
  11 consecutive years (2003–2013)
- A fixed vulnerability matrix (0–4 scale) applied identically to every year, ensuring temporal comparability
- Consistent rescaling protocol (99.99th quantile normalization with log transform for skewed distributions)
  applied uniformly across all years and stressors
- WGS84 Mollweide projection with nearest-neighbor resampling to preserve area and avoid interpolation
  artifacts across years
problem_structure:
  objects: A global raster grid of ~1 km² cells, each containing a time series of 14 stressor intensity
    values (rescaled to 0–1) and a vulnerability matrix mapping 21 marine ecosystems to stressor sensitivity
    scores (0–4).
  unknown: The per-cell annual slope of cumulative human impact (CHI) over 2003–2013, its statistical
    significance, and the attribution of that slope to individual stressors.
  constraints: Only stressors with available annual spatial data could be included; several known stressors
    (deep sea mining, plastic pollution, noise pollution, aquaculture) were excluded entirely due to lack
    of temporal or spatial data [s:018]. The linear rescaling assumption ignores ecological thresholds
    known for very few stressors [s:027].
  objective: Identify which ocean cells show statistically significant increasing or decreasing cumulative
    impact trends, quantify the global proportion and magnitude of change, and attribute trends to specific
    stressor categories.
  regime: Global ocean at ~1 km spatial resolution over a 10-year window (2003–2013), with 14 stressors
    and 21 ecosystems; results are explicitly conservative because post-2013 worsening and excluded stressors
    are not captured [s:018].
  invariants: The vulnerability matrix, stressor definitions, rescaling protocol, and projection remain
    fixed across all 11 years, ensuring that any detected temporal change in CHI reflects real stressor
    intensity change rather than methodological drift [s:018].
failed_attempts:
- approach: Static single-year cumulative impact mapping
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Previous cumulative impact assessments mapped the intensity of human stressors at a single
    point in time, producing a static picture that could not answer the pressing policy question of how
    quickly cumulative impact was changing, because most global datasets did not provide results at regular
    annual intervals [s:002][s:003].
  span: s:002
- approach: Inclusion of all known human stressors in cumulative impact assessment
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Several stressors used in earlier impact analyses (invasive species, ocean pollution,
    UV intensity, benthic structures) were excluded entirely because they lacked the temporal resolution
    needed to estimate annual change, and many known activities (deep sea mining, plastic pollution, offshore
    energy, aquaculture, noise pollution) could not be included at all due to limited or nonexistent data
    on their spatial distribution or temporal change [s:025][s:018].
  span: s:025
operator_interface:
  requires:
  - A multi-dimensional composite indicator computable per spatial cell from component stressor rasters
  - A consistent rescaling scheme (common quantile or threshold) applicable uniformly across all time
    steps
  - A vulnerability or weight matrix mapping each component to each affected subsystem
  - At least ~10 consecutive annual observations per cell to support per-cell regression
  produces:
  - Per-cell statistically significant temporal slope of the composite indicator
  - Attribution of trend direction and magnitude to individual component stressors
  - A dynamic trend map distinguishing accelerating, stable, and decelerating regions
  conflicts_with:
  - When component stressors lack annual temporal resolution, per-cell slopes cannot be estimated
  - When the rescaling or weighting scheme changes across time steps, detected trends conflate real change
    with methodological drift
  - When the number of time steps is too short for reliable per-cell linear regression significance testing
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: constant_methodology_temporal_differentiation
  abstract_form: 'Compute a weighted composite indicator per spatial unit at each of N consecutive time
    steps under a held-constant methodology, then apply per-unit linear regression to extract statistically
    significant temporal slopes, converting a static composite map into a dynamic trend map with per-component
    driver attribution.

    '
  before_state: 'A static composite indicator map at a single point in time, aggregating multiple weighted
    components per spatial cell, with no information about the rate or direction of change.

    '
  obstacle: 'The composite indicator is a function of multiple components whose individual temporal trajectories
    are unknown; a single snapshot cannot distinguish a stable high-value region from one rapidly approaching
    a critical threshold, and most component datasets lack the annual resolution needed for direct trend
    estimation.

    '
  transformation: '(1) Rescale each component to a common [0,1] range using a fixed quantile or threshold
    rule applied identically across all N years. (2) Compute the composite indicator per cell per year
    by weighting each rescaled component by a fixed vulnerability/impact matrix and summing. (3) Apply
    ordinary least-squares linear regression to each cell''s N-year composite time series to extract slope
    and p-value. (4) Attribute trend drivers by examining individual component trends and leave-one-component-out
    sensitivity.

    '
  invariant_exploited: 'Methodological invariance across time steps — the rescaling rule, weight matrix,
    and aggregation formula are held constant for all N years — so that any detected temporal slope in
    the composite reflects genuine change in component intensities rather than artifacts of changing methodology.

    '
  cost_paid: 'Exclusion of all components lacking annual temporal resolution (conservative underestimation
    of total impact); linear rescaling ignores known and unknown ecological thresholds; per-cell OLS assumes
    approximately linear trends over the observation window and loses power for short or noisy time series;
    computational cost scales as O(cells × components × years).

    '
  preconditions:
  - Each component stressor must have a spatially explicit raster available at annual temporal resolution
    for all N years
  - A fixed, justifiable rescaling rule (e.g., global quantile or biological threshold) must be applicable
    uniformly across all years
  - A vulnerability or weight matrix must be defined for all component-subsystem pairs
  - N must be large enough (≥ ~8–10) for per-cell linear regression to yield reliable significance tests
  failure_modes:
  - If the rescaling or weighting scheme is modified mid-series, detected trends conflate real change
    with methodological drift
  - If a dominant component's data availability changes mid-series (e.g., sensor change, coverage gap),
    the composite trend is confounded by data artifacts
  - If true dynamics are strongly nonlinear (e.g., threshold effects, tipping points), linear per-cell
    slopes underestimate acceleration near critical transitions
  - If the number of time steps is too short or inter-annual noise is too high, per-cell significance
    testing loses power and produces spurious null results
sources:
- id: PMC-6691109
  title: Recent pace of change in human impact on the world’s ocean
  url: https://doi.org/10.1038/s41598-019-47201-9
solves:
- P-recent-pace-of-change-in-human-impact-on-the-world-s-oce
uses:
- gross-vs-net-change-accounting
breaks_obstacle:
- static-snapshot-hides-temporal-trajectory
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a7743cbef512
  domain_engineer:
    role: eng-07
    exec_on: eng-23
    box: BoxF
    port: '19023'
    tok_s: 63.44
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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

- **What Was Getting In The Way:** Prior work could only produce static snapshots of cumulative human impact on the ocean at a single point in time, leaving a fundamental gap in understanding how fast cumulative impacts are actually changing — the pace, direction, and drivers of change across ocean space were invisible [s:002].
- **What Changed:** The authors computed annual cumulative human impact (CHI) for every 1 km² raster cell across 11 consecutive years (2003–2013), then applied a per-cell linear regression to extract statistically significant slopes, turning a static map into a dynamic trend map [s:004].
- **What Moved:** 59% of the global ocean was found to be experiencing significantly increasing cumulative impact (slope > 0, p < 0.05), with the median global CHI nearly doubling from 0.59 in 2003 to 1.0 in 2013 [s:006].
- **One-Sentence Insight:** A snapshot of ocean impact gives a false sense of condition because the vast majority of the ocean is on a steep upward trajectory that a static map cannot reveal [s:016].
- **The Trick:** By holding the methodology constant across all 11 years — same stressor definitions, same vulnerability matrix, same rescaling — the authors isolated genuine temporal change from methodological artifacts, making the trend slopes robust to model parameters [s:018].
- **Counterfactual:** Without annual resolution, the doubling of median global impact over a single decade would have been invisible, and regions like the Black Sea already at risk of ecosystem collapse would not have been flagged as accelerating fastest [s:006][s:009].

## 1. What Was the Problem?

Human activities interact with the oceans through at least 14 distinct stressors — including climate change, fishing, land-based pollution, and shipping — and their combined cumulative effect threatens marine ecosystems globally [s:002]. Policy frameworks like the EU's Marine Strategy Framework Directive and UN Sustainable Development Goal 14 require understanding not just where cumulative impacts are high, but how fast they are changing, to guide strategic management [s:003]. The critical missing piece was the pace of change: existing analyses provided only static maps of cumulative human impact at a single moment, unable to distinguish a stable high-impact zone from one rapidly deteriorating toward ecosystem collapse [s:002]. Expanding ocean uses — offshore energy, ocean farming, ocean mining — demanded a dynamic baseline showing whether cumulative impact at any given location was rising, falling, or holding steady, and which stressors drove those changes [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous cumulative impact assessments mapped the intensity of human stressors at a single point in time, producing a static picture of where impacts were concentrated [s:002]. This static approach could not answer the pressing policy question: how quickly is cumulative impact changing? [s:003]. The bottleneck was fundamentally a data and methodology problem — most global datasets reporting stressor intensity did not provide results at regular annual intervals, making it impossible to compute temporal trends [s:025]. Several stressors used in earlier impact analyses (invasive species, ocean pollution, UV intensity, benthic structures) were excluded entirely because they lacked the temporal resolution needed to estimate annual change from 2003 to 2013 [s:025]. Additionally, many known human activities — deep sea mining, plastic pollution, offshore energy, aquaculture, noise pollution — could not be included at all due to limited or nonexistent data on their spatial distribution or temporal change [s:018]. The result was that prior static maps, while useful, gave a false sense of condition by hiding the trajectory of change beneath a single-year snapshot [s:016].

## 3. What Solution Worked

The authors built on previous cumulative impact methodology but extended it to compute CHI annually for each of 11 years (2003–2013) at ~1 km resolution [s:004]. For each year, they mapped the intensity of 14 stressors rescaled to 0–1 values, multiplied each stressor's intensity by the corresponding vulnerability of 21 marine ecosystems, summed across stressors to get cumulative impact per cell, and then applied a linear regression model to each raster cell to extract the annual slope and its statistical significance [s:004][s:021]. Stressor intensity rasters were rescaled by dividing by the 99.99th quantile across all global cells and years (capped at 1), with log transformation applied where distributions were highly skewed [s:027][s:028]. Ocean acidification was rescaled using known biological thresholds rather than quantiles [s:027]. The vulnerability matrix assigned each ecosystem-stressor pair a value from 0 to 4, and stressor impacts were computed by multiplying intensity × ecosystem presence × vulnerability, summed across habitats and divided by the number of habitats per cell [s:022]. This consistent methodology across all years meant that any detected trend reflected real change in stressor intensity, not methodological drift [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Assemble annual stressor rasters.** For each of 11 years (2003–2013), 14 stressor intensity layers were compiled at ~1 km resolution, covering four categories: fishing (5 sub-stressors), climate change (SST, ocean acidification, sea level rise), land-based pressures (nutrient pollution, organic chemical pollution, direct human, light), and commercial activities [s:024].
2. **Rescale to a common 0–1 scale.** Each stressor was divided by its 99.99th quantile across all years and global cells, with log transformation for highly skewed distributions, enabling direct comparison across stressors with different units [s:027][s:028].
3. **Compute ecosystem-specific impacts.** For each stressor *j* and ecosystem *i*, the stressor intensity raster was multiplied by the ecosystem presence raster and the vulnerability value μ_ij (0–4), then summed across all habitats and divided by the number of habitats *m* per cell [s:022].
4. **Sum to cumulative impact.** All 14 stressor impact rasters were summed to produce a single CHI raster per year per km² cell [s:023].
5. **Extract temporal trends.** A linear regression was applied to each raster cell's 11-year CHI time series; cells with slope significantly different from zero (p < 0.05) were flagged as showing significant change [s:021].
6. **Attribute drivers.** The contribution of each stressor to the overall trend was isolated by examining individual stressor trends and by removing specific stressors (e.g., SST) to see how the remaining stressors' trends shifted [s:011][s:012].
7. **Result:** 59% of the global ocean showed significantly increasing CHI; climate change stressors (SST anomalies and ocean acidification) accounted for ~75% and ~16% of the global increase respectively; median global CHI nearly doubled from 0.59 to 1.0 [s:006][s:011].

## 5. Concrete Walkthrough / Core Equation

The core equation computes cumulative impact per cell by summing stressor impacts, where each stressor impact is the product of intensity, ecosystem presence, and vulnerability, averaged across habitats [d:toy_check].

Consider a toy cell with 2 habitats (coral reef and seagrass) and 3 stressors (SST, fishing, pollution). We set up the vulnerability matrix and compute CHI step by step [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

# Toy: 1 cell, 2 habitats, 3 stressors
# Habitat presence: coral=1, seagrass=1 (both present)
# Vulnerability matrix (habitats x stressors), values 0-4
V = np.array([
    [4, 2, 3],  # coral: SST=4, fishing=2, pollution=3
    [1, 3, 2],  # seagrass: SST=1, fishing=3, pollution=2
])

# Stressor intensities (0-1 scale) for this cell
D = np.array([0.8, 0.5, 0.6])  # SST, fishing, pollution

# Ecosystem presence (1 if present)
E = np.array([1, 1])  # both habitats present

# Step 1: stressor impact per stressor = sum(E_i * V_ij * D_j) / m
m = len(E)  # 2 habitats
stressor_impacts = np.array([
    np.sum(E * V[:, j] * D[j]) / m for j in range(len(D))
])
# SST: (1*4*0.8 + 1*1*0.8)/2 = (3.2+0.8)/2 = 2.0
# Fishing: (1*2*0.5 + 1*3*0.5)/2 = (1.0+1.5)/2 = 1.25
# Pollution: (1*3*0.6 + 1*2*0.6)/2 = (1.8+1.2)/2 = 1.5

# Step 2: cumulative impact = sum of stressor impacts
CHI = np.sum(stressor_impacts)

assert np.allclose(stressor_impacts, [2.0, 1.25, 1.5])
assert np.isclose(CHI, 4.75)
```

The SST stressor contributes the most (2.0) because coral reef has the highest vulnerability (4) to SST, demonstrating how the vulnerability weighting amplifies impact where ecosystems are most sensitive [d:toy_check].

## 6. Verification & Where It Breaks

The authors verified robustness by confirming that global patterns and results were stable across model parameters, including stressor vulnerability weights, because the methodology remained consistent across all 11 years [s:018]. The use of the WGS84 Mollweide projection preserved area so that polar regions were not visually over-represented [s:023]. Nearest-neighbor resampling from coarser native resolutions to 1 km preserved original data values without introducing interpolation artifacts [s:023]. However, the results are explicitly conservative: many known stressors were excluded entirely — deep sea mining, plastic pollution, offshore energy, aquaculture, noise pollution, oil spills — primarily due to lack of spatial or temporal data [s:018]. The analysis also excluded the most recent 5 years (post-2013), during which climate-related stressors are expected or known to have further increased [s:018]. The linear rescaling assumption ignores ecological thresholds that likely exist but are known for very few stressors [s:027]. Significant decreases in CHI observed in some high-sea regions (e.g., parts of the Southern Ocean) were attributed to local relaxation of climate stressors, particularly ocean temperature, and do not appear to persist as global climate change continues to accelerate beyond 2013 [s:009]. The framework captures change in measured stressors only; unmeasured and expanding activities mean the true pace of cumulative impact change is almost certainly faster than reported [s:018][s:020].
