---
schema_version: '2.1'
id: W3123807625
kind: solved_problem
title: Social Preferences, Beliefs, and the Dynamics of Free Riding in Public Goods Experiments
year: 2010
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7c26773224a12882f1a1489c2212855e6267d57f4154047a18d0328db12090bf
one_sentence_insight: Cooperation collapses in public goods games because most people conditionally cooperate
  imperfectly—wanting to contribute less than others—rather than from belief drift or preference heterogeneity
  alone.
the_trick: Elicit each subject's complete conditional contribution schedule in a one-shot P-experiment,
  then evaluate that schedule at each subject's own elicited belief about others' contributions in each
  period of a repeated C-experiment to generate a point prediction for every individual's contribution.
  Regression analysis then shows actual contributions are a weighted average of this prediction and the
  belief itself, with coefficients summing to approximately one, fully mediating the temporal decline.
counterfactual: Without simultaneously measuring contribution preferences and beliefs, the decline remains
  an opaque aggregate phenomenon with no decomposable mechanism. If people were unconditionally cooperative
  or held unconditional beliefs, contributions would not decline at all; the decline requires both beliefs
  and contributions to be conditional on others' behavior.
enabling_conditions:
- Incentive-compatible elicitation of complete conditional contribution schedules across all 21 possible
  average contribution levels of others
- Simultaneous period-by-period belief elicitation in the repeated C-experiment under random matching
- Counterbalancing of P-C and C-P order to rule out sequence effects
- Classification of subjects into conditional cooperators, free riders, triangle contributors, and unclassifiable
  types
