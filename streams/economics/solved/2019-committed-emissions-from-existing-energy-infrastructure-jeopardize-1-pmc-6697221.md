---
schema_version: '2.1'
id: PMC-6697221
kind: solved_problem
title: Committed emissions from existing energy infrastructure jeopardize 1.5 °C climate target
year: 2019
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: af2b2517f982bd324cf712ffd09c5134f4199a5b73bc706f48bd41a0d1aedcc4
one_sentence_insight: Existing fossil fuel infrastructure alone will emit roughly 658 Gt CO₂ over its
  lifetime, exceeding the entire remaining 1.5 °C carbon budget of 420–580 Gt CO₂.
the_trick: Build a bottom-up, unit-level inventory of every operating and proposed fossil fuel-burning
  device worldwide, assign each a survival curve derived from observed retirement data, and multiply by
  region- and fuel-specific utilization rates and emission intensities to compute cumulative future CO₂
  locked in by infrastructure already standing. This transparent accounting replaces opaque integrated
  assessment models with a direct, reproducible summation over real assets.
counterfactual: Without unit-level inventory accounting, one might assume that halting new fossil infrastructure
  construction would keep warming within 1.5 °C; the paper shows existing plants alone already overshoot
  the budget, demanding radical lifetime or utilization cuts. Prior aggregate estimates also missed major
  cancellations of proposed coal plants, overestimating commitments by 50–100 Gt CO₂.
enabling_conditions:
- Unit-level infrastructure databases updated to 2018 (GPED-2018, CPED, Platts WEPP, China Ministry of
  Ecology and Environment)
- Empirical survival curves derived from observed retirement data across fuel types and regions
- Region- and fuel-specific capacity factors and emission intensities available at unit granularity
- IPCC SR1.5 carbon budgets providing a clear comparison threshold
- Linear additivity of emissions across individual units enabling fleet-level aggregation
problem_structure:
  objects: Individual fossil fuel-burning infrastructure units (power plants, cement kilns, blast furnaces,
    vehicles) characterized by fuel type, capacity, vintage year, and geographic location.
  unknown: Cumulative future CO₂ emissions locked in by existing and proposed infrastructure if operated
    at historical utilization rates over their remaining lifetimes.
  constraints: Each unit has a finite empirical lifetime derived from retirement data; utilization rates
    are region- and fuel-specific; emission intensities are constant per unit over its lifetime; no new
    infrastructure is assumed to be built.
  objective: Determine whether committed emissions from existing infrastructure are compatible with IPCC
    SR1.5 remaining carbon budgets for 1.5 °C and 2 °C targets.
  regime: Global stock-and-flow accounting regime spanning 2018 to mid-century, covering eight economic
    sectors across all regions with unit-level resolution.
  invariants: Cumulative emissions are linearly additive across units; each unit's total output equals
    capacity × capacity factor × 8760 × emission intensity × remaining lifetime; sector and regional totals
    sum to the global total.
failed_attempts:
- approach: Pfeiffer et al. and Edenhofer et al. committed-emissions estimates from power plants using
    2016 data
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These studies relied on 2016 data and missed substantial cancellations of proposed coal
    plants that occurred by 2018, overestimating proposed coal commitments by 50–100 Gt CO₂ and lacking
    unit-level detail for the fastest-growing economies.
  span: s:035
- approach: Smith et al. reduced-complexity climate model with idealized linear phase-out
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: This approach relied on past estimates of infrastructure age distributions and assumed
    complete parallel phase-out of non-CO₂ forcing, making direct comparison to IPCC carbon budgets difficult
    and misaligned with actual retirement patterns.
  span: s:036
- approach: Integrated assessment models (IAMs) exploring emission scenarios endogenously
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: IAMs were opaque, aspirational, and covered a vast possibility space whose likelihood
    was hard to evaluate, providing no transparent data-driven accounting of what infrastructure actually
    exists and what it will emit under realistic operating assumptions.
  span: s:020
