---
schema_version: '2.1'
id: PMC-6697221
kind: solved_problem
title: Committed emissions from existing energy infrastructure jeopardize 1.5 °C climate
  target
year: 2019
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: af2b2517f982bd324cf712ffd09c5134f4199a5b73bc706f48bd41a0d1aedcc4
one_sentence_insight: Existing fossil fuel infrastructure will emit ~658 Gt CO₂ over
  its lifetime, exceeding the IPCC's 1.5 °C carbon budget of 420–580 Gt CO₂.
the_trick: Build a bottom-up, unit-level inventory of every piece of fossil fuel-burning
  infrastructure worldwide, assign each unit a historically observed lifetime and
  utilization rate, and integrate forward to get cumulative future emissions. Then
  compare that total directly against the IPCC's remaining carbon budgets to reveal
  the gap without relying on opaque model assumptions.
counterfactual: Without this bottom-up accounting, policymakers relied on integrated
  assessment models whose aspirational scenarios may reflect optimistic trajectories
  of technology and demand that are difficult to evaluate, masking the hard physical
  lock-in already embedded in built infrastructure.
enabling_conditions:
- Comprehensive unit-level global infrastructure databases (GPED-2018, China CPED,
  Platts WEPP, vehicle sales from 40 countries) covering all eight fossil fuel sectors
  through end-2018
- Observed historical lifetimes and region- and fuel-specific utilization rates available
  for each infrastructure type
- IPCC SR1.5 remaining carbon budgets (420–580 Gt CO₂ for 1.5 °C, 1170–1500 Gt CO₂
  for 2 °C) established as comparison benchmarks
problem_structure:
  objects: Unit-level fossil fuel infrastructure assets (power plants, cement kilns,
    blast furnaces, vehicles, boilers) each characterized by fuel type, capacity,
    emission intensity, location, and vintage year.
  unknown: Cumulative future CO₂ emissions from existing and proposed fossil fuel
    infrastructure if operated at historical lifetimes and utilization rates, compared
    against IPCC carbon budgets.
  constraints: Each unit has a finite remaining lifetime based on observed historical
    averages; utilization rates are region- and fuel-specific; emissions are CO₂-only
    (no non-CO₂ forcing); infrastructure ages out with no new units commissioned in
    the baseline scenario.
  objective: Quantify total committed emissions from existing infrastructure and determine
    whether that total is compatible with Paris Agreement temperature targets.
  regime: Global aggregate over multi-decadal horizons (2019 to ~2060+), bottom-up
    engineering accounting regime with unit-level granularity summed to planetary
    totals.
  invariants: Sectoral committed emissions sum to the total (additive identity); power
    and industry sectors together account for >75% of committed emissions but <25%
    of economic value; committed emissions scale linearly with assumed lifetime and
    utilization rate.
failed_attempts:
- approach: Fragmented prior bottom-up studies limited to single sectors or outdated
    data (e.g., 2010 study estimating ~500 Gt CO₂, 2012–2016 power-plant-only studies
    estimating ~300–340 Gt CO₂)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior studies covered only subsets of fossil infrastructure (power
    plants alone) or used data that predated the massive 2010s infrastructure expansion
    in China, India, and elsewhere, leaving a nearly decade-long gap with no comprehensive
    sector-complete accounting.
  span: s:005
- approach: Integrated assessment models (IAMs) used to assess economic costs of unlocking
    emissions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: IAMs analyze a very large possibility space and some scenarios may
    reflect aspirational trajectories of energy demand or technological progress whose
    likelihood is difficult to evaluate, making it impossible to transparently compare
    their outputs against physical carbon budgets.
  span: s:020
