---
schema_version: '2.1'
id: W2149530077
kind: solved_problem
title: Understanding the Effects of Government Spending on Consumption
year: 2007
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 5ade078fd2fd65aeba4f45a26071288039ef7bcd9e24914fa852506a510e2b0d
one_sentence_insight: Adding a fraction of hand-to-mouth consumers who spend their
  entire current income to a sticky-price DSGE model makes consumption rise after
  government spending shocks, matching the data.
the_trick: The authors introduce a fraction λ of "rule-of-thumb" consumers who consume
  all of their current after-tax labor income without intertemporal smoothing, so
  any government-spending-driven rise in employment and wages directly boosts their
  consumption. Combined with sticky Calvo prices and deficit financing, this produces
  a modified aggregate Euler equation where consumption depends positively on employment
  and negatively on taxes, generating a Keynesian multiplier inside a micro-founded
  DSGE framework.
counterfactual: 'Without rule-of-thumb consumers (λ = 0), the model collapses to the
  standard neoclassical prediction: higher government purchases raise hours and lower
  the marginal product of labor, which necessarily implies consumption must drop—the
  opposite of what the data show.'
enabling_conditions:
- A fraction λ > 0 of rule-of-thumb consumers who hand-to-mouth consume current after-tax
  labor income
- Sticky prices via Calvo price-setting (nominal rigidities)
- Deficit financing of government spending (fiscal rule with parameter φ_b)
- Coexistence of optimizing Ricardian households and rule-of-thumb households in the
  same economy
problem_structure:
  objects: Two heterogeneous household types (optimizing Ricardian and rule-of-thumb),
    aggregate consumption, employment, real wages, taxes, government purchases, real
    interest rate, inflation, and a fiscal rule governing debt and tax feedback.
  unknown: The dynamic response functions of aggregate consumption, output, hours,
    and real wages to a government spending shock, and the calibrated value of λ that
    matches empirical impulse responses.
  constraints: All consumers must satisfy their respective budget constraints; optimizing
    households follow a standard Euler equation; rule-of-thumb households consume
    exactly their current after-tax labor income; prices follow Calvo staggered setting;
    monetary policy follows a Taylor rule with φ_π > 1; government debt evolves via
    the fiscal rule.
  objective: Match the empirically observed positive and significant consumption response
    to government spending shocks (consumption multiplier rising from ~0.17 to ~0.95
    over two years) while maintaining internal consistency of a DSGE model.
  regime: Post-war US quarterly data; moderate government spending shocks; a regime
    where sticky prices and deficit financing are both active, placing the model between
    pure RBC (flexible prices, balanced budgets) and pure IS-LM (no micro-foundations).
  invariants: The aggregate resource constraint holds; the labor market clears; the
    government budget constraint is satisfied through the fiscal rule; as λ → 0 the
    model must reduce to the standard Euler equation with σ = 1, Θ_n = 0, Θ_τ = 0.
failed_attempts:
- approach: Standard RBC model with fully optimizing Ricardian agents
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The standard RBC model predicts that a rise in government purchases
    raises hours worked and lowers the marginal product of labor, which under the
    optimizing household's first-order condition necessarily implies consumption must
    drop, contradicting the empirical evidence of a significant consumption increase.
  span: s:002
- approach: Textbook new Keynesian model with only optimizing households and sticky
    prices
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Even with sticky prices, if all consumers are forward-looking Ricardian
    agents who smooth consumption via capital markets, the Euler equation still ties
    consumption to expected future real interest rates rather than to current employment
    or wages, so the model cannot generate the observed comovement of consumption
    and government spending without a non-Ricardian channel.
  span: s:004
- approach: Introducing non-Ricardian households alone without nominal rigidities
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The existence of non-Ricardian households cannot in itself generate
    the observed comovement without also incorporating nominal rigidities, because
    without sticky prices the real interest rate would not respond to fiscal shocks
    in a way that permits the consumption increase.
  span: s:004
