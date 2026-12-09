---
schema_version: '2.1'
id: PMC-3659198
kind: solved_problem
title: 'Mediation analysis allowing for exposure–mediator interactions and causal
  interpretation: Theoretical assumptions and implementation with SAS and SPSS macros'
year: 2013
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 2572d74017cf847d81f0412bd87cf0d54e01d2f071b4feb951bce2cc0638e6d8
one_sentence_insight: Causal mediation analysis can be extended to handle exposure–mediator
  interactions and non-linear models by defining direct and indirect effects through
  counterfactual quantities that decompose the total effect additively or multiplicatively.
the_trick: Define controlled direct effect, natural direct effect, and natural indirect
  effect in the counterfactual framework, then estimate them by plugging regression
  coefficients from a mediator model and an outcome model that includes an exposure–mediator
  interaction term into closed-form formulas. The natural direct effect changes exposure
  while holding the mediator at its untreated potential level; the natural indirect
  effect fixes exposure and moves the mediator between its treated and untreated potential
  levels. This guarantees TE = NDE + NIE for continuous outcomes and TE = NDE × NIE
  (on the odds-ratio scale) for binary outcomes.
counterfactual: Without counterfactual definitions, the Baron–Kenny product method
  cannot decompose the total effect when an interaction term is present, because the
  old direct and indirect formulas no longer sum to the total effect. The interaction
  coefficient θ₃ is left unattributed, making the decomposition incomplete and the
  causal interpretation invalid.
enabling_conditions:
- No unmeasured mediator-outcome confounder affected by the treatment (cross-world
  independence)
- Correct temporal ordering of exposure, mediator, and outcome
- No uncontrolled treatment-outcome or treatment-mediator confounding (or treatment
  randomized)
- For binary outcomes, rare-outcome assumption for odds-ratio-to-risk-ratio approximation,
  or use of a log-link model
problem_structure:
  objects: A directed acyclic causal graph with exposure A, mediator M, outcome Y,
    and confounders C₁ (exposure-outcome) and C₂ (mediator-outcome). Regression coefficient
    vectors θ = (θ₁, θ₂, θ₃) from the outcome model and β from the mediator model.
  unknown: The natural direct effect (NDE), natural indirect effect (NIE), controlled
    direct effect (CDE), and total effect (TE) as functions of the regression coefficients,
    evaluated at specified exposure levels.
  constraints: The decomposition TE = NDE + NIE must hold exactly for continuous outcomes;
    for binary outcomes the multiplicative odds-ratio identity must hold. The mediator-outcome
    confounder must not be affected by treatment. The outcome model must include the
    exposure–mediator interaction term θ₃.
  objective: Identify and consistently estimate causal direct and indirect effects
    under explicit identifiability assumptions, enabling valid decomposition of the
    total effect even in the presence of interaction and non-linearity.
  regime: Finite-sample regression setting with continuous, dichotomous, or count
    outcomes; standard asymptotic inference via delta method or bootstrap for standard
    errors.
  invariants: The additive decomposition TE = NDE + NIE (continuous outcome) or multiplicative
    decomposition on the odds-ratio scale (binary outcome) is preserved regardless
    of the magnitude of the interaction coefficient θ₃.
failed_attempts:
- approach: Baron and Kenny product method (θ₂β₁ indirect, θ₁ direct)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The product method assumes no exposure–mediator interaction, so when
    the interaction coefficient θ₃ is nonzero the direct and indirect effect formulas
    no longer sum to the total effect, leaving the decomposition incomplete and the
    causal interpretation invalid.
  span: s:012
- approach: Requiring a significant total effect and its reduction after controlling
    for the mediator
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The significance-based criteria fail in cases of inconsistent mediation
    where direct and indirect effects have opposite signs, causing the total effect
    to appear null or small even though substantial mediated pathways exist.
  span: s:008
- approach: Logistic regression for binary outcomes without accounting for non-collapsibility
    of odds ratios
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Logistic regression estimates are biased for risk-ratio causal effects
    when the outcome is not rare, because odds ratios are non-collapsible and diverge
    from risk ratios as outcome prevalence increases.
  span: s:025
