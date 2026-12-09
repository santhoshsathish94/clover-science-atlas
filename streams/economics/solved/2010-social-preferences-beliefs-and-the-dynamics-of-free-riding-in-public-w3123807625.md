---
schema_version: '2.1'
id: W3123807625
kind: solved_problem
title: Social Preferences, Beliefs, and the Dynamics of Free Riding in Public Goods
  Experiments
year: 2010
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7c26773224a12882f1a1489c2212855e6267d57f4154047a18d0328db12090bf
one_sentence_insight: Cooperation collapses in public goods games because most people
  are imperfect conditional cooperators who want to contribute less than others, not
  because beliefs shift or preferences are merely heterogeneous.
the_trick: 'Fischbacher and Gächter ran two linked experiments: a P-experiment that
  elicited each subject''s full contribution schedule across all 21 possible levels
  of others'' contributions, and a repeated C-experiment that tracked actual behavior
  and beliefs period by period. By evaluating each subject''s elicited schedule at
  their own elicited belief, they produced a point prediction of contribution and
  showed that actual behavior is a weighted average of that prediction and perfect
  conditional cooperation, with coefficients summing to one.'
counterfactual: Without simultaneously measuring individual contribution schedules,
  belief formation dynamics, and heterogeneity, it is impossible to determine which
  mechanism drives the decline—any single-factor explanation (pure learning, pure
  preference heterogeneity, pure belief drift) fails to account for the observed contribution
  patterns.
enabling_conditions:
- Incentive-compatible strategy elicitation method (random draw determines payoff-relevant
  conditional contribution)
- Simultaneous measurement of preferences, beliefs, and realized contributions at
  the individual level
- Repeated-play design with random matching to isolate dynamic effects from strategic
  repetition
- Linear public good payoff structure with known marginal per capita return (0.4)
  enabling clean classification of contribution types
problem_structure:
  objects: Individual contribution schedules (functions mapping others' average contribution
    to own contribution), belief vectors over time, and realized contribution levels
    in a repeated linear public goods game with groups of four and 20-token endowments.
  unknown: The relative causal weight of three mechanisms—individual conditional-cooperation
    preferences, belief formation dynamics, and preference heterogeneity—in driving
    the observed decline of contributions toward zero across repeated rounds.
  constraints: Payoff function fixes private marginal return at 0.4 and social marginal
    return at 1.6 per token, making free riding the dominant strategy in standard
    game theory. Belief formation must satisfy a weighted-average structure with coefficients
    summing to one. Contribution predictions must be consistent with independently
    elicited schedules evaluated at independently elicited beliefs.
  objective: Identify and quantify the mechanism that explains why contributions decline
    systematically over time despite most subjects not being purely selfish, using
    individual-level data linking stated preferences to realized behavior.
  regime: Finite repeated-play regime (10 rounds, random matching, groups of four)
    with heterogeneous subjects; no asymptotic or large-group limit assumed.
  invariants: The sum of belief-formation coefficients equals one (stable weighted
    average). The sum of coefficients on Predicted Contribution and Belief in the
    contribution regression equals approximately one. The coefficient on Period becomes
    insignificant once beliefs and predicted contributions are included, indicating
    no independent time trend.
failed_attempts:
- approach: Pure learning explanation (subjects gradually discover the free-rider
    strategy)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Andreoni (1988) showed that cooperation resumed after a restart of
    the game, which is inconsistent with subjects having learned a fixed free-riding
    strategy; if learning were the driver, cooperation would not recover after a reset.
  span: s:003
- approach: Other-regarding preferences alone (without linking to dynamic behavior)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior studies documented preference heterogeneity but could not connect
    it to the dynamic process of belief updating and contribution decline because
    nobody had systematically measured individual contribution schedules and then
    linked them to actual repeated-play behavior.
  span: s:005
- approach: Disentangling preferences, beliefs, and heterogeneity without simultaneous
    individual-level measurement
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without measuring all three mechanisms—contribution preferences,
    belief formation, and preference heterogeneity—simultaneously at the individual
    level, it was impossible to determine which factor or combination actually caused
    cooperation to collapse, leaving the three explanations confounded.
  span: s:041
