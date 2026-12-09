---
schema_version: '2.1'
id: W2074184944
kind: solved_problem
title: 'The general equilibrium effects of fiscal policy: Estimates for the Euro area'
year: 2008
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: eefebc25a8d4659cfc32ac16b5e74a5e204b98bd91a7cf77e68d18d54bbf5e18
raw_observation:
  what_was_getting_in_the_way: Standard RBC models with a single representative optimizing agent predict
    that a government spending shock reduces private consumption and increases labor supply via a wealth
    effect, which contradicts euro-area data showing the opposite [s:003].
  what_changed: The authors added a fraction γ of non-Ricardian (rule-of-thumb) households who consume
    their entire disposable income period-by-period and cannot save or borrow, alongside a rich fiscal
    block with distortionary tax rates on labor income, capital income, and consumption [s:005][s:004].
  what_moved: The sign of the private consumption response to a government spending shock flips from negative
    (RBC) to positive (New Keynesian with rule-of-thumb agents), and the model now matches euro-area fiscal
    data with estimated persistence of fiscal innovations around 0.96 [s:020][s:019].
one_sentence_insight: Fiscal policy effects in the euro area are dominated by the composition of spending
  and taxation interacting with the share of hand-to-mouth consumers, not by aggregate spending levels
  alone [s:001][s:002].
the_trick: Split households into two types—Ricardian optimizers who smooth consumption over time and non-Ricardian
  hand-to-mouth consumers who spend every dollar of disposable income immediately—inside a New Keynesian
  DSGE model with distortionary taxes on labor, capital, and consumption [s:004][s:015]. Then estimate
  everything simultaneously by Bayesian methods on a newly constructed quarterly euro-area dataset covering
  all six fiscal instruments, so the model's predictions are directly calibrated to observed fiscal data
  rather than assumed.
counterfactual: Without the non-Ricardian fraction, the model would predict contractionary spending shocks
  and a real-wage decline, failing to replicate the observed positive consumption and mild real-wage increase
  after government purchases rise [s:020][s:003].
enabling_conditions:
- A fraction γ of households must be non-Ricardian (hand-to-mouth), consuming all disposable income each
  period with no access to capital or bond markets [s:005].
- Price stickiness (monopolistic competition with Calvo pricing) must be present alongside rule-of-thumb
  consumers to generate a positive private consumption response to spending shocks [s:003].
- Distortionary tax rates on labor income, capital income, and consumption must be modeled explicitly
  rather than using lump-sum taxes [s:004].
- Government spending must be decomposed into goods and services, public employee compensation, and transfers
  as separate fiscal instruments [s:011].
- Tax rates must follow feedback rules responding to the debt level, capturing debt-stabilization motives
  [s:011][s:012].
- A newly constructed quarterly euro-area dataset covering all six fiscal instruments must be available
  for Bayesian estimation [s:014][s:015][s:016].
problem_structure:
  objects: A dynamic stochastic general equilibrium economy with two household types (Ricardian optimizers
    with habit formation and monopolistic labor markets, and non-Ricardian hand-to-mouth consumers), a
    production sector with capital accumulation and adjustment costs, monopolistically competitive firms
    with Calvo price stickiness, a government sector with six fiscal instruments (goods purchases, public
    employment, transfers, and three distortionary tax rates), and a central bank following a Taylor-type
    interest rate rule.
  unknown: The general equilibrium impulse response functions of output, consumption, investment, employment,
    wages, and prices to structural fiscal shocks in each of the six fiscal instruments, plus the posterior
    distributions of all deep parameters estimated via Bayesian inference on euro-area data.
  constraints: Non-Ricardian households consume all disposable income each period with no access to financial
    or capital markets. Ricardian households face quadratic wage adjustment costs and external habit formation.
    Tax rates follow log-linearized feedback rules responding to real debt-to-price ratios plus i.i.d.
    innovations. The government budget constraint must hold period by period.
  objective: Match the empirical regularities of euro-area fiscal data—specifically the positive private
    consumption response and mild real-wage increase after government spending shocks—while identifying
    the transmission channels of each fiscal instrument through general equilibrium effects.
  regime: Quarterly frequency, euro-area aggregate economy, post-1970 sample period, linearized around
    a stochastic steady state, with fiscal innovations exhibiting high persistence (estimated around 0.96).
  invariants: The government budget constraint holds identically each period. Total tax revenue decomposes
    exactly into labor income tax, consumption tax (inclusive of tax on government purchases), and capital
    income tax. The fraction γ of non-Ricardian households is fixed. The revenue identity from equation
    (17) is an accounting identity that must hold in every period.