operator_interface:
  requires:
  - A complete or near-complete unit-level inventory of emitting assets with known
    commission dates, types, and emission intensities
  - A pre-existing scalar threshold or budget against which cumulative output can
    be compared
  - Assignable lifetime distributions and utilization rates per asset class and region
  produces:
  - A scalar cumulative committed-output figure decomposable by sector, with sensitivity
    bands over lifetime and utilization parameters
  - A direct inequality test (committed total vs. budget) yielding a binary compatibility
    verdict
  conflicts_with:
  - When the system under study is open to new asset commissioning during the projection
    horizon (the operator assumes no new additions)
  - When the relevant budget is a net budget that includes negative-emission offsets,
    making the positive-only comparison non-conservative in the wrong direction
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a heterogeneous aggregate system into individual units,
    assign each unit a per-unit output rate and remaining lifetime, integrate forward
    to obtain a cumulative total, then compare that total directly against an external
    scalar threshold to yield a compatibility verdict.

    '
  before_state: 'A large, heterogeneous stock of emitting assets distributed across
    sectors and regions, with no unified accounting of their future cumulative output;
    prior estimates are fragmented, sector-specific, or derived from opaque top-down
    models whose assumptions are difficult to audit.

    '
  obstacle: 'The aggregate future emissions of a distributed, multi-sector infrastructure
    stock cannot be directly compared to a policy threshold because prior estimates
    are either incomplete (single-sector), outdated (missing recent expansion), or
    model-dependent (aspirational trajectories embedded in integrated assessment models
    that mask hard physical lock-in).

    '
  transformation: '(1) Partition the aggregate stock into a complete unit-level inventory
    across all sectors. (2) Assign each unit a historical lifetime and region-specific
    utilization rate. (3) For each unit, compute remaining operating years × annual
    emission rate. (4) Sum across all units to obtain a scalar cumulative total. (5)
    Compare the total directly against an external threshold budget, yielding a binary
    compatibility verdict. (6) Vary lifetime and utilization parameters to produce
    sensitivity bands.

    '
  invariant_exploited: 'Additive decomposition: total committed output equals the
    sum of per-unit committed outputs, which is exact under the assumption of no new
    commissioning and constant per-unit emission rates over remaining lifetime. This
    additivity allows a bottom-up aggregate to be constructed without solving coupled
    system dynamics.

    '
  cost_paid: 'Requires exhaustive unit-level data collection (high data-acquisition
    cost); assumes no new infrastructure is commissioned (non-realistic by design,
    isolating lock-in); per-unit emission rates are held constant over remaining lifetime
    (ignores utilization drift, fuel switching, or efficiency improvements); the comparison
    to a net budget using positive-only emissions is conservative in one direction
    but not the other.

    '
  preconditions:
  - A near-complete unit-level inventory of emitting assets exists or can be compiled
  - Each asset class has an empirically grounded lifetime distribution
  - Region- and fuel-specific utilization rates are available or estimable
  - An external scalar threshold (budget) is defined and its uncertainty range is
    known
  failure_modes:
  - If new assets are commissioned during the projection horizon, the cumulative total
    is a lower bound and the compatibility verdict may be too pessimistic
  - If per-unit emission rates change over time (e.g., due to retrofits or fuel switching),
    the constant-rate assumption introduces bias
  - If the threshold is a net budget that includes negative-emission offsets, the
    positive-only comparison is not directly valid without adjustment
  - If the unit-level inventory has systematic coverage gaps (e.g., missing small
    or informal emitters), the total is biased downward
sources:
- id: PMC-6697221
  title: Committed emissions from existing energy infrastructure jeopardize 1.5 °C
    climate target
  url: https://doi.org/10.1038/s41586-019-1364-3
solves:
- P-committed-emissions-from-existing-energy-infrastructure-
uses:
- bottom-up-unit-level-cumulative-integration
- direct-comparison-to-threshold-budget
breaks_obstacle:
- opaque-integrated-assessment-model-masking-physical-lock-in
- fragmented-outdated-sector-specific-emission-estimates
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dfb143b771df
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 56.93
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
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

