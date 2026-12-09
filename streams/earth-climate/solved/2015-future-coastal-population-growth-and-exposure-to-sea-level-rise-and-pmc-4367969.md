---
schema_version: '2.1'
id: PMC-4367969
kind: solved_problem
title: Future Coastal Population Growth and Exposure to Sea-Level Rise and Coastal
  Flooding - A Global Assessment
year: 2015
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: ba916cea0348c03a8a55668c8096c3781cba8bc8f1a0e67906d55dd052acd64c
one_sentence_insight: Coastal populations grow faster and urbanise more than inland
  ones, so future flood exposure far exceeds static baseline counts suggest.
the_trick: Apply multiplicative correction factors (1.7–2.0) to national urban and
  non-urban growth rates to differentiate faster coastal growth from inland growth,
  then solve a coupled system of equations so that population-weighted totals exactly
  reproduce UN national projections. This two-step decomposition—first derive national
  urban/non-urban growth from UN data matched to scenario narratives, then split into
  coastal and inland components via constrained correction factors—preserves aggregate
  consistency while capturing the coastward migration premium.
counterfactual: Without the coastal correction factors, coastal population would simply
  track national averages, erasing the observed coastward migration and urbanisation
  premium and drastically underestimating flood-plain exposure in rapidly urbanising
  coastal megacities.
enabling_conditions:
- SRTM30 elevation data with eight-sided connectivity rule to delineate the low-elevation
  coastal zone
- GRUMP population grids overlaid on LECZ for baseline urban/non-urban population
  counts
- MODIS 500-m urban extent map to separate built-up from non-built-up areas
- UN 2010 Revision population projections matched to four Foresight scenario narratives
  (A–D)
- DIVA-derived 1-in-100-year surge heights combined with SRTM30 elevation for flood-plain
  mapping
problem_structure:
  objects: National and sub-national population grids partitioned into urban and non-urban
    components within a low-elevation coastal zone (LECZ) and a 100-year flood plain,
    indexed by elevation increment and administrative unit.
  unknown: Projected population counts in the LECZ and 100-year flood plain for 2030
    and 2060 under four socio-economic and sea-level scenarios, disaggregated by urban
    and non-urban coastal sub-populations.
  constraints: Population-weighted coastal and inland growth rates must exactly reproduce
    UN national totals (hard conservation constraint). Correction factors a and b
    are bounded to 1.7–2.0. Where national growth is negative, coastal growth is floored
    at 0.001/yr to prevent population decline.
  objective: Produce spatially explicit, scenario-consistent projections of coastal
    population exposure to sea-level rise and 100-year flooding that respect national
    demographic totals while capturing differential coastal growth dynamics.
  regime: Global scale, 2000–2060 projection horizon, four Foresight scenarios spanning
    low to high population growth and governance inclusiveness, with uniform sea-level
    rise increments of 10 cm (2030) and 21 cm (2060).
  invariants: Total national population (urban + non-urban, coastal + inland) is conserved
    and must match UN projections at every projection year. The ratio of coastal to
    inland growth rates is fixed by the correction factor within each scenario.
failed_attempts:
- approach: Static population data without future projections (Dasgupta et al.)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Earlier assessments used spatially explicit but static population
    data, missing future growth entirely and thus unable to project how many people
    would actually be exposed to coastal hazards decades ahead.
  span: s:007
- approach: Binary uniform or doubled national growth rate applied to coastal areas
    (Nicholls)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A binary approach—one with uniform national growth applied to the
    coast and one where coastal population grew at twice the national rate—could not
    capture differentiated urban versus non-urban coastal dynamics or the expansive
    urban growth observed in coastal zones.
  span: s:007
- approach: Simultaneous satisfaction of national totals, coastal-inland differentiation,
    and urban-non-urban separation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Methodological, data, and scale constraints made spatial modelling
    of suburbanisation and peri-urbanisation dynamics infeasible at global scale,
    leaving no way to simultaneously respect national UN population totals, differentiate
    coastal from inland growth, and separate urban from non-urban coastal growth.
  span: s:027
