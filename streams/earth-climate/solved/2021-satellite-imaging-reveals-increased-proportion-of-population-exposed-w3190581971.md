---
schema_version: '2.1'
id: W3190581971
kind: solved_problem
title: Satellite imaging reveals increased proportion of population exposed to floods
year: 2021
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e71d4f1a2bb05823dbc38e91ee92313f6a36329ce1068bb11d05969ef42aa5dc
one_sentence_insight: Daily 250-meter MODIS satellite imagery reveals 290 million
  people affected by 913 large floods from 2000–2018, showing a 20% increase in flood
  exposure ten times higher than prior model-based estimates.
the_trick: The team bypassed modeled flood hazard maps entirely and instead used empirically
  derived and adaptive Otsu thresholds on short-wave infrared, near-infrared, and
  red MODIS bands to detect actual surface water from 12,719 satellite images, producing
  913 validated flood maps. This direct observation captured real inundation events
  — including dam breaks, pluvial events, and snowmelt — that global flood models
  systematically miss, then overlaid the observed extents with the Global Human Settlement
  Layer to compute population exposure.
counterfactual: Without satellite-observed inundation, population exposure estimates
  would have remained anchored to global flood models that previously reported only
  a 2.6% increase in flood exposure from 1970–2010 across 22 countries, missing the
  widespread increases now documented in 78 countries across all continents.
enabling_conditions:
- Twice-daily global revisit capability of NASA MODIS providing sufficient temporal
  density to capture flood events at 250-meter resolution
- Adaptive Otsu thresholding on SWIR, NIR, and red bands enabling robust water detection
  across varying global and seasonal conditions
- Availability of higher-resolution 30m Landsat scenes for independent validation
  of MODIS-derived flood maps across 123 events
- Global Human Settlement Layer (GHSL) providing spatially explicit population distributions
  to overlay onto observed flood extents
problem_structure:
  objects: Daily multispectral satellite raster images (MODIS bands 1, 2, 7 at 250m
    resolution), binary flood extent maps derived from spectral thresholding, and
    gridded population rasters (GHSL) representing human settlement distributions
    across 78+ countries over 2000–2018.
  unknown: The true spatial extent of flood inundation for each of 913 large flood
    events, and the resulting change in the proportion of global population exposed
    to observed flooding between 2000 and 2015.
  constraints: Satellite imagery is limited to cloud-free acquisitions; flood events
    must coincide with available overpasses; spectral water detection suffers commission
    errors in northern latitudes due to low sun angle on dark soil; early years (2000–2001)
    have sparse coverage before the Aqua satellite launch, raising detection probability
    from 5% to 30% only by 2002.
  objective: Maximize accuracy of observed flood extent mapping and compute the ratio
    of population exposed to floods in the later period versus the earlier period
    per country, identifying where exposure grows faster than total population.
  regime: Continental-to-global scale over an 18-year observational window (2000–2018)
    at 250-meter spatial resolution, covering events from frequent 10-year floods
    to rare events exceeding 500-year return periods.
  invariants: Surface water has distinct spectral reflectance signatures in short-wave
    infrared and near-infrared bands compared to dry land; the spectral separability
    between water and non-water pixels is physically grounded in absorption properties
    of liquid water at these wavelengths.
failed_attempts:
- approach: Global modeled flood hazard maps used as proxies for actual flood extent
    in population exposure assessments
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Global flood models cannot capture events caused by dam breaks, pluvial
    events, snowmelt, and other causes that satellite observations detect, meaning
    the modeled hazard maps systematically underestimated the true spatial footprint
    of flooding and could not represent the full breadth of return periods from frequent
    10-year events to rare events exceeding 500-year recurrence intervals.
  span: s:004
- approach: Landmark study estimating population growth in 100-year floodplains from
    1970–2010 across 22 countries using modeled extents
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The study reported only a 2.6% increase in flood exposure but this
    figure was based on modeled rather than observed flood extents, making it impossible
    to distinguish whether flood exposure was truly stable or whether the models simply
    failed to capture the growing real-world inundation footprint.
  span: s:017
