---
schema_version: '2.1'
id: PMC-4974472
kind: solved_problem
title: Local biodiversity is higher inside than outside terrestrial protected areas
  worldwide
year: 2016
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: b1c3373c6189efa55397f63c1c7eaf32acd39573cd2c9f5fc2e2d0784cca5341
one_sentence_insight: Protected areas hold 10.6% more species and 14.5% more individuals
  than unprotected sites, but most of this advantage traces to location rather than
  protection itself.
the_trick: The authors used primary site-level data with geographic coordinates from
  156 studies (13,669 species, 1,939 inside and 4,592 outside sites) rather than pre-computed
  effect sizes, enabling direct intersection with the World Database on Protected
  Areas. They then controlled for confounding variables (elevation, slope, agricultural
  suitability) and stratified by land-use type, isolating the protection effect from
  the location bias that plagues simpler comparisons.
counterfactual: Without land-use stratification and confounding-variable controls,
  one cannot distinguish whether protection genuinely benefits biodiversity or whether
  protected areas simply sit in less-disturbed locations; the matched-sites analysis
  showed no significant protection effect once land use was held constant, except
  for young and small protected areas.
enabling_conditions:
- Primary site-level data with geographic coordinates (not just effect sizes from
  prior meta-analyses)
- Intersection of sample-site coordinates with the World Database on Protected Areas
- Availability of covariate layers (elevation, derived slope, agricultural suitability)
  fully independent of protected-area presence
- Land-use classification for each sample site enabling stratified and matched comparisons
- Sufficient sample size (156 studies, 13,669 species, 6,531 sites) to power interaction
  tests across land-use types
problem_structure:
  objects: Paired sets of biodiversity sample sites (inside vs. outside 359 terrestrial
    protected areas), each characterized by species presence/abundance records, geographic
    coordinates, land-use type, and covariate values (elevation, slope, agricultural
    suitability).
  unknown: The causal effect of protection status on four biodiversity measures (species
    richness, total abundance, rarefied richness, endemicity), and the global effectiveness
    fraction e of the protected-area network.
  constraints: Confounding variables (elevation, slope, agricultural suitability)
    must be controlled; land-use type must be held constant in matched comparisons;
    protection effects must be tested within eight land-use strata via interaction
    terms; covariates must be independent of protected-area presence.
  objective: Determine whether protection per se increases biodiversity beyond location-driven
    differences, and quantify the global effectiveness of the protected-area network
    at retaining species richness and abundance relative to pristine conditions.
  regime: Global-scale terrestrial biodiversity across all latitudinal zones, taxonomic
    groups, and eight land-use types, with sample sizes ranging from individual studies
    to a pooled database of 156 studies spanning 359 protected areas.
  invariants: The identity 1 − r = a·i + (1 − a)·o linking global biodiversity loss
    r, protected fraction a, and inside/outside biodiversity proportions i and o;
    the effectiveness formula e = 1 − (1 − i)/(1 − o) derived from this identity.
failed_attempts:
- approach: Meta-analysis using pre-computed effect sizes (Geldmann et al., 42 studies;
    Coetzee et al., 86 studies)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These meta-analyses used effect sizes rather than primary data, which
    constrained the biodiversity measures considered and lacked geographic coordinates
    for individual sample sites and data on specific land-use types, making it impossible
    to account for confounding factors such as whether protected areas were simply
    sited in less-disturbed locations.
  span: s:007
- approach: Spatial comparison of inside vs. outside sites without land-use stratification
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without geographic coordinates, researchers could not intersect sample
    sites with the World Database on Protected Areas to create proper inside/outside
    comparisons, and without land-use data they could not determine whether protection
    offers benefits beyond those attributable to reduced land-use change, leaving
    the apparent success of protected areas potentially caused entirely by their location
    rather than protection per se.
  span: s:008
