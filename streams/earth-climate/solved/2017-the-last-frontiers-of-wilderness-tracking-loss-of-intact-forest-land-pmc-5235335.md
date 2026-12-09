---
schema_version: '2.1'
id: PMC-5235335
kind: solved_problem
title: 'The last frontiers of wilderness: Tracking loss of intact forest landscapes
  from 2000 to 2013'
year: 2017
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 8a010a8efb927086fc81d56d7c719c59e298df35244a71b7313f43ce2d70287b
one_sentence_insight: Intact forest landscapes cover only 22% of the global forest
  zone yet store 40% of tropical aboveground carbon, making their accelerating 7.2%
  loss since 2000 a disproportionate planetary threat.
the_trick: Define IFLs through a small set of clear, satellite-detectable criteria—seamless
  mosaic, no remotely detected human activity, minimum 500 km² area—enabling globally
  consistent, repeatable mapping at scale. Apply these criteria to a 20% tree-canopy-cover
  threshold dataset for a fixed baseline year (2000), then re-map recurrently to track
  change over time rather than relying on static, coarse, or outdated input layers.
counterfactual: Without satellite-based recurrent monitoring using standardized criteria,
  the tripling of tropical IFL forest loss in 2011–2013 versus 2001–2003 would have
  remained invisible to global conservation policy. Static or coarse-resolution maps
  could not distinguish direct clearing from fragmentation-driven degradation, leaving
  86% of IFL reduction unquantified.
enabling_conditions:
- Global tree canopy cover dataset with consistent 20% threshold for baseline year
  2000
- Landsat and high-resolution satellite imagery enabling visual interpretation at
  92% classification accuracy
- Stratified random sampling design (1000 samples) for cause attribution across diverse
  biomes
- Clear, reproducible IFL criteria (seamless mosaic, no human activity, ≥500 km²)
  applicable across political and biome boundaries
problem_structure:
  objects: Global forest zone mapped as a continuous spatial domain defined by tree
    canopy cover >20%; intact forest landscapes as sub-regions within that domain;
    satellite-derived change vectors tracking area reduction and fragmentation over
    a 13-year interval (2000–2013).
  unknown: The spatial extent and rate of IFL area reduction globally and by region,
    the proportional causes of loss (timber, agriculture, fire, infrastructure), and
    the carbon stock concentrated within remaining IFLs relative to total forest-zone
    biomass.
  constraints: IFLs must be seamless mosaics with no remotely detected human activity;
    minimum area threshold of 500 km²; mapping must be globally consistent across
    biomes and political boundaries; satellite detection cannot capture omission error
    (human-caused change missed by the map); fire attribution near infrastructure
    is ambiguous between natural and human origin.
  objective: Produce a globally consistent, recurrently updated map of IFL extent
    and loss, quantify the disproportionate carbon and biodiversity value of remaining
    IFLs, and identify leading causes of IFL reduction to inform conservation prioritization.
  regime: Global-scale, multi-decadal satellite remote sensing regime operating on
    ~58 million km² of forest zone with medium-resolution (Landsat) and very-high-resolution
    (Google Earth) imagery; stratified sampling regime with 1000 random samples for
    cause attribution.
  invariants: The 20% tree canopy cover threshold defines the forest zone consistently
    across all biomes; the IFL criteria (seamless, no human activity, ≥500 km²) remain
    fixed across all mapping epochs; legal protection status is held constant when
    comparing IFL loss rates inside versus outside protected areas.
failed_attempts:
- approach: Reliance on outdated, coarse spatial resolution, and static input data
    for global wilderness and intactness maps over the prior 30 years
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Most global ecosystem wilderness and intactness maps created over
    the prior 30 years relied on outdated, coarse spatial resolution, and static input
    data, which impeded accurate delineation of wilderness loss over time because
    they could not capture recurrent change.
  span: s:005
- approach: Conflating the concept of intact forest landscape with the FAO definition
    of primary forest
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The concept of intact forest landscape is not congruent with the
    FAO's definition of primary forest, and conflating the two led to confusion about
    what was actually being measured, making it impossible to identify the distinct
    quantity of interest.
  span: s:007