operator_interface:
  requires:
  - A complete or near-complete unit-level inventory of emitting devices with known vintage year, capacity,
    and fuel type
  - Empirical retirement/survival data sufficient to fit lifetime distributions per device class
  - Region- and fuel-specific utilization (capacity factor) time series or distributions
  - Device-class-specific emission intensity (mass of GHG per unit output)
  produces:
  - Cumulative future emissions (in mass of GHG) attributable to existing infrastructure under a no-new-build
    counterfactual, decomposable by sector, region, and device class
  - A lower-bound emissions floor against which policy-relevant carbon budgets can be compared
  conflicts_with:
  - When infrastructure turnover is so rapid that the existing stock is replaced before its nominal lifetime
    (e.g., <10-year average fleet age), the survival-curve integral overestimates committed emissions
  - When emission intensity is non-stationary over a unit's lifetime (e.g., due to retrofits or fuel switching),
    the constant-intensity assumption introduces unquantified bias
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a monolithic aggregate stock into individual units, assign each unit a stochastic
    lifetime distribution and a per-unit throughput-intensity product, integrate over remaining lifetime
    to obtain per-unit cumulative output, then re-aggregate across all units and strata to recover a total
    that is simultaneously decomposable by any partition dimension.

    '
  before_state: 'A large heterogeneous stock of emitting devices exists with known counts, capacities,
    vintages, and fuel types, but no transparent accounting of their future cumulative emissions; prior
    estimates are opaque, stale, or aggregated at too coarse a resolution to reveal sector- or region-level
    lock-in.

    '
  obstacle: 'The aggregate emissions trajectory is obscured by heterogeneity in device lifetimes, utilization
    rates, and emission intensities across sectors and regions; top-down models cannot resolve which sub-populations
    of devices dominate committed emissions, and prior bottom-up inventories are outdated or lack unit-level
    granularity for the fastest-growing segments.

    '
  transformation: '(1) Partition the stock into unit-level records indexed by sector, region, fuel, and
    vintage year. (2) Fit an empirical survival curve S(t) to observed retirement data for each device
    class. (3) For each unit, compute annual emissions as capacity × utilization_rate × emission_intensity,
    then integrate over the survival-weighted remaining lifetime to obtain cumulative future emissions
    per unit. (4) Sum across all units to recover sector-, region-, and global-level totals, enabling
    direct comparison against externally specified budget thresholds.

    '
  invariant_exploited: 'Linearity of cumulative emissions in capacity and utilization: the total is the
    sum of independent per-unit integrals, so the aggregate is exactly decomposable along any partition
    (sector, region, vintage) without interaction terms, enabling divide-and-conquer aggregation with
    no residual.

    '
  cost_paid: 'Requires exhaustive unit-level data collection (high data-acquisition cost, especially for
    sectors with fragmented ownership); assumes constant emission intensity over each unit''s lifetime
    (ignores retrofits, fuel switching, efficiency improvements); assumes historical utilization rates
    persist (ignores demand-side policy shocks); excludes upstream supply-chain emissions; the 40-year
    reference lifetime is a simplification of heterogeneous empirical distributions.

    '
  preconditions:
  - A near-complete census of emitting devices with known capacity, fuel type, and vintage year (or a
    reliable proxy for completeness)
  - Empirical retirement/survival data sufficient to fit lifetime distributions per device class with
    acceptable confidence intervals
  - Utilization rates (capacity factors or equivalent) available at sufficient spatial and temporal resolution
  - Emission intensities known or estimable per device class with acceptable uncertainty
  failure_modes:
  - If the device inventory is incomplete (missing units in unregulated or informal sectors), cumulative
    emissions are systematically underestimated
  - If survival curves are extrapolated far beyond the observed retirement window, the tail behavior dominates
    and introduces large uncertainty
  - If utilization rates undergo structural breaks (e.g., rapid renewable penetration displacing thermal
    plants), the historical-rate assumption overestimates future emissions
  - If emission intensities are non-stationary due to technology retrofits or fuel switching mid-life,
    the constant-intensity assumption introduces unquantified directional bias
sources:
- id: PMC-6697221
  title: Committed emissions from existing energy infrastructure jeopardize 1.5 °C climate target
  url: https://doi.org/10.1038/s41586-019-1364-3
