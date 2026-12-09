---
schema_version: '2.1'
id: W3080319602
kind: solved_problem
title: Reconstructing Three Decades of Land Use and Land Cover Changes in Brazilian
  Biomes with Landsat Archive and Earth Engine
year: 2020
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 33be076faae419bb289c0c8ea3c62aa86dff5de79e99f8fabd70624c999f2866
one_sentence_insight: MapBiomas built 33 years of annual 30 m land-cover maps for
  all six Brazilian biomes by running a hierarchical random forest on the full Landsat
  archive via Google Earth Engine with biome-specific reference periods.
the_trick: The method constructs a rich per-year feature space from spectral mixture
  analysis fractions, NDFI indices, NDVI quartile-based wet/dry season composites,
  temporal reducers (min, max, difference, standard deviation), and entropy textures,
  then feeds these into a hierarchical random forest with two classification levels—six
  broad classes at Level 1 and detailed subclasses at Level 2. Biome-level maps and
  cross-cutting theme maps (pasture, agriculture, mining, urban, coastal) are integrated
  annually using empirically defined prevalence rules, and post-classification spatial
  filters remove sub-5-pixel noise while temporal filters fill cloud gaps and disallow
  implausible class transitions across the 33-year series.
counterfactual: Without the temporal filter to fill cloud gaps and the spatial filter
  to remove sub-5-pixel noise, the annual maps would suffer from persistent cloud
  contamination and speckle-level classification noise, making 33-year change detection
  unreliable. Without biome-specific reference periods, the spectral confusion among
  classes like grassland versus pasture in highly seasonal biomes would make a single
  uniform classification approach inadequate.
enabling_conditions:
- Full Landsat TM/ETM+/OLI archive (Collection 1 Tier 1) available as analysis-ready
  surface reflectance on Google Earth Engine
- Hierarchical classification scheme with empirically defined prevalence rules to
  integrate biome-level and cross-cutting theme maps into a single coherent national
  product
- Biome-specific reference periods ensuring temporal coherence of annual mosaics across
  heterogeneous vegetation cycles
- Rich multi-temporal feature space (SMA fractions, NDFI, NDVI quartile composites,
  temporal reducers, entropy textures) capturing compositional, spectral, temporal,
  and textural information per pixel per year
- Post-classification spatial and temporal filters to suppress noise and enforce physically
  plausible class transitions
problem_structure:
  objects: Annual 30 m raster land use / land cover maps for each year from 1985 to
    2017, covering 851 Mha across six Brazilian biomes, built from per-pixel feature
    vectors derived from the Landsat time-series archive.
  unknown: The land use and land cover class label for every 30 m pixel in every year,
    plus the area and trajectory of each class over 33 years.
  constraints: Each biome has distinct vegetation structure, soil, climate, and land
    use activities, so a single uniform classifier is inadequate. Spectral confusion
    among classes (e.g., grassland vs. pasture) is severe in seasonal biomes. Cloud
    contamination and sensor gaps create missing observations. A harmonized classification
    system must work across heterogeneous map products and biomes.
  objective: Maximize overall classification accuracy (targeting >80% per biome) while
    producing a spatially and temporally coherent annual time-series of LULC change
    for the entire national territory.
  regime: Continental scale (851 Mha), 30 m spatial resolution, 33-year temporal span
    (1985–2017), multi-sensor (Landsat 5, 7, 8), multi-biome, with per-year classification
    requiring thousands of reference samples per biome.
  invariants: The sum of all class areas must equal the total territory area. Class
    transitions must be physically plausible (e.g., forest cannot revert to pasture
    without an intermediate clearing step). The hierarchical classification scheme
    must remain consistent across biomes and years.
failed_attempts:
- approach: Single uniform classification approach applied across all biomes without
    biome-specific calibration
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Each biome has distinct vegetation structure, soil characteristics,
    water availability, biodiversity, climate conditions, and land use activities,
    making a single uniform classification approach inadequate for all biomes simultaneously.
  span: s:004
- approach: Coarser spatial resolution remote sensing products used with Google Earth
    Engine to map LULC for all biomes in a single year
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Coarser spatial resolution products lacked the detail needed for
    30 m annual time-series, and existing global LULC products had limited inputs,
    restricting both spatial and temporal coverage.
  span: s:032
- approach: Long time-series focused only on deforestation in a single biome (Amazon
    or Cerrado)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior LULC change information was restricted in space and time—covering
    only a few biomes and short periods—leaving four of six Brazilian biomes without
    any annual LULC mapping at all.
  span: s:032