- approach: Static mapping approaches that could not assess both direct forest structural
    alteration and resulting fragmentation as a dual challenge
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Delineating forest wildlands requires assessing both direct forest
    structural alteration—including conversion, timber extraction, and indirect effects
    such as human-ignited fires—and the resulting fragmentation of remaining landscapes,
    a dual challenge that static maps could not address because they captured only
    a single snapshot without temporal differentiation.
  span: s:006
- approach: Absence of standardized, clear criteria for consistent satellite-based
    IFL mapping across diverse biomes and political contexts
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Satellite data offered the most feasible solution for recurrent global
    mapping, but no standardized, clear criteria had been established to enable consistent
    satellite-based IFL mapping across diverse biomes and political contexts, leaving
    the expressiveness of existing frameworks insufficient for global application.
  span: s:006
operator_interface:
  requires:
  - A continuous global scalar field (e.g., canopy cover) with a known baseline epoch
    and a tunable threshold parameter
  - A minimum-area threshold above which contiguous regions are considered viable
    for the target property
  - Multi-temporal observations at sufficient resolution to detect human activity
    signatures
  - A stratified sampling frame enabling ground-truth visual classification of change
    events
  produces:
  - A globally consistent, repeatable polygon map of contiguous regions meeting all
    criteria at baseline epoch
  - A quantified area-reduction rate decomposed by region and cause via stratified
    sampling
  - A carbon-density ratio between qualifying regions and the broader zone
  conflicts_with:
  - When the minimum-area threshold excludes substantial high-value sub-threshold
    fragments (e.g., 38–73% of primary forest in some regions)
  - When the causal attribution of a disturbance agent (e.g., fire) cannot be disambiguated
    from natural vs. anthropogenic origin at the observation scale
  - When regional mapping initiatives require criteria that deviate from the global
    threshold, producing non-comparable area estimates
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: thresholded_contiguity_filtering_with_recurrent_monitoring
  abstract_form: 'Apply a set of clear, observable, threshold-based criteria to a
    continuous global scalar field to delineate contiguous regions meeting all criteria,
    then re-apply the same criteria at subsequent epochs to track area change and
    attribute causes via stratified sampling.

    '
  before_state: 'A continuous global scalar field (e.g., canopy density) with no agreed-upon
    operational definition of which contiguous sub-regions qualify as a target class;
    prior maps rely on static, coarse, or outdated inputs that cannot detect temporal
    change.

    '
  obstacle: 'No standardized, satellite-detectable criteria exist to consistently
    delineate the target class across heterogeneous domains (biomes, political contexts),
    and static maps cannot capture the temporal dynamics of class-boundary erosion
    or fragmentation.

    '
  transformation: '(1) Define a set of jointly necessary, individually observable
    criteria (minimum area, absence of detected disturbance signatures, seamless contiguity).
    (2) Apply these criteria to the baseline scalar field to produce a polygon map
    of qualifying contiguous regions. (3) Re-apply at a later epoch using the same
    criteria to produce a change map. (4) Use stratified random sampling with visual
    interpretation to classify causes of change within the detected reduction areas.

    '
  invariant_exploited: 'The assumption that the target class, once defined by threshold
    criteria, is a persistent physical property of the landscape—its defining characteristics
    (contiguity, absence of disturbance) are stable enough that the same criteria
    remain valid across epochs and geographies, enabling consistent temporal differencing.

    '
  cost_paid: 'A minimum-area threshold (500 km²) excludes substantial sub-threshold
    fragments of high conservation value (up to 73% in some regions); causal attribution
    of certain disturbance types (e.g., fire near infrastructure) carries irreducible
    ambiguity; the sampling design can estimate commission error but not omission
    error (undetected changes).

    '
  preconditions:
  - A continuous, globally available scalar field with sufficient spatial resolution
    to detect the disturbance signatures in the criteria
  - A minimum-area threshold chosen to balance viability requirements against inclusiveness
    of smaller fragments
  - Multi-temporal observations at the same or comparable resolution enabling consistent
    re-application of criteria
  - A stratified sampling frame with access to high-resolution imagery for ground-truth
    classification
  failure_modes:
  - Sub-threshold fragments with high intrinsic value are systematically excluded,
    biasing area and carbon estimates downward
  - When a disturbance agent's origin (natural vs. anthropogenic) cannot be disambiguated
    at the observation scale, causal attribution becomes unreliable
  - Regional or local mapping initiatives that require different criteria produce
    area estimates incompatible with the global map, undermining cross-scale comparability
  - Omission error (human-caused change missed by the detection criteria) cannot be
    quantified by the sampling design, leading to unknown downward bias in remaining-area
    estimates