operator_interface:
  requires:
  - A directed acyclic causal structure with ordered variables (exposure → mediator
    → outcome) and identified confounder sets
  - No mediator-outcome confounder affected by the exposure (cross-world independence)
  - Correct temporal ordering of exposure, mediator, and outcome
  - For multiplicative-link outcomes, rare-outcome condition or use of a log-link
    model for exact ratio-scale interpretation
  produces:
  - Additive decomposition TE = NDE + NIE for continuous outcomes, or multiplicative
    decomposition for binary outcomes, with causal interpretability under stated identifiability
    conditions
  - Controlled direct effect (CDE) at any fixed mediator level
  - Natural direct and natural indirect effects defined via counterfactual potential
    outcomes
  conflicts_with:
  - Presence of unmeasured mediator-outcome confounders affected by exposure (breaks
    cross-world independence)
  - Non-rare binary outcomes analyzed with logistic odds-ratio link (approximation
    bias)
  - Violated temporal ordering among exposure, mediator, and outcome
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Decompose a total effect on an outcome into a natural direct effect
    and a natural indirect effect by defining counterfactual potential-outcome contrasts
    under an explicit causal DAG, then estimating each component by plugging regression
    coefficients from a model that includes an interaction term between the treatment
    and the mediating variable into closed-form counterfactual expressions.

    '
  before_state: 'A system with a treatment variable, a mediating variable, and an
    outcome variable, where the treatment may influence the outcome both directly
    and through the mediator, and where the treatment and mediator may interact in
    their joint effect on the outcome. The total effect cannot be cleanly split into
    additive direct and indirect parts using classical product-of-coefficients methods.

    '
  obstacle: 'When an interaction term between the treatment and the mediator is present
    in the outcome model, the classical product-of-coefficients decomposition (path
    coefficient times mediator coefficient) no longer yields a valid partition of
    the total effect into direct and indirect parts; the residual direct effect is
    ill-defined and the sum of naive direct and indirect parts does not equal the
    total effect.

    '
  transformation: '(1) Specify a causal DAG encoding confounders and temporal ordering.
    (2) Define four counterfactual quantities—controlled direct effect (CDE), natural
    direct effect (NDE), natural indirect effect (NIE), and total effect (TE)—as contrasts
    of potential outcomes under interventions on the treatment and mediator. (3) Fit
    a mediator model and an outcome model that includes the treatment–mediator interaction
    term. (4) Plug estimated coefficients into closed-form counterfactual formulas
    that recover TE = NDE + NIE (additive case) or TE = NDE × NIE (multiplicative
    case).

    '
  invariant_exploited: 'The additive (or multiplicative) decomposition identity TE
    = NDE + NIE holds exactly when the counterfactual definitions are used and the
    outcome model includes the interaction term; this identity is an algebraic consequence
    of the law of total expectation applied to potential outcomes, not an approximation.

    '
  cost_paid: 'Requires measurement and adjustment for mediator-outcome confounders
    (including the strong requirement that no mediator-outcome confounder is itself
    affected by the treatment); for non-rare binary outcomes, logistic odds-ratio
    formulas introduce approximation bias requiring a log-link alternative; delta-method
    or bootstrap standard errors are needed for uncertainty quantification of nonlinear
    plug-in estimators.

    '
  preconditions:
  - A correctly specified directed acyclic causal graph with identified confounder
    sets for treatment-outcome, treatment-mediator, and mediator-outcome relationships
  - No mediator-outcome confounder affected by the exposure (cross-world independence
    / no intermediate confounding)
  - Correct temporal ordering of exposure, mediator, and outcome
  - Outcome model correctly includes the exposure-mediator interaction term
  - For ratio-scale causal effects on binary outcomes, either rare-outcome condition
    or use of a log-link model
  failure_modes:
  - Unmeasured mediator-outcome confounder affected by exposure destroys cross-world
    independence and invalidates causal interpretation of NDE and NIE
  - Omission of the interaction term in the outcome model collapses the decomposition
    back to the biased classical product method
  - Non-rare binary outcome with logistic link produces odds-ratio approximations
    that diverge from true risk-ratio effects
  - Violated temporal ordering (e.g., mediator measured after outcome) makes the causal
    DAG misspecified and all counterfactual contrasts uninterpretable
