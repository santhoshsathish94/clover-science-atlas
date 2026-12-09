---
schema_version: '2.1'
id: W3122199124
kind: solved_problem
title: Using Experimental Economics to Measure Social Capital and Predict Financial
  Decisions
year: 2005
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 227389c7810bb4434cb73051f58e05819e2420dc79e07242ef1b94ccddfac91e
one_sentence_insight: How much a stranger returns money in a lab Trust game directly
  predicts real loan repayment and savings in Peruvian microfinance one year later.
the_trick: Karlan linked controlled experimental game behavior (Player B's return
  percentage in a Trust game) to actual financial outcomes—default, dropout, and voluntary
  savings—observed one year later in a real microfinance program, completing a causal
  chain from game to real decision that prior literature had never closed. The critical
  move was treating the game not as the final outcome of interest but as a measurement
  instrument whose predictive validity could be tested against independently observed
  real-world behavior.
counterfactual: Without the direct link to real financial outcomes, experimental economics
  remains confined to testing theories in controlled laboratory environments where
  game behavior is the final outcome, with no proof of real-world predictive validity.
  The field cannot distinguish whether the Trust game measures genuine individual
  trustworthiness or merely laboratory-specific behavior patterns.
enabling_conditions:
- Real-money stakes in the experimental game (three nuevos soles per participant)
- One-year longitudinal tracking of actual loan repayment, dropout, and savings outcomes
- Random pairing with anonymous partners to isolate individual-specific trustworthiness
  from group dynamics
- Access to a real microfinance program (FINCA) with observable default and savings
  data
- Multiple game variants (Trust game and Public Goods game) enabling differential
  validity testing
problem_structure:
  objects: Individual-level behavioral measurements from controlled economic games
    (Trust game return percentages, Public Goods contributions) mapped against real-world
    financial decision outcomes (loan default probability, dropout probability, voluntary
    savings accumulation) observed over a one-year horizon.
  unknown: Whether and how strongly game-measured trustworthiness (Player B's return
    rate) predicts real financial decisions (default, dropout, savings) outside the
    laboratory, and which game mechanics capture individual-specific traits versus
    group-dynamics artifacts.
  constraints: Participants are randomly paired with anonymous partners who may or
    may not be in the same lending group; the game environment triples the value of
    sent money but caps return at less than 1:1 on average (0.89 coins back per coin
    sent), creating a suboptimal investment structure. No communication or observation
    between partners is permitted.
  objective: Establish predictive validity of experimental game behavior as a measure
    of individual trustworthiness that overcomes real-world market failures (credit
    default, program dropout), and identify which game components carry genuine signal
    versus noise.
  regime: Individual-level cross-sectional prediction in a developing-country microfinance
    context with moderate sample size; outcomes are binary (default yes/no, dropout
    yes/no) and continuous (savings amount), observed one year after the experimental
    intervention.
  invariants: Individual trustworthiness as measured by Player B's return is stable
    enough to predict behavior across a one-year gap; the interaction between game
    behavior and same-group membership is zero, confirming the measure captures individual-specific
    traits rather than sensitivity to social sanctions from continued interaction.
failed_attempts:
- approach: Laboratory-only experimental economics testing theories where game behavior
    is the final outcome of interest
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Studies found that Trust game behaviors correlated intuitively with
    individual attitudes and relationships between players, but these correlations
    were proxies for the ability to overcome market failures, not the outcomes themselves,
    leaving the field unable to determine whether the game measured anything beyond
    laboratory behavior.
  span: s:003
- approach: General Social Survey (GSS) proxy questions and cross-country regressions
    linking trust measures to growth, crime, and civic involvement
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: GSS survey questions and cross-country correlations produced proxies
    or correlates of social capital rather than direct tests of the ability to overcome
    market failures, and cross-cultural studies produced inconsistent results supporting
    the view that trust and fairness norms are culture-specific constructs rather
    than universally measurable traits.
  span: s:008
- approach: Separate linking of Trust game behavior and real-life outcomes without
    completing the direct causal chain between them
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The GSS survey questions and the Trust game were each separately
    linked to real-life outcomes, but no study completed the circle by linking the
    Trust game directly to real-life decisions, leaving the predictive validity of
    the game as a measurement instrument untested.
  span: s:005