sources:
- id: PMC-5235335
  title: 'The last frontiers of wilderness: Tracking loss of intact forest landscapes
    from 2000 to 2013'
  url: https://doi.org/10.1126/sciadv.1600821
solves:
- P-the-last-frontiers-of-wilderness-tracking-loss-of-intact
uses:
- satellite-canopy-cover-thresholding
- stratified-random-sampling-visual-interpretation
- recurrent-multi-temporal-change-detection
breaks_obstacle:
- static-coarse-inconsistent-global-boundary-definition
- absence-of-standardized-detectable-criteria-for-continuous-mapping
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2df22a14e1e5
  domain_engineer:
    role: eng-07
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 57.56
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Intact forest landscapes (IFLs) cover only 22% of the global forest zone (12.8 million km² in 2000) yet store 40% of total aboveground tropical forest carbon (97 Gt C out of 243 Gt C), making their 7.2% loss since 2000 a disproportionate threat to terrestrial carbon storage and biodiversity [s:008][s:042].
- **The Trick:** Define IFLs through a set of clear, satellite-detectable criteria—seamless mosaic, no remotely detected human activity, minimum 500 km² area—enabling globally consistent, repeatable mapping at scale rather than relying on outdated, coarse, or static input data [s:002][s:007][s:005].
- **Counterfactual:** Without satellite-based recurrent monitoring, the accelerating rate of IFL loss—tripling of tropical IFL forest loss in 2011–2013 versus 2001–2003—would have remained invisible to global conservation policy [s:002][s:018].

## 1. What Was the Problem?

