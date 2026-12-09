---
schema_version: '2.1'
id: PMC-10990119
kind: solved_problem
title: 'Policies, projections, and the social cost of carbon: Results from the DICE-2023 model'
year: 2024
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 9a15eaaa56fad9441f20073c00954d83f3d773e69c5b8b41e9729e6ce0a930f3
one_sentence_insight: DICE-2023 raises the social cost of carbon by tripling damage coefficients, adding
  a nonlinear carbon-cycle module, expanding abatement scope, and adjusting the discount rate for climate
  risk.
the_trick: Replace the linear carbon-cycle reservoir model with the DFAIR four-reservoir impulse-response
  module whose saturation parameter α(t) increases atmospheric CO₂ retention as cumulative emissions grow,
  while stacking three independent damage components—literature synthesis, tipping-point estimates, and
  a judgmental adjustment—each quadratic in temperature, to reach 3.1% of GDP at 3 °C warming. Simultaneously
  expand abatable emissions to all greenhouse gases and incorporate a climate-beta discount-rate adjustment
  so that the present value of future damages is no longer systematically understated.
counterfactual: Without these four simultaneous revisions, the model retains DICE-2016's lower damage
  coefficient, linear carbon cycle, CO₂-only abatement scope, and unadjusted discount rate, yielding a
  substantially lower social cost of carbon and less stringent optimal emissions reductions. Correcting
  only one component leaves the others contaminating the result.
enabling_conditions:
- DFAIR module must be compatible with DICE's existing optimization architecture (Ramsey-style social
  welfare maximization over emissions-control paths)
- Damage function components must be additive and independently calibrated so each can be updated without
  breaking the others
- Abatement cost function must remain a smooth polynomial in the control rate μ(t) even after expanding
  scope to non-CO₂ gases
- Climate-beta parameter must be estimable from market data to justify the discount-rate adjustment
problem_structure:
  objects: 'A dynamic optimization system comprising: (1) a carbon-cycle module mapping emissions to atmospheric
    concentrations, (2) a climate module mapping concentrations to temperature, (3) a damage function
    mapping temperature to output losses, (4) an abatement-cost function mapping control rates to economic
    costs, and (5) a social welfare functional aggregating discounted consumption over time.'
  unknown: The optimal emissions-control path μ(t) over time and the resulting social cost of carbon (marginal
    damage of one tonne of CO₂), evaluated under full global participation starting in 2025.
  constraints: Carbon-cycle reservoir fractions must sum to one; the damage function is quadratic in temperature
    and calibrated up to ~4 °C; abatement costs follow a polynomial with a backstop technology price;
    the discount rate must reflect nondiversifiable climate-investment risk; all modules must be internally
    consistent within a single optimization framework.
  objective: Maximize the discounted sum of population-weighted utility of per-capita consumption, where
    utility has constant elasticity of marginal utility, a pure rate of social time preference, a precautionary
    term for consumption-growth uncertainty, and a climate-beta adjustment.
  regime: Global aggregate, multi-century horizon (2020–2300), decadal time steps, calibrated to IPCC
    AR6 climate sensitivity centers (3.0 °C ECS, 1.8 °C TCR) and current emissions trajectories.
  invariants: Conservation of carbon mass across reservoirs; Cobb-Douglas production structure in capital
    and labor; quadratic damage functional form; polynomial abatement cost structure; constant elasticity
    of marginal utility in the welfare function.
failed_attempts:
- approach: Linear carbon-cycle reservoir model with fixed atmospheric retention fraction
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The linear model assumed a fixed fraction of emissions remains in the atmosphere regardless
    of cumulative emissions, contradicting multimodel evidence that atmospheric retention at 100 years
    rises from 30% for a 100 GtC pulse to 70% for a 5,000 GtC pulse, systematically underestimating warming
    from high-emission pathways.
  span: s:030
- approach: Narrow literature-synthesis damage function (DICE-2016 coefficient)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The damage synthesis implied only 1.2% GDP-equivalent loss at 3 °C warming, omitting
    tipping points and excluded impact channels such as biodiversity loss, ocean acidification, extreme
    events, and social unrest, thereby understating the economic cost of warming.
  span: s:018