- approach: Uniform classification system without harmonization across different map
    products
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Defining a classification system that harmonizes different map products
    remained a persistent challenge for remote sensing and land ecosystem studies,
    and spectral confusion among LULC classes such as grassland versus pasture was
    especially problematic in highly seasonal and heterogeneous biomes.
  span: s:008
operator_interface:
  requires:
  - A multi-temporal raster archive at fixed spatial resolution with per-pixel spectral
    bands and cloud-free composites available per time step
  - A partition of the spatial domain into regions with distinct class-conditional
    spectral distributions (e.g., biomes or strata)
  - Reference training samples with multi-interpreter consensus for each class at
    each time step
  produces:
  - A harmonized annual categorical raster time series at fixed spatial resolution
    with spatially smoothed and temporally consistent class labels
  - Per-class area trajectories whose sum equals total domain area at each time step
  conflicts_with:
  - Domains where class-conditional spectral distributions are temporally non-stationary
    beyond the reference period window
  - Tasks requiring sub-pixel or continuous-valued outputs rather than discrete class
    labels
  - Regions with persistent cloud cover that prevent construction of cloud-free annual
    composites
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a heterogeneous domain into sub-regions with locally coherent
    class distributions, classify each sub-region independently using a rich multi-temporal
    feature space and a hierarchical label taxonomy, then integrate sub-region outputs
    via post-classification spatial and temporal filters into a single globally consistent
    categorical time series.

    '
  before_state: 'A multi-temporal raster archive over a spatially heterogeneous domain
    where class-conditional spectral distributions vary across sub-regions, observations
    are corrupted by intermittent occlusions, and no unified classification scheme
    exists across sub-regions.

    '
  obstacle: 'A single uniform classifier cannot separate classes whose spectral signatures
    overlap differently in each sub-region; raw per-pixel classifications are corrupted
    by occlusion gaps and sub-pixel noise; and independently produced sub-region maps
    lack a coherent integration scheme.

    '
  transformation: '(1) Partition the domain into sub-regions with locally coherent
    class distributions. (2) For each sub-region and time step, construct a feature
    space from compositional, spectral, temporal, and textural descriptors computed
    over all available observations. (3) Apply a hierarchical classifier with a two-level
    label taxonomy and sub-region-specific reference periods. (4) Apply a spatial
    majority filter that reclasses contiguous patches below a size threshold to the
    neighboring majority class. (5) Apply a temporal filter that fills occlusion gaps
    and disallows implausible label transitions across the time series. (6) Integrate
    sub-region maps and cross-cutting theme maps via empirically defined prevalence
    rules into a single coherent output.

    '
  invariant_exploited: 'Additivity of class areas: the sum of all class areas equals
    total domain area at every time step, so per-class area changes computed from
    the classified maps are internally consistent. Locality of land-cover transitions:
    real transitions occur in contiguous patches, so isolated sub-threshold patches
    are noise rather than signal.

    '
  cost_paid: 'Requires sub-region-specific reference periods and training samples
    (manual annotation cost scales with number of sub-regions × classes × time steps).
    The spatial filter erases genuine small-scale features below the patch-size threshold.
    The temporal filter may propagate errors when occlusion gaps span multiple years.
    Accuracy degrades in sub-regions with high spectral heterogeneity and seasonal
    variability.

    '
  preconditions:
  - A multi-temporal raster archive with sufficient per-time-step observations to
    construct cloud-free composites per sub-region
  - Sub-regions must have locally stationary class-conditional spectral distributions
    within their reference period
  - A hierarchical label taxonomy must be defined a priori with mutually exclusive
    Level-1 classes
  - Cross-cutting theme maps must be available or producible for prevalence-rule integration
  failure_modes:
  - In sub-regions with high spectral heterogeneity and strong seasonality, class
    confusion (e.g., between two spectrally similar classes) causes accuracy to drop
    below 80%
  - Genuine small-scale land-cover features below the spatial filter threshold are
    erased, biasing area estimates for rare classes
  - The method cannot detect within-class degradation (structural or compositional
    change without class transition)
  - Transition accuracy cannot be independently assessed when reference data are collected
    only for static labels, not for changes
sources:
- id: W3080319602
  title: Reconstructing Three Decades of Land Use and Land Cover Changes in Brazilian
    Biomes with Landsat Archive and Earth Engine
  url: https://doi.org/10.3390/rs12172735