operator_interface:
  requires:
  - A controlled strategic interaction whose behavioral output is a scalar or low-dimensional
    summary statistic per individual
  - A real-world outcome variable observable at a later time point for the same individuals
  - A third-party variable (e.g., group membership) enabling a placebo-style interaction
    test to rule out confounds
  produces:
  - A validated predictive mapping from controlled behavioral metric to real-world
    outcome, with statistical significance and effect size
  - A decomposition of which strategic roles carry predictive signal versus which
    do not
  conflicts_with:
  - When the behavioral game measures a latent trait orthogonal to the target real-world
    outcome (e.g., Public Goods game failing to predict financial decisions)
  - When the interaction test reveals the measure is driven by group-level social
    sanctions rather than individual-specific traits
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'A controlled strategic interaction is administered to individuals,
    and the behavioral output is linked to a temporally separated real-world outcome
    to establish whether the controlled measure possesses external predictive validity,
    with an interaction-based placebo test ruling out confounding group-level mechanisms.

    '
  before_state: 'A behavioral metric is collected in a controlled setting and correlates
    with other proxies, but no evidence exists that it predicts any real-world outcome;
    the metric''s external validity is unknown.

    '
  obstacle: 'The structural gap between a controlled behavioral measurement and a
    real-world outcome variable: prior work establishes internal correlations (metric
    ↔ proxy) but never closes the causal chain (metric → actual decision), leaving
    the measurement''s validity untested.

    '
  transformation: 'Administer a controlled strategic interaction to extract a scalar
    behavioral summary per individual; observe real-world outcomes for the same individuals
    at a later time; regress outcome on behavioral summary; apply an interaction test
    with a third-party grouping variable to isolate individual-specific signal from
    group-level confounds.

    '
  invariant_exploited: 'Individual-specific trait invariance: if the behavioral summary
    captures a stable individual characteristic rather than a context-dependent response,
    its predictive power should be robust to whether the interaction partner is from
    the same social group or a stranger—the interaction term with group membership
    should be insignificant while the main effect remains.

    '
  cost_paid: 'One-year temporal lag between measurement and outcome observation; reliance
    on a single institutional context for external validation; the behavioral game
    must be economically meaningful enough to elicit genuine strategic behavior (real
    stakes required).

    '
  preconditions:
  - The controlled interaction must involve genuine strategic decision-making with
    real stakes (not hypothetical)
  - The same individuals must be observable in both the controlled setting and the
    real-world outcome setting
  - A third-party variable must exist that distinguishes repeated-interaction from
    one-shot contexts, enabling the interaction placebo test
  - The real-world outcome must be binary or count-valued and observable at sufficient
    granularity for regression
  failure_modes:
  - The behavioral game measures a latent trait (e.g., risk tolerance) that is orthogonal
    to the target outcome, yielding near-zero predictive power (as with the Public
    Goods game)
  - The interaction test reveals the measure is driven by anticipated social sanctions
    within a group rather than an individual-specific trait, invalidating the individual-level
    interpretation
  - The temporal gap is too long, introducing unobserved confounders that contaminate
    the predictive link
  - The controlled setting lacks real stakes, causing behavior to reflect hypothetical
    rather than genuine strategic reasoning
sources:
- id: W3122199124
  title: Using Experimental Economics to Measure Social Capital and Predict Financial
    Decisions
  url: https://doi.org/10.1257/000282805775014407
solves:
- P-using-experimental-economics-to-measure-social-capital-a
uses:
- generalized-forecast-error-variance-decomposition
breaks_obstacle:
- lab-behavior-real-world-predictive-validity-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7dc8fe9b068e
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 64.93
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Behavior in a laboratory Trust game—specifically how much Player B returns—directly predicts real-world loan repayment and savings in a Peruvian microfinance program, establishing the game as a valid measure of individual trustworthiness [s:002].
- **The Trick:** The researcher linked controlled experimental game behavior to actual financial outcomes (default, dropout, savings) observed one year later, completing a causal chain from game to real decision that prior literature had never closed [s:005].
- **Counterfactual:** Without this direct link, experimental economics remains confined to testing theories in controlled laboratory environments where game behavior is the final outcome of interest, with no proof of real-world predictive validity [s:003].

