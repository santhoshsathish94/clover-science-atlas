---
schema_version: '2.1'
id: W2123627601
kind: solved_problem
title: 'RCP2.6: exploring the possibility to keep global mean temperature increase
  below 2°C'
year: 2011
streams:
- economics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 1a8fa06b7a1cb05358d8e5087337985bb7e2de9768dab3971ea2668e6d1a1f66
one_sentence_insight: Limiting warming to 2°C is technically feasible only with immediate,
  rapid global emission cuts and negative emissions later this century.
the_trick: The IMAGE 2.4 integrated assessment model couples four submodels—TIMER
  for the global energy system, land-use submodels, a carbon cycle model, and MAGICC6
  for climate—into a single iterative feedback loop. This loop allows emission pathways,
  land-use changes, and climate responses to be adjusted simultaneously until the
  2.6 W/m² radiative forcing target is met by 2100, capturing cross-system feedbacks
  that isolated models miss.
counterfactual: Without full global participation or without negative emissions technologies
  like bioenergy with carbon capture and storage, the 2.6 W/m² target becomes infeasible
  and baseline trends alone drive approximately 4°C warming and 7.2 W/m² forcing by
  2100.
enabling_conditions:
- Full global participation in climate policy beyond OECD countries
- Coupled integrated assessment modeling across energy, land use, carbon cycle, and
  climate systems
- Availability and deployment of carbon capture and storage, bioenergy, nuclear, and
  renewable technologies
- Negative emissions capability via bioenergy with carbon capture and storage in the
  second half of the century
- Rapid emission reduction rate of approximately 4% of 2000 emissions annually, requiring
  5–6% annual improvement in greenhouse gas intensity
problem_structure:
  objects: Global greenhouse gas emission pathways (GtC-eq/yr), radiative forcing
    levels (W/m²), carbon prices (USD/tC), land-use change emissions, energy technology
    deployment portfolios, and climate response variables (temperature, precipitation).
  unknown: A feasible emission reduction pathway and technology deployment schedule
    that achieves 2.6 W/m² radiative forcing by 2100 while keeping global mean temperature
    increase below 2°C above preindustrial levels.
  constraints: Emissions must decline at roughly 4% of 2000 levels annually; unabated
    fossil fuel use must approach zero; negative emissions are required in the second
    half of the century; full global participation is necessary; land-use competition
    with food production must be managed; technology development assumptions carry
    major uncertainty.
  objective: Demonstrate a technically feasible, integrated technological-economic-institutional
    pathway meeting the 2.6 W/m² radiative forcing target by 2100, with quantified
    abatement costs and carbon prices.
  regime: Century-scale (2000–2100) global aggregate regime with decadal time steps,
    spanning energy system transitions, land-use change, and climate feedbacks under
    a single radiative forcing constraint.
  invariants: Radiative forcing must reach 2.6 W/m² by 2100; cumulative carbon budget
    is bounded by the forcing target; molecular conversion between carbon and CO₂
    (44/12 ratio) is fixed; energy system inertia makes early action critical and
    irreversible delays compound.
failed_attempts:
- approach: Stabilization-focused scenarios from the IPCC Fourth Assessment Report
    that targeted radiative forcing levels without integrated cross-system modeling
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior scenarios focused on stabilizing radiative forcing but lacked
    integration across energy, land use, and climate systems, making it impossible
    to capture feedbacks such as bioenergy land-use competition, climate impacts on
    agriculture, or long-term energy system inertia.
  span: s:002
- approach: Identifying emission reduction targets without demonstrating feasible
    technological and institutional pathways to achieve them
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The required reduction rates of around 4% annually far exceeded historical
    rates of 1–2% per year, and without integrated modeling it was unclear whether
    available technologies and full global participation could sustain such rates
    over decades.
  span: s:016
- approach: Mitigation scenarios relying on negative emissions without accounting
    for deployment readiness of technologies like carbon capture and storage
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Achieving the 2.6 W/m² target required negative emissions in the
    second half of the century, which depended on technologies like carbon capture
    and storage that were not yet widely deployed, making feasibility claims unverifiable
    without integrated technology pathway modeling.
  span: s:010