operator_interface:
  requires:
  - Primary site-level observations with geographic coordinates (not pre-computed
    effect sizes)
  - A binary treatment-boundary dataset enabling inside/outside classification via
    spatial intersection
  - At least three covariates fully independent of treatment assignment for confounder
    control
  - A categorical stratification variable with sufficient within-stratum sample sizes
    for interaction testing
  produces:
  - Treatment effect decomposed into location-bias component and residual protection-specific
    component
  - Stratified effect estimates revealing whether treatment effect is uniform or context-dependent
  - Proportional effectiveness metric e = 1 − (1−i)/(1−o) decomposable into area-weighted
    global average
  conflicts_with:
  - When treatment assignment is fully determined by observed covariates (no residual
    variation to identify effect)
  - When within-stratum sample sizes are too small for stable interaction-term estimation
  - When the treatment boundary is unmeasurable or lacks spatial resolution for site-level
    classification
operator_card:
  operator_class: partialling_out
  abstract_form: 'Residualize a binary treatment effect on a set of confounding covariates
    and a categorical stratification variable, then test whether the treatment coefficient
    remains significant within each stratum and in a matched-subset analysis where
    strata are held constant across treatment and control.

    '
  before_state: 'A binary treatment indicator (inside vs. outside a boundary) and
    a continuous outcome measured at spatially located sites, where treatment assignment
    is correlated with unobserved site quality (location bias), and prior analyses
    used only aggregated effect sizes without site-level covariates or coordinates.

    '
  obstacle: 'Treatment assignment is confounded by site-selection bias: treated sites
    were non-randomly chosen and tend to differ in elevation, slope, and land suitability,
    so the raw treatment-outcome association conflates the treatment effect with pre-existing
    location differences; aggregated effect sizes from prior meta-analyses lack the
    granularity to condition on site-level confounders or stratify by land-use category.

    '
  transformation: '(1) Assemble primary site-level data with coordinates and intersect
    with a treatment-boundary polygon to classify each site as treated or control.
    (2) Include covariates independent of treatment assignment in a mixed-effects
    model to partial out location bias. (3) Introduce a categorical stratification
    variable and test treatment × stratum interaction terms. (4) Restrict to a matched
    subset where strata are identical across treatment and control boundaries and
    re-estimate. (5) Decompose the residual treatment effect into a proportional effectiveness
    metric via e = 1 − (1−i)/(1−o).

    '
  invariant_exploited: 'Conditional independence: given the confounding covariates
    and the stratification variable, the residual treatment coefficient isolates the
    treatment-specific contribution; the proportional decomposition identity 1−r =
    a·i + (1−a)·o allows area-weighted aggregation of stratum-level effects into a
    single global effectiveness scalar.

    '
  cost_paid: 'Frisch–Waugh–Lovell variance inflation from conditioning on covariates
    correlated with treatment assignment; matched-subset analysis discards unmatched
    sites, reducing effective sample size; wide confidence intervals on the effectiveness
    metric (e.g., 95% CI spanning 2–81%) reflect residual uncertainty after partialling;
    stratification into multiple categories multiplies interaction parameters and
    demands larger within-stratum samples.

    '
  preconditions:
  - Site-level observations must carry geographic coordinates enabling spatial intersection
    with a treatment-boundary dataset
  - Confounding covariates must be measurable at site level and chosen to be independent
    of treatment assignment by construction
  - A categorical stratification variable must exist with sufficient within-stratum
    observations in both treatment and control groups
  - The treatment boundary must be spatially well-defined (polygon or equivalent)
    to enable unambiguous inside/outside classification
  failure_modes:
  - When treatment assignment is fully explained by observed covariates, the residual
    treatment coefficient is zero by construction and the method cannot distinguish
    protection from location
  - When within-stratum sample sizes are too small, interaction tests lack power and
    matched-subset analysis becomes unstable
  - When the outcome of interest is not captured by the measured metrics (e.g., beta
    diversity, migratory connectivity), the method underestimates the true treatment
    effect
  - When confounding covariates are themselves post-treatment variables, conditioning
    on them introduces collider bias rather than removing confounding
sources:
- id: PMC-4974472
  title: Local biodiversity is higher inside than outside terrestrial protected areas
    worldwide
  url: https://doi.org/10.1038/ncomms12306