operator_interface:
  requires:
  - A population exhibiting a declining aggregate outcome over repeated interaction
    rounds
  - An incentive-compatible mechanism to elicit each agent's complete conditional
    strategy schedule over the full range of possible aggregate behaviors
  - A repeated interaction setting with observable per-period aggregate outcomes and
    elicitable per-period beliefs
  produces:
  - A decomposition of aggregate outcome dynamics into preference-driven and belief-driven
    components with quantified relative weights
  - A point prediction of each agent's behavior from their elicited schedule evaluated
    at their own elicited belief
  - A simulation framework showing how heterogeneous conditional strategies interact
    to drive aggregate collapse
  conflicts_with:
  - Settings where the incentive-compatible strategy elicitation is not payoff-relevant
    or where strategic misreporting dominates
  - Populations where a substantial fraction of agents have unclassifiable or non-monotone
    strategy schedules
  - Settings where belief formation is not well-approximated by a linear weighted
    average of prior belief and last-period observation
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Decompose a declining aggregate outcome into two independently measured
    drivers—agent-specific conditional strategy schedules and time-varying beliefs
    about others'' behavior—by eliciting each agent''s complete strategy function
    over the full input domain, evaluating it at the agent''s own belief to produce
    a point prediction, and regressing observed behavior on both the prediction and
    the belief to attribute the decline.

    '
  before_state: 'A population of agents interacting repeatedly, exhibiting a systematic
    decline in aggregate cooperative output over time, with multiple competing hypotheses
    (learning, preference heterogeneity, belief updating) that are individually plausible
    but jointly untestable because the three candidate mechanisms are confounded in
    observed behavior alone.

    '
  obstacle: 'The aggregate outcome trajectory is a superposition of at least three
    latent processes—individual conditional preferences, belief formation dynamics,
    and their interaction—making it impossible to attribute the decline to any single
    mechanism from observed behavior alone; prior approaches could measure at most
    one of these at a time.

    '
  transformation: '(1) Elicit each agent''s complete conditional strategy function
    s_i: R_{-i} -> R_i over the full domain of possible aggregate behaviors via an
    incentive-compatible mechanism where a random draw determines which conditional
    action is payoff-relevant. (2) Elicit each agent''s belief b_i(t) about others''
    aggregate behavior each period. (3) Compute Predicted_i(t) = s_i(b_i(t)) by evaluating
    the elicited schedule at the elicited belief. (4) Regress actual behavior on Predicted
    and Belief; if their coefficients sum to approximately 1 and Period becomes insignificant,
    the decline is fully mediated through the two measured channels. (5) Model belief
    formation as a weighted average of prior belief and last-period observation, with
    coefficients summing to 1, confirming a stable updating process.

    '
  invariant_exploited: 'The coefficient-sum-to-one identity: both the belief formation
    process (coefficients on prior belief and observation sum to 1) and the contribution
    prediction (coefficients on Predicted Contribution and Belief sum to 1) reflect
    a convex-combination structure, meaning the system preserves a weighted-average
    invariant at each step, allowing the two channels to be cleanly separated without
    residual confounding.

    '
  cost_paid: 'The incentive-compatible strategy elicitation requires each agent to
    report a complete function (21 conditional values) rather than a single action,
    imposing a higher cognitive and experimental cost; approximately 10 percent of
    agents yield unclassifiable schedules, introducing noise; the P-experiment systematically
    understates the degree of conditional behavior observed in the actual repeated
    interaction, requiring post-hoc correction by excluding confused subjects.

    '
  preconditions:
  - Each agent's conditional strategy can be elicited as a function over the full
    range of possible aggregate behaviors via an incentive-compatible mechanism
  - Beliefs about others' behavior are elicitable each period with sufficient accuracy
  - The interaction is repeated with enough rounds to observe the declining trajectory
  - The population is heterogeneous enough that at least some agents are conditional
    on others' behavior (not purely selfish or purely unconditional)
  failure_modes:
  - If a large fraction of agents have non-monotone or unclassifiable strategy schedules,
    the point prediction s_i(b_i) becomes noisy and the regression loses power
  - If belief formation is nonlinear or involves higher-order lag structure, the linear
    weighted-average model mis-specifies the updating process
  - If the incentive-compatible elicitation mechanism itself alters behavior (e.g.,
    by making conditional strategies salient), the P-experiment schedule may not reflect
    true preferences in the C-experiment
  - If the interaction structure changes (e.g., fixed matching instead of random),
    strategic repetition effects confound the belief-updating channel
sources:
- id: W3123807625
  title: Social Preferences, Beliefs, and the Dynamics of Free Riding in Public Goods
    Experiments
  url: https://doi.org/10.1257/aer.100.1.541
solves:
- P-social-preferences-beliefs-and-the-dynamics-of-free-ridi
uses:
- incentive-compatible-strategy-elicitation
- weighted-average-belief-updating
- schedule-evaluation-at-belief
breaks_obstacle:
- confounded-dynamics-attribution
- unobservable-preference-heterogeneity
depends_on:
- id: W3123190515
  span: s:002
- id: W1998800754
  span: s:002
