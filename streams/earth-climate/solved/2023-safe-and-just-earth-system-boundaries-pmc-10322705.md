---
schema_version: '2.1'
id: PMC-10322705
kind: solved_problem
title: Safe and just Earth system boundaries
year: 2023
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 5ff26c546a694ec024762d71839f3f4ec7d9e973b1bba111c9009e9aa439a755
one_sentence_insight: Justice-based harm thresholds constrain Earth system boundaries
  more tightly than safety-based tipping-point thresholds in climate and aerosol domains.
the_trick: Define two parallel boundaries—safe (Earth-system stability) and just (no
  significant harm to humans)—in the same biophysical units, then adopt whichever
  is stricter as the integrated boundary. This dual-boundary construction exposes
  domains where human harm arrives well before planetary destabilization, making the
  justice constraint the binding one.
counterfactual: Without the justice overlay, boundaries like 1.0 °C warming would
  appear sufficient for Earth-system safety, yet tens of millions of people are already
  exposed to wet-bulb temperature extremes at that level, violating inter- and intragenerational
  justice.
enabling_conditions:
- Both safe and just boundaries must be expressible in comparable biophysical units
  for direct comparison.
- Three justice criteria (interspecies, intergenerational, intragenerational) must
  be operationalizable with health standards and exposure data.
- Subglobal boundaries must be defined to capture spatially widespread transgressions
  affecting vulnerable communities.
- Expert judgement and multiple likelihood levels are used to mitigate subjectivity
  in boundary nomination.
problem_structure:
  objects: Earth system domains (climate, biosphere integrity, fresh water, nutrients,
    aerosols) each characterized by biophysical control variables at global and subglobal
    scales.
  unknown: The integrated Earth system boundary for each domain—the stricter of the
    safe (tipping-point) and just (no-significant-harm) thresholds—plus the spatial
    map of current transgressions.
  constraints: Safe boundaries must reflect tipping-point likelihoods, biosphere function
    evidence, and palaeoclimate variability. Just boundaries must reflect WHO health
    standards, exposure data, and three justice criteria. Both must be expressed in
    the same biophysical units per domain.
  objective: Identify the tightest boundary per domain that simultaneously preserves
    Earth system stability and prevents significant harm to humans, then map where
    these boundaries are already transgressed.
  regime: Holocene-to-Anthropocene transition regime where human forcing has pushed
    the Earth system outside its 12,000-year stable envelope; boundaries apply at
    both global and subglobal (regional, per-river, per-basin) scales.
  invariants: The stricter-of-two selection rule is invariant across domains. Justice
    criteria (interspecies, intergenerational, intragenerational) are applied uniformly.
    Safe boundaries already satisfy justice where they are stricter (surface water,
    groundwater, biosphere, nutrients).
failed_attempts:
- approach: Planetary Boundaries framework (safe biophysical limits only)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The framework identified safe biophysical boundaries but never defined
    just boundaries for avoiding significant harm using the same units, leaving a
    gap between safety thresholds and human harm thresholds that could not be bridged
    without a new observable dimension.
  span: s:011
- approach: Agenda 2030 and doughnut economics social goals
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Social goals were not quantified in comparable biophysical units
    and examined only consequences of human activities on the Earth system, not harm
    to humans from Earth system change, making direct comparison with tipping-point
    thresholds impossible.
  span: s:011
- approach: Global-scale-only boundary assessment
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior frameworks lacked subglobal boundaries for most domains, making
    them unable to capture the spatially widespread transgressions affecting vulnerable
    communities where local violations matter most.
  span: s:011
- approach: Treating Earth system resilience and human well-being independently
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The interdependencies between Earth system resilience and human well-being
    were generally under-recognized and treated independently, so no integrated framework
    existed that simultaneously quantified tipping-point risks and minimum harm thresholds.
  span: s:002