problem_structure:
  objects: Individual contribution schedules mapping others' average contribution levels to own contributions;
    period-by-period belief distributions over others' contributions; subject-type classifications (conditional
    cooperator, free rider, triangle contributor, unclassifiable).
  unknown: The relative causal weight of three forces—shape of contribution preferences, belief dynamics
    over time, and heterogeneity in either dimension—in driving the observed temporal decline of cooperation.
  constraints: Belief formation must satisfy a weighted-average structure (coefficients summing to approximately
    one). Actual contributions must be expressible as a weighted average of predicted contribution and
    belief. Random matching in the C-experiment prevents reputation effects. Sequence effects must be
    controlled via counterbalancing.
  objective: Identify and quantify the mechanism that fully mediates the temporal decline of contributions,
    decomposing it into preference shape, belief dynamics, and heterogeneity components.
  regime: Finite repeated public goods game (ten rounds), random matching, laboratory experimental setting
    with approximately 55% conditional cooperators and 23% free riders among subjects.
  invariants: The sum of belief-formation coefficients (belief t-1 and others' contribution t-1) is statistically
    indistinguishable from one. The sum of predicted-contribution and belief coefficients in the contribution
    regression is statistically indistinguishable from one. Cooperation resumes after a restart, ruling
    out pure learning as the driver.
failed_attempts:
- approach: Pure learning explanation—subjects learn the free-rider strategy over time
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Cooperation resumed after a restart of the game, which is inconsistent with pure learning
    because learned behavior would persist through a restart.
  span: s:003
- approach: Andreoni (1995) qualitative interpretation of decline as frustrated attempts at kindness
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The interpretation remained qualitative without a precise mechanism or a design that
    simultaneously measured individual contribution preferences and beliefs, enabling point predictions
    for each subject's behavior.
  span: s:003
- approach: General appeal to other-regarding preferences without quantifying their explanatory power
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Several papers argued other-regarding preferences might explain contributions, but it
    was unknown to what extent conditional cooperation and inter-individual differences in that regard
    could actually account for the observed decline, leaving the three candidate forces confounded.
  span: s:005
operator_interface:
  requires:
  - A population exhibiting a time-varying aggregate outcome driven by at least two conflated latent factors
    (e.g., preference shape and belief dynamics)
  - An incentive-compatible elicitation mechanism capable of recovering each agent's complete conditional
    response schedule over a discretized input domain
  - A repeated-interaction setting with observable per-period beliefs and actions for regression-based
    validation
  produces:
  - A weighted-average identity (coefficients summing to ~1) decomposing observed aggregate behavior into
    a preference-mediated prediction and a belief term
  - Counterfactual simulations isolating which latent factor drives the observed dynamic trajectory
  - A per-agent classification into behavioral types with quantified shares
  conflicts_with:
  - Settings where incentive-compatible elicitation of complete conditional schedules is infeasible (e.g.,
    continuous or high-dimensional action spaces)
  - Populations where a substantial fraction of agents cannot be classified into coherent behavioral types
    (the unclassifiable ~10% degrade predictive power)
  - Non-repeated or single-shot settings where belief dynamics cannot be observed or modeled
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: two_channel_latent_decomposition_via_elicitation
  abstract_form: 'Elicit each agent''s complete conditional response function via an incentive-compatible
    strategy method, evaluate it at each agent''s own elicited belief to form a predicted action, then
    regress observed actions on the predicted action and the belief to obtain a convex-combination identity
    whose coefficients sum to unity, enabling counterfactual simulation that isolates which latent channel
    drives aggregate dynamics.

    '
  before_state: 'A population of agents interacting repeatedly, producing an aggregate outcome that declines
    (or changes) over time. Two or more latent factors—each agent''s conditional preference schedule and
    each agent''s evolving beliefs about others—contribute to the observed trajectory but are conflated
    in raw data.

    '
  obstacle: 'The aggregate dynamic (e.g., monotone decline) is consistent with multiple distinct causal
    mechanisms (preference shape, belief drift, or heterogeneity in either), and no single observational
    regression can disentangle them because the latent factors are correlated and jointly determined.

    '
  transformation: '(1) Elicit each agent''s complete conditional response schedule over a discretized
    domain of others'' behavior via an incentive-compatible one-shot mechanism. (2) Evaluate each agent''s
    schedule at their own period-specific belief to produce a predicted action. (3) Regress observed actions
    on predicted action and belief; verify that the two coefficients sum to approximately 1 (convex-combination
    identity). (4) Simulate counterfactual trajectories by varying one latent channel while holding the
    other fixed at its estimated distribution.

    '
  invariant_exploited: 'The convex-combination constraint (coefficients on predicted action and belief
    sum to ~1) acts as an over-identification restriction: it reduces the free parameters in the behavioral
    model by one degree of freedom, enabling a statistical test (F-test on the sum) that validates the
    decomposition and sharply constrains counterfactual simulations.

    '
  cost_paid: 'Requires a two-part experimental design (one-shot elicitation + repeated interaction), doubling
    the experimental burden relative to a standard repeated game. The elicitation step assumes agents
    can meaningfully report conditional responses over a discretized grid; in high-dimensional or continuous
    strategy spaces the grid becomes intractable. Approximately 10% of agents remain unclassifiable, weakening
    the predictive identity for those individuals.

    '
  preconditions:
  - Agents' conditional response schedules are elicitable over a manageable discretized domain of others'
    aggregate behavior
  - Beliefs about others' behavior are elicitable each period and are meaningfully formed (not noise)
  - The interaction is repeated enough times for belief dynamics to be observable
  - A substantial majority of agents fall into classifiable behavioral types (the method degrades when
    the unclassifiable fraction is large)
  failure_modes:
  - When the unclassifiable fraction is large, the coefficient on predicted action drops substantially
    and the convex-combination identity weakens
  - When beliefs are uninformative (e.g., random matching with no feedback), the belief channel carries
    no signal and the decomposition collapses to a single-channel model
  - When the strategy space is too high-dimensional for complete schedule elicitation, the predicted-action
    channel cannot be constructed
  - Counterfactual simulations rely on the estimated belief-updating process being correctly specified;
    misspecification propagates into incorrect attribution of the dynamic driver