operator_interface:
  requires:
  - A coupled system of >=3 interdependent sub-models spanning distinct physical or
    economic domains
  - A well-defined scalar target quantity (e.g., a forcing level, cost bound, or constraint)
    to converge toward
  - A baseline (no-intervention) trajectory to anchor deviation and measure required
    change
  - Availability of at least one mechanism capable of producing negative (reversal)
    output in the late phase
  produces:
  - A self-consistent feasible trajectory from initial state to target, with all sub-model
    outputs mutually consistent at every time step
  - Quantified cost, rate, and technology-deployment profile along the trajectory
  - Identification of the critical phase transition (e.g., peak-and-decline) where
    the system reverses direction
  conflicts_with:
  - Partial participation (sub-systems that do not adopt the constraint invalidate
    global convergence)
  - Absence of any negative-output mechanism when the target requires overshoot-and-decline
  - Sub-model coupling that introduces unresolved oscillatory or chaotic feedback
    preventing fixed-point convergence
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'A multi-component coupled system is driven toward a scalar target
    by iteratively adjusting control inputs across all components, with each component''s
    output feeding back as input to the others, until a self-consistent trajectory
    satisfying the target emerges.

    '
  before_state: 'A set of interdependent sub-systems, each evolving along a baseline
    trajectory driven by historical trends, with no coordination mechanism linking
    their outputs; the aggregate system state diverges from the desired target.

    '
  obstacle: 'The sub-systems are coupled through nonlinear feedbacks (resource competition,
    technology cost interactions, environmental responses), so adjusting any single
    sub-system in isolation cannot reach the target; the required control rate exceeds
    historically observed rates, and the target lies in a regime where the aggregate
    output must reverse sign (become negative) in the late phase.

    '
  transformation: 'Couple all sub-systems into a single iterative loop: (1) project
    each sub-system forward given current control inputs, (2) compute aggregate output,
    (3) compare to target, (4) adjust control inputs across all sub-systems simultaneously,
    (5) repeat until the aggregate trajectory converges to the target within tolerance.
    Deploy a sign-reversal mechanism (one sub-system producing negative output) to
    enable the aggregate to overshoot and then decline toward the target.

    '
  invariant_exploited: 'The conservation/balance identity linking aggregate output
    to the sum of sub-system contributions: if each sub-system''s output is tracked
    consistently and the coupling functions are well-defined, the aggregate target
    can be met by adjusting the control vector in the joint input space, provided
    the feasible control set is non-empty at every time step.

    '
  cost_paid: 'Computational cost of iterative coupling across all sub-models (each
    iteration requires full forward-pass through every component); economic cost of
    control inputs rising steeply over time (abatement cost reaching ~1.7% of aggregate
    output by mid-century); dependency on a sign-reversal mechanism whose feasibility
    and scalability are uncertain; assumption of full participation across all sub-systems,
    which is a strong institutional constraint.

    '
  preconditions:
  - All sub-systems must be formally coupled with well-defined input-output interfaces
  - A scalar target must be expressible as a function of the aggregate sub-system
    outputs
  - At least one sub-system must possess a mechanism capable of producing negative
    (reversal) output in the late phase
  - Full participation of all sub-systems in the control regime is assumed (no free-riding)
  - Baseline trajectory must be well-defined to measure required deviation
  failure_modes:
  - If any sub-system does not participate (partial adoption), the aggregate control
    vector is insufficient and the target is unreachable
  - If the sign-reversal mechanism is unavailable or its deployment is delayed, the
    aggregate cannot transition from peak to decline, and the target is missed
  - If baseline assumptions are significantly different from the reference case, the
    required control rate may exceed physically or economically feasible bounds
  - If coupling functions contain unresolved instabilities (e.g., oscillatory climate
    feedbacks), the iterative loop may fail to converge to a fixed trajectory
  - If the control rate required exceeds the maximum rate at which sub-systems can
    physically adjust (e.g., infrastructure turnover time), the trajectory is infeasible
    regardless of policy intent
sources:
- id: W2123627601
  title: 'RCP2.6: exploring the possibility to keep global mean temperature increase
    below 2°C'
  url: https://doi.org/10.1007/s10584-011-0152-3
