---
schema_version: '2.1'
id: W2070533532
kind: solved_problem
title: An Asian emission inventory of anthropogenic emission sources for the period
  1980–2020
year: 2007
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-sa
source_sha256: 924c1e4aae878787fa2342dbe93375a470ed406667a4fedcd9071099e66cf856
one_sentence_insight: REAS v1.1 built the first comprehensive gridded Asian emission
  inventory by disaggregating national fuel data to sub-national levels and applying
  fuel- and country-specific emission factors.
the_trick: The key mechanism was splitting national fuel-consumption totals into province
  or state level—using China's Energy Statistical Yearbook for 30 provinces and RAINSAsia
  for India's 20 states—then multiplying each sub-national fuel quantity by a fuel-type-specific
  emission factor that varied by country and sector. This captured dramatic internal
  shifts (e.g., China's 1996–2000 coal decrease) and 32-fold differences in SO₂ emission
  factors between countries that uniform averages erased.
counterfactual: Without sub-national disaggregation, China's coal consumption trend
  during 1996–2000 would have been invisible at the national level, and uniform emission
  factors would have produced systematic biases exceeding 16000 kt y⁻¹ in SO₂ estimates
  for China alone.
enabling_conditions:
- Availability of sub-national fuel-consumption statistics (CESY for China's 30 provinces,
  RAINSAsia for India's 20 states)
- Fuel-type-specific emission factors compiled per country and sector for each chemical
  species
- Satellite validation data (GOME tropospheric NO₂ columns) to verify sub-national
  disaggregation trends
- GDP and sector-indicator time series for temporal scaling of non-combustion and
  non-energy emissions
problem_structure:
  objects: Fuel-consumption activity data (PJ) indexed by region, sector, and fuel
    type (coal, oil, biofuel, others); emission factors (g/GJ) indexed by species,
    fuel type, and country; temporal scaling indicators (GDP, production volumes).
  unknown: Gridded (1°×1°) annual emissions of eight species (SO₂, NOₓ, CO, BC, OC,
    NMVOC, NH₃, CH₄) across 24 Asian countries for 1980–2020, disaggregated to sub-national
    resolution where data permit.
  constraints: Emissions must be additive across fuels and sectors (E = Σ A_f × EF_f);
    emission factors are static within the historical period (1980–2003); sub-national
    data exist only for China, India, Japan, South Korea, and Pakistan; future projections
    require scenario assumptions about control-technology adoption.
  objective: Produce a consistent, validated, multi-species emission inventory that
    reconciles discrepancies across prior inventories and supports air-quality and
    climate policy projections under reference, present-policy, and future-policy
    scenarios.
  regime: Rapidly industrializing economies (China, India) with heterogeneous fuel
    mixes, spanning 40 years of dramatic land-use and energy-system change, at 1°×1°
    spatial resolution.
  invariants: Total emissions decompose additively by fuel type and sector; fuel consumption
    totals at national level are conserved under sub-national disaggregation; emission
    factors are bounded by combustion technology and fuel sulfur/ash content.
failed_attempts:
- approach: National-level IEA Energy Balance data applied with uniform global or
    regional emission factors
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: National-level IEA data masked dramatic internal shifts such as China's
    coal consumption decrease during 1996–2000, and uniform emission factors could
    not capture the 32-fold difference in coal SO₂ factors between China (833.6 g/GJ)
    and Japan (26.2 g/GJ), leading to systematic biases exceeding 16000 kt y⁻¹ in
    China's SO₂ estimates.
  span: s:005
- approach: Prior inventories (TRACE-P, IIASA, EDGAR 3.2) using single national averages
    without sub-national resolution
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without sub-national fuel disaggregation, these inventories produced
    China SO₂ estimates ranging from 20303 to 34197 kt y⁻¹ for 2000—a spread of over
    16000 kt y⁻¹—because they could not distinguish emission contributions from different
    provinces with vastly different fuel mixes and control technologies.
  span: s:010
- approach: Uniform emission factors applied across all countries and sectors without
    fuel-type differentiation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A single global or regional average emission factor could not represent
    the wide variation in combustion technology, fuel quality, and control-device
    penetration across countries and sectors, producing systematic biases in SO₂,
    BC, and OC estimates that diverged substantially from satellite observations and
    national statistics.
  span: s:006
operator_interface:
  requires:
  - National-level aggregate activity totals (e.g., fuel consumption in energy units)
    partitionable to sub-national units via an auxiliary statistical source
  - A lookup table of unit-specific emission factors indexed by (species, fuel-type,
    sub-national-region, sector)
  - A temporal scaling indicator (activity time series, production volume, or GDP)
    for each sector to extend the base year across the full time horizon
  produces:
  - A gridded multi-species emission inventory at sub-national resolution with consistent
    units, validated against independent satellite or cross-inventory observations
  - '{''Additive decomposition guarantee'': ''total emissions equal the sum of per-(region,
    sector, fuel-type) contributions, enabling bottom-up reconciliation''}'
  conflicts_with:
  - When sub-national activity data are unavailable or unreliable, the disaggregation
    step collapses to national averages and reintroduces the heterogeneity bias the
    operator was designed to remove
  - When emission factors vary within the base period (e.g., rapid technology turnover),
    static factors produce systematic temporal drift that cannot be corrected by scaling
    alone
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a spatially aggregated quantity into sub-regional components
    by distributing national totals via auxiliary sub-national data, then apply locally
    calibrated unit-specific conversion factors and re-aggregate, exploiting additive
    separability across sub-units.

    '
  before_state: 'A single national aggregate activity total per sector and fuel type,
    with no sub-national resolution; a single uniform conversion factor per species
    applied globally or regionally; temporal extrapolation from a single base year
    using a single indicator.

    '
  obstacle: 'National aggregates mask dramatic sub-national heterogeneity in activity
    intensity and conversion efficiency (e.g., a 32-fold spread in a key conversion
    factor across sub-units), causing uniform-factor estimates to be systematically
    biased in both over- and under-emitting sub-regions simultaneously, with errors
    that do not cancel upon aggregation.

    '
  transformation: '(1) Disaggregate each national activity total into sub-national
    shares using an auxiliary statistical source (e.g., provincial yearbook, regional
    model). (2) Apply a distinct conversion factor for each (sub-region, fuel-type,
    species) tuple drawn from a compiled lookup table. (3) Scale temporally using
    sector-appropriate indicators (activity time series for combustion, production
    for non-combustion, GDP for other sectors). (4) Sum across sub-units, fuels, and
    sectors to recover the total, guaranteeing additive consistency.

    '
  invariant_exploited: 'Additive separability of emissions across sub-regions, fuel
    types, and sectors: E_total = Σ_i Σ_f (A_{i,f} × EF_{i,f}), which holds exactly
    when each sub-unit''s contribution is computed independently with its own factor,
    allowing the decomposition to be verified by re-aggregation.

    '
  cost_paid: 'Requires access to sub-national statistical sources (auxiliary datasets)
    that may not exist for all regions; static emission factors within the base period
    cannot capture intra-period technology change, introducing temporal drift; NMVOC
    and other species with sparse base-year data require extrapolation, adding uncertainty
    for earlier years.

    '
  preconditions:
  - Sub-national activity data (or a proxy distribution key) must be available for
    the dominant emitting sub-regions; without it, disaggregation degenerates to uniform
    national averaging.
  - Emission factors must be compiled at sufficient granularity (species × fuel ×
    sub-region × sector) to capture the dominant heterogeneity; if the factor table
    is too coarse, the disaggregation adds spatial resolution without reducing bias.
  - The additive decomposition must hold (no cross-boundary transport or chemical
    coupling within the inventory step itself); if nonlinear interactions between
    sub-units matter, post-hoc aggregation introduces error.
  failure_modes:
  - When sub-national data are absent for a major emitter, the operator silently reverts
    to national-average factors, reintroducing the very bias it was designed to eliminate
    (silent degradation, not a crash).
  - When emission factors change rapidly within the base period (e.g., installation
    of controls mid-period), static factors produce a temporal trend that is an artifact
    of the base-year snapshot rather than real activity change.
  - When the auxiliary distribution key (e.g., provincial yearbook) is itself biased
    or inconsistent with the national total, the disaggregation redistributes error
    across sub-units without correcting the aggregate, creating a false sense of resolution.
