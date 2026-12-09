---
schema_version: '2.1'
id: W2152811544
kind: solved_problem
title: 'The Fire INventory from NCAR (FINN): a high resolution global model to estimate
  the emissions from open burning'
year: 2011
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: d83e1b588e8cc39bec7b8e13823b85d321ecaf4aafbf7fc27fc826dae4eff65f
one_sentence_insight: FINNv1 converts satellite-detected fire hotspots into daily,
  1 km resolution global trace gas and particle emissions by multiplying burned area
  by land-cover-specific biomass loading, burn fraction, and emission factors.
the_trick: Rather than relying on burned-area products that systematically miss small
  fires, FINNv1 uses MODIS Thermal Anomalies (hotspot) detections to locate and time
  fires, then assigns area burned per hotspot using land-cover-class-specific assumptions.
  This bypasses the burned-area detection bottleneck entirely by treating each detected
  hotspot as a fire event and inferring its burned area from the vegetation type it
  falls in.
counterfactual: Without the hotspot-based approach, the standard MODIS burned-area
  product would have reported zero hectares for 14 prescribed fires totaling 1843
  ha in the US, leaving a critical emission source completely invisible. FINNv1's
  ~500 ha estimate—while still an underestimate—provides a non-zero, actionable emission
  signal where none existed before.
enabling_conditions:
- MODIS Thermal Anomalies Product provides daily global fire hotspot detections from
  NASA Terra and Aqua satellites
- MODIS Land Cover Type classifies each pixel into six generic vegetation types with
  distinct fuel and emission properties
- Land-cover-class-specific fuel loading values (g/m²) and emission factors (g/kg)
  compiled from field campaigns and literature
- Multiplicative emission equation structure allows modular substitution of any fire
  detection input
problem_structure:
  objects: Satellite-detected fire hotspot pixels (location, date), land cover classification
    maps, fuel loading tables per land-cover class and region, species-specific emission
    factor tables, and a burn fraction scalar.
  unknown: Daily, 1 km resolution global emission maps for 15+ trace gas and particle
    species (CO₂, CO, CH₄, NOx, NMOC, PM2.5, OC, BC, etc.) as mass per unit area per
    day.
  constraints: Emissions must be computed per pixel per day from a deterministic multiplicative
    chain (area × loading × burn fraction × emission factor). Land cover classification
    drives all lookup tables. Fire detection is limited to satellite overpass times
    and thermal detection thresholds.
  objective: Produce continuous, global-scale, daily emission inventories at 1 km
    resolution suitable for input into regional and global chemical transport models.
  regime: Global scale, daily temporal resolution, 1 km spatial resolution, spanning
    multiple years (2005–2010), covering all open-burning fire types (wildfire, agricultural,
    prescribed).
  invariants: Each fire pixel maps to exactly one land cover class, which determines
    its fuel loading and emission factor set. The multiplicative equation structure
    is fixed; only the input detection source can be swapped.
failed_attempts:
- approach: Site-specific emission inventories (e.g., Biscuit Fire 2002, Southern
    California 2003)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Site-specific studies could not scale globally because they depended
    on local measurements and campaign-specific data that did not generalize to unmonitored
    regions.
  span: s:002
- approach: Regional inventories for specific campaigns (e.g., Asia March–May 2001)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Regional inventories covered specific time periods or regions but
    lacked the temporal and spatial resolution needed for daily chemical transport
    modeling at global scale.
  span: s:002
- approach: Standard MODIS burned-area product for fire detection
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The standard MODIS burned-area product systematically missed small
    fires, reporting zero hectares for 14 prescribed US fires totaling 1843 ha actual
    burned area, because most global fires are small and evade burned-area detection
    thresholds.
  span: s:013