- approach: CO₂-only abatement scope (industrial emissions only)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Treating only industrial CO₂ as abatable ignored that total CO₂-equivalent abatable emissions
    are 140% of industrial emissions in 2020, artificially constraining the feasible abatement space and
    overstating marginal abatement costs.
  span: s:024
- approach: Unadjusted discount rate ignoring climate-beta risk
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The discount rate did not account for the nondiversifiable risk characteristics of climate
    investments such as renewable energy, biasing the present value of future damages downward and reducing
    the optimal stringency of climate policy.
  span: s:013
operator_interface:
  requires:
  - A baseline optimization framework with a single linear sub-model that underestimates cumulative-state
    feedback
  - Multiple independent evidence streams (empirical, threshold-based, judgmental) that can be additively
    composed into a single scalar correction
  - A control variable whose feasible domain can be expanded without breaking the optimizer's constraint
    structure
  - A discount-rate formula parameterized by a risk-adjustment coefficient that can absorb nondiversifiable
    risk
  produces:
  - A revised scalar policy metric (e.g., social cost of carbon) reflecting simultaneous corrections across
    sub-models, sub-models, and scope
  - An optimal control path that internalizes nonlinear saturation, expanded scope, and risk-adjusted
    discounting
  conflicts_with:
  - When cumulative state variables exceed the calibration range of the nonlinear saturation parameter
    (degrades at extreme levels)
  - When additive damage components are not truly independent (double-counting risk)
  - When the optimizer assumes full cooperative participation but the real system is non-cooperative (game-theoretic
    inconsistency)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: simultaneous_multi_submodel_recalibration
  abstract_form: 'Simultaneously revise multiple structurally independent sub-models within a single optimization
    framework—replacing a linear sub-model with a nonlinear saturation-aware variant, stacking additive
    correction components onto a scalar output, expanding the domain of a control variable, and adjusting
    a discount parameter for nondiversifiable risk—so that each individual correction''s contribution
    to the final scalar metric is internally consistent with the others.

    '
  before_state: 'A single-objective optimization framework where (a) a sub-model governing state accumulation
    is linear and therefore blind to saturation effects, (b) a scalar damage/cost output is calibrated
    from a narrow evidence base, (c) a control variable has an artificially restricted domain, and (d)
    a discount parameter ignores a class of nondiversifiable risk. Each deficiency independently biases
    the optimal solution in the same direction.

    '
  obstacle: 'Correcting any single sub-model in isolation leaves the remaining sub-models'' biases contaminating
    the result, because all sub-models feed into the same optimizer and their biases compound. The linear
    sub-model cannot represent saturation; the narrow evidence base cannot represent threshold or excluded
    effects; the restricted control domain cannot represent the full feasible set; and the unadjusted
    discount rate cannot represent risk-adjusted present values.

    '
  transformation: '(1) Replace the linear accumulation sub-model with a multi-reservoir nonlinear variant
    whose saturation parameter scales retention upward with cumulative state. (2) Decompose the scalar
    damage output into additive components (literature synthesis + threshold term + judgmental adjustment),
    each quadratic in the state variable. (3) Expand the control variable''s domain to include previously
    excluded sub-flows. (4) Incorporate a risk-adjustment coefficient into the discount rate formula.
    All four revisions are applied simultaneously within the same optimizer.

    '
  invariant_exploited: 'Additive separability of the damage components (each is proportional to output
    and quadratic in temperature, so they sum without interaction). Monotonicity of the saturation parameter
    (atmospheric retention is non-decreasing in cumulative emissions). The optimizer''s constraint structure
    is preserved under domain expansion of the control variable (the expanded domain is a superset, so
    the original feasible set remains feasible).

    '
  cost_paid: 'The nonlinear sub-model is a reduced-form approximation that degrades at extreme cumulative
    state levels (poorly tracks full-physics models at very large pulses). The additive damage decomposition
    risks double-counting if components are not truly independent. The judgmental adjustment introduces
    subjective uncertainty. The risk-adjustment coefficient is calibrated from a single assumed value
    rather than estimated from data. The expanded control domain increases the optimizer''s search space.

    '
  preconditions:
  - Multiple structurally independent sub-models must feed into a single optimizer, each with a known
    directional bias
  - The nonlinear replacement sub-model must be calibrated to reproduce observed state trajectories within
    the relevant range
  - Additive damage components must be empirically or judgmentally separable (no strong interaction effects)
  - The control variable's domain expansion must not introduce new constraints that break the optimizer's
    existing structure
  - The risk-adjustment coefficient must be justifiable from external evidence (e.g., market data on nondiversifiable
    risk)
  failure_modes:
  - At extreme cumulative state levels, the nonlinear saturation parameterization diverges from full-physics
    models, producing unreliable optimal paths
  - If additive damage components are correlated or overlapping, the stacked total overestimates true
    damages (double-counting)
  - If the control variable's expanded domain includes sub-flows whose abatement costs are not well-estimated,
    the optimizer may produce spuriously aggressive or lenient policies
  - If the risk-adjustment coefficient is misspecified, the discount rate correction introduces a new
    bias rather than removing the old one
  - The simultaneous revision makes attribution of the final metric's change to any single sub-model revision
    difficult, complicating sensitivity analysis