operator_interface:
  requires:
  - Repeated temporal observations of a spatially distributed scalar field at moderate
    spatial resolution (≥ daily revisit, ≤ ~250 m pixel)
  - A spectral or multi-band signal whose target class (e.g., surface water) occupies
    a distinct reflectance regime separable by thresholding
  - A static or slowly-varying covariate layer (e.g., population distribution) co-registered
    to the observation grid for downstream overlay
  - A higher-resolution reference dataset available for a representative subset of
    events to calibrate and validate detection accuracy
  produces:
  - Empirically observed spatial extent of a hazard event per occurrence, replacing
    modeled static hazard zones
  - A time-resolved change ratio of exposed-population proportion that isolates hazard-exposure
    growth from total-population growth
  - Per-event inundation maps covering a wide range of return periods (from frequent
    to >500-year) that static models cannot represent
  conflicts_with:
  - Regions with persistent cloud cover or low sun angle where spectral water detection
    fails (commission errors >65% at high latitudes)
  - Events too rapid or too small relative to sensor revisit time and pixel footprint
    (e.g., flash floods) to be captured by the imagery
  - Early-period records before a second satellite is launched, where detection probability
    is severely reduced (~5% vs ~30% after dual-satellite coverage)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Replace a static modeled hazard boundary with empirically observed
    event extents by applying adaptive per-event thresholds on multi-band spectral
    observations, then overlay a static covariate layer to compute a temporal change
    ratio that isolates hazard-exposure growth from total-population growth.

    '
  before_state: 'A hazard-exposure estimate derived from a single static modeled boundary
    (e.g., a 100-year flood zone) intersected with population data, yielding one snapshot
    of exposure with no ability to track per-event variation, diverse event types,
    or temporal change in exposure proportion.

    '
  obstacle: 'The modeled hazard boundary is a static, model-dependent construct that
    systematically underestimates the true spatial footprint of events caused by mechanisms
    outside the model (dam breaks, pluvial events, snowmelt), and cannot distinguish
    whether changes in exposure are driven by hazard change or population change.

    '
  transformation: '(1) Acquire dense temporal imagery at moderate spatial resolution.
    (2) For each event, apply an adaptive threshold (Otsu) on multi-band spectral
    features to segment the observed extent from background, producing a per-event
    binary inundation map. (3) Validate against a higher-resolution reference for
    a representative subset. (4) Take the union (maximum spatial extent) of all observed
    event maps. (5) Overlay a static population covariate to compute exposed population
    per period. (6) Form the ratio of exposed-population proportion (later period
    / earlier period) to isolate hazard-exposure change from total-population change.

    '
  invariant_exploited: 'The spectral reflectance of surface water occupies a distinct,
    physically motivated regime in short-wave infrared and near-infrared bands that
    is separable from soil, vegetation, and built surfaces by thresholding; the adaptive
    (Otsu) threshold exploits the bimodal histogram structure of each scene to find
    the optimal cut without a fixed global cutoff.

    '
  cost_paid: 'Moderate spatial resolution (250 m) misses sub-pixel inundation; ~17–20%
    commission errors (especially at high latitudes with low sun angle); detection
    probability is low (~5%) before dual-satellite coverage; only events with sufficient
    clear-sky imagery are captured, biasing the event catalog toward slower, larger
    floods; computational cost of processing >12,000 scenes and validating >30,000
    points.

    '
  preconditions:
  - A satellite sensor with daily-to-sub-daily revisit frequency and at least three
    spectral bands spanning visible through short-wave infrared
  - Sufficiently clear atmospheric conditions during or shortly after each event for
    optical detection
  - A co-registered static population or asset distribution layer on a compatible
    grid
  - A higher-resolution reference dataset available for accuracy validation on a representative
    event subset
  failure_modes:
  - Persistent cloud cover or low sun angle causes spectral water detection to fail
    or produce high commission errors (e.g., >65% at northern latitudes)
  - Events too rapid or too small relative to sensor revisit time and pixel footprint
    are missed entirely (flash floods)
  - Single-satellite periods yield severely reduced detection probability, creating
    a spurious temporal trend in early records
  - Adaptive Otsu thresholding can fail on scenes lacking a clear bimodal histogram
    (e.g., partially frozen surfaces, shallow turbid water)
sources:
- id: W3190581971
  title: Satellite imaging reveals increased proportion of population exposed to floods
  url: https://doi.org/10.1038/s41586-021-03695-w
solves:
- P-satellite-imaging-reveals-increased-proportion-of-popula
uses:
- adaptive-threshold-spectral-water-detection
- multi-temporal-satellite-imagery-acquisition
- high-resolution-cross-validation
- population-overlay-exposure-computation
breaks_obstacle:
- modeled-hazard-map-underestimation
- static-flood-zone-inability-to-capture-diverse-event-types
- data-sparse-global-exposure-estimation
depends_on:
- id: W3157632309
  span: s:016