solves:
- P-local-biodiversity-is-higher-inside-than-outside-terrest
uses:
- primary-site-level-data-assembly-with-geospatial-intersection
- confounder-controlled-mixed-effects-modeling
- stratified-subgroup-interaction-testing
- matched-sites-restriction-analysis
- proportional-effectiveness-decomposition
breaks_obstacle:
- effect-size-only-meta-analysis-cannot-control-site-level-confounders
- location-bias-confounds-treatment-effect
- absence-of-geographic-coordinates-prevents-proper-treatment-control-matching
depends_on: []
combines_with:
- PMC-5451287
provenance:
  memory_snapshot_sha: 2a1f7753409d
  domain_engineer:
    role: eng-07
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 66.65
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Local species richness is 10.6% higher and abundance 14.5% higher inside terrestrial protected areas compared with outside, but the positive effects are mostly attributable to differences in land use between protected and unprotected sites rather than protection per se [s:002].
- **The Trick:** The authors used primary site-level data from 156 studies (13,669 species, 1,939 inside and 4,592 outside sites across 359 protected areas) rather than effect sizes from prior meta-analyses, and controlled for confounding variables (elevation, slope, agricultural suitability) while stratifying by land use to isolate the protection effect from location bias [s:009][s:025].
- **Counterfactual:** Without land-use stratification and confounding-variable controls, one cannot determine whether protection itself benefits biodiversity or whether protected areas simply sit in less-disturbed locations; the matched-sites analysis showed no significant protection effect once land use was held constant, except for young and small protected areas [s:018].

## 1. What Was the Problem?