solves:
- P-reconstructing-three-decades-of-land-use-and-land-cover-
uses:
- hierarchical-random-forest-classification
- spectral-mixture-feature-construction
- post-classification-spatial-majority-filter
- post-classification-temporal-consistency-filter
- prevalence-rule-multi-source-integration
breaks_obstacle:
- biome-heterogeneity-defeats-uniform-classifier
- spectral-confusion-among-similar-classes
- cloud-contamination-corrupts-annual-observations
- sub-pixel-noise-creates-speckle-classification
depends_on: []
combines_with:
- ARXIV-2505.21357
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 52.22
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** MapBiomas reconstructed 33 years of annual land use and land cover maps for all six Brazilian biomes at 30 m resolution by applying a random forest classifier to the full Landsat archive via Google Earth Engine, using a hierarchical classification scheme with biome-specific reference periods and post-classification temporal/spatial filters [s:002][s:007].
- **The Trick:** The method builds a rich feature space per year from spectral mixture analysis fractions, NDVI quartile-based wet/dry season composites, temporal reducers (min, max, difference, standard deviation), and entropy textures, then applies a hierarchical random forest with empirically defined prevalence rules to combine biome-level and cross-cutting theme classifications into a single coherent national product [s:012][s:011].
- **Counterfactual:** Without the temporal filter to fill cloud gaps and the spatial filter to remove sub-5-pixel noise, the annual maps would suffer from persistent cloud contamination and speckle-level classification noise, making 33-year change detection unreliable [s:013].

## 1. What Was the Problem?
Brazil has a monitoring system for annual forest conversion in the Amazon and, more recently, the Cerrado, but there was no annual land use and land cover (LULC) information covering all Brazilian biomes [s:002]. Existing countrywide mapping efforts lacked regularly updated, high spatial resolution time-series data needed to understand historical LULC dynamics and their impacts across the country's six unique biodiversity-rich biomes—Amazon, Cerrado, Caatinga, Pampa, Pantanal, and Atlantic Forest [s:002][s:004]. Spatially explicit information on historical LULC trajectories is key for planning, sustainable management of natural resources, and policy formulation, yet maps for measuring historical extent and intensity of LULC change were often restricted to the Amazon and Cerrado, and were scarce or lacked adequate temporal coverage for the other biomes [s:003]. The challenge was to produce a harmonized, 30 m resolution, annual time-series of LULC change from 1985 to 2017 for the entire 851 Mha territory [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior LULC change information in Brazil was either restricted in space and time—covering only a few biomes and short periods—or consisted of long time-series but focused only on deforestation in a single biome [s:032]. Coarser spatial resolution remote sensing products had been used with Google Earth Engine to map LULC for all biomes in a single year, and global LULC products existed but with limited inputs [s:032]. The core bottleneck was that each biome has distinct vegetation structure, soil characteristics, water availability, biodiversity, climate conditions, and land use activities, making a single uniform classification approach inadequate [s:004]. Additionally, defining a classification system that harmonizes different map products remained a persistent challenge for remote sensing and land ecosystem studies [s:008][s:009]. The spectral confusion among LULC classes—such as grassland versus pasture—was especially problematic in highly seasonal and heterogeneous biomes like the Cerrado, Caatinga, Pantanal, and Pampa [s:033].