- id: W2015053255
  span: s:016
- id: ARXIV-1810.03596
  span: s:016
- id: W2002570697
  span: s:016
- id: W2883478268
  span: s:016
- id: PMC-3597245
  span: s:016
combines_with:
- W2485420366
provenance:
  memory_snapshot_sha: 00090290309b
  domain_engineer:
    role: eng-07
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 72.65
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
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

- **One-Sentence Insight:** Nearly two decades of daily 250-meter MODIS satellite imagery reveal that 290 million people were directly affected by 913 large flood events from 2000–2018, covering 2.23 million km² of flooded area, and that at least 86 million people newly settled in locations where satellites observed inundation — a 20% increase in the proportion of population exposed to floods, ten times higher than previous estimates [s:003].
- **The Trick:** Instead of relying on modeled flood hazard maps with high uncertainty, the team used empirically derived and adaptive Otsu thresholds on short-wave infrared, near-infrared, and red MODIS bands to detect actual surface water from 12,719 satellite images, producing 913 validated flood maps that capture real inundation events including dam breaks, pluvial events, and snowmelt that global models miss [s:006][s:018].
- **Counterfactual:** Without satellite-observed inundation, population exposure estimates would have remained anchored to global flood models, which previously reported only a 2.6% increase in flood exposure from 1970–2010 across 22 countries, missing the widespread increases now documented in 78 countries across all continents [s:017][s:018].

## 1. What Was the Problem?