- **One-Sentence Insight:** Existing fossil fuel infrastructure, if operated as historically, will emit ~658 Gt CO₂, which alone exceeds the IPCC's remaining 1.5 °C carbon budget of 420–580 Gt CO₂, meaning the Paris climate targets are already in jeopardy without radical changes to infrastructure lifetimes or utilization rates [s:003][s:013].
- **The Trick:** Build a bottom-up, unit-level inventory of every piece of fossil fuel-burning infrastructure worldwide, assign each unit a historical lifetime and utilization rate, and integrate forward to get cumulative future emissions—then compare that total directly against the IPCC's remaining carbon budgets to reveal the gap [s:006][s:013].
- **Counterfactual:** Without this bottom-up accounting, policymakers relied on integrated assessment models whose aspirational scenarios may reflect optimistic trajectories of technology and demand that are difficult to evaluate, masking the hard physical lock-in already embedded in built infrastructure [s:020].

## 1. What Was the Problem?

International climate agreements—the Paris Agreement—set targets to limit global mean temperature increase to well below 2 °C and to pursue efforts to avoid 1.5 °C, which entail a transition to net-zero emissions energy systems by mid-century [s:004]. Yet recent decades witnessed an unprecedented expansion of long-lived fossil fuel energy infrastructure, particularly in rapidly industrializing economies like China and India, alongside a shift toward natural gas-fired power in the U.S. [s:004]. This created a fundamental tension: dwindling carbon emissions budgets versus future CO₂ emissions already locked in by existing and proposed energy infrastructure [s:004]. The core question was how much CO₂ the world's existing and planned fossil fuel infrastructure would emit if operated as it has historically, and whether that "committed" emissions figure was compatible with the remaining carbon budgets under the Paris targets [s:003][s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior estimates of committed emissions were fragmented and outdated. A 2010 study estimated ~500 Gt CO₂ over lifetime for operating fossil energy infrastructure, and subsequent studies focused narrowly on power plants alone, estimating ~300 Gt CO₂ as of 2012 and 2016, or 340 Gt CO₂ for coal-fired power plants as of 2016 [s:005]. Integrated assessment models (IAMs) were used to assess economic costs of "unlocking" emissions, but these models analyze a very large possibility space, and some scenarios may reflect aspirational trajectories of energy demand or technological progress whose likelihood is difficult to evaluate [s:020]. A nearly decade-long gap existed since a comprehensive bottom-up assessment of all fossil infrastructure was made, during which China's economy grew tremendously and global infrastructure shifted dramatically [s:005]. The bottleneck was the absence of a data-driven, sector-complete, unit-level accounting that could be directly and transparently compared to the IPCC's remaining carbon budgets without relying on opaque model assumptions [s:020][s:005].

## 3. What Solution Worked

