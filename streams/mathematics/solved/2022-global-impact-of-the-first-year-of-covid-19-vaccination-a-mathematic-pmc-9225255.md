---
schema_version: '2.1'
id: PMC-9225255
kind: solved_problem
title: 'Global impact of the first year of COVID-19 vaccination: a mathematical modelling study'
year: 2022
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: f98053ac2d4159623a07cb0253254cb701ec2b0cd61c8b7884e4ce52f13b34b8
one_sentence_insight: Fitting an age-structured SEIRS model to both reported and excess mortality across
  185 countries, then subtracting a no-vaccination counterfactual, reveals 19.8 million deaths averted
  in the first vaccination year.
the_trick: The authors re-simulate each country's epidemic along the same inferred time-varying transmission
  trajectory R_t but with zero vaccine supply, so the entire gap between observed and counterfactual mortality
  is attributable to vaccination. A third scenario—vaccines delivered but no transmission reduction—further
  decomposes the total into direct protection (79%) and indirect herd-level protection. One hundred posterior
  draws per country yield 95% credible intervals on every estimate.
counterfactual: Without the counterfactual subtraction, there is no way to isolate the vaccination effect
  from the concurrent background of non-pharmaceutical interventions, variant dynamics, and seasonal forcing
  that all shaped the observed death curve simultaneously. The single R_t trajectory acts as the control
  variable; removing it would confound every intervention's contribution.
enabling_conditions:
- All-cause excess mortality estimates available for countries with incomplete vital registration, providing
  a fitting target where reported deaths alone are a severe lower bound.
- Country-level demography, age-based mixing patterns, and health-care capacity parameters assembled for
  185 countries, enabling a unified age-structured SEIRS model.
- Descending-age-order vaccine roll-out data and inferred per-vaccine efficacy parameters, including delta
  variant immune escape, available from Our World in Data and WHO dashboards.
problem_structure:
  objects: Age-structured SEIRS compartmental model per country, with time-varying effective reproduction
    number R_t, country-specific demography vectors, age-based mixing matrices, health-care capacity constraints,
    and vaccine roll-out schedules parameterised by dose, age priority, and variant immune escape.
  unknown: Per-country and global deaths averted (counterfactual minus observed), decomposed into direct
    and indirect protection, with 95% credible intervals from posterior draws.
  constraints: A single R_t trajectory per country implicitly absorbs all non-pharmaceutical interventions,
    so the counterfactual holds interventions constant. Excess mortality estimates carry wide uncertainty
    in low-income countries. China is excluded entirely. The analysis endpoint is fixed at Dec 8, 2021.
  objective: Quantify total and per-country deaths averted by vaccination in the first year, separating
    direct from indirect effects, and project additional savings under COVAX (20%) and WHO (40%) coverage
    targets.
  regime: Global scale across 185 countries over a 12-month window (Dec 2020–Dec 2021), spanning heterogeneous
    health-system capacities, vaccine access gradients, and variant turnover (alpha to delta).
  invariants: The closure identity observed_deaths + deaths_averted = counterfactual_deaths holds per
    country and in aggregate. The R_t trajectory is shared between observed and counterfactual simulations,
    making the subtraction the sole source of attribution.
failed_attempts:
- approach: Single-region or sub-national studies (Italy, California, Stockholm) estimating vaccination
    impact
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: All eight prior studies were confined to single regions or sub-national units, making
    any extrapolation to global scale unreliable given heterogeneous vaccine access, staggered two-dose
    regimens, prioritisation of high-risk groups, and variant emergence.
  span: s:007
- approach: WHO European Region study quantifying only direct protection
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The WHO European Region study quantified only direct protection of vaccinated individuals
    and ignored indirect transmission-blocking effects entirely, leaving the herd-immunity contribution
    unmeasured.
  span: s:007
- approach: Fitting models to officially reported deaths only
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: No prior study used excess mortality as a fitting target, leaving countries with weak
    vital-registration systems—where 40% of global deaths in 2020 were unregistered—completely unquantifiable.
  span: s:008