operator_interface:
  requires:
  - A single aggregate dynamic equation (e.g., Euler equation) derived from a homogeneous
    optimizing agent
  - A shock whose empirical response contradicts the homogeneous agent's predicted
    sign or magnitude
  - A well-defined sub-population whose behavioral rule is non-optimizing and mechanically
    tied to the shock-transmission variable
  produces:
  - A modified aggregate equation with additional state-dependent terms parameterized
    by the sub-population fraction
  - A continuous interpolation between the original homogeneous prediction (fraction
    → 0) and a qualitatively different regime (fraction > 0)
  - A testable reduced-form coefficient linking the sub-population fraction to observable
    aggregate responses
  conflicts_with:
  - When the sub-population fraction is empirically indistinguishable from zero, the
    operator collapses to the original homogeneous model and adds no explanatory power
  - When the shock does not mechanically move the sub-population's behavioral variable
    (e.g., a pure interest-rate shock with no income effect), the added terms vanish
    and the operator is inert
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a single homogeneous agent type in an equilibrium system
    with a calibrated mixture of two agent types—one optimizing and one mechanically
    reactive—so that the aggregate equation acquires additional state-dependent terms
    parameterized by the reactive fraction, unifying two previously contradictory
    qualitative predictions into a single continuous model.

    '
  before_state: 'A dynamic equilibrium system in which all agents are identical optimizing
    agents following a single first-order condition (Euler equation), producing a
    unique sign prediction for the aggregate response to any exogenous shock.

    '
  obstacle: 'The homogeneous optimizing agent''s first-order condition imposes a necessary
    sign constraint on the aggregate response (e.g., a rise in one policy variable
    must decrease the aggregate outcome), which is contradicted by empirical evidence
    showing the opposite sign.

    '
  transformation: 'Partition the agent population into a fraction λ of mechanically
    reactive agents (whose behavior is a direct function of current state variables)
    and a fraction (1−λ) of optimizing agents. Derive the aggregate equation as a
    weighted combination of the two behavioral rules, yielding a modified aggregate
    equation with additional terms proportional to λ that couple the shock variable
    to the aggregate outcome through the reactive channel.

    '
  invariant_exploited: 'The algebraic identity that the modified aggregate equation
    continuously reduces to the original homogeneous equation as λ → 0 (all added
    terms vanish), ensuring the operator is a strict generalization rather than an
    ad-hoc addition; the sign of each added term is determined by the structural parameters
    and λ, so the direction of the qualitative change is analytically predictable.

    '
  cost_paid: 'One additional free parameter λ must be calibrated to data; the model
    loses the analytical tractability of a single representative agent (the system
    dimension roughly doubles); the added parameters interact nonlinearly, complicating
    identification and increasing sensitivity to calibration choices.

    '
  preconditions:
  - The system must contain a well-defined sub-population whose behavioral rule is
    mechanically (not intertemporally) tied to the shock-transmission variable
  - The original homogeneous model must produce a sign prediction that is empirically
    falsified
  - The sub-population fraction λ must be bounded in (0,1) and empirically identifiable
    from aggregate data
  failure_modes:
  - If λ is too small, the added terms are negligible and the model cannot generate
    a response large enough to match the data
  - If λ is too large, other model implications (e.g., responses of other aggregates)
    become inconsistent with evidence, creating a calibration tension
  - If the shock does not mechanically move the reactive sub-population's behavioral
    variable, the added terms vanish and the operator provides no explanatory gain
    over the original model
sources:
- id: W2149530077
  title: Understanding the Effects of Government Spending on Consumption
  url: https://doi.org/10.1162/jeea.2007.5.1.227
solves:
- P-understanding-the-effects-of-government-spending-on-cons
uses:
- heterogeneous-agent-mixture
- sticky-price-monetary-policymodel
breaks_obstacle:
- homogeneous-agent-euler-equation-blocks-nonstandard-response
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bab1aa934ec6
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 63.56
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Recent empirical evidence shows that consumption *rises* in response to an increase in government spending, a finding that cannot be easily reconciled with existing optimizing business cycle models [s:001].
- **The Trick:** The authors extend the standard new Keynesian model by introducing a fraction λ of "rule-of-thumb" consumers who hand-to-mouth consume their entire current labor income net of taxes, so that any government-spending-driven rise in employment and wages directly boosts their consumption, creating a Keynesian multiplier even within a dynamic stochastic general equilibrium framework [s:004][s:014].
- **Counterfactual:** Without rule-of-thumb consumers (λ = 0), the model collapses to the standard neoclassical prediction: an increase in government purchases raises hours and lowers the marginal product of labor, which necessarily implies that consumption must *drop*—the opposite of what the data show [s:005].