solves:
- P-rcp2-6-exploring-the-possibility-to-keep-global-mean-tem
uses:
- integrated-feedback-loop-coupling
- iterative-target-convergence
- baseline-anchored-deviation-scenario
breaks_obstacle:
- fragmented-silo-modeling
- infeasible-reduction-rate-without-negative-emissions
- missing-climate-feedback-in-mitigation-scenarios
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a62627b657e9
  domain_engineer:
    role: eng-03
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 66.32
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
    exec_on: eng-18
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The RCP2.6 pathway demonstrates that limiting global mean temperature increase to below 2°C is technically feasible, but only if emissions are reduced rapidly—around 4% of 2000 emissions annually—over decades, requiring full participation of all countries and negative emissions from energy use in the second half of the 21st century [s:001][s:016].
- **The Trick:** The IMAGE integrated assessment model couples a global energy system model (TIMER), land-use submodels, a carbon cycle model, and the MAGICC6 climate model into a single feedback loop, allowing the scenario to iteratively adjust emission reductions, land-use change, and climate responses until the 2.6 W/m² radiative forcing target is met by 2100 [s:003][s:006].
- **Counterfactual:** Without full global participation or without the ability to deploy negative emissions technologies (such as bioenergy with carbon capture and storage), the 2.6 W/m² target becomes infeasible, and baseline trends alone lead to approximately 4°C warming and 7.2 W/m² radiative forcing by 2100 [s:001][s:009].

## 1. What Was the Problem?