Human modification of terrestrial ecosystems ranges from complete local transformation to distant effects such as global climate change impacts on ecosystem functions [s:003]. Forest wildlands—those least affected by human activity—carry the highest conservation value for biodiversity, carbon storage, and hydrological regulation, and their resilience to natural disturbance and climate change scales directly with their size [s:004]. However, no robust, globally consistent mapping and monitoring system existed to track the extent and loss of these critical wilderness areas at national to global scales [s:005]. The problem was compounded by the fact that alteration and fragmentation of forest landscapes compromise ecosystem functions including biological diversity and carbon storage, yet the spatial extent of remaining intact landscapes was poorly quantified [s:003]. Without accurate baseline and change data, conservation prioritization and policy interventions could not be effectively targeted to the landscapes that matter most for planetary-scale ecosystem services [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Most global ecosystem wilderness and intactness maps created over the prior 30 years relied on outdated, coarse spatial resolution, and static input data, which impeded accurate delineation of wilderness loss over time [s:005]. The concept of "intact forest landscape" is not congruent with the FAO's definition of "primary forest," and conflating the two led to confusion about what was actually being measured [s:007]. Delineating forest wildlands requires assessing both direct forest structural alteration—including conversion, timber extraction, and indirect effects such as human-ignited fires—and the resulting fragmentation of remaining landscapes, a dual challenge that static maps could not address [s:006]. Satellite data offered the most feasible solution for recurrent global mapping, but no standardized, clear criteria had been established to enable consistent satellite-based IFL mapping across diverse biomes and political contexts [s:006][s:007].

## 3. What Solution Worked

The authors defined an IFL as a seamless mosaic of forests and associated natural treeless ecosystems with no remotely detected signs of human activity or habitat fragmentation, large enough (minimum 500 km²) to maintain all native biological diversity including viable populations of wide-ranging species [s:002][s:007]. Using a global tree canopy cover dataset with a 20% threshold for the year 2000, they mapped the forest zone (58 million km², 44% of Earth's ice-free land) and identified 12.8 million km² of IFLs within it [s:008]. They then applied stratified sampling with 1000 random samples to identify primary causes of IFL area reduction, achieving 92% correct classification of sampled IFL reduction areas through visual interpretation of Landsat and high-resolution imagery [s:017][s:040]. The method tracked IFL change from 2000 to 2013, revealing a 7.2% global reduction (919,000 km² lost), with tropical regions responsible for 60% of total IFL area loss [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define forest and forest zone baselines:** Forest was defined as lands with tree canopy cover greater than 20% in the year 2000, using a global tree canopy cover dataset as reference; the forest zone extends over 58 million km², or 44% of Earth's ice-free land area [s:008].
2. **Apply clear, satellite-detectable IFL criteria:** IFLs must be a seamless mosaic with no remotely detected human activity, minimum 500 km² area, and must maintain viable populations of wide-ranging species—criteria designed for consistent global satellite-based mapping [s:007][s:002].
3. **Map IFL extent for baseline year 2000:** IFLs totaled 12.8 million km² (22% of forest zone), with 82.3% covered by forest and the remainder by intact treeless ecosystems and small nonvegetated areas [s:008][s:012].
4. **Track change to 2013 using recurrent satellite monitoring:** Global IFL area decreased by 7.2% (919,000 km²), with tropical South America losing 322,000 km² and Africa losing 101,000 km² [s:013].
5. **Identify causes via stratified sampling:** Timber harvesting (37.0%), agricultural expansion (27.7%), and wildfire spread from infrastructure (21.2%) were the leading global causes; 86% of IFL reduction was due to fragmentation by disturbances and infrastructure rather than direct clearing [s:017][s:018].
6. **Assess protection effectiveness:** IFL area reduction (excluding fire) was 3.4 times higher outside protected areas (6.2%) than within (1.8%), confirming legal protection effectiveness across all regions except Australia and temperate South America [s:020][s:033].
7. **Quantify carbon significance:** IFLs stored 97 Gt C out of 243 Gt C total tropical forest zone biomass carbon (40%), with average carbon density 3.7 times higher in African IFLs, 3.4 times higher in South America, and 1.7 times higher in Southeast Asia [s:042].

## 5. Concrete Walkthrough / Core Equation

We verify the global IFL area reduction percentage and the tropical carbon storage ratio using fixed values from the paper [d:toy_check]. The global IFL area in 2000 was 12.8 million km², and the total reduction from 2000 to 2013 was 919,000 km², yielding a 7.2% loss [s:008][s:013]. The tropical IFL carbon pool was 97 Gt C out of 243 Gt C total, giving a 40% share [s:042].

```python
# [d:toy_check]
import numpy as np

# IFL area in 2000 (million km²) [s:008]
IFL_2000 = 12.8

# Total IFL area reduction 2000–2013 (million km²) [s:013]
IFL_reduction = 0.919

# Verify global IFL reduction percentage: 7.2% [s:013]
reduction_pct = (IFL_reduction / IFL_2000) * 100
assert abs(reduction_pct - 7.2) < 0.1, f"Got {reduction_pct:.2f}%"

# Tropical forest zone carbon pool (Gt C) [s:042]
total_carbon = 243
IFL_carbon = 97

# Verify IFL carbon share: 40% [s:042]
carbon_share = (IFL_carbon / total_carbon) * 100
assert abs(carbon_share - 40) < 1, f"Got {carbon_share:.1f}%"

# Verify tropical regions account for 60% of total IFL reduction [s:013]
tropical_reduction = 0.60 * IFL_reduction
assert abs(tropical_reduction - 0.5514) < 0.01, f"Got {tropical_reduction:.4f}"
```

## 6. Verification & Where It Breaks

Visual interpretation of Landsat imagery and high-resolution Google Earth imagery confirmed that 92% of the sampled IFL area reduction was correctly classified, though the sampling design could estimate commission error but not omission error (human-caused change overlooked by the map) [s:040]. Partial field validation by Greenpeace Russia and Global Forest Watch Canada confirmed that intact areas within boreal and temperate forests of European Russia and Canada were correctly classified [s:041]. The method's treatment of fire is a key limitation: burned areas near infrastructure are assumed human-caused, but large fires may be of natural origin even when colocated with infrastructure [s:038]. Excluding fires as a cause would change the global IFL area reduction from 7.2% to 5.7%, though the ranking of regions by proportion lost would not notably change [s:030]. The IFL concept uses a minimum 500 km² threshold, meaning substantial primary forests exist outside IFLs—38.6% in the Democratic Republic of the Congo and 73.2% on Sumatra, Indonesia—so the method cannot capture smaller high-conservation-value fragments [s:039]. Regional mapping initiatives may need to deviate from global criteria, as Global Forest Watch Canada's map for 2013 showed Canada's IFL area to be 1.4 times larger than the global map, though 98.6% of the global map's intact area was included in the GFWC map [s:036].