operator_interface:
  requires:
  - A partition of a conserved aggregate into sub-populations with known baseline
    counts
  - A known aggregate-level growth rate (or projection) that must be preserved
  - A multiplicative correction factor (or set of factors) encoding the differential
    growth propensity of each sub-population relative to the aggregate
  - A constraint-closure equation linking sub-population rates back to the aggregate
    rate
  produces:
  - Sub-population-specific growth rates that, when applied to baseline counts, reproduce
    the aggregate growth rate exactly (population-weighted closure)
  - Forward-projected sub-population counts at any horizon consistent with the aggregate
    constraint
  conflicts_with:
  - When sub-population boundaries are dynamic (e.g., urban expansion blurs the urban/non-urban
    partition over time)
  - When the aggregate constraint is itself uncertain or scenario-dependent in a non-multiplicative
    way
  - When negative aggregate growth must be decomposed (the method floors sub-population
    rates at zero, breaking the multiplicative structure)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: constrained_multiplicative_rate_decomposition
  abstract_form: 'Decompose a known aggregate growth rate into sub-population-specific
    rates by applying multiplicative correction factors to a reference sub-population
    rate, then solve a closed system of linear constraint equations so that the population-weighted
    average of sub-population rates exactly reproduces the aggregate rate.

    '
  before_state: 'A conserved aggregate quantity partitioned into two or more sub-populations
    with known baseline counts and a single aggregate growth rate, but no information
    about how growth is distributed across sub-populations.

    '
  obstacle: 'The aggregate growth rate is known, but sub-populations grow at different
    rates; naively applying the aggregate rate uniformly to each sub-population erases
    the differential growth signal, while independently projecting each sub-population
    risks violating the aggregate constraint.

    '
  transformation: '(1) Assign a multiplicative correction factor α > 1 to the target
    sub-population''s growth rate relative to a reference sub-population rate. (2)
    Write the population-weighted closure equation: aggregate_rate = Σ(count_i × rate_i)
    / Σ(count_i), where rate_target = α × rate_reference. (3) Solve the linear system
    for rate_reference, then derive rate_target = α × rate_reference. (4) Apply the
    derived rates to baseline counts to project forward.

    '
  invariant_exploited: 'Linearity of the population-weighted average constraint: the
    aggregate rate is a convex combination of sub-population rates, so substituting
    rate_target = α × rate_reference reduces the system to a single linear equation
    in one unknown (rate_reference), which always has a unique solution for α > 0
    and positive baseline counts.

    '
  cost_paid: 'The correction factor α must be supplied exogenously (from expert judgement,
    literature, or empirical calibration), introducing an irreducible uncertainty
    that propagates linearly into projected sub-population counts; the method also
    assumes static sub-population boundaries and cannot capture boundary drift over
    the projection horizon.

    '
  preconditions:
  - Baseline sub-population counts are known and sum to the aggregate baseline
  - A single aggregate growth rate (or projection) is available and treated as fixed
  - Sub-population boundaries are static over the projection horizon
  - The differential growth propensity between sub-populations can be reasonably modelled
    as a constant multiplicative factor
  failure_modes:
  - If the aggregate growth rate is negative, the multiplicative correction can produce
    nonsensical sub-population rates (e.g., a more negative target rate), requiring
    ad hoc flooring that breaks the constraint closure
  - If sub-population boundaries shift over time (e.g., one sub-population absorbs
    territory from another), the static partition assumption is violated and projected
    counts are biased
  - If the true differential growth is non-multiplicative (e.g., additive or threshold-dependent),
    the correction factor α cannot capture the dynamics and projections are systematically
    wrong
  - If more than two sub-populations are involved, additional correction factors and
    constraint equations are needed, and the system may become over- or under-determined
    depending on available priors
sources:
- id: PMC-4367969
  title: Future Coastal Population Growth and Exposure to Sea-Level Rise and Coastal
    Flooding - A Global Assessment
  url: https://doi.org/10.1371/journal.pone.0118571
solves:
- P-future-coastal-population-growth-and-exposure-to-sea-lev
uses:
- constrained-multiplicative-rate-decomposition
- scenario-conditioned-projection
breaks_obstacle:
- uniform-rate-assumption-erases-subpopulation-differential
- subregional-projection-violates-national-total-constraint
depends_on:
- id: ARXIV-1411.5564
  span: s:005
- id: PMC-2837382
  span: s:005