combines_with: []
provenance:
  memory_snapshot_sha: 01156c06917e
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 59.76
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The decline of voluntary cooperation in public goods experiments is driven by individual preferences for imperfect conditional cooperation—many people's desire to contribute less than others—rather than by changing beliefs over time or by heterogeneity in preferences alone, so universal free riding eventually emerges despite most people not being selfish [s:001].
- **The Trick:** Fischbacher and Gächter designed a two-part experiment that separately elicits each subject's contribution *schedule* (how much they would contribute at every possible level of others' contributions) via an incentive-compatible "P-experiment," then observes actual behavior in a repeated "C-experiment," and links the two by evaluating each subject's elicited schedule at their own elicited beliefs to produce a point prediction of their contribution [s:012][s:014].
- **Counterfactual:** If people were purely selfish rational actors, contributions would start at zero and never decline; if people were purely unconditional cooperators, contributions would stay high forever; the observed decline requires that both beliefs and contributions are conditional on others' behavior [s:042].

## 1. What Was the Problem?

Voluntary contributions to public goods decline over time in both experimental and real-world settings, yet many people contribute more than pure self-interest predicts [s:001][s:003]. The puzzle is that cooperation is fragile: free riding increases across repeated play in numerous experiments spanning various parameters and participant pools [s:003][s:004]. Standard game theory predicts complete free riding (zero contributions) because contributing a token yields a private marginal return of only 0.4 while the social marginal benefit is 1.6, making free riding the dominant strategy [s:009]. Yet real people do contribute substantial amounts initially. The core question is: what drives the *dynamics*—the systematic decline from high initial cooperation toward universal free riding? [s:001][s:003].

The experimental design used a standard linear public good game with groups of four, each endowed with 20 tokens, and a payoff function where each token contributed yields 0.4 to the contributor and 1.6 to each of the other three members [s:009]. The C-experiment consisted of ten rounds under random matching to minimize strategic repetition effects [s:010]. Contributions and beliefs declined in six out of six sessions, contributions were lower than beliefs in almost all instances, and mean contributions and beliefs were highly significantly positively correlated (Spearman rank correlation, p<0.007) [s:020].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Several competing explanations existed but none fully accounted for the decline. A pure learning argument—that people gradually discover the free-rider strategy—was inconsistent with Andreoni (1988), who showed cooperation resumed after a restart [s:003]. Andreoni (1995) later interpreted the decline as "frustrated attempts at kindness, rather than learning the free-riding incentives" [s:003]. Other-regarding preferences were proposed as an alternative, but the critical gap was that nobody had systematically measured *individual* contribution preferences and then linked them to actual dynamic behavior in a repeated setting [s:005][s:007].

The real bottleneck was the inability to disentangle three distinct mechanisms: (1) what people's *preferences* are (how much they would contribute given others' contributions), (2) how people *form and update beliefs* about others' contributions over time, and (3) whether *heterogeneity* in preferences or beliefs drives the decline [s:041]. Without measuring all three simultaneously at the individual level, it was impossible to determine which factor—or combination—actually caused cooperation to collapse [s:007][s:041]. Prior studies documented preference heterogeneity but could not connect it to the dynamic process of belief updating and contribution decline [s:005].

## 3. What Solution Worked

The solution combined three elements. First, an incentive-compatible **P-experiment** elicited each subject's complete contribution schedule: for each of the 21 possible average contribution levels of other group members (0 to 20), subjects stated how much they would contribute [s:012]. This revealed that 55 percent were conditional cooperators, 23 percent were free riders, 12 percent were "triangle contributors," and 10 percent were unclassifiable [s:007]. Second, subjects' **beliefs** about others' contributions were elicited each period in the C-experiment, with a small financial incentive for accuracy [s:014][s:015]. Third, econometric models showed that beliefs form as a weighted average of prior beliefs and observed contributions: Belief(t) = 0.569 × Belief(t−1) + 0.415 × Others' contribution(t−1), with the sum of coefficients insignificantly different from 1 (F(1,5) = 0.41, p=0.549) [s:031][s:032].