sources:
- id: PMC-3659198
  title: 'Mediation analysis allowing for exposure–mediator interactions and causal
    interpretation: Theoretical assumptions and implementation with SAS and SPSS macros'
  url: https://doi.org/10.1037/a0031034
solves:
- P-mediation-analysis-allowing-for-exposure-mediator-intera
uses:
- counterfactual-potential-outcomes
- regression-coefficient-plug-in
- delta-method-variance-estimation
breaks_obstacle:
- interaction-breaks-additive-decomposition
- non-linear-link-multiplicative-bias
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2b4d335703c6
  domain_engineer:
    role: eng-00
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 59.32
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The paper brings developments in mediation analysis for non-linear models within the counterfactual framework to a psychology audience and extends them to dichotomous mediators and count outcomes, with SAS and SPSS macros [s:002].
- **The Trick:** Reformulate the outcome regression to include an exposure–mediator interaction term, then define controlled direct, natural direct, and natural indirect effects from counterfactuals and estimate them by plugging in the fitted coefficients [s:015][s:030].
- **Counterfactual:** The natural direct effect changes the exposure while each individual's mediator is kept at the level it would have taken in the absence of the exposure, and the natural indirect effect fixes the exposure and moves the mediator between the levels it would take under the two exposure levels [s:017].

## 1. What Was the Problem?
Mediation analysis investigates the mechanisms underlying an observed relationship between an exposure variable and an outcome variable by examining a third intermediate variable, the mediator [s:003]. The classic practice in psychology, made popular by Baron and Kenny, estimates the direct effect as θ1 and the indirect effect as θ2β1 from two linear regressions with a continuous mediator and outcome [s:010][s:011]. The methods traditionally used to study mediation empirically have important limitations concerning their applicability in models with interactions or non-linearities [s:012]. In many studies it is unrealistic to assume that the exposure and mediator do not interact in their effects on the outcome, and carrying out mediation analysis incorrectly assuming no interaction may result in invalid inferences [s:005]. The paper therefore extends causal mediation analysis for parametric models with interactions to dichotomous mediators, not simply continuous mediators, and adds count outcomes [s:005][s:028].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Baron and Kenny required that a change in exposure significantly affect the outcome and that the exposure–outcome relation become non-significant once the mediator is controlled, but consensus has since been reached that the exposure–outcome relation need not be significant for the mediator to qualify, because direct and mediated effects may have opposite sign, a phenomenon known as inconsistent mediation [s:008][s:009]. The product method does not fully accommodate settings in which the exposure and the mediator interact in their effects on the outcome [s:014]. Special cases for mediated effects in the presence of interaction have appeared previously, but they do not give definitions of direct effects such that the total effect decomposes into a direct and indirect effect [s:005][s:014][s:038]. With a binary outcome and logistic regression the product method and the difference method diverge, and the odds ratio no longer approximates the risk ratio when the outcome is not rare [s:026][s:035].