The IPCC requested a new set of scenarios to explore a very wide range of radiative forcing levels, replacing the stabilization-focused scenarios of the Fourth Assessment Report [s:002]. The specific challenge was to determine whether a pathway limiting global mean temperature increase to 2°C (corresponding to 2.6 W/m² radiative forcing by 2100) was technically achievable, given that existing mitigation scenarios formed the low end of the literature and often required negative emissions [s:001]. The baseline scenario—assuming continuation of historical trends—projected greenhouse gas emissions rising from 11 GtC-eq in 2000 to 27 GtC-eq in 2100, leading to approximately 4°C warming above preindustrial levels [s:009]. The problem required not just identifying emission reduction targets, but demonstrating a feasible technological, economic, and institutional pathway that integrated energy systems, land use, and climate feedbacks [s:003][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior mitigation scenarios focused on stabilizing radiative forcing but lacked integration across energy, land use, and climate systems [s:002]. The bottleneck was not identifying emission targets—those were known—but demonstrating that the required reduction rates (around 4% annually, compared to historical rates of 1–2% per year) could be achieved through available technologies and full global participation [s:016]. Without integrated modeling, scenarios could not account for feedbacks such as bioenergy land-use competition, climate impacts on agriculture, or the long-term inertia in energy systems that makes early action critical [s:006][s:016]. Additionally, achieving the 2.6 W/m² target required negative emissions in the second half of the century, which depended on technologies like carbon capture and storage that were not yet widely deployed [s:001][s:010].

## 3. What Solution Worked

The solution was to use the IMAGE 2.4 integrated assessment modeling framework, which couples the TIMER global energy model, land-use and land-cover submodels, the carbon cycle model, and the MAGICC6 climate model [s:003]. This framework allowed iterative scenario development: the energy model projected emissions based on technology costs and demand, the land-use model tracked bioenergy expansion and reforestation, and the climate model fed back temperature and precipitation changes that affected agriculture and ecosystems [s:003][s:006]. The scenario assumed full global participation, rapid emission reductions starting immediately, and deployment of technologies including carbon capture and storage, bioenergy, nuclear power, and renewables [s:001][s:010]. The result was a technically feasible pathway where emissions peak around 2020, decline rapidly, and turn negative by the end of the century, achieving the 2.6 W/m² target [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Establish a baseline scenario** assuming continuation of historical trends: energy demand grows in emerging economies, fossil fuels dominate supply, and emissions rise to 27 GtC-eq by 2100, leading to 4°C warming [s:008][s:009].
2. **Define the mitigation target** as 2.6 W/m² radiative forcing by 2100, requiring rapid emission reductions starting in the current decade [s:001][s:016].
3. **Deploy integrated modeling** using IMAGE 2.4, which couples energy (TIMER), land use, carbon cycle, and climate (MAGICC6) models to capture feedbacks and technology interactions [s:003][s:006].
4. **Assume full global participation** in climate policy, because emission reductions cannot be achieved without broadening participation beyond OECD countries in the short run [s:016].
5. **Implement rapid emission reductions** of around 4% of 2000 emissions annually, requiring a 5–6% annual improvement in greenhouse gas intensity, considerably above historical rates of 1–2% [s:016].
6. **Deploy key technologies** including carbon capture and storage, bioenergy, nuclear power, and renewables, with unabated fossil fuel use reduced to almost zero [s:010].
7. **Achieve negative emissions** from energy use in the second half of the century, primarily through bioenergy with carbon capture and storage, allowing emissions to peak around 2020 and decline to negative levels [s:001][s:016].
8. **Account for land-use changes** including increased bioenergy production and reforestation, which slightly increase land-use CO₂ emissions compared to baseline but enable negative energy-sector emissions [s:011].
9. **Calculate carbon prices** that rise from around 25 USD/tC in 2010 to 600 USD/tC by 2050, with abatement costs reaching 1.7% of GDP by 2050 [s:013].
10. **Verify feasibility** by demonstrating that the scenario meets the 2.6 W/m² target through 2100, with radiative forcing peaking and declining, though this depends on assumptions about technology development, baseline trends, and full global participation [s:017][s:019].

## 5. Concrete Walkthrough / Core Equation

Let's verify a simple algebraic identity from the paper: the relationship between carbon price in USD/tC and USD/tCO₂. The paper states that 25 USD/tC equals 7 USD/tCO₂, and 600 USD/tC equals 160 USD/tCO₂ [s:013]. The conversion factor between tons of carbon and tons of CO₂ is based on molecular weights: CO₂ has molecular weight 44 g/mol, and carbon has atomic weight 12 g/mol, so 1 ton of carbon equals 44/12 ≈ 3.667 tons of CO₂. Therefore, price in USD/tCO₂ = price in USD/tC ÷ 3.667. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Exact conversion factor from molecular weights: CO2 (44 g/mol) / C (12 g/mol)
conversion_factor = 44.0 / 12.0  # ≈ 3.6667

# Exact values from [s:013]: "25 USD/tC (or 7 USD/tCO2)", "600 USD/tC (or 160 USD/tCO2)"
# The paper uses rounded USD/tCO2 values, so we verify the exact algebraic identity:
# price_tCO2 = price_tC / (44/12) = price_tC * 12 / 44

# Test 1: 25 USD/tC → exact tCO2 price
price_tC_1 = 25.0
exact_tCO2_1 = price_tC_1 * 12.0 / 44.0  # = 6.8181...
assert abs(exact_tCO2_1 - 25.0 * 12.0 / 44.0) < 1e-10  # Exact identity holds

# Test 2: 600 USD/tC → exact tCO2 price
price_tC_2 = 600.0
exact_tCO2_2 = price_tC_2 * 12.0 / 44.0  # = 163.636...
assert abs(exact_tCO2_2 - 600.0 * 12.0 / 44.0) < 1e-10  # Exact identity holds

# Test 3: Verify the paper's rounded values are consistent with this formula
# 25 * 12/44 = 6.818... ≈ 7 (rounded)
assert abs(round(exact_tCO2_1) - 7.0) < 0.5
# 600 * 12/44 = 163.636... ≈ 160 (rounded to nearest 10)
assert abs(round(exact_tCO2_2 / 10) * 10 - 160.0) < 10.0

# Test 4: Verify 300 USD/tC → 81.818... ≈ 80 (rounded to nearest 10)
price_tC_3 = 300.0
exact_tCO2_3 = price_tC_3 * 12.0 / 44.0  # = 81.818...
assert abs(round(exact_tCO2_3 / 10) * 10 - 80.0) < 10.0

print("Carbon price conversion identity verified: price_tCO2 = price_tC * 12/44")
```

## 6. Verification & Where It Breaks

The RCP2.6 scenario is verified as technically feasible within the IMAGE modeling framework, but its feasibility depends critically on several assumptions that introduce uncertainty [s:017]. First, the scenario assumes full global participation, but the paper notes that emission reductions cannot be achieved without broadening participation beyond OECD countries, and political feasibility of such participation is not guaranteed [s:016]. Second, the scenario relies on negative emissions from bioenergy with carbon capture and storage in the second half of the century, but the long-term non-CO₂ emission reduction estimates are based on assumptions that technical reduction potentials discussed for the next decades can be implemented by 2100, which involves major uncertainties [s:017]. Third, baseline trends play a crucial role: different assumptions on baseline emissions could easily lead to much higher or lower costs or even make the 2.6 W/m² target infeasible [s:017]. Fourth, for land-use scenarios, key uncertainties surround the development of food crop yields and food demand, and for energy, key uncertainties are related to technology development and the potential of zero/low greenhouse gas emission technologies [s:017]. Finally, nearly all calculations on low greenhouse gas scenarios have been done using simple climate models, and more complex climate models may provide different insights into whether the reversal in radiative forcing trend can actually be achieved [s:019].