Flooding affects more people than any other environmental hazard and hinders sustainable development, yet where and how floods occur — and who is exposed — is changing due to rapid urbanization, new flood mitigation infrastructure, and increasing human settlements in floodplains [s:003]. From 2000–2017 there were an estimated $18-billion in annual flood damages globally, and only 13% of all disaster funds are allocated towards disaster preparedness, mitigation, and adaptation [s:004]. The core problem was that previous studies estimating population exposed to floods relied on global models with high uncertainty rather than direct observations, making it impossible to accurately determine whether flood exposure was growing, shrinking, or staying constant across different countries and regions [s:003][s:004]. Without reliable observational data, policymakers could not prioritize flood adaptation measures for regions where flood exposure was growing fastest or where it might grow faster than total population under a changing climate [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was the lack of observational data on actual flood extent. Previous studies examining changes to flood exposure, vulnerability, and the relative role of socioeconomic and climate change all relied on modeled flood hazard maps rather than satellite-observed inundation [s:004]. One landmark study estimated that population growth in 100-year floodplains had outpaced total population by only 2.6 percent from 1970–2010 in 22 countries, but this figure was based on modeled rather than observed flood extents [s:004][s:017]. Global flood models cannot capture events caused by dam breaks, pluvial events, snowmelt, and other causes that satellite observations detect, meaning the modeled hazard maps systematically underestimated the true spatial footprint of flooding [s:018]. Additionally, the Dartmouth Flood Observatory records events from a wide range of return periods — from frequent 10-year events to the highest flood on record of unknown recurrence interval exceeding 500-year return periods — a breadth that static modeled flood zones cannot represent [s:018].

## 3. What Solution Worked

The team analyzed 12,719 NASA MODIS images from 2000–2018 to produce 913 flood maps, detecting surface water at 250-m resolution via a remote sensing algorithm applying empirically derived thresholds for short-wave infrared (band 7), near-infrared (band 2), and red (band 1) wavelengths [s:006]. They modified the algorithm by using adaptive Otsu thresholds to account for varying global and seasonal flood conditions in coastal and riverine floods [s:006]. Results were validated using higher spatial resolution (30m) Landsat scenes coincident to maximum flood day across 123 events, with an accuracy assessment based on 30,685 individual validation points finding an overall mean accuracy of 83% (std. 15%) for empirical thresholds and 80% (std. 12%) for Otsu derived thresholds [s:006]. This satellite-observed inundation data was then combined with the Global Human Settlement Layer (GHSL) to compute population exposure changes, yielding estimates of 2.23 million km² of flooded area and 290 million people directly affected across 913 large flood events [s:003][s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Acquire daily satellite imagery:** 12,719 NASA MODIS images spanning 2000–2018 were collected from an orbiting optical satellite that images the entire earth twice daily, providing the temporal density needed to capture flood events [s:006].
2. **Apply spectral water detection:** Surface water was detected at 250-m resolution using empirically derived thresholds for short-wave infrared (band 7), near-infrared (band 2), and red (band 1) wavelengths, modified with adaptive Otsu thresholds to handle varying global and seasonal conditions [s:006].
3. **Validate against higher-resolution imagery:** MODIS-derived flood maps were validated using 30m Landsat scenes coincident to maximum flood day (n = 123 events), with 30,685 validation points yielding 83% mean accuracy for empirical thresholds and 80% for Otsu thresholds [s:006].
4. **Compile the Global Flood Database:** 913 flood maps were produced, representing only those events for which high-quality data was available after quality control, covering 2.23 million km² of flooded area [s:003][s:007].
5. **Overlay population data:** The maximum spatial extent of observed inundation was combined with the Global Human Settlement Layer (GHSL) to compute population exposure, finding 290 million people directly affected [s:003][s:016].
6. **Compute change in exposure proportion:** Using maximum spatial extent of observed inundation, the change in proportion of population exposed to floods was calculated as 1.20 averaged across all countries, representing a 20% mean increase from 2000 (std = +/-53%), with the proportion increasing (>1.02) in 78 countries [s:009].
7. **Project near-future exposure:** For 120 countries, Aqueduct flood risk estimates projected that by 2030, up to 758 million people will reside in the 100-year flood zone, with increases due to demographic change (117 million people) and climate change (50.3 million people, based on RCP 8.5) [s:014].

## 5. Concrete Walkthrough / Core Equation

The core equation from the paper computes the change in proportion of population exposed to floods between two time periods. For each country, the proportion exposed is the ratio of population living in observed inundation areas to total population. The change ratio compares the later period to the earlier period. If the ratio exceeds 1.0, flood exposure is growing faster than total population [s:009]. Below is a deterministic numpy verification of this ratio identity using fixed toy arrays representing two hypothetical countries with population and exposed-population data at two time steps [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy data: two countries, two time periods
# pop_2000, pop_2015: total population
# exposed_2000, exposed_2015: population in observed inundation areas
pop_2000 = np.array([100000, 50000])
pop_2015 = np.array([120000, 55000])
exposed_2000 = np.array([5000, 3000])
exposed_2015 = np.array([8000, 3200])

# Proportion exposed at each time step
prop_2000 = exposed_2000 / pop_2000   # [0.05, 0.06]
prop_2015 = exposed_2015 / pop_2015   # [0.0667, 0.0582]

# Change ratio (Eq. 7 style): proportion_later / proportion_earlier
change_ratio = prop_2015 / prop_2000  # [1.333, 0.9697]

# Country 0: exposure grew (ratio > 1.0)
assert np.isclose(change_ratio[0], (8000/120000) / (5000/100000), rtol=1e-10)
# Country 1: exposure shrank (ratio < 1.0)
assert change_ratio[1] < 1.0
# Verify identity: change_ratio = (exposed_2015 * pop_2000) / (exposed_2000 * pop_2015)
assert np.allclose(change_ratio, (exposed_2015 * pop_2000) / (exposed_2000 * pop_2015))
```

## 6. Verification & Where It Breaks

The satellite-derived flood maps were validated against higher spatial resolution (30m) Landsat scenes, with an overall mean accuracy of 83% (std. 15%) for empirical thresholds and 80% (std. 12%) for Otsu derived thresholds across 30,685 individual validation points [s:006]. Large errors of commission (>65%) were concentrated in Northern Latitudes, likely due to low sun angle on dark soil with low reflectance being confused with water [s:006]. The study's 20% increase in flood exposure proportion from 2000–2015 is significantly higher than the previously reported 2.6% from a study examining trends from 1970–2010, and the estimates may be higher than previous simulation studies because inundation observations capture events caused by flood dynamics not included in global models, such as dam breaks, pluvial events, and snowmelt [s:017][s:018]. The 913 flood events only represent those for which high-quality data was available, and population and area exposure to floods are lower in 2000 and 2001 until a second satellite (Aqua) was launched, increasing the probability of mapping a flood event from 5% in 2000 to 30% in 2002 and afterwards [s:007]. Future work should further improve population exposure estimates by incorporating more flood events, using additional satellites, modeling flood event extents when imagery fails to capture events (e.g., in flash floods), and assigning event return periods [s:018].