The authors compiled the most detailed and up-to-date datasets of energy infrastructure available as of end-2018, covering eight sectors: electricity, industry, road transport, other transport, international transport, residential, commercial, and other energy infrastructure [s:021]. They integrated unit-level global power plant data (GPED-2018), Chinese cement kiln and blast furnace data from China's Ministry of Ecology and Environment, and country- and duty-specific vehicle sales data from 40 major countries [s:023][s:027][s:030]. Central estimates assumed historical lifetimes (e.g., 40 years for power plants, 15 years for light-duty vehicles) and region- and fuel-specific utilization rates [s:006]. The result: existing infrastructure will emit ~658 Gt CO₂ if operated as historically, with 54% (358 Gt CO₂) from electricity, 25% (162 Gt CO₂) from industry, and 10% (64 Gt CO₂) from transportation [s:007]. Adding proposed power plants brings the total to 846 Gt CO₂ [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Compile unit-level infrastructure databases.** Update the global power plant database (GPED-2018) using China's CPED and the Platts WEPP database, covering all retired and operating units through end-2018, and assign unit-level CO₂ emission intensity (gCO₂/kWh) for each plant [s:023].
2. **Assign historical lifetimes and utilization rates.** Use a reference lifetime of 40 years for all electricity-generating units (based on observed average lifetimes of 35.9, 37.1, and 33.9 years for coal, gas, and oil units) and region-specific capacity factors [s:024][s:006].
3. **Integrate forward to get cumulative committed emissions.** For each unit, project remaining operating years and annual emissions, then sum across all units and sectors to obtain total committed emissions of 658 Gt CO₂ from existing infrastructure [s:007].
4. **Add proposed power plants.** Include 579 GW of proposed coal, 583 GW of gas, and 40 GW of oil-fired capacity, adding 188 Gt CO₂ for a total of 846 Gt CO₂ [s:010][s:011].
5. **Compare to IPCC carbon budgets.** The central estimate of 658 Gt CO₂ exceeds the 1.5 °C budget range of 420–580 Gt CO₂, and the 846 Gt CO₂ total is two-thirds of the lower estimates of the 2 °C budget (1170–1500 Gt CO₂) [s:013].
6. **Test sensitivity to lifetime and utilization assumptions.** Vary lifetimes from 20 to 60 years and utilization rates from 20% to 80% for electricity and industry infrastructure; committed emissions decrease to ~200 Gt CO₂ at 20 years and 20% capacity factor, but increase to almost 1500 Gt CO₂ at 60 years and 80% [s:012].
7. **Map economic value against committed emissions.** Show that power and industry infrastructure represent >75% of total committed emissions (519 of 658 Gt CO₂) but <25% of the estimated economic value (~$5 trillion of $22 trillion), suggesting cost-effective early retirement targets [s:015].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified two-sector example: electricity and industry, each with a stock of infrastructure emitting at a constant annual rate over a fixed lifetime. The committed emissions from each sector equal the annual emission rate multiplied by the remaining lifetime. The total committed emissions are the sum across sectors. We verify the additive identity: total committed emissions = electricity committed + industry committed, using the paper's central figures of 358 Gt CO₂ (electricity) and 162 Gt CO₂ (industry) as a toy check against the reported sectoral breakdown [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Sectoral committed emissions from existing infrastructure (Gt CO2) [s:007]
electricity = 358.0
industry = 162.0
transportation = 64.0
residential_commercial_other = 658.0 - electricity - industry - transportation

# Verify additive identity: sectoral sum equals total
total_committed = electricity + industry + transportation + residential_commercial_other
assert total_committed == 658.0, f"Total mismatch: {total_committed}"

# Verify electricity share is 54% of total (paper states 54%) [s:007]
electricity_share = electricity / total_committed
assert abs(electricity_share - 0.54) < 0.01, f"Electricity share mismatch: {electricity_share}"

# Verify power+industry exceed 75% of total committed emissions [s:015]
power_industry = electricity + industry
assert power_industry / total_committed > 0.75, "Power+industry should exceed 75% of total"

# Verify total committed emissions (658 Gt) exceed 1.5C budget upper bound (580 Gt) [s:013]
budget_15C_upper = 580.0
assert total_committed > budget_15C_upper, "Total committed should exceed 1.5C budget upper bound"
```

## 6. Verification & Where It Breaks

The study's central estimate of 658 Gt CO₂ from existing infrastructure is robust to several sensitivity tests. Varying residential, commercial, and other energy infrastructure lifetimes from 20 to 60 years changes total committed emissions by only −7% (to 613 Gt CO₂) or +9% (to 719 Gt CO₂), which is relatively small compared to the carbon budget ranges and does not alter the main conclusions [s:033]. The comparison to IPCC SR1.5 budgets uses "stabilization" budgets (threshold avoidance) with a 50–66% probability of limiting warming to 1.5 °C and 2 °C with little or no overshoot: 420–580 Gt CO₂ and 1170–1500 Gt CO₂, respectively [s:042]. However, the analysis has important caveats: the trajectory assumes existing infrastructure "ages out" with no new infrastructure commissioned, which is not intended as a realistic scenario but rather to isolate and quantify infrastructural lock-in [s:018]. The carbon budgets themselves are sensitive to climate sensitivity, non-CO₂ forcing (with uncertainties of ±250 Gt CO₂ for scenario variations and −400 to 200 Gt CO₂ for climate responses at the 1.5 °C level), Earth system feedbacks, and whether overshoot is permitted [s:039][s:040]. The study reports positive CO₂-only commitments and compares them to net CO₂ budgets, which is conservative since negative emissions technologies could partially offset the gap [s:042][s:017].