operator_interface:
  requires:
  - A fitted dynamic model with inferred time-varying transmission trajectory per unit
  - Observed outcome time series (or model-based proxy) for each unit
  - Intervention delivery schedule (dose rates, coverage, timing) per unit
  - Posterior draws from model fitting to propagate uncertainty into counterfactuals
  produces:
  - Per-unit and aggregate attributable outcome difference (counterfactual minus observed)
  - Decomposition into direct vs indirect intervention effect via a third scenario
  - Credible intervals on averted outcomes from posterior ensemble spread
  - Scalable equity-target scenarios by constant-factor roll-out rescaling
  conflicts_with:
  - When interventions co-vary with the inferred transmission trajectory (confounded counterfactual)
  - When outcome registration is so poor that even model-based proxies carry unquantifiable bias
  - When the intervention changes the transmission trajectory itself (e.g., behavioral relaxation post-intervention),
    violating the constant-R_t counterfactual assumption
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: counterfactual_trajectory_subtraction
  abstract_form: 'Fit a structured dynamic model to observed outcomes across heterogeneous units, then
    re-simulate each unit along the same inferred latent trajectory with the intervention removed, attributing
    the entire gap between counterfactual and observed outcomes to the intervention.

    '
  before_state: 'A population of heterogeneous units, each with observed outcome time series, an inferred
    time-varying latent transmission/forcing trajectory, and a known intervention delivery schedule; no
    global aggregate attributable-effect measure exists.

    '
  obstacle: 'Prior estimates were confined to single units and could not extrapolate; unregistered outcomes
    made some units invisible; no study jointly captured direct and indirect intervention effects at scale;
    heterogeneous intervention schedules and variant dynamics precluded simple cross-unit pooling.

    '
  transformation: '(1) Fit a structured dynamic model per unit to observed outcomes, yielding posterior
    distributions over the latent trajectory and intervention efficacy. (2) For each unit, draw from the
    posterior and re-simulate with zero intervention, holding the latent trajectory fixed. (3) Subtract
    observed from counterfactual to obtain per-unit attributable outcomes. (4) Introduce a third scenario
    (intervention delivered but no transmission reduction) to decompose direct vs indirect effects. (5)
    Sum across units for global aggregate.

    '
  invariant_exploited: 'Additive decomposition identity: observed + averted = counterfactual. The latent
    trajectory (inferred R_t) is held invariant across scenarios, so the entire difference is attributable
    to the intervention channel being toggled.

    '
  cost_paid: 'Full dynamic model must be fitted per unit (185 fits); 100 posterior draws per unit per
    scenario multiply simulation cost by 300; the constant-R_t counterfactual assumption conflates intervention
    effects with any post-intervention behavioral or policy changes; excess-mortality proxies in data-poor
    units carry wide uncertainty that propagates into averted-outcome estimates.

    '
  preconditions:
  - A dynamic model flexible enough to capture unit-level demography, mixing, and intervention dynamics
  - Observed outcome data (direct or proxy) available for every unit
  - Intervention delivery schedule known or inferable per unit
  - The latent trajectory is not itself altered by the intervention (no feedback from intervention to
    trajectory)
  failure_modes:
  - If the intervention changes the latent trajectory (e.g., post-vaccination behavioral relaxation),
    the counterfactual is confounded and attribution is biased
  - If outcome data are systematically missing in a subset of units, global aggregates are incomplete
    and biased
  - If the model structure is misspecified (e.g., wrong age-mixing or variant dynamics), posterior draws
    inherit structural bias that propagates into counterfactuals
  - When the counterfactual epidemic reaches herd immunity, higher immune escape paradoxically increases
    estimated averted outcomes, creating a non-monotone sensitivity
sources:
- id: PMC-9225255
  title: 'Global impact of the first year of COVID-19 vaccination: a mathematical modelling study'
  url: https://doi.org/10.1016/s1473-3099(22)00320-6
solves:
- P-global-impact-of-the-first-year-of-covid-19-vaccination-
uses:
- counterfactual-subtraction-attributable-fraction
- posterior-draw-scenario-simulation
breaks_obstacle:
- single-region-extrapolation-failure
- unregistered-outcome-blindness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b71bdd8d6d5d
  domain_engineer:
    role: eng-00
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 53.74
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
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
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Fitting a single age-structured SEIRS transmission model to both reported deaths and all-cause excess mortality across 185 countries, then subtracting a no-vaccination counterfactual, reveals that 19·8 million (95% Crl 19·1–20·4) deaths were averted, representing a global reduction of 63% in total deaths (19·8 million of 31·4 million) during the first year of vaccination [s:003][s:028].
- **The Trick:** The counterfactual is constructed by re-simulating each country's epidemic along the same inferred time-varying transmission trajectory $R_t$ but with zero vaccine supply, so the entire gap between observed and counterfactual mortality is attributable to vaccination—direct and indirect protection combined [s:018].
- **Counterfactual:** Three scenarios are simulated per country from 100 posterior draws of $R_t$ and vaccine efficacy: (1) no vaccines ever, (2) vaccines delivered but no transmission reduction, and (3) observed reality—yielding credible intervals on deaths averted [s:018].

## 1. What Was the Problem?