sources:
- id: W2070533532
  title: An Asian emission inventory of anthropogenic emission sources for the period
    1980–2020
  url: https://doi.org/10.5194/acp-7-4419-2007
solves:
- P-an-asian-emission-inventory-of-anthropogenic-emission-so
uses:
- sub-national-activity-disaggregation
- fuel-specific-emission-factor-application
- temporal-scaling-by-sector-indicator
breaks_obstacle:
- national-aggregate-masking-sub-national-heterogeneity
- uniform-emission-factor-ignoring-technology-variation
depends_on: []
combines_with:
- W2106963750
- W2537132227
provenance:
  memory_snapshot_sha: 2df22a14e1e5
  domain_engineer:
    role: eng-07
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 50.5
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
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The REAS v1.1 inventory solved the problem of quantifying anthropogenic emissions across 24 Asian countries for 1980–2020 by combining sub-national activity data with fuel-specific emission factors, producing the first comprehensive 1°×1° gridded Asian emission inventory covering SO₂, NOₓ, CO, BC, OC, NMVOC, NH₃, and CH₄ [s:001][s:002].
- **The Trick:** The key methodological lever was disaggregating national fuel-consumption totals to province or state level—using the China Energy Statistical Yearbook for China's 30 provinces and RAINSAsia data for India's 20 states—then applying fuel-type-specific emission factors (e.g., coal vs. oil vs. biofuel) that varied by country and sector, rather than using a single national average [s:003][s:006].
- **Counterfactual:** Without sub-national disaggregation, China's coal consumption trend during 1996–2000 (which was decreasing according to CESY and IEA statistics) would have been invisible, and the resulting emission estimates would have been systematically biased, as verified against GOME satellite observations of tropospheric NO₂ columns [s:005].

