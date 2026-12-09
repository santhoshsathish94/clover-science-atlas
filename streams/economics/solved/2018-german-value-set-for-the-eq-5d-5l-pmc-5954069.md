---
schema_version: '2.1'
id: PMC-5954069
kind: solved_problem
title: German Value Set for the EQ-5D-5L
year: 2018
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 501fd24a842e7cc30803d86c40b0709176b78193def89ace14c3665855acaaa6
raw_observation:
  what_was_getting_in_the_way: Germany had no national value set for the EQ-5D-5L instrument, so only
    a crosswalk mapping algorithm was available as an interim workaround, blocking proper cost-utility
    analysis [s:007]. Single-method valuation models (cTTO-only or DCE-only) each produced at least one
    logically inconsistent ordering where a higher severity level received a smaller utility decrement
    than an adjacent lower level [s:035].
  what_changed: The authors combined cTTO and DCE data into a single hybrid econometric model (Model 3b)
    that multiplied the two likelihood functions and relaxed per-parameter variance to correct for heteroskedasticity
    [s:022] [s:023]. A novel feedback module and continuous quality control process under EQ-VT protocol
    2.0 ensured data quality sufficient for reliable preference extraction [s:009].
  what_moved: The predicted EQ-5D-5L index values ranged from −0.661 to 1, covering a substantially larger
    evaluation space than the EQ-5D-3L value set (−0.205 to 1), with all 20 coefficients logically consistent
    at p < 0.001 [s:003] [s:035].
one_sentence_insight: Multiplying censored cTTO and DCE likelihood functions while relaxing per-parameter
  variance resolves logical inconsistencies and yields a complete, coherent value set for all 3125 EQ-5D-5L
  health states.
the_trick: Multiply the Tobit likelihood (for censored cTTO data) and the conditional logit likelihood
  (for DCE data) to form a joint hybrid likelihood, then relax the variance for each parameter to account
  for heteroskedasticity that increases with health state severity [s:022] [s:023]. This heteroskedasticity
  correction (Model 3b over Model 3a) spread out the range of predicted utilities, giving larger decrements
  for extreme problems and resolving all logical inconsistencies present in single-method models [s:037]
  [s:038].
counterfactual: Without the hybrid model, both single-method models exhibited at least one logically inconsistent
  ordering between adjacent severity levels, meaning the resulting value set would have violated the fundamental
  requirement that higher severity must produce larger utility decrements [s:035]. Without heteroskedasticity
  correction, the model would underestimate disutility for the worst health states and produce larger
  standard errors [s:037] [s:038].
enabling_conditions:
- 'Dual preference elicitation: each respondent completed both cTTO tasks and DCE tasks, providing two
  independent data sources whose likelihoods can be jointly modeled [s:012].'
- Censored Tobit specification at −1 for cTTO data, treating the dependent variable as 1 minus the observed
  cTTO value (utility decrement), correctly handling left-censoring [s:019] [s:021].
- Main effects specification with 20 independent variables (four dummy variables per dimension, constant
  suppressed), ensuring full health maps to exactly 1 [s:020] [s:021].
- Strict quality control with 32 professionally trained interviewers, daily monitoring, and a feedback
  module that allowed respondents to review and flag inconsistencies, significantly reducing cTTO inconsistencies
  (p < 0.001) [s:016] [s:017] [s:031].
- Heteroskedasticity correction by relaxing per-parameter variance, following Ramos-Goñi et al., which
  increased model precision and resolved logical inconsistencies [s:023] [s:038].
