---
schema_version: '2.1'
id: W2116151775
kind: solved_problem
title: 'The Short-Run and Long-Run Effects of Behavioral Interventions: Experimental
  Evidence from Energy Conservation'
year: 2014
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5f9f76fe96959577e0fac2257a1d54aeeff8ae40d92b8726128b3c17c4a3a32f
one_sentence_insight: Social-comparison energy reports produce a large initial savings
  spike that cycles down but stabilizes at a persistent level decaying only 10–20
  percent per year after reports stop, dramatically improving cost-effectiveness.
the_trick: The authors exploit a staggered randomized rollout (monthly vs. quarterly
  report delivery) combined with a deliberate discontinuation of reports after two
  years for some households, creating clean variation in both report timing and post-drop
  persistence. A difference-in-differences panel regression with weather controls
  separates the high-frequency "arrival spike" from the stabilized between-report
  baseline and the slow post-drop decay rate, yielding an empirically grounded decay
  parameter instead of an assumed zero.
counterfactual: Without the empirical decay estimates, planners assumed zero persistence
  after reports stopped, inflating cost-effectiveness estimates by roughly three times
  (3.31–4.44 cents/kWh versus the observed 0.95–1.49 cents/kWh). This made programs
  appear far more expensive per unit of energy saved than they actually were, risking
  cancellation or failure to scale.
enabling_conditions:
- Large-scale randomized experiment with staggered report arrival creating timing
  variation across millions of households
- Deliberate discontinuation (drop) of reports for a subset of households after two
  years, enabling direct observation of post-treatment decay
- High-frequency panel data on household electricity consumption with weather controls
  (heating and cooling degrees)
- Sufficient post-drop observation window to estimate a linear decay coefficient
problem_structure:
  objects: Household-level daily electricity consumption panels; treatment indicators
    for report arrival periods and post-arrival periods; post-drop time counter; weather
    covariates (heating and cooling degree days).
  unknown: The post-discontinuation decay rate (annual percentage or absolute kWh/day
    per year) of energy savings induced by social-comparison reports, and the stabilized
    long-run savings level between report cycles.
  constraints: Savings exhibit high-frequency cycling (spike on arrival, partial reversion
    before next report) superimposed on a secular downward trend; decay must be identified
    separately from cycling; weather confounds must be controlled; outlier households
    (>300 kWh/day) require robustness checks.
  objective: Identify the causal decay parameter of post-drop savings to compute lifetime
    cost-effectiveness (cents per kWh saved) and determine whether the program is
    cost-justified.
  regime: Large-N panel regime (millions of households, two-year treatment window
    plus post-drop observation); linear decay assumed within observed window but extrapolated
    beyond it.
  invariants: Randomization ensures treatment assignment is independent of household
    baseline consumption; weather controls hold climate-driven demand constant; the
    placebo test confirms no spurious effects in untreated groups at matched report
    timings.
failed_attempts:
- approach: Zero-persistence assumption (all savings vanish immediately when reports
    stop)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Previous analyses assumed zero persistence because no longitudinal
    data tracked household electricity use for years after treatment discontinuation,
    making it impossible to estimate the decay parameter; this assumption inflated
    cost-effectiveness estimates by roughly three times.
  span: s:015
- approach: Taking short-run savings estimates at face value without separating cycling
    from secular trend
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: High-frequency action-and-backsliding cycles—where savings spike
    upon each new report arrival then partially revert before the next report—complicated
    the signal and made short-run estimates misleading if taken at face value, conflating
    transient spikes with persistent savings.
  span: s:001