failed_attempts:
- approach: Representative-agent real business cycle (RBC) models with lump-sum taxes
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Frictionless RBC models with a single representative optimizing agent predict that a
    government spending shock crowds out private consumption through a wealth effect and raises labor
    supply, which is the opposite of what euro-area data show [s:003].
  span: s:003
- approach: New Keynesian models with lump-sum taxes only (Galí et al. 2007, Coenen and Straub 2005)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior work including Galí et al. and Coenen and Straub (2005) focused essentially on
    lump-sum taxes, ignoring the distortionary tax rates on labor income, capital income, and consumption
    that actually drive euro-area fiscal policy [s:004].
  span: s:004
- approach: Models treating government consumption as a single undifferentiated aggregate
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Government consumption in national accounts conflates purchases of goods and services
    with compensation for public employees, a distinction recognized since Rotemberg and Woodford (1992)
    but rarely modeled separately [s:004].
  span: s:004
- approach: Overlapping-generations models for fiscal analysis
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Mankiw (2000) argued that a model mixing rational and rule-of-thumb agents—who consume
    their income period by period and cannot save or borrow—is better suited for fiscal analysis than
    either neoclassical or overlapping-generations models [s:003].
  span: s:003
operator_interface:
  requires:
  - A single-agent dynamic model whose aggregate response to a policy shock has a sign contradicted by
    data
  - A population that can be partitioned into at least two sub-populations with distinct budget constraints
    or decision rules
  - Observable data on the policy shock and the contradicted response variable(s) for Bayesian estimation
  produces:
  - A corrected sign and magnitude of the aggregate response to the policy shock, consistent with observed
    data
  - Posterior distributions over structural parameters including the sub-population share parameter
  conflicts_with:
  - When the sub-population share parameter is near zero, the model collapses back to the original single-agent
    prediction and the sign flip vanishes
  - When the policy shock is perfectly anticipated, the forward-looking sub-population fully offsets the
    shock and the correction is muted
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: heterogeneous_agent_sign_correction
  abstract_form: 'Partition a homogeneous-agent system into two sub-populations with distinct constraint
    sets, where one sub-population''s binding constraint causes it to respond directly to flow income
    changes, thereby reversing the sign of the aggregate response to a policy shock relative to the homogeneous-agent
    prediction.

    '
  before_state: 'A dynamic system with a single representative agent whose optimizing behavior implies
    a specific (and empirically wrong) sign for the aggregate response to an exogenous policy shock, driven
    by a wealth or substitution effect that dominates in the homogeneous setting.

    '
  obstacle: 'The representative-agent assumption forces a single intertemporal elasticity of substitution
    and a single budget constraint, producing a deterministic aggregate response sign that is structurally
    incapable of matching observed data—the obstruction is not noise but a systematic sign error baked
    into the agent''s optimality conditions.

    '
  transformation: 'Introduce a fraction γ of agents who are constrained to consume their entire current
    disposable income each period (no access to savings or capital markets), while the remaining fraction
    retains full optimizing behavior. The aggregate response becomes a γ-weighted blend of the two sub-populations''
    distinct Euler-equation responses, and for sufficiently large γ the sign of the aggregate response
    to the policy shock flips relative to the purely optimizing prediction.

    '
  invariant_exploited: 'The budget-constraint heterogeneity creates a non-trivial marginal propensity
    to consume out of current income for the constrained sub-population (equal to one), which is structurally
    different from the optimizing sub-population''s intertemporal Euler-equation-determined MPC; this
    difference in response coefficients is what reverses the aggregate sign.

    '
  cost_paid: 'One additional structural parameter γ (the share of constrained agents) must be estimated,
    increasing model dimensionality; the constrained agents'' exclusion from capital and bond markets
    is a strong assumption that may not hold in all economies; the model requires distortionary tax rates
    and a rich fiscal block to generate realistic general-equilibrium feedback, adding further parameters
    and estimation complexity.

    '
  preconditions:
  - The population admits a meaningful partition into at least two sub-populations with qualitatively
    different budget constraints or decision rules
  - The policy shock generates a flow-income change that the constrained sub-population passes through
    directly to spending
  - Sufficient data variation exists to identify the sub-population share parameter γ via Bayesian or
    likelihood-based estimation
  failure_modes:
  - If γ is very small, the aggregate response remains dominated by the optimizing agents and the sign
    does not flip, leaving the original contradiction intact
  - If the policy shock is fully anticipated and the optimizing agents' wealth effect is large enough,
    even a moderate γ may not reverse the aggregate sign
  - The constrained sub-population's assumption of zero marginal propensity to save may be violated in
    economies with informal credit or precautionary saving, breaking the mechanism