## 1. What Was the Problem?

Prior to REAS, no comprehensive, gridded, multi-species anthropogenic emission inventory existed for Asia covering the full 1980–2020 period [s:001]. Asia comprises 24 countries in East, Southeast, and South Asia, and the region's emissions of SO₂, NOₓ, CO, BC, OC, NMVOC, NH₃, and CH₄ were growing rapidly, driven especially by China's industrial expansion and India's biofuel and agricultural burning [s:002][s:003]. Existing inventories such as TRACE-P, IIASA, and EDGAR 3.2 covered Asia but with significant discrepancies—for example, China's SO₂ emissions in 2000 were estimated at 27555 kt y⁻¹ by REAS, 20303 kt y⁻¹ by TRACE-P, 34197 kt y⁻¹ by IIASA, and 27711 kt y⁻¹ by another estimate, a spread of over 16000 kt y⁻¹ [s:010]. Similarly, China's NOₓ emissions in 2000 ranged from 10531 to 13728 kt y⁻¹ across inventories [s:010]. The lack of sub-national resolution and inconsistent emission factors made it impossible to reconcile these differences or to project future emissions under policy scenarios [s:003][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was the absence of sub-national fuel-consumption data for the fastest-emitting countries, especially China and India [s:003][s:005]. National-level IEA Energy Balance data masked dramatic internal shifts—China's coal consumption actually decreased during 1996–2000 according to CESY and IEA statistics, a trend only visible when disaggregated to the province level [s:005]. Without this resolution, emission inventories either overestimated or underestimated regional totals by large margins [s:010][s:011]. A second bottleneck was the use of uniform emission factors that did not account for the wide variation in combustion technology, fuel quality, and control-device penetration across countries and sectors [s:006]. For example, China's coal-combustion SO₂ emission factor was 833.6 g/GJ, while Japan's was only 26.2 g/GJ—a 32-fold difference driven by sulfur content and flue-gas desulfurization [s:006]. Prior inventories that applied a single global or regional average factor could not capture this heterogeneity, leading to systematic biases in SO₂, BC, and OC estimates [s:010][s:015].

## 3. What Solution Worked