operator_interface:
  requires:
  - A staggered or randomized treatment-onset schedule creating exogenous timing variation
    across units
  - A deliberate discontinuation (drop) phase with a post-treatment observation window
    long enough to estimate decay
  - Panel data with sufficient temporal resolution to separate high-frequency cycling
    from secular trend
  - A stable confounding baseline (e.g., weather or covariate controls) to isolate
    the treatment signal
  produces:
  - A persistent post-treatment savings level with an empirically estimated linear
    decay rate
  - Corrected lifetime cost-effectiveness integrating observed persistence rather
    than assuming zero persistence
  - Separation of arrival-period spike from post-arrival stabilized baseline
  conflicts_with:
  - Extrapolation far beyond the observed post-drop window where linear decay may
    not hold
  - Settings where treatment frequency is uniform (no staggered variation to identify
    cycling vs. trend)
  - Populations with heterogeneous decay rates where a single linear coefficient is
    a poor summary
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'A staggered-onset randomized rollout with a deliberate discontinuation
    phase, analyzed via difference-in-differences panel regression, isolates the causal
    treatment effect from high-frequency cycling noise and estimates a persistent
    post-treatment level plus a linear decay rate for corrected lifetime cost-benefit
    accounting.

    '
  before_state: 'A population receiving a repeated intervention whose effects are
    known to spike on arrival and partially revert between arrivals; the long-run
    secular trend and post-discontinuation decay are unobserved, and planners assume
    zero persistence after cessation.

    '
  obstacle: 'High-frequency cycling (arrival spikes and inter-arrival reversion) confounds
    the long-run signal, and the absence of a post-discontinuation observation window
    makes the decay parameter unidentifiable, leading to a zero-persistence assumption
    that inflates cost-effectiveness estimates by roughly 3×.

    '
  transformation: '(1) Randomize treatment onset timing across units to create staggered
    variation; (2) estimate a panel regression with arrival-period and post-arrival-period
    dummies plus covariate controls to decompose cycling from trend; (3) introduce
    a deliberate drop phase for a subset of units; (4) estimate a linear decay model
    on the post-drop panel to recover the persistent level and annual decay coefficient;
    (5) integrate the decay curve over the projected lifetime to recompute cost-effectiveness.

    '
  invariant_exploited: 'The exogenous staggered timing of treatment onset serves as
    a natural instrument: report arrival is randomized and therefore orthogonal to
    unobserved household heterogeneity, allowing clean separation of the causal arrival
    spike from the stabilized baseline via within-unit differencing across treatment
    periods.

    '
  cost_paid: 'Requires a multi-year panel with a deliberate discontinuation phase
    (2+ years of treatment followed by 1–2 years of observation), sacrificing short-term
    program efficiency for long-term identification; the linear decay model is an
    extrapolation beyond the observed window and may underestimate acceleration of
    decay.

    '
  preconditions:
  - Treatment can be randomly assigned to units with staggered onset timing
  - A deliberate discontinuation phase is feasible (treatment can be ethically and
    logistically stopped for a subset)
  - The post-drop observation window is long enough to estimate a non-trivial decay
    slope
  - A stable external covariate (e.g., weather) exists to control for time-varying
    confounders
  failure_modes:
  - Linear decay extrapolated far beyond the observed window may overstate persistence
    if true decay is convex or accelerating
  - Heterogeneous decay rates across subpopulations collapse to a single coefficient,
    masking subgroup-specific dynamics
  - If treatment frequency is uniform across all units, the high-frequency cycling
    cannot be separated from the secular trend
  - If the discontinuation phase is too short, the decay slope is poorly identified
    and confidence intervals are wide
sources:
- id: W2116151775
  title: 'The Short-Run and Long-Run Effects of Behavioral Interventions: Experimental
    Evidence from Energy Conservation'
  url: https://doi.org/10.1257/aer.104.10.3003
solves:
- P-the-short-run-and-long-run-effects-of-behavioral-interve
uses:
- randomized-staggered-rollout-design
- difference-in-differences-panel-regression
- linear-decay-extrapolation
breaks_obstacle:
- zero-persistence-assumption-erasing-real-effects
- high-frequency-cycling-confounding-long-run-signal
depends_on: []
combines_with:
- PMC-5062054
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 54.87
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Social-comparison home energy reports produce a large initial savings spike that cycles down but then stabilizes at a persistent level decaying only 10–20 percent per year after reports stop, dramatically improving cost-effectiveness over prior assumptions [s:001].
- **The Trick:** The authors exploit the staggered arrival and eventual discontinuation of Opower reports across millions of households, using a difference-in-differences panel design with weather controls to isolate the causal effect of each report cycle and the post-discontinuation decay rate [s:007][s:008].
- **Counterfactual:** Without the empirical decay estimates, planners assumed zero persistence after reports stopped, yielding cost-effectiveness estimates of 3.31–4.44 cents/kWh; observed persistence cuts this to 0.95–1.49 cents/kWh [s:015].

## 1. What Was the Problem?
The Opower program mailed social-comparison-based home energy reports to more than six million households nationwide, and a critical question remained: how long do the resulting energy savings actually last? [s:001] Prior conservative assumptions about post-intervention persistence had dramatically understated cost-effectiveness, meaning policymakers were making suboptimal decisions about whether to fund such programs. [s:001] The bottleneck was not whether reports worked initially—they clearly did—but whether their effects persisted after mailing stopped, and at what rate they decayed. [s:001] Without knowing the decay rate, the lifetime cost per kilowatt-hour saved could not be reliably computed, and programs risked being cancelled or never scaled despite being far cheaper than assumed. [s:015]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous analyses assumed zero persistence: once reports stopped, all savings vanished immediately. [s:015] This assumption made cost-effectiveness look roughly three times worse than reality—3.31 cents/kWh versus 1.23 cents/kWh at Site 1, for example. [s:015] The real bottleneck was the absence of longitudinal data tracking household electricity use for years after treatment discontinuation. [s:001] Without observing the post-drop period, no one could estimate the decay parameter. [s:008] Additionally, high-frequency "action and backsliding" cycles—where savings spike upon each new report arrival then partially revert before the next report—complicated the signal and made short-run estimates misleading if taken at face value. [s:001] The authors needed to separate the high-frequency cycling from the long-run secular trend in savings. [s:007][s:008]