sources:
- id: W2074184944
  title: 'The general equilibrium effects of fiscal policy: Estimates for the Euro area'
  url: https://doi.org/10.1016/j.jpubeco.2008.09.010
solves:
- P-the-general-equilibrium-effects-of-fiscal-policy-estimat
uses:
- heterogeneous-agent-marginal-propensity-weighting
- fiscal-feedback-rule-identification
breaks_obstacle:
- representative-agent-sign-flip
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b98b8c1c70b3
  domain_engineer:
    role: eng-03
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 62.59
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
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
- **What Was Getting In The Way:** Standard RBC models with a single representative optimizing agent predict that a government spending shock *reduces* private consumption and *increases* labor supply via a wealth effect, which contradicts euro-area data showing the opposite [s:003].
- **What Changed:** The authors added a fraction γ of non-Ricardian (rule-of-thumb) households who consume their entire disposable income period-by-period and cannot save or borrow, alongside a rich fiscal block with distortionary tax rates on labor income, capital income, and consumption [s:005][s:004].
- **What Moved:** The sign of the private consumption response to a government spending shock flips from negative (RBC) to positive (New Keynesian with rule-of-thumb agents), and the model now matches euro-area fiscal data with estimated persistence of fiscal innovations around 0.96 [s:020][s:019].
- **One-Sentence Insight:** Fiscal policy effects in the euro area are dominated by the composition of spending and taxation interacting with the share of hand-to-mouth consumers, not by aggregate spending levels alone [s:001][s:002].
- **The Trick:** Splitting households into Ricardian optimizers and non-Ricardian hand-to-mouth consumers inside a New Keynesian DSGE model with distortionary taxes, then estimating everything by Bayesian methods on newly constructed quarterly euro-area fiscal data [s:004][s:015].
- **Counterfactual:** Without the non-Ricardian fraction, the model would predict contractionary spending shocks and a real-wage decline, failing to replicate the observed positive consumption and mild real-wage increase after government purchases rise [s:020][s:003].