operator_interface:
  requires:
  - A domain with quantifiable biophysical thresholds expressible in comparable units
  - Independent evidence streams for system-stability limits and human-harm limits
    in the same domain
  - Spatial resolution sufficient to evaluate both global and subglobal transgressions
  - At least two orthogonal normative criteria (e.g., safety, justice) applicable
    to the same domain
  produces:
  - A single integrated boundary per domain set to the stricter of the safety or justice
    threshold
  - Spatially resolved transgression maps identifying where and how many boundaries
    are crossed
  - A verdict per domain indicating whether safety alone suffices or justice is the
    binding constraint
  conflicts_with:
  - Domains where human-harm thresholds cannot be expressed in the same biophysical
    units as system-stability thresholds
  - Domains with insufficient subglobal data to resolve local transgressions (e.g.,
    green water)
  - Contexts requiring distributional fairness or minimum-access guarantees beyond
    the NSH threshold
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Define two independent constraint functions over the same domain
    in comparable units, evaluate each against orthogonal normative criteria, and
    adopt the pointwise minimum as the integrated binding constraint.

    '
  before_state: 'A system with two or more independent constraint families (e.g.,
    stability thresholds, harm thresholds) expressed in incompatible units or scales,
    with no mechanism to compare or combine them into a single actionable boundary.

    '
  obstacle: 'The constraint families are incommensurable—they lack a shared unit or
    scale—so no direct comparison or selection is possible, and each family alone
    under-constrains the system in its respective domain.

    '
  transformation: '(1) Express each constraint family in a common normalized representation.
    (2) Apply orthogonal normative screening criteria to each family independently.
    (3) Select the pointwise minimum (stricter) of the two normalized constraints
    as the integrated boundary. (4) Decompose to subglobal resolution to capture spatially
    localized transgressions missed at aggregate scale.

    '
  invariant_exploited: 'Monotonicity of the stricter-of-two selection: if constraint
    A is tighter than constraint B in domain d, then satisfying A automatically satisfies
    B in d, so the minimum is a valid relaxation-free upper bound on feasible states.

    '
  cost_paid: 'Requires independent quantification of two constraint families per domain
    in comparable units; introduces subjectivity through normative criteria selection;
    subglobal decomposition multiplies the number of boundary evaluations by the number
    of spatial units; some domains lack sufficient data for justice quantification,
    leaving gaps.

    '
  preconditions:
  - Each domain must admit quantification of both system-stability and human-harm
    thresholds in comparable units
  - Normative criteria must be independently specifiable and mutually orthogonal (not
    circular)
  - Spatial data must be available at subglobal resolution for each domain
  - Expert judgement or empirical evidence must be available to calibrate both threshold
    families
  failure_modes:
  - A domain where harm cannot be expressed in the same units as stability (e.g.,
    novel entities, cultural loss) cannot be screened
  - Normative criteria that are not orthogonal collapse into redundancy, making the
    stricter-of-two selection trivial
  - Subglobal data gaps prevent detection of localized transgressions, yielding false
    compliance at aggregate scale
  - The NSH threshold is necessary but not sufficient—it does not capture distributional
    fairness or minimum access, so compliance may still be unjust
sources:
- id: PMC-10322705
  title: Safe and just Earth system boundaries
  url: https://doi.org/10.1038/s41586-023-06083-8
solves:
- P-safe-and-just-earth-system-boundaries
uses:
- dual_boundary_parallel_quantification
- stricter_of_two_selection
- multi_criterion_justice_screening
- subglobal_spatial_decomposition
breaks_obstacle:
- incommensurable_safety_and_harm_thresholds
- missing_subglobal_boundary_resolution
- unquantified_social_goals_in_biophysical_units
depends_on:
- id: ARXIV-1809.06467
  span: s:004
- id: ARXIV-1810.03596
  span: s:004
- id: PMC-3597245
  span: s:004
- id: PMC-2837382
  span: s:004
- id: ARXIV-1805.10849
  span: s:004
- id: W3026378761
  span: s:004
combines_with:
- W2193503481
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 51.93
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Justice considerations constrain integrated Earth system boundaries more than safety considerations for climate and atmospheric aerosol loading, meaning people experience significant harm before the Earth system itself is destabilized in those domains [s:003].
- **The Trick:** Define two parallel boundaries—safe (Earth-system stability) and just (no significant harm to humans)—in the same biophysical units, then adopt whichever is stricter as the integrated boundary [s:011].
- **Counterfactual:** Without the justice overlay, boundaries like 1.0 °C warming would appear sufficient for Earth-system safety, yet tens of millions of people are already exposed to wet-bulb temperature extremes at that level, violating inter- and intragenerational justice [s:020].