Protected areas are considered essential for biodiversity conservation, with parties to the Convention on Biological Diversity committing to increase terrestrial protection from 15.4% to at least 17% by 2020 [s:004]. However, management effectiveness reports suggest only 22% of protected areas have "sound management," experts estimate only half of all tropical reserves are effective, and declines in animal and plant abundance have been documented inside protected areas [s:005]. The core problem was that few global studies had demonstrated whether protection actually benefits a broad range of species, and it remained unclear whether protection solely maintains greater numbers of individuals or additionally maintains a greater variety of ecological niches [s:007]. Quantifying effectiveness is crucial to justify maintaining and expanding the network, especially given that protecting all terrestrial sites of conservation significance could cost US$76 billion annually [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Two prior meta-analyses (Geldmann et al. with 42 studies, Coetzee et al. with 86 studies) found positive effects of protection but were limited because they used effect sizes rather than primary data, which constrained the biodiversity measures that could be considered [s:007]. Critically, these meta-analyses lacked geographic coordinates for individual sample sites and data on specific land use types, making it impossible to account for confounding factors such as whether protected areas were simply sited in less-disturbed locations [s:008]. Without geographic coordinates, researchers could not intersect sample sites with the World Database on Protected Areas to create proper inside/outside comparisons. Without land-use data, they could not determine whether protection offers benefits beyond those attributable to reduced land-use change [s:008]. The apparent success of protected areas may have been caused entirely by their location rather than protection per se, and this bias could not be resolved with prior data structures [s:008].

## 3. What Solution Worked

The authors used the PREDICTS database, which collated primary data on species presence or abundance at sampled sites with geographic coordinates, allowing intersection with the World Database on Protected Areas [s:009]. They extracted data from 156 studies covering 13,669 species of vertebrates, invertebrates, and plants, with 1,939 sites inside and 4,592 sites outside 359 terrestrial protected areas [s:009]. They calculated four biodiversity measures: within-sample species richness, total abundance, rarefied richness, and endemicity (community weighted mean log₁₀ geographic range size) [s:024]. They used generalized linear mixed-effects models with elevation, slope, and agricultural suitability as covariates to control for location bias [s:025]. They then tested whether protection effects varied by land use, management category, latitudinal zone, taxonomic group, and protected area size/age class [s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data assembly:** PREDICTS database provided geographic coordinates for 13,669 species across 156 studies; sites were classified as inside or outside protected areas by intersecting coordinates with the World Database on Protected Areas [s:009][s:024].
2. **Four biodiversity metrics computed:** Within-sample species richness, total abundance, rarefied richness (based on fewest individuals at any site within each study), and endemicity (inverse of community weighted mean log₁₀ geographic range size from GBIF) [s:024].
3. **Confounder control:** Elevation, derived slope (at ~1 km² resolution), and agricultural suitability (at 10 km² resolution) included as covariates in all models—variables chosen to be fully independent of protected area presence [s:025].
4. **Land-use stratification:** Protection effects tested within eight land-use types (primary vegetation, mature/intermediate/young secondary vegetation, plantation, cropland, pasture, urban) using interaction terms [s:014][s:034].
5. **Matched-sites analysis:** Restricted to 144 studies with 3,296 outside and 1,719 inside sites where land use could be matched across the protected area boundary [s:031].
6. **Key finding — richness and abundance:** Samples from protected sites contained 10.6% more species (χ²=9.99, df=1, P=0.002) and 14.5% more individuals (χ²=5.09, df=1, P=0.024) than unprotected sites [s:011].
7. **Key finding — rarefied richness and endemicity:** No significant effect of protection on rarefied richness (χ²=1.33, df=1, P>0.2) or endemicity, indicating higher richness reflects higher abundance rather than more species per individual [s:011].
8. **Land-use interaction:** Protection effects varied among land uses (χ²=15.26, df=7, P=0.033 for richness); protection had little effect within primary/secondary vegetation but significantly more individuals and species in human-dominated land uses (plantation, cropland), particularly in the tropics [s:015].
9. **Global effectiveness estimate:** Using the formula e=1−(1−i)/(1−o), the global protected area network was estimated at 41% (95% CI: 2 to 81%) effective at retaining species richness and 54% (95% CI: 0 to 136%) effective at retaining abundance [s:020][s:029].

## 5. Concrete Walkthrough / Core Equation

The global effectiveness formula from the paper is e = 1 − (1−i)/(1−o), where i and o are modelled site-level biodiversity inside and outside protected areas expressed as proportions of pristine conditions [s:029]. This derives from the equation 1−r = a·i + (1−a)·o, where r is global average biodiversity loss relative to pristine, and a is the fraction of land area protected [s:029]. Below is a deterministic numpy check verifying this identity with fixed values. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Fixed toy values: a = fraction protected, i = biodiversity inside, o = biodiversity outside
# All expressed as proportions of pristine (pristine = 1.0)
a = 0.15          # 15% of land is protected
i = 0.70          # biodiversity inside protected areas = 70% of pristine
o = 0.50          # biodiversity outside protected areas = 50% of pristine

# Compute global average biodiversity
global_biodiv = a * i + (1 - a) * o   # = 0.15*0.70 + 0.85*0.50 = 0.53

# Compute r (global loss relative to pristine)
r = 1 - global_biodiv  # = 0.47

# Compute effectiveness e = 1 - (1 - i) / (1 - o)
e = 1 - (1 - i) / (1 - o)  # = 1 - 0.30/0.50 = 1 - 0.60 = 0.40

# Verify the identity: r = 1 - (a*i + (1-a)*o)
assert np.isclose(global_biodiv, 0.53), f"Expected 0.53, got {global_biodiv}"
assert np.isclose(r, 0.47), f"Expected 0.47, got {r}"
assert np.isclose(e, 0.40), f"Expected 0.40, got {e}"

# Cross-check: rearrange to verify a*i + (1-a)*o = 1 - r
assert np.isclose(a * i + (1 - a) * o, 1 - r), "Identity check failed"
```

[d:toy_check]

## 6. Verification & Where It Breaks

The analysis relies on spatial comparisons, which cannot reveal the mechanism behind differences between protected and unprotected sites—protected areas may have been selected based on pre-existing biodiversity gradients, or protection may preserve populations lost from surrounding areas [s:012]. The matched-sites analysis (holding land use constant) found no significant effect of protection on any biodiversity measure for any management category group, taxonomic group, or latitudinal zone, except for young (<20 years) and small (<400 km²) protected areas which had higher species richness [s:018]. The study may underestimate the overall contribution of protection because many protected areas aim to protect features not included in the analyses, such as beta diversity, particular rare species, migratory routes, or ecological processes [s:012]. The effectiveness estimates carry wide confidence intervals (41% effectiveness for richness has 95% CI: 2 to 81%), reflecting uncertainty in management data and lower numbers of sites with the most restrictive management categories [s:020][s:022]. The finding that rarefied richness does not differ significantly means protection does not consistently benefit species with small ranges or increase the variety of ecological niches [s:002].