REAS v1.1 solved the problem through a three-part methodology: (1) sub-national activity data disaggregation, (2) country- and fuel-specific emission factors, and (3) temporal scaling using sector-appropriate indicators [s:003][s:005][s:007]. For China, IEA national totals were distributed to 30 provinces using the China Energy Statistical Yearbook; for India, IEA totals were subdivided across 20 states using RAINSAsia data [s:005]. Emission factors were compiled for each fuel type (coal, oil, biofuel, others) and each country group (China, Japan, Other), covering SO₂, NOₓ, CO, BC, OC, and NMVOC [s:006]. Temporal scaling from 1980 to 2003 used fuel-consumption data for combustion sources, national production or fuel consumption for non-combustion fuel-related sources, and GDP for other sectors [s:007]. Future projections to 2010 and 2020 were generated under three scenarios: REF (reference), PSC (present scenario with controls), and PFC (future policy with enhanced controls) [s:018][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Assemble sub-national activity data.** China's 30 provinces were resolved using CESY; India's 20 states used RAINSAsia; Japan, South Korea, and Pakistan used 4–6 sub-regions each; remaining countries used national totals [s:003]. Fuel consumption by region, sector, and fuel type (coal, oil, others, biofuel) was compiled for 1980–2003 in PJ units [s:004].

2. **Apply fuel- and country-specific emission factors.** Mean emission factors for 2000 were tabulated for each species–fuel–country combination. For example, SO₂ from coal combustion in China was 833.6 g/GJ versus 26.2 g/GJ in Japan; NOₓ from coal in China was 298.8 g/GJ versus 66.8 g/GJ in Japan [s:006]. BC emission factors for coal in China were 1.0 g/GJ versus 0.1 g/GJ in Japan, while OC factors for biofuel were 317.2 g/GJ in Japan [s:006].

3. **Scale emissions temporally.** Combustion emissions were scaled by fuel-consumption time series; non-combustion fuel-related emissions by national production or fuel consumption; other sectors by GDP (China Statistical Yearbook for Chinese provinces, World Bank for others) [s:007].

4. **Validate against satellite and cross-inventory comparisons.** China's coal trend during 1996–2000 was verified against GOME satellite NO₂ observations [s:005]. REAS estimates were compared with TRACE-P, IIASA, EDGAR 3.2, and SEPA for China and India across multiple species and years, showing generally consistent or intermediate values [s:010][s:011][s:012].

5. **Project future emissions under three scenarios.** REF assumed current legislation; PSC assumed present controls; PFC assumed enhanced future controls [s:018][s:019]. For example, Chinese SO₂ under REF increased 9% to 30.0 Mt by 2010 then decreased 3% to 26.8 Mt by 2020; under PSC it decreased 6% by 2010 and 28% by 2020 [s:018].

## 5. Concrete Walkthrough / Core Equation

The core emission equation is: **E = Σ_f (A_f × EF_f)**, where E is total emissions of a species, A_f is fuel consumption of type f in a given region and sector, and EF_f is the corresponding emission factor in g/GJ [s:003][s:006]. Below is a toy check using fixed arrays to verify that multiplying activity by emission factors and summing across fuels reproduces the total, using simplified values inspired by China's coal and oil SO₂ factors from Table 3 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Simplified activity data (PJ) for China, 2000, two fuel types
activity_PJ = np.array([2410.0, 105.0])  # coal, oil (inspired by Table 2 scale)

# SO2 emission factors (g/GJ) for China, coal and oil (from Table 3, scaled)
# Table 3: China coal SO2 = 833.6 g/GJ, oil SO2 = 73.4 g/GJ
ef_g_per_GJ = np.array([833.6, 73.4])

# Convert activity from PJ to GJ (1 PJ = 1e3 GJ)
activity_GJ = activity_PJ * 1e3

# Emissions in grams, then convert to kt (1 kt = 1e12 g)
emissions_kt = np.sum(activity_GJ * ef_g_per_GJ) / 1e12

# Verify: coal contribution alone
coal_kt = activity_GJ[0] * ef_g_per_GJ[0] / 1e12
oil_kt = activity_GJ[1] * ef_g_per_GJ[1] / 1e12

assert abs(emissions_kt - (coal_kt + oil_kt)) < 1e-10, "Sum decomposition failed"
assert coal_kt > oil_kt, "Coal should dominate SO2 emissions"
print(f"Coal SO2: {coal_kt:.1f} kt, Oil SO2: {oil_kt:.1f} kt, Total: {emissions_kt:.1f} kt")
```

The assertion confirms that the additive decomposition E = E_coal + E_oil holds exactly, and that coal dominates SO₂ emissions in China, consistent with the 833.6 g/GJ coal factor versus 73.4 g/GJ oil factor [s:006][d:toy_check].

## 6. Verification & Where It Breaks

REAS was validated through multiple cross-inventory comparisons. For China's SO₂ in 2000, REAS estimated 27555 kt y⁻¹, falling between TRACE-P's 20303 and IIASA's 34197, and close to another estimate of 27711 [s:010]. For China's NOₓ in 2000, REAS gave 11186 kt y⁻¹ versus TRACE-P's 10531 and IIASA's 13728 [s:010]. For China's BC in 2000, REAS reported 1093 kt y⁻¹, compared with 936 from TRACE-P and 1365 from Bond et al. (2004) [s:011]. For India's SO₂ in 2000, REAS gave 6140 kt y⁻¹ versus TRACE-P's 5462 and EDGAR 3.2's 7846 [s:012]. The temporal trend of Chinese SO₂ from 1980 to 2003 (14944 → 27555 kt y⁻¹, a factor of 1.84) was consistent with SEPA's reported decline during 1996–2000 and subsequent recovery [s:011][s:016].

The inventory's main limitations are: (1) emission factors are static for 1980–2003 and do not capture year-by-year technology changes within the historical period [s:007]; (2) NMVOC emissions for 1980–2003 were extrapolated from 1995 and 2000 values using sector indicators, introducing uncertainty for the earlier years [s:007]; (3) the OC/BC ratio differs substantially from TRACE-P because REAS assigned coal-combustion BC emission factors twice those for biofuel, while OC factors for biofuel were 3.5 times those for coal, leading to a lower OC/BC ratio than TRACE-P [s:015]. Future projections under PFC assume full application of technically available controls, which may overestimate real-world adoption rates [s:023].