solves:
- P-committed-emissions-from-existing-energy-infrastructure-
uses:
- empirical-survival-curve-integration
- unit-level-bottom-up-aggregation
- capacity-utilization-emission-intensity-product
breaks_obstacle:
- opaque-aggregate-emissions-estimation
- stale-infrastructure-data-gap
depends_on: []
combines_with:
- W1991308688
- PMC-9605864
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 55.94
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** If all existing fossil fuel infrastructure runs for its historical lifetime at historical utilization rates, it will emit ~658 Gt CO₂, which alone exceeds the IPCC's remaining 1.5 °C carbon budget of 420–580 Gt CO₂, meaning the Paris climate targets are already in jeopardy without new infrastructure ever being built [s:003][s:013].
- **The Trick:** Build a bottom-up, unit-level inventory of every operating and proposed fossil fuel-burning device worldwide, assign each a survival curve derived from observed retirement data, and multiply by region- and fuel-specific utilization rates and emission intensities to get cumulative future CO₂ locked in by infrastructure already standing [s:006][s:021].
- **Counterfactual:** Without this inventory-based accounting, one might assume that simply halting new fossil infrastructure construction would keep warming within 1.5 °C; the paper shows that existing plants alone already overshoot the budget, demanding radical lifetime or utilization cuts [s:016][s:013].

## 1. What Was the Problem?
International climate targets under the Paris Agreement aim to limit warming to well below 2 °C and pursue 1.5 °C, which requires net-zero CO₂ emissions by mid-century [s:004]. Yet decades of rapid fossil fuel infrastructure expansion—especially in China, India, and U.S. gas-fired power—have created a massive stock of "committed" future emissions from plants, vehicles, and industrial equipment already built or under construction [s:004][s:003]. The core problem is quantifying exactly how much CO₂ this existing and proposed infrastructure will emit if operated as historically, and whether those emissions are compatible with remaining carbon budgets [s:006][s:013]. Prior to this study, no comprehensive bottom-up assessment had been done in nearly a decade, during which China's economy grew tremendously and global infrastructure shifted dramatically [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous estimates of committed emissions relied on older data (2010–2016) and lacked unit-level detail for the fastest-growing economies [s:005]. Studies like Edenhofer et al. and Pfeiffer et al. estimated committed emissions from power plants using 2016 data, but they missed substantial cancellations of proposed coal plants that occurred by 2018—overestimating proposed coal commitments by 50–100 Gt CO₂ [s:035]. Smith et al. used a reduced-complexity climate model with an idealized linear phase-out, but relied on past estimates of infrastructure age distributions and assumed complete parallel phase-out of non-CO₂ forcing, making direct comparison to IPCC budgets difficult [s:036][s:037]. Integrated assessment models (IAMs) could explore scenarios endogenously but were opaque, aspirational, and covered a vast possibility space whose likelihood was hard to evaluate [s:020]. The bottleneck was the absence of a transparent, data-driven, unit-level accounting of what infrastructure actually exists and what it will emit under realistic operating assumptions [s:006][s:021].