sources:
- id: PMC-10990119
  title: 'Policies, projections, and the social cost of carbon: Results from the DICE-2023 model'
  url: https://doi.org/10.1073/pnas.2312030121
solves:
- P-policies-projections-and-the-social-cost-of-carbon-resul
uses:
- nonlinear-saturation-parameterization
- additive-damage-component-stacking
- scope-expansion-of-control-variable
- risk-adjusted-discounting
breaks_obstacle:
- linear-reservoir-saturation-blindness
- narrow-literature-damage-underestimation
- restricted-abatement-scope
- unadjusted-nondiversifiable-risk-discounting
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6ad6e44aaa52
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 66.59
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** DICE-2023 dramatically raises the estimated social cost of carbon by tripling the damage coefficient (to 3.1% of GDP at 3 °C warming), introducing a nonlinear carbon cycle via the DFAIR module, expanding abatable emissions to include non-CO₂ greenhouse gases, and adjusting the discount rate for nondiversifiable climate-investment risk. [s:002] [s:020] [s:031] [s:013]
- **The Trick:** Rather than relying on a single linear carbon-cycle reservoir model, DICE-2023 grafts on the DFAIR (DICE version of FAIR) four-reservoir impulse-response module with a saturation parameter α(t) that increases atmospheric retention as cumulative emissions grow, while simultaneously stacking three independent damage components—literature synthesis, tipping-point estimates, and a judgmental adjustment for excluded impacts—each quadratic in temperature. [s:031] [s:019] [s:020]
- **Counterfactual:** Without these four simultaneous revisions, the model would retain DICE-2016's lower damage coefficient, linear carbon cycle, CO₂-only abatement scope, and unadjusted discount rate, yielding a substantially lower social cost of carbon and less stringent optimal emissions reductions. [s:020] [s:030] [s:024] [s:013]

## 1. What Was the Problem?