operator_interface:
  requires:
  - A binary or probabilistic fire-detection signal at pixel resolution with daily
    temporal cadence (e.g., satellite thermal anomalies)
  - A discrete land-cover classification map assigning each pixel to a finite set
    of fuel-type categories
  - Tabulated lookup tables of fuel loading (mass per unit area) and species-specific
    emission factors indexed by land-cover class and region
  - An assumed or measured burn fraction (fraction of available fuel consumed per
    detected fire pixel)
  produces:
  - Daily, pixel-resolved, species-specific emission flux maps (mass per unit area
    per unit time per chemical species)
  - Chemical speciation partitioning of aggregate emissions into mechanism-ready species
    fractions
  conflicts_with:
  - Regions where land-cover classification is ambiguous or inconsistent across products
    (classification choice introduces factor-of-several variability in emissions)
  - Fire regimes dominated by sub-pixel or smoldering combustion that evades thermal
    detection entirely
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a high-dimensional, spatiotemporally resolved emission estimation
    problem to a deterministic multiplicative composition of four independent lookup
    quantities—detection signal, categorical class label, scalar loading, and scalar
    yield factor—each sourced from a separate domain-specific table, thereby unifying
    heterogeneous fire types (wildfire, agricultural, prescribed) under a single pixel-level
    equation without requiring a dedicated physical combustion model.

    '
  before_state: 'A set of discrete detection events (binary fire flags) on a regular
    grid at daily cadence, with no associated quantitative estimates of fuel consumed,
    species emitted, or emission rates; existing area-based products return zero for
    the majority of small events.

    '
  obstacle: 'The standard area-based measurement product systematically fails to detect
    small-scale events (returning zero for events that constitute the majority of
    occurrences), and site-specific physical measurements cannot be scaled to global
    coverage, leaving a gap between detection and quantification.

    '
  transformation: 'Replace the missing area-based quantification with a categorical
    lookup chain: (1) assign each detected event to a discrete class from a finite
    taxonomy, (2) retrieve a scalar loading and a vector of species-specific yield
    factors from class-indexed tables, (3) multiply detection × loading × burn fraction
    × yield factor per pixel per day to produce a complete emission vector in a single
    deterministic pass.

    '
  invariant_exploited: 'Multiplicative separability of the emission estimate into
    independent factors (area, loading, combustion completeness, chemical yield),
    each of which can be estimated from a different data source with different uncertainty
    structure, allowing the weakest link to be improved without redesigning the entire
    pipeline.

    '
  cost_paid: 'Large systematic underestimation of total event magnitude (factor ~3–4×
    for small fires); high sensitivity to the choice of categorical classification
    system (different land-cover products yield 3× differences in regional totals);
    compounding, non-quantifiable uncertainty from the product of four independent
    error sources (detection probability, classification accuracy, loading variability,
    yield-factor variability).

    '
  preconditions:
  - A detection product with sufficient sensitivity to register the majority of events
    of interest (even if imperfect)
  - A discrete land-cover taxonomy with known accuracy and a mapping to fuel-type
    categories
  - Representative tabulated values for loading and yield factors per class per region,
    with known provenance
  - An assumed or empirically constrained burn fraction applicable to the event class
  failure_modes:
  - Events too small or too cool to trigger the detection product are entirely invisible,
    producing zero emissions regardless of actual burning
  - Misclassification of land-cover type assigns wrong loading and yield factor, producing
    large per-pixel errors that compound regionally
  - Regions with atypical fuel loading (not represented in lookup tables) receive
    systematically biased estimates
  - Temporal mismatch between detection cadence and actual burn duration leads to
    double-counting or under-counting of multi-day events
sources:
- id: W2152811544
  title: 'The Fire INventory from NCAR (FINN): a high resolution global model to estimate
    the emissions from open burning'
  url: https://doi.org/10.5194/gmd-4-625-2011