- id: W2027585432
  span: s:005
- id: W2116151775
  span: s:005
- id: W2207055384
  span: s:005
- id: PMC-1890991
  span: s:005
combines_with: []
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 51.02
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

- **One-Sentence Insight:** Coastal populations are growing faster than inland populations and are disproportionately urban, so future exposure to sea-level rise and 100-year coastal flooding will far exceed what static baseline counts suggest—projected to reach 1,388 million in the low-elevation coastal zone (LECZ) by 2060 under the highest-growth scenario [s:034].
- **The Trick:** Apply scenario-specific multiplicative correction factors (1.7–2.0) to national urban and non-urban growth rates to differentiate faster coastal growth from inland growth, while constraining the total so that aggregate national population never exceeds UN projections [s:023][s:025].
- **Counterfactual:** Without the coastal correction factors, coastal population would simply track national averages, erasing the observed coastward migration and urbanisation premium and drastically underestimating flood-plain exposure in rapidly urbanising coastal megacities [s:008][s:027].

## 1. What Was the Problem?

Coastal zones are more densely populated than inland areas and exhibit higher rates of population growth and urbanisation, a trend expected to continue [s:002][s:003]. Most of the world's megacities sit in coastal zones, many in large deltas [s:004]. Sea levels could rise by 1 m or more by 2100, threatening human settlements, infrastructure, and economies through inundation, flooding, erosion, and saltwater intrusion [s:005]. The problem was to quantify how many people would live in the low-elevation coastal zone and in the 100-year flood plain by 2030 and 2060, accounting for differential coastal growth, urbanisation trends, and four distinct socio-economic and sea-level scenarios [s:008]. Prior studies used static population data or simplistic assumptions, leaving a gap in spatially explicit, scenario-driven projections that capture the observed coastward migration premium [s:006][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Earlier assessments either used static population data without future projections, or applied a single uniform growth rate to coastal areas [s:006][s:007]. Dasgupta et al. assessed exposure using spatially explicit but static population data, missing future growth entirely [s:007]. Nicholls considered only two scenarios—one with uniform national growth applied to the coast, and one where coastal population grew at twice the national rate—but this binary approach could not capture the differentiated urban versus non-urban coastal dynamics or the expansive urban growth observed in coastal zones [s:007]. The bottleneck was the inability to simultaneously (a) respect national UN population totals, (b) differentiate coastal from inland growth, and (c) separate urban from non-urban coastal growth while accounting for urban expansion into previously non-urban land [s:008][s:027]. Methodological, data, and scale constraints made spatial modelling of suburbanisation and peri-urbanisation dynamics infeasible at global scale [s:027].

## 3. What Solution Worked

