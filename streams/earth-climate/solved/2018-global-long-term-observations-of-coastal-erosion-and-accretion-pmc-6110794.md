---
schema_version: '2.1'
id: PMC-6110794
kind: solved_problem
title: Global long-term observations of coastal erosion and accretion
year: 2018
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 704a3346db8d085cdf4979d3a5e33046dfc3a7d99beec36bb9defb0c8523b6a5
raw_observation:
  what_was_getting_in_the_way: Local monitoring techniques (laser, cameras, aerial photography) produced
    high-resolution data for small areas, but their local character, differing measures of change, and
    differing space-time settings made comparative global analysis impossible, and deploying them at larger
    scales was too demanding in manpower, equipment, and costs [s:005].
  what_changed: The authors exploited the Global Surface Water Explorer dataset — derived from over 3
    million satellite images mapping water presence over 32 years — and analyzed changes in water presence
    along more than 2 million virtual transects orthogonal to the coastline, processed on Google Earth
    Engine's petascale computational power [s:006][s:007].
  what_moved: 'A globally consistent quantification emerged: approximately 28,000 km² of eroded land versus
    about 14,000 km² of gained land, a net loss of roughly 14,000 km² for human settlements and terrestrial
    ecosystems, with anthropogenic factors clearly emerging as the dominant driver of change [s:009][s:002].'
one_sentence_insight: Replacing explicit coastline extraction with pixel-level water-presence transitions
  along virtual transects enables a globally consistent 32-year coastal morphodynamic record without tide
  models or local field data.
the_trick: Classify each 30 m pixel as permanent water, land, or seasonal water (the "active zone"), then
  measure cross-shore transitions between these states along 2,142,679 virtual transects spaced 250 m
  apart. Slice each transect into 60 m stripes and compute transition lengths stripe by stripe, stopping
  when a slice with more than 50% permanent land is encountered. This converts a messy coastline-tracking
  problem into a simple pixel-state bookkeeping exercise that scales globally.
counterfactual: Without the GSWE dataset and Google Earth Engine, a comprehensive global analysis of shoreline
  evolution would remain impossible, as existing local techniques cannot be scaled and no prior global
  study existed [s:005][s:007].
enabling_conditions:
- Global Surface Water Explorer dataset providing 32-year pixel-level water presence at 30 m resolution
  from over 3 million satellite images
- Google Earth Engine petascale computational platform for processing millions of transects
- OpenStreetMap coastline data for transect orientation and spacing
- Pixel classification into three discrete states (permanent water, land, seasonal/active zone) enabling
  transition bookkeeping without tide models
problem_structure:
  objects: 2,142,679 virtual transects orthogonal to the coastline, each sliced into 60 m stripes; each
    30 m pixel classified as permanent water, permanent land, or seasonal water (active zone); six transition
    categories (three erosion, three accretion) defined by pixel state changes.
  unknown: Cross-shore lengths of lost and gained permanent land (Llost, Lgain) and active zone (Alost,
    Again) per transect, aggregated globally and yearly over 1984–2015.
  constraints: Transects spaced 250 m apart; stripe width 60 m; algorithm stops at first stripe with >50%
    permanent land; only latitudes below 63° with sufficient valid observations are included (~86% of
    coastline); 30 m spatial and 8–16 day temporal resolution floor.
  objective: Produce a globally consistent, comparable database of coastal morphodynamic change (erosion
    and accretion extents and shifts) valid for any type of shore.
  regime: Global scale, 32-year temporal window (1984–2015), 30 m pixel resolution, millions of transects
    — a regime where local high-resolution methods are infeasible and statistical averaging suppresses
    geometric errors below 1% at continental scales.
  invariants: Pixel state classification (permanent water, land, seasonal) is consistent across all 32
    years from the same GSWE product; transect geometry (250 m spacing, 60 m stripes) is uniform globally;
    transition categories are fixed and exhaustive across the three pixel states.
failed_attempts:
- approach: Direct measuring of distance and monitoring with laser, cameras, or aerial photography
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These techniques produced high-resolution data for small areas, but their local character,
    together with the use of different measures of change and differing space-time settings, made comparative
    global analysis impossible, and they were too demanding in manpower, equipment, and costs to deploy
    at larger scales.
  span: s:005
- approach: Space-based observations for detecting local coastal morphological change (last decade prior
    to this study)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Although some studies used space observations for detecting local coastal morphological
    change, a comprehensive global analysis of shoreline evolution was still lacking because no consistent,
    scalable method existed to translate pixel-level water observations into comparable cross-shore erosion
    and accretion metrics across millions of coastal transects worldwide.
  span: s:005