sources:
- id: W3123807625
  title: Social Preferences, Beliefs, and the Dynamics of Free Riding in Public Goods Experiments
  url: https://doi.org/10.1257/aer.100.1.541
solves:
- P-social-preferences-beliefs-and-the-dynamics-of-free-ridi
uses:
- incentive-compatible-strategy-method
- two-stage-belief-then-action-regression
- counterfactual-simulation-decomposition
breaks_obstacle:
- multi-cause-decline-attribution-ambiguity
- stated-preference-revealed-behavior-gap
depends_on: []
combines_with:
- ARXIV-2411.03026
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 54.13
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-19
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The decline of cooperation in public goods games is driven by individual preferences for *imperfect* conditional cooperation—most people want to contribute less than others—rather than by changing beliefs over time or by heterogeneity in preferences alone [s:001].
- **The Trick:** Elicit each subject's complete conditional contribution schedule in a one-shot "P-experiment," then evaluate that schedule at each subject's own elicited belief about others' contributions in each period of a repeated "C-experiment" to generate a point prediction for every individual's contribution, and show that actual contributions track a weighted average of this prediction and the belief itself [s:014][s:040].
- **Counterfactual:** If people were unconditionally cooperative or held unconditional beliefs, contributions would not decline at all; the decline requires both beliefs and contributions to be conditional on others' behavior [s:042].

## 1. What Was the Problem?

Voluntary contributions to public goods reliably decline over time in experimental and real-world settings, even though many people contribute more than pure self-interest predicts [s:003]. The puzzle is that most people are *not* selfish—roughly 55 percent are conditional cooperators who match others' contributions—yet universal free riding eventually emerges [s:007][s:001]. The core question is whether this collapse is driven by (a) the *shape* of people's contribution preferences, (b) the way beliefs about others' contributions evolve over time, or (c) heterogeneity in either dimension [s:041]. Without disentangling these three forces, the mechanism behind the decline remains opaque.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The obvious candidate explanation—learning the free-rider strategy—was ruled out because cooperation resumed after a restart, which is inconsistent with pure learning [s:003]. Andreoni (1995) interpreted the decline as "frustrated attempts at kindness, rather than learning the free-riding incentives," but this remained a qualitative interpretation without a precise mechanism [s:003]. Several papers argued that other-regarding preferences might explain non-confusion-driven contributions, but it was unknown *to what extent* conditional cooperation and inter-individual differences in that regard could actually explain the decline [s:005]. The bottleneck was the lack of a design that simultaneously measured individual contribution preferences and beliefs, enabling point predictions for each subject's behavior in the repeated game [s:007].

## 3. What Solution Worked