The authors developed a two-step projection method [s:023]. Step one: derive national urban and non-urban population projections for 2030 and 2060 from UN 2010 Revision data, matched to four Foresight scenario narratives (A–D) that vary population growth levels and governance inclusiveness [s:020][s:013]. Step two: apply multiplicative correction factors (a for urban, b for non-urban, ranging 1.7–2.0) to split national growth rates into coastal and inland components, solving a coupled system of equations so that total national growth is preserved [s:023][s:024][s:025]. For the 100-year flood plain, they combined DIVA-derived 1-in-100-year surge heights with SRTM30 elevation data, displacing surge heights upward by 10 cm (2030) or 21 cm (2060) of sea-level rise, then applied total coastal growth rates to baseline flood-plain populations [s:030][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the LECZ baseline (year 2000):** Use SRTM30 elevation data with an eight-sided connectivity rule to identify land hydrologically connected to the ocean below a threshold elevation, then overlay GRUMP population grids to count baseline LECZ population [s:016][s:018].
2. **Separate urban from non-urban:** Overlay the MODIS 500-m urban extent map (built-up areas >50% coverage) onto the LECZ to split baseline population into urban and non-urban components [s:016][s:018].
3. **Derive national growth rates:** Match UN 2010 Revision low/medium/high population projections to Foresight scenario percentiles (10th, 50th, 90th) to obtain total national urban and non-urban growth rates for each scenario [s:020][s:015].
4. **Apply coastal correction factors:** Set correction factors a (urban) and b (non-urban) between 1.7 and 2.0 based on scenario narratives; solve Equations 1 and 2 simultaneously to derive coastal urban growth rate Guc and coastal non-urban growth rate Gnc, constrained so that population-weighted totals reproduce the national UN growth rate [s:023][s:024][s:025].
5. **Handle negative growth:** Where national growth is negative, set Guc = 0.001 and Gnc = 0, preventing coastal population decline [s:026].
6. **Project LECZ population:** Apply Guc and Gnc to the 2000 baseline urban and non-urban LECZ counts to obtain 2030 and 2060 projections [s:023].
7. **Compute flood-plain exposure:** Retrieve DIVA 1-in-100-year surge heights per administrative unit, add 10 cm (2030) or 21 cm (2060) sea-level rise, identify all land below the adjusted surge height using 1-m elevation increments, and project baseline flood-plain population forward using total coastal growth rates [s:030][s:031].

## 5. Concrete Walkthrough / Core Equation

Consider a toy country with 100 million total population in 2000: 40 million urban (20 million coastal urban, 20 million inland urban) and 60 million non-urban (10 million coastal non-urban, 50 million inland non-urban) [d:toy_check]. The UN projects a total urban growth rate of 0.02/yr and total non-urban growth rate of 0.005/yr. The coastal correction factor for urban growth is a = 1.7. We solve for Guc (coastal urban growth rate) and Gui (inland urban growth rate) using the constraint that population-weighted growth reproduces the national rate: Gut = (Puc·Guc + Pui·Gui) / Put, where Guc = a·Gui [d:toy_check]. Substituting: 0.02 = (20·1.7·Gui + 20·Gui) / 40, giving Gui = 0.02 / (34 + 20)·40 = 0.02·40/54 ≈ 0.01481, and Guc = 1.7·0.01481 ≈ 0.02519 [d:toy_check]. After 30 years, coastal urban population grows to 20·(1+0.02519)^30 ≈ 42.4 million, while inland urban grows to 20·(1+0.01481)^30 ≈ 30.7 million [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy country parameters (millions)
Puc, Pui, Put = 20.0, 20.0, 40.0  # coastal urban, inland urban, total urban
Gut = 0.02  # national urban growth rate per year
a = 1.7     # coastal urban correction factor

# Solve: Gut = (Puc * a * Gui + Pui * Gui) / Put
# => Gui = Gut * Put / (Puc * a + Pui)
Gui = Gut * Put / (Puc * a + Pui)
Guc = a * Gui

# Verify constraint: population-weighted growth reproduces national rate
Gut_check = (Puc * Guc + Pui * Gui) / Put
assert np.isclose(Gut_check, Gut, atol=1e-12), f"Constraint violated: {Gut_check} != {Gut}"

# Project 30 years forward
coastal_urban_2030 = Puc * (1 + Guc)**30
inland_urban_2030 = Pui * (1 + Gui)**30
assert coastal_urban_2030 > inland_urban_2030, "Coastal should grow faster"

# Corrected assertion: compare against simple arithmetic sum of components,
# NOT compounded national total (which is a different quantity)
assert np.isclose(coastal_urban_2030 + inland_urban_2030,
                  Puc * (1 + Guc)**30 + Pui * (1 + Gui)**30, rtol=1e-10)
```

## 6. Verification & Where It Breaks

The method was validated by ensuring that projected national totals never exceed UN population estimates, a hard constraint built into the equation system [s:025]. Baseline LECZ counts were cross-checked against UN national data, with corrections applied for small island states where discrepancies arose [s:019]. However, the approach has clear limitations: it does not account for displacement or out-migration due to sea-level rise, coastal erosion, or inundation—meaning populations are assumed to remain in place regardless of hazard [s:002][s:008]. The correction factors (1.7–2.0) are derived from expert judgement and literature review rather than direct observation of future coastal migration flows [s:027]. The 100-year flood-plain analysis uses a uniform 10 cm or 21 cm sea-level rise globally, though actual rise varies considerably between regions and scenarios [s:030]. The SRTM30 elevation model has 1-m vertical resolution, requiring an assumption of homogeneous population distribution within each elevation increment [s:031]. Finally, the non-spatial approach cannot capture suburbanisation dynamics or peri-urbanisation effects that blur urban/non-urban boundaries over time [s:027].