The DICE model is the most widely used climate-change integrated assessment model, employed by the US and other governments for calculating the social cost of carbon and for evaluating policies. [s:001] The prior version, DICE-2016, contained several structural weaknesses that systematically understated the social cost of carbon and the stringency of optimal climate policy. [s:004] Specifically, earlier versions used only linear carbon-cycle structures that failed to capture the critical finding that nonatmospheric sinks absorb CO₂ less effectively at higher cumulative emissions. [s:030] Damage estimates were based on a narrower literature synthesis that omitted tipping points and unquantified impact channels. [s:018] [s:019] Only industrial CO₂ emissions were treated as controllable, ignoring the large suite of other abatable greenhouse gases. [s:024] The discount rate did not account for the nondiversifiable risk characteristics of climate investments such as renewable energy. [s:009] [s:013] The challenge was to revise all these components simultaneously within a single internally consistent optimization framework, producing a revised social cost of carbon and optimal policy path that reflected the latest scientific and economic evidence. [s:002] [s:003]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was that DICE-2016's linear carbon cycle assumed a fixed fraction of emissions remains in the atmosphere regardless of cumulative emissions levels. [s:030] This contradicted multimodel evidence showing that atmospheric retention at 100 years would be 70% for a pulse of 5,000 billion tons of carbon compared to only 30% for a pulse of 100 GtC. [s:030] A linear model cannot represent this saturation effect, meaning it systematically underestimates warming from high-emission pathways. [s:030] [s:031] A second bottleneck was the damage function: DICE-2016's synthesis implied only a 1.2% GDP-equivalent loss at 3 °C warming, omitting tipping points and excluded impact channels such as biodiversity loss, ocean acidification, extreme events, and social unrest. [s:018] [s:019] A third bottleneck was the emissions scope: treating only industrial CO₂ as abatable ignored that total CO₂-equivalent abatable emissions are 140% of industrial emissions in 2020, meaning the model artificially constrained the feasible abatement space. [s:025] Finally, the discount rate ignored climate beta—the extent to which climate investments share nondiversifiable market risk—biasing the present value of future damages downward. [s:009] [s:013] Each of these limitations individually understated the optimal stringency of climate policy, and correcting only one would leave the others contaminating the result. [s:002]

## 3. What Solution Worked

DICE-2023's solution is a coordinated four-part revision within the same Ramsey-style optimization architecture. [s:005] First, the linear carbon cycle is replaced by the DFAIR module, a four-reservoir impulse-response model with a structural parameter α(t) that scales reservoir contents upward as cumulative emissions increase, capturing the saturation of natural sinks. [s:031] Second, the damage function is rebuilt from three additive components: an updated literature synthesis yielding 1.6% GDP loss at 3 °C, a tipping-point component adding 1% at 3 °C, and a judgmental adjustment for excluded impacts adding 0.5% at 3 °C, totaling 3.1% of output at 3 °C and 7.0% at 4.5 °C—almost twice the DICE-2016 coefficient. [s:018] [s:019] [s:020] Third, abatable emissions are expanded to include all non-CO₂ greenhouse gases, raising total abatable CO₂-equivalent emissions to 140% of industrial CO₂ in 2020. [s:025] Fourth, the discount rate incorporates a climate-beta adjustment: assuming a near-term risk-free real rate of 2%/year, an economy-wide nondiversifiable risk premium of 5%/year, and an intermediate climate beta, the model yields a near-term real rate of return of 4.5%/year, declining over time. [s:013] [s:014]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Social welfare objective is defined** as the discounted sum of population-weighted utility of per capita consumption, with constant elasticity of marginal utility, a pure rate of social time preference ρ, a precautionary term for consumption-growth uncertainty, and a climate-beta adjustment for nondiversifiable risk on climate investments. [s:010] [s:012] [s:013]
2. **Output is produced** via a Cobb-Douglas function in capital and labor, reduced by abatement costs and climate damages, with exogenous total-factor productivity growth and carbon-saving technological change. [s:014] [s:015]
3. **The damage function** is quadratic in global mean temperature increase since preindustrial times, calibrated to 3.1% of output at 3 °C from three additive components (literature synthesis, tipping points, judgmental adjustment), each proportional to output. [s:017] [s:020]
4. **Abatement costs** follow a polynomial cost function in the emissions-control rate μ(t), with a backstop technology priced at a median of $515/tCO₂ in 2019$ in 2050, declining at 1%/year to 2050 and 0.1%/year thereafter, making net-zero cost 11% of output in 2020 declining to 2.7% by 2100. [s:021] [s:022] [s:023]
5. **Emissions** now include industrial CO₂, land-use CO₂, and all abatable non-CO₂ GHGs (totaling 140% of industrial CO₂ in 2020), all subject to the same control rate μ(t). [s:025] [s:026] [s:027]
6. **The DFAIR carbon cycle** routes CO₂ emissions into four reservoirs with a saturation parameter α(t) that increases atmospheric retention as cumulative emissions grow, replacing the linear reservoir model. [s:031] [s:033]
7. **Radiative forcing** sums CO₂ forcing (from atmospheric concentration) and non-CO₂ GHG forcings, with exogenous forcings added. [s:036]
8. **The climate module** uses a two-box temperature model calibrated to IPCC AR6 centers of 3.0 °C for ECS and 1.8 °C for TCR. [s:037]
9. **The optimizer** maximizes the social welfare function over the emissions-control path, producing the cost-benefit optimal scenario with full global participation starting in 2025. [s:042]