The authors designed a two-part experiment: a one-shot "P-experiment" that elicits each subject's complete conditional contribution schedule (how much they would contribute for each of 21 possible average contribution levels of others), and a ten-round repeated "C-experiment" under random matching [s:010][s:012]. By evaluating each subject's elicited schedule at their own elicited belief in each period, the authors generate a "predicted contribution" for every individual in every period [s:014]. Regression analysis then shows that actual contributions are a weighted average of predicted contribution and belief, with the sum of coefficients not significantly different from 1 [s:040]. Simulations based on these two-stage processes (belief formation then contribution) demonstrate that the decline is driven by imperfect conditional cooperation—people's desire to contribute less than others—rather than by belief dynamics or preference heterogeneity alone [s:001][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Elicit complete contribution schedules.** Each subject states their contribution for all 21 possible average contribution levels of others (0–20 tokens), in an incentive-compatible one-shot design [s:012]. This classifies subjects into types: ~55% conditional cooperators, ~23% free riders, ~12% triangle contributors, ~10% unclassifiable [s:007].
2. **Run a ten-round repeated public goods game** with random matching, eliciting beliefs about others' contributions each period [s:010][s:014].
3. **Model belief formation.** Beliefs in period *t* are a weighted average of the belief in period *t−1* (coefficient 0.569) and observed others' contributions in period *t−1* (coefficient 0.415), with the sum insignificantly different from 1 [s:031][s:032].
4. **Regress actual contributions on predicted contribution and belief.** Both matter significantly; the "Period" variable becomes insignificant once these two are included, meaning the decline is fully mediated by beliefs and preferences [s:037][s:038].
5. **Exclude unclassifiable subjects.** The coefficient on predicted contribution rises substantially (from 0.242 to 0.443), and the sum of predicted-contribution and belief coefficients equals 0.998, not significantly different from 1 [s:038][s:040].
6. **Simulate counterfactuals.** Using the estimated belief-formation process and elicited schedules, simulations show that imperfect conditional cooperation (contributing less than others) drives the decline, not belief drift or heterogeneity [s:001][s:042].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified two-player version of the belief-contribution identity from Model 4a. The paper finds that actual contribution $C_i$ is a weighted average of predicted contribution $P_i$ (the subject's elicited schedule evaluated at their belief) and belief $B_i$, with coefficients summing to approximately 1 [s:040]. Specifically, Model 4a gives $C_i = 0.614 \cdot P_i + 0.376 \cdot B_i$ (rounded from the reported 0.614 and 0.376 in Table 2, column 4c) [s:036]. For a toy player whose elicited schedule predicts $P_i = 8$ tokens and whose belief is $B_i = 10$ tokens, the predicted actual contribution is $0.614 \times 8 + 0.376 \times 10 = 4.912 + 3.76 = 8.672$ [d:toy_check]. This lies between the predicted contribution (8) and perfect conditional cooperation (10), consistent with the paper's finding that subjects behave as if they are *more* conditionally cooperative than their elicited schedule alone predicts [s:040].

```python
# [d:toy_check]
import numpy as np

# Coefficients from Table 2, Model 4c (rounded) [s:036]
coef_predicted = 0.614
coef_belief    = 0.376

# Toy player: predicted contribution and belief
P_i = 8.0   # elicited schedule evaluated at belief
B_i = 10.0  # belief about others' average contribution

# Weighted-average contribution identity
C_i = coef_predicted * P_i + coef_belief * B_i

# Verify the identity
assert abs(C_i - 8.672) < 0.01, f"Expected ~8.672, got {C_i}"

# Verify coefficients sum to ~1 (paper: 0.998, p=0.7863) [s:040]
assert abs((coef_predicted + coef_belief) - 0.990) < 0.02, "Coefficients should sum to ~1"

# Verify C_i lies between P_i and B_i (intermediate conditional cooperation) [s:040]
assert min(P_i, B_i) <= C_i <= max(P_i, B_i), "C_i must be between P_i and B_i"

print(f"Predicted contribution: {C_i:.3f}")
print("All checks passed.")
```

## 6. Verification & Where It Breaks

The key verification is that the sum of the predicted-contribution and belief coefficients is statistically indistinguishable from 1 (F(1,5) = 0.08, p = 0.7863 in Model 4a) [s:040], confirming the weighted-average structure. The belief-formation model also satisfies a similar constraint: the sum of the belief(t−1) and others'-contribution(t−1) coefficients is insignificantly different from 1 (F(1,5) = 0.41, p = 0.549) [s:031]. The design controls for sequence effects by counterbalancing P-C and C-P orders, finding no significant differences (Mann-Whitney tests, p > 0.21) [s:024]. However, the approach breaks down for the ~10% of subjects who cannot be classified into a clear type [s:038], and the coefficient on predicted contribution is surprisingly low (0.242) when these subjects are included, suggesting the P-experiment understates the extent of conditional cooperation that occurs in the C-experiment [s:008][s:038]. The simulation-based explanation of the decline relies on counterfactual assumptions about belief updating and cannot be directly tested against alternative mechanisms outside the experimental setting [s:042].