## 1. What Was the Problem?

The central question is what happens to aggregate consumption when government purchases rise, a question of enormous policy importance since consumption is the largest component of aggregate demand and its response is a key determinant of the size of the government spending multiplier [s:002]. The standard RBC model generally predicts a decline in consumption in response to a rise in government spending, while the textbook IS-LM model predicts that consumption should rise, amplifying the expansionary effect on output [s:002]. The empirical evidence decisively favors the IS-LM prediction: the authors' own VAR estimates show that a positive government spending shock leads to a significant increase in consumption, with the response of consumption tracking, almost one-for-one, that of disposable income [s:007]. Their point estimates imply a consumption multiplier going from 0.17 on impact to 0.95 at the end of the second year, while the output multiplier reaches 1.74 at the end of the second year [s:008]. No evidence in the literature points to the large and significant negative consumption response that would be consistent with the predictions of the neoclassical model [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was structural: standard optimizing business cycle models—both RBC and textbook new Keynesian—assume that all consumers are forward-looking Ricardian agents who smooth consumption via access to capital markets [s:001][s:011]. Under these models, a rise in government purchases raises hours worked and, under standard assumptions, lowers the marginal product of labor, which means consumption must drop for the optimizing household's first-order condition to be satisfied [s:005]. A necessary condition for consumption to rise in response to a fiscal expansion is therefore the existence of a simultaneous decline in the wedge μ_t, which motivates the introduction of sticky prices in goods markets and, in one version, imperfectly competitive labor markets [s:005]. But sticky prices alone are not enough: the existence of non-Ricardian households cannot in itself generate the observed comovement without also incorporating nominal rigidities [s:004]. The real bottleneck was the absence of a mechanism that links government spending shocks to consumption through a channel other than the Euler equation of fully optimizing agents—precisely the channel that rule-of-thumb consumers provide [s:014][s:022].

## 3. What Solution Worked

The solution is to extend the standard new Keynesian model with staggered Calvo price setting by adding a fraction λ of rule-of-thumb consumers who consume their current after-tax labor income fully and do not smooth consumption or intertemporally substitute in response to interest rate changes [s:004][s:014]. The remaining fraction (1 − λ) are optimizing Ricardian households with standard log utility and access to capital markets [s:011][s:013]. The interaction of these two household types with sticky prices and deficit financing generates a modified aggregate Euler equation in which aggregate consumption depends positively on aggregate employment (through the coefficient Θ_n) and negatively on taxes accruing to rule-of-thumb consumers (through Θ_τ) [s:021]. When government spending rises, employment and real wages increase, which directly raises rule-of-thumb consumption, which in turn raises aggregate demand, output, and employment further—triggering a multiplier effect analogous to traditional Keynesian models [s:022]. The model's predictions for consumption, output, hours, and the real wage are in line with the existing evidence given plausible calibrations of λ, the degree of price stickiness, and the extent of deficit financing [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Two household types coexist:** A fraction (1 − λ) of infinitely-lived optimizing households with access to capital markets and log utility, and a fraction λ of rule-of-thumb households who consume their current labor income net of taxes, i.e., C_r_t = W_t N_r_t − T_r_t [s:011][s:014].
2. **Aggregate consumption is a weighted average:** c_t = λ c_r_t + (1 − λ) c_o_t, so any shock that moves either group's consumption shifts the aggregate [s:020].
3. **Rule-of-thumb consumption responds to wages and taxes:** In log-linear form, c_r_t = (wN/C_r)(w_t + n_r_t) − (Y/C_r)t_r_t, so a rise in employment or wages directly raises their consumption [s:019].
4. **Optimizing households follow a standard Euler equation:** c_o_t = E_t{c_o_{t+1}} − (r_t − E_t{π_{t+1}}), so their consumption responds only to expected real interest rates [s:019].
5. **Combining yields a modified aggregate Euler equation:** c_t = E_t{c_{t+1}} − σ(r_t − E_t{π_{t+1}}) + Θ_n n_t − Θ_τ τ_r_t, where σ, Θ_n, and Θ_τ are all functions of λ, the Frisch elasticity parameter φ, the steady-state consumption-output ratio γ_c, and the markup μ_p [s:021].
6. **The key channel:** As λ → 0, σ → 1, Θ_n → 0, and Θ_τ → 0, recovering the standard Euler equation; as λ > 0, the employment and tax terms become nonzero, so a government spending shock that raises employment and wages feeds directly into aggregate consumption [s:021][s:022].
7. **Sticky prices are essential:** Without nominal rigidities, the real interest rate would not respond to fiscal shocks in a way that permits the consumption increase; the Calvo price-setting mechanism ensures that the monetary policy rule (Taylor principle φ_π > 1) interacts with the fiscal shock to produce the observed dynamics [s:005][s:017].
8. **Deficit financing matters:** The extent of deficit financing (parameterized by φ_b in the fiscal rule) determines how much taxes must rise to service the debt, which feeds back into rule-of-thumb consumption through Θ_τ [s:017][s:022].