## 3. What Solution Worked
The MapBiomas protocol applied a random forest classifier to the full Landsat TM/ETM+/OLI archive (Collection 1 Tier 1, converted to top-of-atmosphere reflectance) using Google Earth Engine [s:011]. The classification scheme was hierarchical with two levels: Level 1 defined six classes (forest, non-forest natural formation, farming, non-vegetated area, water, not observed), and Level 2 broke these into detailed subclasses like natural forest formation, forest plantation, pasture, annual/perennial crops, and mosaic of agriculture and pasture [s:009][s:010]. Annual mosaics were built per biome with biome-specific reference periods, and a rich feature space was constructed from spectral mixture analysis (SMA) fractions, NDFI indices, NDVI quartile-based wet/dry season composites, temporal reducers, and entropy textures [s:012]. Post-classification spatial filters reclassified patches of ≤5 pixels based on neighboring majority, and temporal filters filled cloud gaps and disallowed implausible class transitions [s:013]. Biome-level maps and cross-cutting theme maps (pasture, agriculture, mining, urban, coastal zone) were integrated annually using empirically defined prevalence rules [s:007][s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Landsat Collection 1 Tier 1 imagery from Landsat 5, 7, and 8 was converted to TOA reflectance and orthorectified, then annual mosaics were built per biome using biome-specific reference periods to ensure temporal coherence [s:011][s:012].
2. A feature space was constructed for each year from compositional, spectral, temporal, and textural information: SMA fractions and NDFI indices, NDVI quartile-based wet/dry season composites, temporal reducers (min, max, difference, standard deviation), and entropy textures from all cloud-free pixels [s:012].
3. A random forest classifier was applied to the feature space using reference samples inspected by three independent interpreters, with disagreements resolved by a senior interpreter via the TVI web application that integrated Landsat composites, MODIS vegetation indices, precipitation time-series, and high-resolution imagery [s:014].
4. Post-classification spatial filters segmented classes into contiguous regions and reclassified patches of ≤5 pixels (≈half a hectare) based on neighboring majority class [s:013].
5. Temporal filters filled cloud-induced information gaps and disallowed implausible LULC class transitions across the 33-year time series [s:013].
6. Biome-level maps and cross-cutting theme maps were integrated annually using empirically defined prevalence rules to produce a single coherent national product [s:007][s:011].
7. Accuracy was assessed using stratified reference samples proportional to six slope classes, yielding 89.13% overall accuracy at Level 1 for Brazil, with the Amazon at 95.13% and Pantanal at 73.17% [s:017].

## 5. Concrete Walkthrough / Core Equation
The core quantitative identity in this paper is the area change decomposition: the total change in a LULC class between two time points equals the difference between its mapped area at the end and start years, and the sum of all class areas must equal the total territory. For example, forest area changed from 600.0 Mha in 1985 to 539.0 Mha in 2017, a loss of 61.0 Mha (−10%), while farming expanded from 172.0 Mha to 238.0 Mha, a gain of 66.0 Mha (+38%) [s:015][s:016]. The spatial filter's majority-rule reclassification for small patches can be verified with a simple neighborhood check. Below is a toy verification of the area-change identity and the spatial filter majority rule:

```python
# [d:toy_check]
import numpy as np

# Verify area-change identity from Table 3 (s:015)
# Forest: 1985=600.0, 2017=539.0, change=-61.0
# Farming: 1985=172.0, 2017=238.0, change=+66.0
# Non-forest: 1985=63.6, 2017=57.9, change=-5.7
# Non-veg: 1985=2.2, 2017=3.1, change=+1.0 (rounded)
# Water: 1985=12.5, 2017=13.5, change=+1.0
forest_change = 539.0 - 600.0
assert forest_change == -61.0, f"Forest change mismatch: {forest_change}"
farming_change = 238.0 - 172.0
assert farming_change == 66.0, f"Farming change mismatch: {farming_change}"

# Verify spatial filter majority rule on a 5x5 grid
# Center pixel (2,2) is class 0, surrounded by class 1 majority
grid = np.ones((5, 5), dtype=int)
grid[2, 2] = 0  # single pixel of class 0
# Majority of neighbors of (2,2) is class 1
neighbors = [grid[1,1], grid[1,2], grid[1,3],
             grid[2,1],           grid[2,3],
             grid[3,1], grid[3,2], grid[3,3]]
majority = 1 if sum(neighbors) > len(neighbors) / 2 else 0
assert majority == 1, "Majority rule failed"
# After filter, pixel should be reclassified to majority class
grid[2, 2] = majority
assert grid[2, 2] == 1, "Spatial filter reclassification failed"
```
[d:toy_check]

## 6. Verification & Where It Breaks
Overall accuracy was 89.13% at Level 1 for Brazil, but dropped below 80% in highly seasonal and heterogeneous biomes: Cerrado (81.40%), Caatinga (80.03%), Pantanal (73.17%), and Pampa (81.25%) [s:017]. The Amazon, dominated by forest, achieved the highest accuracy at 95.13% [s:017]. Less predominant LULC classes had lower accuracy across all biomes, and spectral similarity among classes such as grassland and pasture remained challenging to separate, even with hyperspectral images [s:033]. The reference dataset for accuracy assessment was built from visual interpretation of Landsat color composites with ancillary spectra-temporal data and higher-resolution imagery, but the authors could not estimate classification error for transitions because no reference data were generated for transition accuracy [s:033][s:032]. Area estimates were therefore based on pixel counting, and the authors explicitly noted these results as a first attempt to characterize LULC change in long time series [s:032]. The method does not detect land cover degradation processes—changes in structure or composition from wood harvesting, non-timber forest product extraction, or fires—within areas classified as persistent LULC [s:029].