## 1. What Was the Problem?
Economists lacked a consensus on how fiscal policy—government spending on goods, public employment, transfers, and various tax rates—affects the euro-area economy in both the short and medium run [s:002]. The difficulty was compounded by the fact that most discretionary fiscal measures in the 2000s were adopted with little agreement among economists about their effects [s:002]. Existing models either ignored the composition of fiscal instruments (using only lump-sum taxes) or relied on representative-agent frameworks that could not match the empirical regularities of government variables in euro-area data [s:004][s:003]. The authors set out to build a dynamic stochastic general equilibrium model that could estimate the general equilibrium effects of six distinct fiscal instruments—government purchases of goods and services, compensation for public employees, transfers to households, and tax rates on labor income, capital income, and consumption—using a newly computed quarterly dataset for the euro area [s:001][s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Frictionless real business cycle models with a single representative optimizing agent predict that a government spending shock crowds out private consumption through a wealth effect and raises labor supply, which is the opposite of what euro-area data show [s:003]. Mankiw (2000) argued that a model mixing rational and rule-of-thumb agents—who consume their income period by period and cannot save or borrow—is better suited for fiscal analysis than either neoclassical or overlapping-generations models [s:003]. Building on this, Galí et al. (2007) showed that both price stickiness and rule-of-thumb consumers are necessary to generate a positive private consumption response to spending shocks [s:003]. However, prior work including Galí et al. and Coenen and Straub (2005) focused essentially on lump-sum taxes, ignoring the distortionary tax rates on labor income, capital income, and consumption that actually drive euro-area fiscal policy [s:004]. Additionally, government consumption in national accounts conflates purchases of goods and services with compensation for public employees, a distinction recognized since Rotemberg and Woodford (1992) but rarely modeled separately [s:004].

## 3. What Solution Worked
The authors constructed a New Keynesian DSGE model based on Christiano, Eichenbaum, and Evans (2005), which Smets and Wouters (2003) showed matches euro-area data well, and extended it with three key additions [s:004]. First, they introduced a fraction γ of non-Ricardian households who consume all disposable income each period and cannot access financial or capital markets [s:005]. Second, they modeled distortionary tax rates on labor income, capital income, and consumption, computed as effective average rates on a quarterly basis following Mendoza et al. (1994) [s:004]. Third, they separated government spending into purchases of goods and services (Cg_t) and compensation for public employees (Wt·lg_t), with transfers to households as a third expenditure category [s:011]. Tax rates follow feedback rules that respond to the debt level, consistent with debt-stabilization motives, plus i.i.d. innovation terms representing unexpected policy changes [s:011][s:012]. The model is solved using linear techniques and estimated via Bayesian inference with a Kalman filter on a newly constructed quarterly euro-area dataset covering all six fiscal instruments [s:014][s:015][s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Household split:** A fraction γ of households are non-Ricardian—they have no access to capital or bond markets and consume their entire after-tax labor income plus transfers each period [s:005]. Ricardian households have separable preferences over consumption and leisure with external habit formation, monopoly power in the labor market, and face quadratic wage adjustment costs [s:007][s:006].
2. **Fiscal decomposition:** Government spending is split into goods and services (Cg_t), public employee compensation (Wt·lg_t), and transfers (Trt), with total revenues Tt decomposed into labor income taxes, consumption taxes, and capital income taxes [s:011].
3. **Tax feedback rules:** Each tax rate follows a log-linearized rule responding to the real debt-to-price ratio plus an i.i.d. innovation, capturing debt-stabilization behavior [s:011][s:012].
4. **Monetary policy:** The ECB follows a Taylor-type interest rate rule responding to lagged inflation, contemporaneous output, inflation changes, and output growth [s:013].
5. **Estimation:** The model is log-linearized, mapped to a state-space form, and estimated via Bayesian methods using quarterly euro-area data on output, consumption, investment, inflation, wages, interest rates, and all six fiscal variables [s:014][s:015][s:016].
6. **Key results:** Government spending and public employment shocks have small, short-lived expansionary effects on private consumption; transfers have the biggest impact because they translate one-to-one into disposable income for non-Ricardians; labor income and consumption tax cuts boost consumption and output; capital income tax cuts favor investment and output in the medium run [s:019][s:020][s:021].

## 5. Concrete Walkthrough / Core Equation
Consider the government budget constraint from equation (16): the change in nominal bonds equals government purchases plus public employee compensation plus transfers minus total revenues [s:011]. We verify the revenue identity from equation (17), which decomposes total tax revenues into three components: labor income tax, consumption tax (inclusive of the tax on government purchases), and capital income tax [s:011]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy calibration: steady-state values for euro-area-like economy
W_l = 100.0       # wage bill (Wt * lt)
P_c = 80.0        # private consumption expenditure (Pt * ct)
Cg  = 20.0        # government purchases of goods and services
Rk_k = 50.0       # capital income (Rk_t * kt)
D    = 10.0       # dividends
tau_w = 0.30      # labor income tax rate
tau_c = 0.20      # consumption tax rate
tau_k = 0.25      # capital income tax rate

# Revenue identity from [s:011] eq (17):
# Tt = tau_w * Wt*lt + tau_c/(1+tau_c) * (Pt*ct + Cg) + tau_k * (Rk*kt + D)
T_labor = tau_w * W_l
T_consumption = (tau_c / (1 + tau_c)) * (P_c + Cg)
T_capital = tau_k * (Rk_k + D)
T_total = T_labor + T_consumption + T_capital

# Verify each component sums correctly
assert np.isclose(T_labor, 30.0), f"Labor tax revenue: {T_labor}"
assert np.isclose(T_consumption, (0.20/1.20)*(80.0+20.0)), f"Consumption tax: {T_consumption}"
assert np.isclose(T_capital, 0.25*(50.0+10.0)), f"Capital tax: {T_capital}"
assert np.isclose(T_total, 30.0 + (0.20/1.20)*100.0 + 15.0), f"Total: {T_total}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The model's key predictions are validated against euro-area data through Bayesian posterior estimation: most parameters are well identified, with posteriors either shifted from or tightened around their priors [s:018]. The labor income tax rate's response to debt is well identified because social security contributions have risen over the past twenty years to control social security deficits, a major driver of public debt growth in most European countries [s:018]. However, some parameters are poorly identified—the investment adjustment cost s'', the monetary policy response to inflation ρπ, and to a degree the debt-response coefficients for consumption and capital income tax rates [s:018]. The model's predictions are consistent with a New Keynesian framework but inconsistent with RBC-style models: the positive response of private consumption after a spending shock and the mild increase in real wages after a government purchases shock both contradict RBC predictions [s:020]. The authors note that comparisons with VAR studies and macroeconomic models are complicated because those approaches are either not microfounded or assume certain variables as exogenous, making direct comparison difficult [s:022]. The presence of non-Ricardian consumers has a stabilizing effect on output, as the expansionary effect of a capital income tax cut on capacity utilization and investment is partially offset by reduced employment and disposable income for non-Ricardians [s:021].