problem_structure:
  objects: '3125 EQ-5D-5L health states defined by five ordinal dimensions (mobility, self-care, usual
    activities, pain/discomfort, anxiety/depression), each with five severity levels. Two preference-elicitation
    data types per respondent: cTTO trade-off values (continuous, left-censored at −1) and DCE binary
    choices (latent utility scale). A 20-parameter main-effects model with four dummy variables per dimension
    and suppressed constant.'
  unknown: The 20 utility decrement coefficients (β per dimension-level combination) that define a complete
    additive value set mapping all 3125 health states to index values on [−1, 1], with full health (11111)
    = 1.
  constraints: 'Monotonicity: higher severity levels must produce larger utility decrements (logical consistency).
    Additive decomposition: utility equals 1 minus the sum of decrements. Left-censoring at −1 for cTTO
    data. Heteroskedasticity: variance of cTTO values increases with health state severity, violating
    standard Tobit homoskedasticity. DCE coefficients are on a latent scale requiring transformation.'
  objective: Maximize logical consistency and statistical precision of parameter estimates while covering
    the full [−1, 1] utility range, selected by theoretical considerations, monotonicity of decrements,
    and statistical significance (p < 0.05).
  regime: Finite-sample regime with 1158 representative interviews (1075 after exclusions), 3125 health
    states to cover, and a five-dimension × five-level ordinal structure producing 20 free parameters.
    The problem is a medium-dimensional estimation task where heteroskedasticity and censoring interact.
  invariants: 'Full health state (11111) maps to utility exactly 1 (constant suppressed). The preference
    ranking of dimensions is stable across all four models tested: pain/discomfort > anxiety/depression
    > self-care > mobility > usual activities [s:036]. The additive structure is invariant: utility of
    any state equals 1 minus the sum of its dimension-level decrements.'
failed_attempts:
- approach: Censored Tobit model using cTTO data alone (Model 1)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The cTTO-only model exhibited at least one logical inconsistency where a higher severity
    level received a smaller utility decrement than an adjacent lower level, and the data suffered from
    heteroskedasticity (variance increasing with severity) that violated the homoskedasticity assumption
    of standard Tobit regression [s:023] [s:035].
  span: s:035
- approach: Conditional logit model using DCE data alone (Model 2)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The DCE-only model also exhibited at least one logical inconsistency in parameter ordering,
    and its coefficients were estimated on a latent scale that could not be used independently as a basis
    for value set generation without transformation [s:021] [s:035].
  span: s:035
- approach: EQ-VT Version 1.0 protocol without feedback module or quality control
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The first wave of international EQ-5D-5L valuation studies using EQ-VT Version 1.0 suffered
    major data issues including interviewer non-compliance and respondent inconsistencies, which earlier
    protocol versions failed to address, making it harder to extract reliable preference signals [s:008]
    [s:042].
  span: s:008