operator_interface:
  requires:
  - A globally available pixel-level binary or ternary state map (presence/absence of a boundary indicator)
    accumulated over a long temporal baseline from a uniform remote-sensing or equivalent sensor
  - A geometric reference frame (e.g., boundary orientation) enabling systematic orthogonal transect generation
    at fixed spacing
  - A petascale or equivalent distributed-compute platform capable of processing millions of transects
    × hundreds of temporal slices
  produces:
  - Globally comparable cross-shore transition-length metrics (erosion vs. accretion) aggregated into
    net balance per transect and per region
  - Yearly time-series of boundary state (permanent vs. active zone) along each transect, enabling trend
    attribution
  conflicts_with:
  - Coastline geometries with strong convexity or concavity at sub-transect-spacing scales, where transect
    superposition or under-coverage introduces geometric bias (though averaging over N segments reduces
    error as ~1/sqrt(N))
  - Regions with insufficient valid sensor observations (persistent cloud, polar night, snow cover) where
    the state map is unreliable
  - Applications requiring sub-pixel or sub-temporal-resolution boundary dynamics (e.g., tidal-scale or
    event-scale morphodynamics)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'The global coastline is partitioned into ~2.1 million orthogonal virtual
    transects spaced 250 m apart; each transect is further sliced into 60 m stripes along its length.
    Transition lengths are computed stripe-by-stripe and aggregated upward to transect-level and then
    regional/continental balances, forming a three-level scale hierarchy (stripe → transect → global).

    '
  abstract_form: 'Partition a continuous boundary into a dense set of parallel orthogonal probes, classify
    each probe''s pixels into discrete state categories, measure state-transition lengths stripe-by-stripe
    along each probe, and aggregate stripe-level transitions into globally comparable net-change balances.

    '
  before_state: 'A globally available but unstructured pixel-level state map (e.g., water presence/absence
    over decades) with no method to convert it into comparable cross-boundary change metrics; local monitoring
    techniques exist but use incompatible measures, scales, and definitions, preventing synthesis.

    '
  obstacle: 'Local high-resolution monitoring techniques produce heterogeneous, non-comparable metrics
    (different definitions of change, different spatial and temporal baselines) that cannot be aggregated
    into a global picture, and their cost and manpower requirements make direct scaling infeasible.

    '
  transformation: '(1) Classify each pixel into discrete boundary-state categories (permanent water, permanent
    land, seasonal/active zone). (2) Generate a dense lattice of virtual transects orthogonal to the boundary
    at fixed spacing. (3) Slice each transect into fixed-width stripes. (4) Along each stripe, compute
    the length of transition between state categories, stopping at a threshold criterion (e.g., >50% permanent
    land). (5) Aggregate stripe-level transition lengths into transect-level and then regional net balances.

    '
  invariant_exploited: 'The binary/ternary pixel-state classification is invariant to local coastline
    geometry, tide models, and sensor-specific calibration; the orthogonal transect lattice provides a
    uniform sampling frame that makes transition lengths directly comparable across all locations regardless
    of local boundary orientation or curvature.

    '
  cost_paid: '(1) Spatial resolution is capped at the sensor pixel size (e.g., 30 m), losing sub-pixel
    boundary dynamics. (2) Temporal resolution is capped at the sensor revisit cycle (e.g., 16 days),
    missing short-term events. (3) Geometric bias at convex/concave boundary angles causes overestimation
    or underestimation at individual transects, though averaging over N segments reduces error as ~1/sqrt(N).
    (4) Coverage is incomplete (~86% of coastline below 63° latitude) due to regions with insufficient
    valid observations. (5) Requires petascale compute infrastructure to process millions of transects
    across hundreds of temporal slices.

    '
  preconditions:
  - A globally consistent, long-baseline pixel-level state map derived from a uniform sensor system (e.g.,
    satellite imagery classified into discrete boundary states)
  - A geometric reference (e.g., coastline orientation data) sufficient to generate orthogonal transects
    at systematic spacing
  - Computational infrastructure capable of processing O(10^6) transects × O(10^2) temporal slices in
    parallel
  failure_modes:
  - At strongly convex or concave boundary geometries with features smaller than the transect spacing,
    transect superposition or under-coverage introduces geometric bias that does not vanish at individual
    transects
  - In regions with persistent sensor obstruction (cloud, snow, polar night), the state map is unreliable
    and transects are filtered out, creating coverage gaps
  - The method does not produce a precise coastline definition as a side-product; it yields only extents
    and shifts of boundary states along transects, which may be insufficient for applications requiring
    exact boundary geometry
sources:
- id: PMC-6110794
  title: Global long-term observations of coastal erosion and accretion
  url: https://doi.org/10.1038/s41598-018-30904-w