solves:
- P-the-fire-inventory-from-ncar-finn-a-high-resolution-glob
uses:
- satellite-thermal-hotspot-detection
- land-cover-classification-lookup
- multiplicative-emission-equation
breaks_obstacle:
- small-fire-detection-blindness
- site-specific-emission-scaling-barrier
depends_on: []
combines_with:
- W2002570697
provenance:
  memory_snapshot_sha: 6d7ef974338a
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 61.4
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** FINNv1 converts satellite-detected fire hotspots into daily, 1 km resolution global trace gas and particle emissions by multiplying detected burned area by land-cover-specific biomass loading, burn fraction, and emission factors in a single deterministic equation [s:003].
- **The Trick:** Rather than requiring a burned-area product (which misses most small fires), FINNv1 uses MODIS Thermal Anomalies (hotspot) detections to locate and time fires, then assigns area burned per hotspot using land-cover-class-specific assumptions, bypassing the burned-area detection bottleneck entirely [s:003][s:013].
- **Counterfactual:** Without this hotspot-based approach, the standard MODIS burned-area product would have reported zero hectares for 14 prescribed fires totaling 1843 ha in the US, and FINNv1's ~500 ha estimate—while still an underestimate—provides a non-zero, actionable emission signal [s:013].

## 1. What Was the Problem?
Estimating global emissions of trace gases and particles from open burning of biomass—wildfire, agricultural fires, and prescribed burning—had no high-resolution, near-real-time solution [s:001]. Existing inventories were either site-specific (e.g., the 2002 Biscuit Fire in Oregon) or regional snapshots for particular campaigns (e.g., Asia for March–May 2001), leaving a gap for continuous, global-scale estimates [s:002]. Carbon dioxide released from large-scale burning has important implications for the carbon cycle, and reasonable estimates of open burning emissions are critical to characterizing air quality problems, understanding in situ measurements, and simulating chemistry and climate [s:002]. The challenge was to produce daily, highly resolved emissions estimates usable in both regional and global chemical transport models [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior emission inventories relied on burned-area products or site-specific measurements, each with critical limitations [s:002]. Site-specific studies (e.g., Campbell et al., 2007 for the Biscuit Fire; Muhle et al., 2007 for Southern California 2003 fires) could not scale globally [s:002]. Regional inventories covered specific time periods or regions but lacked the temporal and spatial resolution needed for daily chemical transport modeling [s:002]. Crucially, the standard MODIS burned-area product systematically missed small fires: in one validation, 14 prescribed fires in the US totaling 1843 ha actual burned area yielded zero hectares from the MODIS burned-area product, and only 5 of 14 registered as hotspots [s:013]. Similarly, in southern Mexico in 2006, 56 fires were sampled, only 10 registered as MODIS hotspots, and burned-area information was not reported [s:013]. The bottleneck was that most global fires are "small" and evade burned-area detection [s:012].

## 3. What Solution Worked
FINNv1 provides daily, 1 km resolution, global estimates of trace gas and particle emissions from open burning using a multiplicative emission equation: E_i = A(x,t) × B(x) × FB × ef_i, where A is area burned at time t and location x, B is biomass loading at location x, FB is the fraction of biomass burned, and ef_i is the emission factor for species i [s:003]. Fire location and timing come from the MODIS Thermal Anomalies Product (hotspot detections from NASA Terra and Aqua satellites) [s:003]. Land cover classifications from MODIS LCT assign each pixel to a generic vegetation type (e.g., boreal forest, tropical forest, temperate forest, woody savanna/shrublands, savanna/grasslands, cropland), each with specific emission factors for 15+ species and specific fuel loadings by global region [s:004][s:005]. This design allows FINNv1 to use any fire detection data available while defaulting to MODIS hotspots [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Fire detection:** MODIS Thermal Anomalies Product identifies active fire hotspots globally from NASA Terra and Aqua polar-orbiting satellites, providing daily location and timing [s:003].
2. **Land cover assignment:** Each detected fire pixel is classified by MODIS Land Cover Type into one of six generic vegetation types (e.g., BOR, TROP, TEMP, WS, SG, Agriculture) [s:004].
3. **Biomass loading lookup:** Each generic land cover class and global region receives a fuel loading value (g m⁻²) based on averages from Hoelzemann et al. (2004) and Akagi et al. (2011), with values tabulated per region in Table 2 of the paper [s:005].
4. **Emission factor application:** Each land cover class carries species-specific emission factors (g kg biomass burned⁻¹) for CO₂, CO, CH₄, NOx, NMOC, PM2.5, OC, BC, and others, as tabulated per generic vegetation type in Table 1 of the paper [s:004].
5. **Emission calculation:** The core equation E_i = A(x,t) × B(x) × FB × ef_i is applied per pixel per day, producing daily 1 km emissions maps [s:003].
6. **Chemical speciation:** NMOC emissions are partitioned into specific chemical mechanisms (MOZART-4, SAPRC99) using land-cover-class-specific speciation factors, as tabulated in Tables 3 and 4 of the paper [s:007][s:008].
7. **Global output:** Annual global emissions for 2005–2010 are reported in Table 6 (Tg-Species yr⁻¹), with tropical forests producing the highest emissions due to highest hotspot counts and biomass burned [s:009][s:006].

## 5. Concrete Walkthrough / Core Equation
Consider a single pixel where a fire burns in a tropical forest region. The MODIS hotspot detection assigns an area burned A in square meters. The tropical forest fuel loading B is looked up in Table 2 (g m⁻²) for the relevant region [s:005]. The burn fraction FB represents the fraction of available biomass consumed. The CO₂ emission factor ef_CO₂ for tropical forest is looked up in Table 1 (g kg⁻¹) [s:004]. The core equation E_i = A(x,t) × B(x) × FB × ef_i is then applied: biomass burned equals area times loading times burn fraction, and CO₂ emitted equals biomass burned times the emission factor, with unit conversions from grams to kilograms to teragrams as needed [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Core equation from [s:003]: E_i = A(x,t) * B(x) * FB * ef_i
# Toy values chosen for arithmetic clarity (not from paper tables)
A_m2 = 5e8          # area burned in m² (0.5 km²)
B_kg_m2 = 20.0      # biomass loading in kg/m²
FB = 0.5            # burn fraction
ef_CO2 = 1000.0     # emission factor in g CO2 per kg biomass burned

# Step-by-step: E_i = A * B * FB * ef_i
biomass_burned_kg = A_m2 * B_kg_m2 * FB
CO2_emitted_g = biomass_burned_kg * ef_CO2

# Verify algebraic identity: E_i equals product of all four factors
assert np.isclose(CO2_emitted_g, A_m2 * B_kg_m2 * FB * ef_CO2, rtol=1e-12)
# Verify intermediate: biomass burned = area * loading * fraction
assert np.isclose(biomass_burned_kg, 5e8 * 20.0 * 0.5, rtol=1e-12)
# Verify final: CO2 = biomass * ef
assert np.isclose(CO2_emitted_g, 5e8 * 20.0 * 0.5 * 1000.0, rtol=1e-12)
```

## 6. Verification & Where It Breaks
FINNv1 produces consistent emission estimates from coarse grid scales to local scales, facilitating comparisons and nested applications [s:012]. Global annual emissions for 2005–2010 are reported in Table 6, with tropical forests dominating due to the highest number of hotspots and the amount of biomass burned [s:009][s:006]. However, the estimates are very uncertain and have only begun to be compared to observations [s:012]. Small fires remain systematically underestimated: FINNv1 estimated ~500 ha for 14 US prescribed fires whose actual burned area was 1843 ha, and ~100 ha for six Mexican fires totaling 368 ha actual [s:013]. Land cover classification choice introduces large regional variability: using GLOBCOVER instead of MODIS LCT produced more than 3 times the amount of temperate forest burning globally, and 70% more forest fires assigned to the contiguous US, Mexico, and Central America, leading to 20% higher CO and 24% higher NMOC emissions in those regions [s:014]. Equatorial Asia shows the most variability in area and biomass burned across years [s:006]. A quantitative assignment of overall uncertainty is difficult due to compounding uncertainties in land cover classifications, fire detections, assumed area burned, and biomass loadings [s:014].