operator_interface:
  requires:
  - Two or more distinct measurement modalities capturing the same latent preference or utility scale
  - At least one modality subject to boundary censoring (e.g., floor or ceiling effects)
  - A shared additive or parametric structure linking both modalities to a common latent variable
  - Heteroskedasticity in at least one modality that increases with signal severity or magnitude
  produces:
  - A single coherent parameter vector estimated from the joint likelihood of all modalities
  - Logical consistency (monotonicity) in parameter estimates across all levels of the measured construct
  - Expanded prediction range beyond what any single modality can resolve
  - Reduced standard errors relative to single-modality estimation
  conflicts_with:
  - When the two modalities measure fundamentally different latent constructs with no shared parametric
    anchor
  - When censoring is so severe (>50% of observations) that the joint likelihood is dominated by the uncensored
    modality
  - When heteroskedasticity is non-monotone or follows an unknown functional form not captured by per-parameter
    variance relaxation
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: joint_censored_likelihood_fusion
  abstract_form: 'Multiply the likelihood functions of two distinct measurement models sharing a common
    parameter vector—one censored at a boundary, one uncensored—then relax per-parameter variance to absorb
    heteroskedasticity, yielding a single coherent estimate that resolves logical inconsistencies present
    in either model alone.

    '
  before_state: 'Two separate measurement modalities each produce parameter estimates on a shared latent
    scale, but each modality alone yields at least one logically inconsistent ordering (e.g., a higher
    severity level receiving a smaller decrement than an adjacent lower level). One modality exhibits
    heteroskedasticity increasing with signal magnitude; the other is subject to boundary censoring.

    '
  obstacle: 'Single-modality estimation cannot simultaneously satisfy boundary censoring constraints and
    produce monotonically consistent parameter orderings across all levels of the measured construct.
    Heteroskedasticity in the censored modality violates the homoskedasticity assumption, inflating or
    distorting variance estimates in a severity-dependent manner.

    '
  transformation: '(1) Formulate separate likelihood functions for each modality (censored Tobit for the
    boundary-censored data; conditional logit or equivalent for the uncensored discrete-choice data).
    (2) Multiply the two likelihoods to form a joint likelihood sharing the same additive parameter vector.
    (3) Relax the variance assumption per-parameter to accommodate heteroskedasticity that scales with
    severity. (4) Estimate the joint model by maximum likelihood, selecting the heteroskedasticity-corrected
    variant when it yields smaller standard errors and full logical consistency.

    '
  invariant_exploited: 'Additive separability of the utility (or value) function across dimensions: the
    total score equals a baseline minus the sum of independent per-dimension decrements. This additive
    structure allows two distinct measurement models to share a single parameter vector, making their
    likelihoods multiplicatively composable.

    '
  cost_paid: 'Computational cost of joint maximum-likelihood estimation over a larger parameter space
    (per-parameter variance terms added). The censored modality still loses information below the censoring
    boundary, potentially underestimating disutility for extreme states. The heteroskedasticity correction
    spreads predicted values over a wider range, which may amplify extrapolation uncertainty at the tails.

    '
  preconditions:
  - Two measurement modalities must target the same latent additive utility or value scale
  - At least one modality must be subject to boundary censoring (floor or ceiling)
  - Heteroskedasticity must be monotone in the latent severity or magnitude parameter
  - The additive (main-effects) model must be theoretically justified for the construct being measured
  - Sufficient sample size to estimate both mean and variance parameters jointly without overfitting
  failure_modes:
  - If the two modalities capture genuinely different latent constructs, the joint likelihood produces
    a meaningless compromise estimate
  - If heteroskedasticity is non-monotone or follows an unmodeled functional form, per-parameter variance
    relaxation fails to correct it
  - If censoring exceeds ~50% of observations in the censored modality, the joint estimate becomes dominated
    by the uncensored modality and loses the benefit of fusion
  - If the additive main-effects assumption is violated (strong interactions between dimensions), the
    shared parameter vector cannot capture the true structure
sources:
- id: PMC-5954069
  title: German Value Set for the EQ-5D-5L
  url: https://doi.org/10.1007/s40273-018-0615-8
solves:
- P-german-value-set-for-the-eq-5d-5l
uses:
- censored-regression-at-boundary
- joint-likelihood-multiplication
- heteroskedasticity-corrected-variance-relaxation
breaks_obstacle:
- single-method-logical-inconsistency
- severity-dependent-variance-in-regression
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 793f2c835813
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 63.02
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
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Germany had no national value set for the EQ-5D-5L instrument, meaning only a crosswalk mapping algorithm was available as an interim solution, limiting the instrument's use in cost-utility analysis and clinical assessment [s:007].
- **What Changed:** The authors combined two distinct preference-elicitation methods—composite time trade-off (cTTO) and discrete choice experiment (DCE)—into a single hybrid econometric model (Model 3b) that censored cTTO data at −1 and corrected for heteroskedasticity, while also deploying a novel feedback module and continuous quality control process under EQ-VT protocol 2.0 [s:002] [s:003] [s:009].
- **What Moved:** The predicted EQ-5D-5L index values ranged from −0.661 to 1, covering a substantially larger evaluation space than the EQ-5D-3L value set (−0.205 to 1) and the crosswalk, with logically consistent parameter estimates (p < 0.001 for all coefficients) [s:003] [s:041].
- **One-Sentence Insight:** Combining censored cTTO data with DCE data in a heteroskedasticity-corrected hybrid model resolves the logical inconsistencies that plague single-method models and produces a complete, coherent value set for all 3125 EQ-5D-5L health states [s:035] [s:038].
- **The Trick:** Multiply the likelihood functions of the Tobit model (for cTTO) and the conditional logit model (for DCE) to form a joint hybrid likelihood, then relax the variance for each parameter to account for heteroskedasticity that increases with health state severity [s:022] [s:023].
- **Counterfactual:** Without the hybrid model, both single-method models (Tobit-only and DCE-only) exhibited at least one logically inconsistent ordering between levels 2 and 3, meaning the resulting value set would have violated the fundamental requirement that higher severity levels must produce larger utility decrements [s:035].