## 3. What Solution Worked
The authors compiled the most detailed and up-to-date datasets of energy infrastructure available as of end-2018, covering eight sectors: electricity, industry, road transport, other transport, international transport, residential, commercial, and other energy [s:021]. For electricity, they updated the GPED database to 2018 (GPED-2018) using unit-level data from China's CPED and the Platts WEPP database, assigning each unit a fuel-specific CO₂ emission intensity and a 40-year reference lifetime [s:023][s:024]. For China's industry—the world's largest industrial emitter—they used unit-level data on cement kilns and blast furnaces from China's Ministry of Ecology and Environment, covering ~47% of global industrial emissions [s:027][s:028]. For road transport, they used country-, region-, and duty-specific vehicle sales data from 1977–2017 with class- and model-year-specific survival rates [s:030]. They then computed cumulative future emissions by integrating survival curves, utilization rates, and emission intensities, and compared results against IPCC SR1.5 carbon budgets [s:013][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Compile unit-level infrastructure inventory.** Update GPED to 2018 with all operating and retired power plant units globally, plus proposed plants from CoalSwarm and WEPP databases, covering coal, gas, and oil-fired generation [s:023][s:026].
2. **Assign survival curves and lifetimes.** Derive empirical survival curves from observed retirement data (average lifetimes: coal 35.9 years, gas 37.1 years, oil 33.9 years), simplify to a 40-year reference lifetime for the central estimate, and test sensitivity from 20 to 60 years [s:024][s:038].
3. **Assign utilization rates and emission intensities.** Use region- and fuel-specific capacity factors for power plants, region-specific vehicle miles traveled and fuel economy for transport, and constant unit-level gCO₂/kWh intensities over each unit's lifetime [s:006][s:023][s:030].
4. **Integrate cumulative emissions by sector and region.** Multiply surviving capacity by utilization and emission intensity year-by-year, summing over each unit's remaining lifetime to get cumulative future CO₂ per sector and country [s:007][s:009].
5. **Compare to IPCC carbon budgets.** Overlay total committed emissions (658 Gt CO₂ existing; 846 Gt CO₂ including proposed) against SR1.5 remaining budgets (420–580 Gt CO₂ for 1.5 °C; 1170–1500 Gt CO₂ for 2 °C) to show the gap [s:013][s:042].
6. **Quantify economic value of stranded assets.** Amortize asset values to show that power and industry infrastructure represent >75% of committed emissions but <25% of economic value (~$5 trillion of $22 trillion), making early retirement cost-effective [s:015].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example: a single coal power plant with 1 GW capacity, emission intensity of 1000 gCO₂/kWh, capacity factor of 50%, and a 40-year lifetime starting in 2018 [d:toy_check]. Annual emissions = capacity × capacity_factor × hours_per_year × emission_intensity. Cumulative emissions over lifetime = annual emissions × 40 years. We verify that cumulative emissions equal the product of these parameters, and then check that a fleet of 100 such plants yields 100× the single-plant total, confirming linearity [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Single coal plant parameters
capacity_gw = 1.0          # GW
capacity_factor = 0.50     # 50% utilization
hours_per_year = 8760
emission_intensity_gco2_kwh = 1000  # gCO2/kWh

# Annual emissions in Gt CO2
annual_emissions_gt = (capacity_gw * 1e6 *  # kW
                       capacity_factor *
                       hours_per_year *
                       emission_intensity_gco2_kwh *
                       1e-9 *  # gCO2 -> ktCO2
                       1e-6)   # ktCO2 -> GtCO2
# = 1e6 * 0.5 * 8760 * 1000 * 1e-9 * 1e-6 = 0.00438 Gt CO2/yr

lifetime_years = 40
cumulative_emissions_gt = annual_emissions_gt * lifetime_years
# = 0.00438 * 40 = 0.1752 Gt CO2

# Verify single plant
assert abs(cumulative_emissions_gt - 0.1752) < 1e-3, "Single plant cumulative mismatch"

# Fleet of 100 identical plants
n_plants = 100
fleet_cumulative = cumulative_emissions_gt * n_plants
assert abs(fleet_cumulative - 17.52) < 0.01, "Fleet cumulative mismatch"

# Verify linearity: fleet = n * single
assert abs(fleet_cumulative - n_plants * cumulative_emissions_gt) < 1e-9
```

The core identity is: cumulative committed emissions = capacity × capacity_factor × hours_per_year × emission_intensity × lifetime, summed over all units [s:006][s:023].

## 6. Verification & Where It Breaks
The authors validated their estimates through sensitivity analysis: total committed emissions range from ~200 Gt CO₂ (lifetimes cut to 20 years, capacity factors to 20%) to ~1500 Gt CO₂ (lifetimes extended to 60 years, capacity factors to 80%), with the central estimate of 658 Gt CO₂ sitting between these bounds [s:012][s:003]. The least-supported assumptions concern residential, commercial, and other energy infrastructure (~10% of total emissions), where no unit-level data exists; varying lifetimes from 20 to 60 years changes total committed emissions by only −7% to +9%, which is small relative to carbon budget uncertainties [s:033]. The study's scenario assumes no new infrastructure is ever built and existing infrastructure simply "ages out"—this is not a realistic forecast but an accounting exercise to isolate infrastructural lock-in [s:018]. Carbon budget comparisons are sensitive to climate sensitivity, non-CO₂ forcing assumptions, and whether budgets are "threshold avoidance" or "stabilization" types; the authors use SR1.5 stabilization budgets at 50–66% probability with no overshoot [s:039][s:041][s:042]. The approach also excludes upstream emissions from fuel extraction and processing, which would increase total committed emissions further [s:013].