## 1. What Was the Problem?
Social capital—trust and trustworthiness—is theorized to help solve market failures where contracts are difficult to enforce or observe [s:003]. The Trust game had become a popular tool for measuring individual-level social capital, conducted in university labs and field locations in developing countries [s:003]. However, a critical gap persisted: no one had established whether behavior in these games actually predicts real financial decisions outside the laboratory [s:002]. The General Social Survey (GSS) contained questions purporting to measure social capital, and cross-country regressions found correlations with growth, crime, and civic involvement, but these were proxies or correlates, not direct tests of the ability to overcome market failures [s:008]. The question was whether experimental economics games could measure something that genuinely predicts whether a poor borrower in Peru will repay a loan [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Experimental economics historically limited itself to testing theories in controlled laboratory environments where behavior in the game was the outcome of interest [s:003]. Studies found that Trust game behaviors correlated intuitively with individual attitudes and relationships between players, but these correlations were proxies for the ability to overcome market failures, not the outcomes themselves [s:003]. The GSS survey questions and the Trust game were each separately linked to real-life outcomes, but no study completed the circle by linking the Trust game directly to real-life decisions [s:005]. Prior cross-country and cross-cultural studies produced inconsistent results on trust, reciprocity, and sharing across the United States, Mongolia, Israel, and Peru, supporting the view that trust and fairness norms are culture-specific constructs [s:017]. Without a direct test connecting game behavior to actual financial consequences, the field could not determine whether the Trust game measured anything beyond laboratory behavior [s:003].

## 3. What Solution Worked
Karlan conducted two experiments—a Trust game and a Public Goods game—plus a survey to measure social capital among participants in a Peruvian group lending microfinance program (FINCA) [s:002]. He then tracked actual loan repayment, dropout, and voluntary savings outcomes one year later [s:024]. The key finding: individuals identified as "trustworthy" by the Trust game (those who returned more as Player B) were significantly less likely to default on their loans, less likely to drop out due to default or discipline, and more likely to accumulate voluntary savings [s:026]. A shift from 25 to 50 percent returned by Player B predicted a 6.1 percentage point drop in the probability of dropout and a 7.4 percentage point drop in the probability of default [s:026]. The GSS survey questions also predicted higher repayment and higher savings [s:005]. However, the Public Goods game showed no predictive power for financial decisions [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Random pairing with real stakes:** All participants received three nuevos soles (real money), were randomly paired, and assigned roles A or B with no opportunity to observe or communicate with their partner [s:008][s:009].
2. **Trust game measures trustworthiness via Player B's return:** Player A decides how much to pass; Player B decides how much to return. Player B's return percentage becomes the trustworthiness measure [s:015].
3. **Link to real financial outcomes one year later:** Savings and loan outcome data were gathered one year after the game, enabling direct prediction tests [s:014][s:024].
4. **Interaction terms rule out group dynamics as explanation:** Interacting game behavior with a dummy for whether partners were in the same group showed the interaction term was not significant—the straight term (percent passed) remained robust, proving the game measures individual-specific trustworthiness, not sensitivity to social sanctions from continued interaction [s:028][s:030].
5. **Player A behavior reveals risk-taking, not trust:** Those who passed more as Player A saved less and were more likely to drop out, suggesting Player A measures propensity to take risks (gamblers), not trust [s:026][s:030].
6. **Public Goods game fails to predict:** Point estimates for Public Goods contributions predicting financial decisions were close to zero, ruling out this game as a predictor in this context [s:028].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified version of the prediction relationship from Table 4, Panel B: the probability of default as a linear function of trustworthiness (percent returned by Player B). The paper reports that a shift from 25% to 50% returned predicts a 7.4 percentage point drop in default probability [s:026]. We can verify this linear relationship algebraically. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# From [s:026]: shift from 25% to 50% returned -> 7.4 pp drop in default
# Linear model: P(default) = a + b * trustworthiness
# Delta trustworthiness = 50 - 25 = 25 percentage points
# Delta default = -7.4 percentage points
# Implied slope b = -7.4 / 25 = -0.296

delta_trust = 50 - 25          # 25 pp
delta_default = -7.4 / 100     # convert to proportion: -0.074
slope = delta_default / delta_trust  # -0.00296

# Verify: applying slope to the two trust levels
# If P(default) at trust=25 is p25, then at trust=50 it should be p25 + slope*25
p25 = 0.30  # hypothetical baseline default probability at 25% trust
p50 = p25 + slope * delta_trust

assert abs(p50 - (p25 - 0.074)) < 1e-10, "Linear prediction identity fails"
assert abs(slope - (-0.00296)) < 1e-10, "Implied slope calculation fails"
```

## 6. Verification & Where It Breaks
The Trust game's predictive power for trustworthiness (Player B) holds robustly across specifications: the interaction with same-group membership is insignificant, confirming the measure captures individual-specific traits rather than group dynamics [s:028][s:030]. However, the game breaks down as a measure of trust for Player A: those who pass more are gamblers or risk-takers, not trusting individuals—they save less and are more likely to drop out [s:026][s:030]. The Public Goods game has no predictive power whatsoever for financial decisions, with point estimates close to zero [s:028]. The distinction between innate trustworthiness and trustworthiness driven by fear of reprisal remains partially open, though the interaction test provides evidence favoring innate individual-specific trustworthiness [s:030]. The paper also notes that Player B's return rate is economically suboptimal as an investment (passing one coin yields only 0.89 back on average), meaning Player A's behavior may reflect gambling rather than trust calculations [s:010][s:027].