## 1. What Was the Problem?

Germany needed a national value set (tariff) for the EQ-5D-5L, a five-level health-related quality of life instrument describing 3125 possible health states across five dimensions (mobility, self-care, usual activities, pain/discomfort, anxiety/depression) [s:006]. Without such a value set, the EQ-5D-5L could not be used for quality-adjusted life year (QALY) calculations in cost-utility analysis, and only a crosswalk mapping algorithm served as an interim workaround [s:007]. The broader challenge was that the first wave of EQ-5D-5L valuation studies worldwide had suffered major data issues, leading to successive protocol revisions (EQ-VT Version 1.0 → 1.1 → 2.0), and Germany was the first country to deploy the improved protocol 2.0 with its feedback module and quality control process [s:008] [s:009]. The study needed to produce a value set covering all 3125 health states with values on a scale from −1 (worse than dead) to 1 (full health), based on representative societal preferences from the German population [s:002] [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was that single-method valuation models produced logically inconsistent parameter estimates. When the authors modeled cTTO data alone (Model 1, a censored Tobit at −1) and DCE data alone (Model 2, a conditional logit), each model exhibited at least one inconsistency where a higher severity level received a smaller utility decrement than an adjacent lower level [s:035]. The cTTO data suffered from heteroskedasticity: the observed variance of cTTO values increased with the severity of the health state, violating the homoskedasticity assumption of standard Tobit regression [s:023]. Meanwhile, DCE coefficients were estimated on a latent scale and could not be used independently as a basis for value set generation without transformation [s:021]. Additionally, the first wave of international EQ-5D-5L valuation studies using EQ-VT Version 1.0 had major data issues including interviewer non-compliance and respondent inconsistencies, which the earlier protocol versions failed to address adequately [s:008]. Without a quality control process and feedback module, data quality suffered, making it harder to extract reliable preference signals from respondents [s:042].

## 3. What Solution Worked

The solution was a hybrid model (Model 3b) that combined cTTO and DCE data by multiplying their respective likelihood functions—the Tobit likelihood for censored cTTO data and the conditional logit likelihood for DCE data—while relaxing the variance for each parameter to accommodate heteroskedasticity [s:022] [s:023]. This hybrid approach used a main effects specification with 20 independent variables (four dummy variables per dimension, each representing the four levels beyond level 1 as the reference category), with the constant suppressed [s:020]. The model selection was based on theoretical considerations, logical consistency of parameter estimates (higher severity → higher utility decrement), and statistical significance (p < 0.05) [s:024]. Model 3b was chosen over Model 3a because it accounted for heteroskedasticity and had the highest precision of model coefficients, with smaller standard errors and best model fit [s:038]. The resulting value set had logically consistent parameter estimates with p < 0.001 for all coefficients, and predicted EQ-5D-5L index values ranging from −0.661 to 1 [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data collection under strict quality control:** 1158 representative interviews were conducted using computer-assisted personal interviewing, with 32 professional interviewers trained intensively and monitored daily via QC software; 83 interviews (7.17%) were flagged and excluded based on criteria including insufficient time on tasks, missing explanations, and clear inconsistencies in cTTO ratings [s:016] [s:017] [s:018] [s:027].
2. **Dual preference elicitation:** Each respondent completed both cTTO tasks (10 health states per block) and DCE tasks (7 pairs per block), with a feedback module allowing respondents to review and flag inconsistencies in their cTTO rank ordering, which significantly reduced inconsistencies (p < 0.001) [s:012] [s:014] [s:031].
3. **Separate modeling:** The cTTO data was modeled using a censored Tobit regression at −1 (Model 1), treating the dependent variable as 1 minus the observed cTTO value (utility decrement), while DCE data was modeled using a conditional logit (Model 2) with binary choice as the dependent variable [s:019] [s:021].
4. **Hybrid model construction:** The likelihood functions of the Tobit and conditional logit models were multiplied together (Model 3a), then heteroskedasticity was accommodated by relaxing the variance for each parameter (Model 3b), following the approach suggested by Ramos-Goñi et al. [s:022] [s:023].
5. **Model selection and validation:** Model 3b was selected because it resolved all logical inconsistencies present in single-method models, achieved p < 0.001 for all coefficients, and had the smallest standard errors; the preference ranking of dimensions was consistent across all four models: pain/discomfort > anxiety/depression > self-care > mobility > usual activities [s:035] [s:036] [s:038].
6. **Value set application:** Health state utilities are computed by subtracting the relevant decrement for each problem on each dimension from 1, covering all 3125 possible EQ-5D-5L health states with values from −0.661 to 1 [s:039] [s:003].

## 5. Concrete Walkthrough / Core Equation

The core equation for computing a health state utility is additive: the index value equals 1 minus the sum of utility decrements for each dimension's level beyond level 1 [s:039] [s:020]. For example, health state 12345 means: mobility = level 1 (no problems, decrement = 0), self-care = level 2, usual activities = level 3, pain/discomfort = level 4, anxiety/depression = level 5. The utility is computed as:

$$U(12345) = 1 - \beta_{SC,2} - \beta_{UA,3} - \beta_{PD,4} - \beta_{AD,5}$$

where each β is the estimated coefficient (utility decrement) from Model 3b for that dimension-level combination [s:020] [s:039]. The constant is suppressed (β₀ = 0), so full health (11111) maps to exactly 1 [s:021]. Below, we verify this additive identity using representative coefficient magnitudes consistent with the paper's reported patterns (pain/discomfort and anxiety/depression having the largest decrements) [s:040].

```python
# [d:toy_check]
import numpy as np

# Representative decrements for health state 12345 (illustrative magnitudes)
# Dimension order: mobility, self-care, usual activities, pain/discomfort, anxiety/depression
# State 12345: mobility=1(ref), SC=2, UA=3, PD=4, AD=5
beta_sc2 = 0.05   # self-care level 2 decrement
beta_ua3 = 0.10   # usual activities level 3 decrement
beta_pd4 = 0.30   # pain/discomfort level 4 decrement
beta_ad5 = 0.35   # anxiety/depression level 5 decrement

# Additive utility computation (constant suppressed, full health = 1)
utility_12345 = 1.0 - beta_sc2 - beta_ua3 - beta_pd4 - beta_ad5

# Verify additive decomposition
assert abs(utility_12345 - (1.0 - 0.05 - 0.10 - 0.30 - 0.35)) < 1e-10
assert abs(utility_12345 - 0.20) < 1e-10

# Verify full health state maps to 1 (no decrements)
utility_11111 = 1.0 - 0.0 - 0.0 - 0.0 - 0.0
assert utility_11111 == 1.0

# Verify monotonicity: adding severity increases decrement
assert beta_pd4 > beta_ua3 > beta_sc2  # logical ordering holds
assert utility_12345 < 1.0  # any problem reduces utility below full health
```
[d:toy_check]

## 6. Verification & Where It Breaks

The hybrid model (Model 3b) was verified through multiple checks: all 20 parameter estimates were logically consistent (higher severity → larger decrement) with p < 0.001 for every coefficient [s:035] [s:038]. The preference ranking of dimensions was stable across all four models tested (Tobit-only, DCE-only, hybrid 3a, hybrid 3b): pain/discomfort ranked most important, followed by anxiety/depression, self-care, mobility, and usual activities [s:036]. The scatterplots comparing predictions across models showed large agreement, with a mean absolute difference of parameter estimates of only 0.01 between the cTTO-only and hybrid predictions [s:037]. However, the value set has limitations: prediction accuracy could not be assessed via mean absolute error because of the missing counterfactual for hybrid model predictions [s:024]. The cTTO data was left-censored at −1, meaning respondents who would have traded off more than 10 years are treated as censored, potentially underestimating disutility for the worst health states [s:021]. The account of heteroskedasticity spread out the range of predicted utilities, with decrements for extreme problems being higher than under the homoskedastic model [s:037]. The sensitivity analysis excluding flagged or suspect respondents showed only non-significant marginal differences, supporting the decision to retain all available data [s:026].