solves:
- P-global-long-term-observations-of-coastal-erosion-and-acc
uses:
- spatially-unresolved-global-loss-flux-blindness
breaks_obstacle:
- spatially-unresolved-global-loss-flux-blindness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 0092e4045e2e
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 64.56
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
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

- **What Was Getting In The Way:** Local monitoring techniques (laser, cameras, aerial photography) produced high-resolution data for small areas, but their local character, differing measures of change, and differing space-time settings made comparative global analysis impossible, and deploying them at larger scales was too demanding in manpower, equipment, and costs [s:005].
- **What Changed:** The authors exploited the Global Surface Water Explorer (GSWE) dataset — derived from over 3 million satellite images mapping water presence over 32 years (1984–2015) — and analyzed changes in water presence along more than 2 million virtual transects orthogonal to the coastline, processed on Google Earth Engine's petascale computational power [s:006][s:007].
- **What Moved:** A globally consistent quantification emerged: approximately 28,000 km² of eroded land versus about 14,000 km² of gained land, a net loss of roughly 14,000 km² for human settlements and terrestrial ecosystems, with anthropogenic factors clearly emerging as the dominant driver of change [s:009][s:002].
- **One-Sentence Insight:** By replacing explicit coastline extraction with pixel-level water-presence transitions along virtual transects, a globally consistent 32-year coastal morphodynamic record becomes possible without needing tide models or local field data [s:026][s:006].
- **The Trick:** Classify each 30 m pixel as permanent water, land, or seasonal water (active zone), then measure cross-shore transitions between these states along 2,142,679 virtual transects spaced 250 m apart, slicing each transect into 60 m stripes and computing transition lengths stripe by stripe [s:025][s:028][s:030].
- **Counterfactual:** Without the GSWE dataset and Google Earth Engine, a comprehensive global analysis of shoreline evolution would remain impossible, as existing local techniques cannot be scaled and no prior global study existed [s:005][s:007].

## 1. What Was the Problem?

Coastal environments host about 40% of the world's global population, key infrastructures, ecosystems, and precious marine biosystems, yet understanding long-term changes at a global scale remained a challenge [s:003][s:002]. Coasts undergo constant changes as rivers, nearshore currents, and waves move sediments, and morphological evolution accelerates under extreme events like tsunamis, storms, and tropical cyclones [s:004]. Human presence leaves a strong footprint through planned exploitation of coastal resources and side effects of activities that deteriorate the coastal environment, while relative sea-level rise (RSLR) contributes to erosion especially in low-lying areas [s:004]. Although coasts are monitored locally in many places, understanding long-term changes at a global scale remained a challenge because local studies used different measures of change and differing space-time settings, hampering comparative analyses [s:002][s:005]. The problem was to produce a global, consistent, and comparable database of coastal morphodynamics valid for any type of shore [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Several techniques had been developed to monitor coastal morphology dynamics, including direct measuring of distance and monitoring with laser, cameras, or aerial photography [s:005]. These studies produced high-resolution data for rather small areas, but their local character, together with the use of different measures of change (e.g., cross-shore lengths referred to different estimated coastlines, or surfaces, or surface per year of erosion/accretion) and differing space-time settings, hampered their use for comparative analyses [s:005]. Because these techniques were demanding in terms of manpower, equipment, and costs, it was difficult to deploy them at larger scales [s:005]. Although in the last decade some studies used space observations for detecting local coastal morphological change, a comprehensive global analysis of shoreline evolution was still lacking [s:005]. The bottleneck was not data availability per se — Landsat imagery existed globally — but the absence of a consistent, scalable method to translate pixel-level water observations into comparable cross-shore erosion and accretion metrics across millions of coastal transects worldwide [s:006][s:027].

## 3. What Solution Worked