## 5. Concrete Walkthrough / Core Equation

We verify the key algebraic identity for the coefficient Θ_n from the competitive labor market case. The paper defines Θ_n ≡ λ / [Γ(1 − α)(1 + φ)φ] where Γ ≡ 1 / [μ_p φ γ_c + (1 − α)(1 − λ(1 + φ))] [s:021]. We check that Θ_n is positive and increasing in λ, and that it vanishes as λ → 0, consistent with the paper's stated limit [s:021]. We also verify that σ = (1 − λ)Γ[μ_p φ γ_c + (1 − α)] and that σ → 1 as λ → 0 [s:021]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Fixed calibration from plausible parameter ranges in the paper
lam = 0.20       # fraction of rule-of-thumb consumers
alpha = 0.36     # capital share
phi = 1.0        # inverse Frisch elasticity
mu_p = 1.6       # gross frictionless price markup
gamma_c = 0.65   # steady-state consumption-output ratio

# Compute Gamma
Gamma = 1.0 / (mu_p * phi * gamma_c + (1 - alpha) * (1 - lam * (1 + phi)))

# Compute sigma and Theta_n
sigma = (1 - lam) * Gamma * (mu_p * phi * gamma_c + (1 - alpha))
Theta_n = lam / (Gamma * (1 - alpha) * (1 + phi) * phi)

# Verify sigma is positive and less than 1 for lam > 0
assert sigma > 0, "sigma must be positive"
assert sigma < 1, "sigma should be less than 1 when lam > 0"

# Verify Theta_n is positive
assert Theta_n > 0, "Theta_n must be positive"

# Verify limits: as lam -> 0, sigma -> 1 and Theta_n -> 0
lam_zero = 0.0
Gamma_zero = 1.0 / (mu_p * phi * gamma_c + (1 - alpha))
sigma_zero = (1 - lam_zero) * Gamma_zero * (mu_p * phi * gamma_c + (1 - alpha))
Theta_n_zero = lam_zero / (Gamma_zero * (1 - alpha) * (1 + phi) * phi)
assert np.isclose(sigma_zero, 1.0), "sigma must equal 1 when lam=0"
assert np.isclose(Theta_n_zero, 0.0), "Theta_n must equal 0 when lam=0"
```

[d:toy_check]

## 6. Verification & Where It Breaks

The model's predictions are verified against multiple empirical identification strategies. The authors' own VAR estimates show a government spending multiplier on output of 0.78 on impact and 1.74 at the end of the second year, with a consumption multiplier going from 0.17 on impact to 0.95 at the end of the second year [s:008]. These results are robust to alternative VAR specifications including four versus eight variables, different sample periods, and alternative definitions of government spending [s:008]. The evidence from Blanchard and Perotti (2002) and Fatás and Mihov (2001) also finds positive consumption responses [s:006]. However, the model faces limits: Mountford and Uhlig (2004) find that government spending shocks hardly change consumption—the response is small and insignificant [s:009]. Ramey and Shapiro (1998) find that nondurable consumption displays a slight, though hardly significant, decline [s:009]. The model also does not naturally account for "non-Keynesian effects" during large fiscal consolidations, though the evidence on those episodes is mixed and cuts in government spending raise both output and consumption on average [s:010]. The critical parameter is λ: if the fraction of rule-of-thumb consumers is too small, the model cannot generate a consumption response large enough to match the data, and if it is too large, other model implications (such as the response of investment and the real wage) may become inconsistent with the evidence [s:005].