The key econometric finding was that contributions depend on both "Predicted Contribution" (the elicited schedule evaluated at the subject's own belief) and "Belief" itself, with coefficients summing to approximately 1 (e.g., 0.998 in regression 4a, F(1,5) = 0.08, p=0.7863) [s:040]. This means subjects behave as a weighted average of their own elicited preference and perfect conditional cooperation (matching their belief exactly) [s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Elicit contribution schedules** via the P-experiment: each subject states their contribution for all 21 possible average contribution levels of others, in an incentive-compatible way where a random draw determines which conditional contribution is payoff-relevant [s:012][s:013].
2. **Classify subjects** by their schedule shape: free riders (slope 0, mean 0), conditional cooperators (slope ~1, mean ~10), triangle contributors, and unclassifiable types [s:007][s:022].
3. **Run the repeated C-experiment** (10 rounds, random matching) and elicit beliefs about others' contributions each period [s:010][s:014].
4. **Model belief formation** as a weighted average of prior belief and last-period observation: Belief(t) = 0.569 × Belief(t−1) + 0.415 × Others' contribution(t−1), with coefficients summing to 1 [s:031][s:032].
5. **Predict individual contributions** by evaluating each subject's P-experiment schedule at their own elicited belief in each C-experiment period [s:014].
6. **Regress actual contributions** on Predicted Contribution and Belief: both matter significantly, Period becomes insignificant when these are included, proving the decline is driven by beliefs and preferences, not time per se [s:037][s:038].
7. **Simulate** the two-stage process (belief formation → contribution) to show that imperfect conditional cooperation—where most people want to contribute less than others—drives the decline to universal free riding [s:001][s:041][s:042].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified belief-formation model from Table 1, Model 3: Belief(t) = 0.569 × Belief(t−1) + 0.415 × Others' contribution(t−1) [s:032]. Suppose in period 1, a subject believes others will contribute 12 tokens, and others actually contribute 12 tokens. In period 2, the subject's updated belief becomes 0.569 × 12 + 0.415 × 12 = 0.984 × 12 = 11.808. If others then contribute 10, the period-3 belief is 0.569 × 11.808 + 0.415 × 10 = 6.719 + 4.150 = 10.869. Now suppose a conditional cooperator's schedule says they contribute exactly what others contribute on average, so their predicted contribution equals their belief. If they also weight perfect conditional cooperation equally, their actual contribution is approximately (Predicted + Belief)/2 = Belief. The contribution thus tracks the declining belief, which itself declines because each period's belief is a weighted average that includes the (lower) observed contribution from the prior period [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Belief formation model from Table 1, Model 3 [s:032]
beta_belief = 0.569   # coefficient on Belief(t-1)
beta_obs    = 0.415   # coefficient on Others' contribution(t-1)

# Verify coefficients sum to ~1 (F-test p=0.549, insignificantly different from 1) [s:031]
assert abs(beta_belief + beta_obs - 1.0) < 0.02, "Coefficients should sum to ~1"

# Simulate deterministic belief trajectory given declining contributions
beliefs = [12.0]  # period 1 belief
contributions = [12.0]  # period 1 actual contribution

for t in range(2, 6):
    b = beta_belief * beliefs[-1] + beta_obs * contributions[-1]
    beliefs.append(b)
    # Assume conditional cooperator contributes = belief (perfect CC)
    contributions.append(b)

# Beliefs should decline monotonically if contributions decline
for i in range(1, len(beliefs)):
    assert beliefs[i] <= beliefs[i-1], "Beliefs must decline monotonically"

# Verify period-2 belief: 0.569*12 + 0.415*12 = 11.808
assert abs(beliefs[1] - 11.808) < 0.001, f"Expected 11.808, got {beliefs[1]}"
```

## 6. Verification & Where It Breaks

The model's explanatory power is verified by several checks. First, the coefficient on "Period" in the contribution regression drops from −0.639 (Model 1, significant) to −0.060 (Model 2, insignificant) once Predicted Contribution and Belief are included, confirming that the decline is fully mediated through beliefs and preferences rather than an independent time trend [s:036][s:038]. Second, the sum of coefficients on Predicted Contribution and Belief equals 0.998 (F(1,5) = 0.08, p=0.7863), consistent with subjects behaving as a weighted average of their own schedule and perfect conditional cooperation [s:040]. Third, the belief formation model's coefficients sum to 1 (F(1,5) = 0.41, p=0.549), confirming a stable weighted-average updating process [s:031].

The model breaks down or faces limitations in several ways. The coefficient on Predicted Contribution is surprisingly low (0.242 in Model 2, rising to 0.443 only after excluding "confused" subjects), suggesting the P-experiment understates the extent of conditional cooperation that occurs in the C-experiment [s:036][s:038][s:008]. The 10 percent of unclassifiable subjects introduce noise [s:007]. The simulation-based approach cannot fully separate all mechanisms—preferences, beliefs, and heterogeneity interact in ways that are difficult to disentangle with counterfactuals alone [s:041][s:042]. Finally, the Arellano-Bond dynamic panel estimation produced inconsistent estimates due to significant second-order correlation in residuals (p<0.05), and its simulations could not explain the data patterns at all [s:030].