The first vaccine was administered on Dec 8, 2020, yet more than 3·5 million reported deaths had occurred globally since that date [s:005]. Global coverage reached only 55·9% with at least one dose and 45·5% fully vaccinated, leaving COVAX (20%) and WHO (40%) targets unmet in many countries [s:005][s:010]. The core question was how many lives vaccination actually saved worldwide, accounting for both direct protection of the vaccinated and indirect reduction of transmission for everyone [s:012]. Prior studies covered only specific regions—Italy, California, Stockholm, the WHO European Region—and none quantified indirect effects or operated at global scale [s:007]. A further complication: WHO estimated that 40% of global deaths that occurred in 2020 were unregistered, making reported death counts a severe lower bound [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Eight published studies had attempted to estimate vaccination impact, but all were confined to single regions or sub-national units [s:007]. The WHO European Region study quantified only direct protection and ignored indirect transmission-blocking effects [s:007]. No study used excess mortality as a fitting target, leaving countries with weak vital-registration systems unquantifiable [s:008][s:011]. Heterogeneous vaccine access, staggered two-dose regimens, prioritisation of high-risk groups, and variant emergence (notably delta) made any single-region extrapolation unreliable [s:006]. Without a unified model that simultaneously captured demography, age-structured mixing, health-care capacity, and variant dynamics across 185 countries, no global counterfactual could be constructed [s:013].

## 3. What Solution Worked

The authors built a population-based, age-structured SEIRS model incorporating country-level demography, age-based mixing patterns, and health-care capacity, then fit it to both officially reported deaths and all-cause excess mortality (using model-based estimates where registration was incomplete) [s:013][s:016]. The fit yielded a time-varying effective reproduction number $R_t$ per country, implicitly absorbing all non-pharmaceutical interventions [s:013]. Vaccine roll-out was modelled as descending-age-order distribution with inferred efficacy by vaccine type, and delta variant immune escape was explicitly included [s:014]. Deaths averted were computed as the difference between the counterfactual (no-vaccine) simulation and the observed fit, using 100 posterior draws to produce 95% credible intervals [s:018]. COVAX and WHO target scenarios were explored by scaling each country's roll-out by a constant factor to reach the target coverage by Dec 8, 2021 [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data assembly:** Vaccination rates (first and second doses) were sourced from Our World in Data and the WHO dashboard; mortality data came from official reports and excess-mortality estimates [s:014][s:016].
2. **Model fitting:** The SEIRS model was fit to reported deaths and excess mortality separately across 185 countries, producing posterior distributions of $R_t$ and vaccine efficacy [s:013].
3. **Counterfactual construction:** For each country, 100 draws from the posterior were used to simulate a world with no vaccines, following the same $R_t$ trajectory, isolating the vaccination effect [s:018].
4. **Decomposition into direct vs. indirect:** A third scenario (vaccines delivered but no transmission reduction) separated direct protection—79% (15·5 million of 19·8 million) of deaths averted—from indirect protection [s:030].
5. **Equity scenarios:** Vaccine roll-out was scaled by a constant factor per country to test what COVAX (20%) and WHO (40%) targets would have saved—an additional 156,900 (95% CrI 147,800–165,400) and 599,300 (95% CrI 577,700–622,400) deaths respectively [s:019][s:036].
6. **Sensitivity checks:** Varying delta variant immune escape and age–IFR relationships confirmed robustness; estimates were unchanged when the delta wave did not breach health-care capacity [s:040].

## 5. Concrete Walkthrough / Core Equation

The core identity is a simple subtraction: deaths averted = counterfactual deaths − observed deaths. We verify this with a tiny deterministic example using fixed arrays [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy: 3 countries, fixed counterfactual and observed deaths (in thousands)
counterfactual_deaths = np.array([500.0, 300.0, 100.0])   # no-vaccine scenario
observed_deaths       = np.array([200.0, 150.0,  80.0])   # with vaccination

# Core identity: deaths averted = counterfactual - observed
deaths_averted = counterfactual_deaths - observed_deaths
assert np.allclose(deaths_averted, [300.0, 150.0, 20.0]), "Subtraction identity failed"

# Fraction averted = deaths_averted / counterfactual_deaths
fraction_averted = deaths_averted / counterfactual_deaths
assert np.allclose(fraction_averted, [0.6, 0.5, 0.2]), "Fraction identity failed"

# Global total averted equals sum of per-country averted
global_averted = deaths_averted.sum()
assert global_averted == 470.0, "Global sum identity failed"

# Verify: observed + averted == counterfactual (closure)
assert np.allclose(observed_deaths + deaths_averted, counterfactual_deaths), "Closure failed"
```

The paper's global figures satisfy the same identity: 19·8 million (95% Crl 19·1–20·4) deaths averted out of 31·4 million (95% CrI 30·6–32·1) counterfactual total, leaving 17·99 million (95% CrI 17·61–18·53) modelled excess deaths with vaccination [s:026][s:028].

## 6. Verification & Where It Breaks

The estimates are sensitive to the assumed relationship between delta variant immune escape and epidemic size: when the delta wave was large enough to reach herd immunity in the counterfactual, higher immune escape paradoxically increased estimated averted deaths because the effective susceptible pool grew [s:040]. Varying the age–IFR relationship shifted estimates—higher IFRs meant greater vaccine impact [s:040]. Excess mortality estimates themselves carry wide uncertainty, especially in low-income countries where model-based estimates were used instead of vital registration [s:016][s:028]. The analysis endpoint (Dec 8, 2021) may have slightly understated impact for countries that reached targets by calendar year-end [s:042]. China was excluded entirely due to its unique epidemic origin and population size, so global totals are not truly global [s:020]. The model assumes a single $R_t$ trajectory per country, implicitly absorbing all NPIs, which means the counterfactual holds interventions constant—a simplification that may over- or under-estimate impact depending on whether countries relaxed or tightened measures post-vaccination [s:013][s:030].