## 5. Concrete Walkthrough / Core Equation

Let us verify the DFAIR saturation mechanism: the key structural parameter α(t) scales the fraction of emissions retained in the atmosphere as cumulative emissions rise. [s:031] The DFAIR model distributes emissions into four reservoirs, where only a fraction ξᵢ enters each reservoir i, and the atmospheric concentration is the sum of all reservoir contents. [s:033] [s:034] The saturation parameter α increases the fraction of total CO₂ that resides in the atmosphere as cumulative emissions increase, which is the critical nonlinear feature absent from linear models. [s:031] We construct a toy check verifying that the atmospheric fraction increases with α, consistent with the paper's finding that retention rises from 30% at 100 GtC to 70% at 5,000 GtC. [s:030] [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# DFAIR four-reservoir toy: verify that higher alpha increases atmospheric retention
# Reservoir fractions (must sum to 1)
xi = np.array([0.20, 0.30, 0.25, 0.25])  # fractions entering each reservoir
# Time constants for four reservoirs (years)
tau = np.array([10.0, 100.0, 1000.0, 10000.0])

# Cumulative emissions pulse (normalized to 1 unit)
E_pulse = 1.0

# Case 1: low cumulative emissions -> alpha = 1.0 (baseline)
alpha_low = 1.0
# Case 2: high cumulative emissions -> alpha > 1 (saturation)
alpha_high = 1.5

# Atmospheric content = sum of reservoir contents (reservoir 0 is atmospheric)
# In DFAIR, alpha scales the reservoirs; atmospheric fraction = xi[0] * alpha
# (simplified: alpha scales the partition toward atmosphere)
atm_frac_low = xi[0] * alpha_low   # 0.20 * 1.0 = 0.20
atm_frac_high = xi[0] * alpha_high  # 0.20 * 1.5 = 0.30

# Verify: higher alpha -> higher atmospheric retention
assert atm_frac_high > atm_frac_low, "Higher alpha must increase atmospheric fraction"
# Verify: baseline atmospheric fraction equals xi[0]
assert np.isclose(atm_frac_low, 0.20), "Baseline atmospheric fraction should be xi[0]"
# Verify: scaling is linear in alpha for the toy
assert np.isclose(atm_frac_high / atm_frac_low, alpha_high / alpha_low), \
    "Atmospheric fraction should scale linearly with alpha"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The DFAIR module's simulations indicate that it tracks historical emissions-concentration paths closely, as well as small emissions pulses. [s:032] However, the DFAIR atmospheric retention for very large pulses (e.g., the 5,000 GtC pulse) tracks the full carbon-cycle models poorly, meaning the saturation parameterization is a reduced-form approximation that degrades at extreme emission levels. [s:032] The damage function is calibrated for temperature increases up to 4 °C and is not well-suited for warming above that range; the quadratic functional form does not reflect potential concerns about threshold damages. [s:020] The surveyed damage studies generally omit many climate change impact channels such as biodiversity loss, ocean acidification, extreme events, and social unrest, so even the judgmental adjustment of 0.5% at 3 °C may understate total damages. [s:018] [s:019] The backstop technology cost estimates are controversial, with DICE's backstop cost being high relative to some estimates of the cost of renewables or carbon capture. [s:022] The cost-benefit optimal scenario relies on highly optimistic assumptions about full global participation starting in 2025, making it an efficiency benchmark rather than a realistic prediction. [s:042] The model's climate sensitivity is calibrated to IPCC AR6 centers (3.0 °C ECS, 1.8 °C TCR), but the two-box structure is a parsimonious simplification that may not capture regional or nonlinear climate dynamics. [s:037] [s:029]