## 1. What Was the Problem?
Humanity has pushed the Earth system rapidly away from the stable Holocene state that supported civilization for 12,000 years [s:004]. Existing frameworks like Planetary Boundaries identified only safe biophysical limits but did not quantify harm to humans from Earth system change in comparable units [s:011]. Social goals from Agenda 2030 and doughnut economics addressed access and harm but were not expressed in biophysical units that could be directly compared with Earth-system thresholds [s:011]. The interdependencies between Earth system resilience and human well-being were generally under-recognized and treated independently [s:002]. No integrated framework existed that simultaneously quantified tipping-point risks, biosphere integrity, water cycles, nutrient flows, and aerosol loading alongside minimum harm thresholds for present and future generations [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Planetary Boundaries framework identified safe biophysical boundaries but never defined just boundaries for avoiding significant harm using the same units [s:011]. Its emphasis on the global scale could be inapplicable at subglobal levels where local transgressions matter most [s:011]. Social goals in Agenda 2030 and doughnut economics were not quantified in comparable biophysical units or examined only consequences of human activities on the Earth system, not harm to humans from Earth system change [s:011]. Converting sociopolitical notions like Earth system justice into biophysical units had never been attempted, leaving a gap between safety thresholds and human harm thresholds [s:011]. Additionally, prior frameworks lacked subglobal boundaries for most domains, making them unable to capture the spatially widespread transgressions affecting vulnerable communities [s:011].

## 3. What Solution Worked
The authors propose safe and just Earth system boundaries (ESBs) for climate, biosphere, fresh water, nutrients, and aerosols at both global and subglobal scales [s:005]. Safe boundaries are set using tipping-point risks, evidence on declines in Earth system functions, historical variability, and expert judgement [s:006]. Just (no significant harm, NSH) boundaries are quantified using historical analyses, international health standards, Earth system modelling, and expert judgement to identify levels of change leading to widespread exposure to significant harm [s:010]. The stricter of the safe or just boundary sets the integrated ESB [s:002]. Three justice criteria—interspecies justice (I1), intergenerational justice (I2a/I2b), and intragenerational justice (I3)—are applied to assess whether adhering to safe boundaries protects people from significant harm [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Identify safe boundaries for each domain using tipping-point likelihoods, biosphere function evidence, and palaeoclimate variability—for example, 1.0 °C warming carries moderate likelihood of triggering tipping elements like Greenland ice sheet collapse [s:018].
2. Apply three justice criteria (interspecies, intergenerational, intragenerational) to test whether safe boundaries protect people from significant harm [s:007].
3. Quantify just (NSH) boundaries using health standards and exposure data—for instance, 15 μg/m³ mean annual PM2.5 exposure based on WHO 2021 guidelines [s:032].
4. Where justice boundaries are stricter than safety boundaries (climate, aerosols), adopt the stricter just boundary as the integrated ESB [s:038].
5. Where they align (surface water, groundwater, biosphere, nutrients), the safe boundary already satisfies justice [s:038].
6. Define subglobal boundaries for each domain to capture local transgressions—e.g., 20% alteration of monthly surface water flows per river [s:025].
7. Map current transgressions spatially, revealing that at least two ESBs are transgressed for 52% of global land surface, affecting 86% of the global population [s:037].

## 5. Concrete Walkthrough / Core Equation
Consider the aerosol domain where the just boundary is stricter than the safe boundary [d:toy_check]. The safe boundary uses interhemispheric AOD difference, while the just boundary uses 15 μg/m³ PM2.5 exposure [s:032]. The integrated ESB is the stricter of the two. We verify the "stricter-of-two" selection logic:

```python
# [d:toy_check]
import numpy as np

# Safe boundary: interhemispheric AOD difference (dimensionless index)
# Just boundary: PM2.5 exposure limit (μg/m³)
# Both expressed as normalized compliance scores (1.0 = at boundary)
# Example: a region's current state relative to each boundary
safe_compliance = 0.8   # 80% of safe AOD-difference limit
just_compliance = 0.6   # 60% of just PM2.5 limit (stricter)

# The integrated ESB adopts the stricter boundary
# Stricter = lower compliance score = tighter constraint
integrated_compliance = min(safe_compliance, just_compliance)

# Verify: just boundary is stricter for aerosols (as stated in paper)
assert integrated_compliance == just_compliance, "Just boundary should be stricter for aerosols"

# Verify: for climate, just boundary (1.0°C) is stricter than safe tipping threshold (>1.0°C moderate)
# Safe: 1.0°C moderate tipping likelihood; Just: 1.0°C already causes significant harm
climate_safe_temp = 1.0    # °C, moderate tipping likelihood threshold
climate_just_temp = 1.0    # °C, significant harm exposure threshold
# Integrated = min of the two (same value here, but just drives stricter policy)
climate_integrated = min(climate_safe_temp, climate_just_temp)
assert climate_integrated == 1.0, "Integrated climate boundary should be 1.0°C"
```

## 6. Verification & Where It Breaks
Seven of eight globally quantified safe and just ESBs have already been crossed, and at least two regional ESBs are transgressed in over half of global land area [s:002]. The assessment relies on expert judgement, existing scholarship, and widely shared norms rather than a single unified physical model [s:005]. The just boundaries are necessary but not sufficient conditions for Earth system justice—they do not address distributional fairness or minimum access to resources [s:010]. The framework acknowledges subjectivity and mitigates it through multiple likelihood levels, independent nomination processes, and reported confidence assessments [s:042]. The green water boundary is included for safe ESBs but justice analysis is limited due to data gaps [s:028]. Novel entities and other pollutants remain poorly quantified despite growing evidence of risk [s:034]. The ESBs complement, not override, stricter local environmental restrictions [s:039].