## 3. What Solution Worked
The authors used a large-scale randomized experiment with staggered report arrival (monthly vs. quarterly groups) and a deliberate discontinuation ("drop") of reports after two years for some households. [s:001] They estimated a panel regression with treatment-period interactions and weather controls (heating and cooling degrees), separating the "arrival period" effect (the spike when a report lands) from the "post-arrival period" effect (the stabilized level between reports). [s:007][s:008] For persistence, they estimated a linear decay model: after reports stop, savings decay at a rate parameterized by a coefficient on post-drop time. [s:014] The key finding: consumers are slow to habituate—they continue responding to repeated treatment even after two years, and post-drop savings decay at only 10–20 percent per year. [s:001]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Randomized staggered rollout:** Households were assigned to monthly or quarterly report delivery, creating variation in report timing that identifies the high-frequency cycling effect. [s:007]
2. **High-frequency decomposition:** The regression separates the "arrival period" dummy (report just landed) from the "post-arrival period" dummy (between reports), showing initial savings of roughly −0.17 to −0.20 kWh/day in the post-arrival period for the first four reports. [s:007]
3. **Long-run level estimation:** After the first four reports, the post-arrival effect shrinks to −0.03 to −0.05 kWh/day for monthly groups, indicating cycles attenuate but a stable baseline saving persists. [s:008]
4. **Drop experiment:** Some households stopped receiving reports after two years; the post-drop coefficient shows an immediate level of roughly −0.60 to −0.83 kWh/day, confirming persistence. [s:012][s:014]
5. **Decay estimation:** The interaction of post-drop × time yields a decay coefficient of 0.08–0.18 kWh/day per year, translating to 10–20 percent annual decay of the savings level. [s:014][s:001]
6. **Cost-effectiveness recalculation:** Using observed persistence instead of zero persistence, lifetime savings per household rise from 523–628 kWh (treatment only) to 1,203–2,119 kWh total, cutting cost-effectiveness to 0.95–1.49 cents/kWh. [s:015]

## 5. Concrete Walkthrough / Core Equation
The core persistence equation models post-drop electricity savings as a linear decay: Savings(t) = Level₀ + DecayRate × t, where t is years since reports stopped. [d:toy_check] For example, if a household has a post-drop savings level of 0.60 kWh/day and a decay rate of 0.12 kWh/day per year, after 2 years savings would be 0.60 − 0.12×2 = 0.36 kWh/day. [d:toy_check] The cost-effectiveness improvement comes from integrating this decay over the projected lifetime to get total savings, then dividing program cost by total savings. [s:015]

```python
# [d:toy_check]
import numpy as np

# Post-drop savings decay model from Table A8/A9
# Savings(t) = Level0 - DecayRate * t (linear decay)
level0 = 0.60        # kWh/day savings at drop (from Table A8: ~0.601-0.832)
decay_rate = 0.12    # kWh/day per year (from Table A8: ~0.114-0.176)

# Verify decay after 2 years
t = 2.0
savings_at_t = level0 - decay_rate * t
assert np.isclose(savings_at_t, 0.36), f"Expected 0.36, got {savings_at_t}"

# Verify cost-effectiveness logic: total lifetime savings
# If lifetime = 5 years, integrate savings over [0, 5]
# Integral = level0*T - 0.5*decay_rate*T^2
T = 5.0
total_savings = level0 * T - 0.5 * decay_rate * T**2
# = 0.60*5 - 0.5*0.12*25 = 3.0 - 1.5 = 1.5 kWh/day-years
assert np.isclose(total_savings, 1.5), f"Expected 1.5, got {total_savings}"

# Verify zero-persistence vs observed cost-effectiveness ratio
cost_per_hh = 17.0  # dollars (Site 1, Table A9)
savings_zero_persist = 523.0  # kWh (Table A9)
savings_observed = 1412.0     # kWh (Table A9)
ce_zero = cost_per_hh / savings_zero_persist * 100  # cents/kWh
ce_observed = cost_per_hh / savings_observed * 100   # cents/kWh
assert np.isclose(ce_zero, 3.25, atol=0.1), f"Expected ~3.25, got {ce_zero}"
assert np.isclose(ce_observed, 1.20, atol=0.1), f"Expected ~1.20, got {ce_observed}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
**Verification:** The placebo test (Table A5) confirms no spurious effects for reports the quarterly group received but the monthly group had not yet received—arrival and post-arrival coefficients are near zero and insignificant. [s:011] Robustness checks excluding high-usage outliers (>300 kWh/day or baseline >150 kWh/day) leave estimates virtually unchanged. [s:006][s:007] Balanced-panel estimates (Table A7) excluding movers replicate the main results closely. [s:013]

**Where it breaks:** The linear decay model is an extrapolation beyond the observed post-drop window; actual decay may be nonlinear or accelerate. [s:014] The bimonthly group shows much larger post-arrival effects (−0.21 to −0.23 kWh/day) than monthly groups, suggesting frequency matters and the model may not generalize to other mailing cadences. [s:008] Subgroup analysis (Table A6) shows decay differs by baseline usage and mailing frequency, so a single decay rate is an approximation. [s:012] Self-reported actions show only small treatment-control differences (e.g., 0.010 for "any steps to reduce energy use"), suggesting the mechanism operates through small behavioral nudges rather than large capital investments. [s:004]