The authors built a global-scale and consistent database of coastal morphodynamics based on the Global Surface Water Explorer (GSWE) dataset, which maps water presence over 32 years from over 3 million satellite images at 30 m resolution [s:006]. They defined more than 2 million virtual transects orthogonal to the coastline, spaced 250 m apart, using OpenStreetMap coastline data for orientation [s:027][s:028]. Each pixel was classified as permanent water, land, or seasonal water (the "active zone"), and six transition categories were characterized: three for erosion (permanent land → permanent sea, permanent land → active zone, active zone → sea) and three for accretion (permanent sea → permanent land, permanent sea → active zone, active zone → land) [s:029]. The algorithm sliced each transect into 60 m stripes, computed transition intersections stripe by stripe, and stopped when a slice with more than 50% permanent land was encountered [s:030]. Processing was performed on Google Earth Engine's petascale computational power, yielding globally comparable metrics of lost and gained land and active zone [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Source data selection:** The GSWE dataset classifies each 30 m pixel as permanent water, land, or seasonal water based on all valid satellite observations over 32 years (1984–2015), providing a pixelwise history of water presence without needing tide models [s:025][s:026].
2. **Transect generation:** Virtual transects were generated at 250 m spacing using OpenStreetMap coastline orientation data, producing Nt = 2,142,679 transects, each extending from permanent sea to permanent land, with 200 m wide stripes for coverage [s:028].
3. **Transition classification:** Six transition categories were defined — three erosion types and three accretion types — based on pixel state changes between permanent land, active zone, and permanent sea [s:029].
4. **Stripe-based measurement:** Each transect was sliced into 60 m stripes along its length; starting from the seaward side, the algorithm computed the intersection of each slice with each transition surface, stopping when a slice with more than 50% permanent land was encountered [s:030].
5. **Aggregation into balances:** Transitions were aggregated to provide a balance of lost and gained land (Llost, Lgain) and a balance of lost and gained active zone (Alost, Again) [s:029].
6. **Yearly time series:** For transects with transitions above 30 m, yearly lengths of permanent land and active zone were estimated by studying yearly water occurrence surfaces from GSWE along each transect [s:031].
7. **Quality filtering:** Locations with insufficient valid observations (e.g., near poles, cloudy regions) were filtered out, leaving about 86% of the coastline at latitudes below 63 degrees covered [s:032].
8. **Validation:** Results were compared against 8 independent studies covering 12 areas at different scales, showing good agreement [s:035].

## 5. Concrete Walkthrough / Core Equation

Consider a single virtual transect sliced into 60 m stripes, where we compute the total cross-shore erosion length by summing transition intersections stripe by stripe until we hit a slice that is more than 50% permanent land [d:toy_check]. The core identity from the paper's method is that the total transition length for a transect equals the sum of transition lengths across all qualifying stripes, where each stripe's contribution is the average length of the transition inside that stripe [s:030]. Below is a deterministic numpy check verifying this stripe-sum identity on a small fixed array [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Simulate a transect sliced into 60 m stripes.
# Each stripe has a transition fraction (0 = no transition, 1 = full transition).
# The algorithm sums stripe contributions until a stripe with >50% permanent land is hit.
# Here we model transition fractions directly.

# Stripe transition fractions (6 stripes, each 60 m wide)
stripe_transitions = np.array([0.0, 0.3, 0.8, 1.0, 0.6, 0.0])
# Permanent land fraction per stripe (0 = all water/active, 1 = all permanent land)
permanent_land_frac = np.array([0.0, 0.0, 0.1, 0.2, 0.3, 0.7])

# The algorithm stops at the first stripe where permanent_land_frac > 0.5
stop_idx = np.argmax(permanent_land_frac > 0.5)

# Total transition length = sum of stripe transitions up to (and including) stop stripe
# Each stripe is 60 m wide, so transition length in a stripe = fraction * 60 m
stripe_width = 60  # meters
total_transition_length = np.sum(stripe_transitions[:stop_idx + 1]) * stripe_width

# Verify: stripes 0..4 are included (stop at index 5 where perm_land=0.7 > 0.5)
# Sum of transitions in stripes 0-4: 0.0 + 0.3 + 0.8 + 1.0 + 0.6 = 2.7
# Total length = 2.7 * 60 = 162 m
assert stop_idx == 5, f"Expected stop at index 5, got {stop_idx}"
assert np.isclose(total_transition_length, 162.0), f"Expected 162.0 m, got {total_transition_length}"
```

The assertion confirms that the stripe-based summation correctly accumulates transition lengths until the permanent-land threshold is crossed, reproducing the paper's algorithm [s:030][d:toy_check].

## 6. Verification & Where It Breaks

The accuracy of this study depends strongly on the accuracy of the GSWE data, which has been extensively validated [s:035]. A large-scale validation against field measurements was hampered by their scarcity and heterogeneity, so the authors compared results versus 8 different independent studies covering 12 areas at different scales, showing good agreement [s:035]. The spatial resolution of 30 m and temporal resolution of 8-day (or 16-day) cycles prevent capturing small-scale or short-term changes [s:033]. The coverage of the global coast is incomplete: only about 86% of the coastline at latitudes below 63 degrees is analyzed, because areas with insufficient valid observations (e.g., near poles, frequent cloud or snow, long polar night) were filtered out [s:032]. A geometric limitation arises at convex and concave angles of the coastline: at convex sides, transects superimpose leading to overestimation of transition surface, while at concave sides they under-cover leading to underestimation [s:034]. However, this statistical error drops below 1% when transitions are averaged on continental scales, because the error of the mean on N coastal segments scales approximately as 1/√N [s:034]. The method does not lead directly to a definition of coastline as a useful side-product; it only provides extents and shifts of land and active zone along given transects [s:026].