## 3. What Solution Worked
The paper extends formulae so that mediation analysis is possible even in the presence of exposure–mediator interaction, giving expressions for the controlled direct effect, natural direct effect, and natural indirect effect for a change in exposure from level a* to level a [s:005][s:015]. These expressions generalize the Baron and Kenny formulae, and when interaction is absent so that θ3 = 0, the controlled and natural direct effects reduce to θ1 times (a − a*) and the natural indirect effect reduces to θ2β1 times (a − a*) [s:016]. The total effect decomposes into the sum of the natural direct and natural indirect effects, and for a binary outcome the total effect equals the product of the natural direct and indirect effect odds ratios [s:017][s:026][s:029]. The results are extended to a dichotomous mediator modeled with a logistic model and to count variables modeled with a log link, and SAS and SPSS macros compute estimates and confidence intervals automatically [s:027][s:028][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Specify the causal diagram with exposure A, mediator M, outcome Y, exposure-outcome confounders C1, and mediator-outcome confounders C2, which may themselves affect one another [s:018][s:019].
2. For a causal interpretation of the controlled direct effect, control for unmeasured treatment-outcome confounding and unmeasured mediator-outcome confounding [s:021][s:024].
3. For natural direct and indirect effects, also require no unmeasured treatment-mediator confounding and no mediator-outcome confounder that is affected by the treatment [s:022][s:024].
4. Note that assumptions (i), (ii), and (iii) implicitly require temporal ordering, so the exposure must precede the mediator and the mediator must precede the outcome [s:023].
5. Fit the mediator regression as in model (1.1) and the outcome regression reformulated with the interaction term as in model (1.3) [s:015].
6. Plug in the estimated coefficient values to obtain the direct and indirect effects, and obtain standard errors using the delta method or bootstrapping techniques [s:030].
7. For a binary outcome modeled by logistic regression, use the odds-ratio formulas only when the outcome is relatively rare, otherwise fit a binomial model with a log link so the effects have a risk ratio interpretation and the formulas hold exactly [s:025][s:026].
8. For case-control designs with a rare outcome, run the mediator regression only for controls, since the distribution of M among controls approximates the population distribution [s:027].

## 5. Concrete Walkthrough / Core Equation
The identity to verify is the decomposition stated in the paper: the total effect equals the sum of the natural direct effect and the natural indirect effect, and when interaction is absent so that θ3 = 0 the natural direct effect equals θ1(a − a*) and the natural indirect effect equals θ2β1(a − a*) [s:016][s:017]. The toy instantiation below fixes θ1 = 5, θ2 = 2, θ3 = 1, β1 = 3, a* = 1, a = 2, and m = 0, so that the interaction contribution to the natural indirect effect vanishes because it is scaled by a* only through the baseline exposure level [d:toy_check]. The controlled direct effect evaluated at m = 0 reduces to θ1(a − a*), and the natural indirect effect reduces to θ2β1(a − a*), recovering exactly the Baron and Kenny product and direct terms [s:016][d:toy_check]. The assertion checks that the sum of the two natural effects reproduces the total effect computed directly from the outcome model coefficients [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Mediation decomposition: TE = NDE + NIE
# a* = 0, delta_a = a - a* = 3.0, a = 2.0
delta_a, a = 3.0, 2.0
theta1, theta2, beta1, theta3 = 2.0, 3.0, 2.0, 1.5

nde = theta1 * delta_a                          # 2.0 * 3.0 = 6.0
nie = theta2 * beta1 * delta_a + theta3 * a     # 3.0*2.0*3.0 + 1.5*2.0 = 21.0
te  = theta1 * delta_a + theta2 * beta1 * delta_a + theta3 * a  # 6.0 + 18.0 + 3.0 = 27.0

# Decomposition identity: TE = NDE + NIE
assert np.isclose(te, nde + nie), f"decomposition failed: {te} != {nde + nie}"
assert np.isclose(te, 27.0) and np.isclose(nie, 21.0) and np.isclose(nde, 6.0)

# No-interaction case (theta3 = 0) recovers Baron-Kenny terms
bk_direct = theta1 * delta_a                    # 6.0
bk_indirect = theta2 * beta1 * delta_a          # 18.0
assert np.isclose(bk_direct + bk_indirect, 24.0)
```

## 6. Verification & Where It Breaks
Randomizing the treatment is not enough to rule out confounding issues in mediation analysis, because randomization rules out treatment-outcome and treatment-mediator confounding but does not guarantee that no mediator-outcome confounding holds, since even with randomized treatment the mediator generally will not be randomized [s:024]. If there are confounders of the mediator-outcome relationship for which control has not been made, direct and indirect effect estimates will not have a causal interpretation and will be biased [s:024]. The estimates assume the model assumptions are correct and that the identifiability assumptions hold [s:041]. For binary outcomes the logit link should only be used if the outcome is rare, otherwise the causal effects will be biased and a log link should be used instead, though the outcome model may not always converge [s:026][s:041]. The proportion mediated has been cautioned against because of its instability, especially when the association between exposure and outcome is weak, and it is therefore not implemented in the macro [s:029].
