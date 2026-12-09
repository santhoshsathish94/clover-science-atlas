---
schema_version: '2.1'
id: W3123190515
kind: solved_problem
title: Understanding Social Preferences with Simple Tests
year: 2002
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ca4fe42860a35540a303dd0d39cac8428229fed57f69fda4629efc6916e1b7c1
one_sentence_insight: People are far more motivated to increase total welfare—especially
  helping the worst-off—than to reduce payoff gaps between themselves and others.
the_trick: Design 29 games that systematically separate inequality reduction from
  efficiency gains and from reciprocity motives, so that competing social-preference
  models make different observable predictions. Embed all candidate models (self-interest,
  competitive, difference-aversion, social-welfare) as special cases of a single three-parameter
  utility function, then test in games where those cases diverge.
counterfactual: Without disentangled game design, inequality reduction and helpful
  sacrifice remain confounded in every observed departure from self-interest, so difference-aversion
  models would continue to fit well purely as an artifact of the restricted menu of
  games rather than reflecting true preferences.
enabling_conditions:
- Seven dictator games that isolate distributional preferences by removing strategic
  interaction and reciprocity
- Twenty response games that vary whether helping is efficient, inequality-reducing,
  or both
- A single three-parameter utility function (rho, sigma, theta) that nests all competing
  models as special cases
- Large sample (467 participants, 1697 decisions) enabling statistical discrimination
  between models
- Use of the strategy method to elicit complete contingent plans across all game variants
problem_structure:
  objects: 'Finite strategic games with two players, each offering a menu of payoff
    allocations (pi_A, pi_B). Games vary along three binary axes: whether helping
    is efficient (Pareto-improving), whether helping reduces or increases inequality,
    and whether reciprocity motives are activated by prior moves.'
  unknown: The true social-preference parameters (rho, sigma, theta) governing each
    subject's utility, and which model class—self-interest, competitive, difference-aversion,
    or social-welfare—best explains observed choice distributions across the full
    game menu.
  constraints: In standard ultimatum and bargaining games, any departure from self-interest
    simultaneously reduces inequality and helps the other player, making the two motivations
    observationally equivalent. Reciprocity motives can masquerade as distributional
    concern when punishment coincides with inequality reduction. The linear utility
    form and strategy method impose structural assumptions on elicited preferences.
  objective: Identify which social-preference model class best predicts observed choices
    across a maximally varied set of games, by finding games where model predictions
    diverge and testing which predictions subjects actually follow.
  regime: Finite-sample experimental regime with 467 participants across 14 sessions
    in two cities; statistical power sufficient to discriminate between nested model
    classes at conventional significance levels but not designed for asymptotic identification.
  invariants: Each subject faces the same set of 29 games with fixed payoff structures;
    the ordering of model predictions (social-welfare vs. difference-aversion vs.
    competitive) is invariant to payoff scaling within each game; the confound between
    inequality reduction and efficiency gains is structurally baked into any game
    where only two players split a fixed or variable sum.
failed_attempts:
- approach: Calibrating difference-aversion models on ultimatum and bargaining games
    where inequality reduction and efficiency gains are confounded.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: In ultimatum and bargaining games, any helpful sacrifice also reduces
    inequality, so difference-aversion predictions coincide with the only observable
    departures from self-interest; the tight fit reflects the restricted menu of games
    rather than evidence about true social preferences.
  span: s:009
- approach: Attributing all non-selfish behavior in two-player games to inequality
    aversion without testing reciprocity as a separate motive.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Inequality-reducing sacrifices could be attributed to retaliation
    or reciprocity rather than pure distributional concern, but prior game designs
    could not separate these two motivations because punishment and inequality reduction
    were always bundled together.
  span: s:009
- approach: Treating the tight fit of difference-aversion models to existing data
    as definitive evidence for those models over social-welfare models.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The fit may merely reflect the fact that in many games studied, difference-aversion
    predictions happen to be the only way subjects can depart from self-interest,
    and to be the same as reciprocity predictions, making the menu of games manifestly
    misleading for model comparison.
  span: s:014
operator_interface:
  requires:
  - A set of decision environments where candidate models make divergent observable
    predictions (i.e., the prediction menu is not degenerate)
  - A parametric utility family that nests competing hypotheses as special cases
  - Ability to independently vary efficiency and distributional consequences of each
    available action
  produces:
  - A ranked ordering of competing preference models by explanatory power over observed
    choices
  - Identified parameter regions (e.g., ρ > σ > 0) that characterize the dominant
    behavioral type
  - Quantified proportion of subjects consistent with each nested model
  conflicts_with:
  - Environments where all available actions simultaneously reduce inequality and
    increase efficiency (confounded menu)
  - Domains requiring explanation of Pareto-damaging behavior without a reciprocity
    extension
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Design a maximally diverse set of decision environments that systematically
    vary which competing hypotheses predict different observable outcomes, embed all
    hypotheses as nested special cases of a single parametric model, and identify
    the dominant hypothesis by comparing fit across the disentangled menu.

    '
  before_state: 'Multiple competing models of an agent''s decision-making all fit
    existing observational data equally well because the available decision environments
    confound the predictions of each model—every observable departure from baseline
    behavior is simultaneously consistent with all hypotheses.

    '
  obstacle: 'The prediction menu is degenerate: in the restricted set of available
    decision environments, the observable consequences of competing hypotheses coincide,
    making it impossible to discriminate between them regardless of sample size or
    statistical power.

    '
  transformation: '(1) Construct a wide set of decision environments that orthogonally
    vary the structural features along which competing models diverge. (2) Embed all
    competing models as nested parameter regions of a single utility function. (3)
    Test each model''s predictions in the environments where they diverge. (4) Rank
    models by explanatory power across the disentangled menu.

    '
  invariant_exploited: 'When two hypotheses make identical predictions across all
    available observations, no amount of data can distinguish them; only by expanding
    the observation space to include environments where predictions diverge does the
    identifiability problem become tractable.

    '
  cost_paid: 'Requires substantially more decision environments (29 games vs. the
    1–2 typically used), larger participant pools (467 participants), and a richer
    parametric model with more free parameters; some environments may be ecologically
    unrealistic or costly to implement.

    '
  preconditions:
  - Competing hypotheses must be formalizable within a common parametric family (nesting
    property)
  - At least two hypotheses must make distinguishable predictions in at least one
    environment in the expanded menu
  - Decision environments must be independently constructible with controlled payoff
    structures
  failure_modes:
  - If the expanded menu still fails to include environments where models diverge,
    the identifiability problem persists
  - If a dominant hypothesis cannot explain certain observed behaviors (e.g., Pareto-damaging
    rejections), a complementary mechanism (e.g., reciprocity) must be added
  - If the parametric family is too restrictive, the true behavioral type may lie
    outside all nested special cases, leading to misidentification
sources:
- id: W3123190515
  title: Understanding Social Preferences with Simple Tests
  url: https://doi.org/10.1162/003355302760193904
solves:
- P-understanding-social-preferences-with-simple-tests
uses:
- disentangled-multi-game-discriminant-design
- nested-utility-parameter-space
breaks_obstacle:
- confounded-prediction-menu
depends_on: []
combines_with:
- W3123807625
provenance:
  memory_snapshot_sha: c3058275c288
  domain_engineer:
    role: eng-03
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 57.94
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
    exec_on: eng-07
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

- **One-Sentence Insight:** People are far more motivated to increase total social welfare—especially helping the worst-off—than to reduce payoff differences between themselves and others, a finding that overturns the dominant "difference-aversion" models of social preferences. [s:002] [s:008]
- **The Trick:** Design a wide array of simple games (29 games, 467 participants, 1697 decisions) that deliberately separate inequality reduction from efficiency gains and from reciprocity motives, so that competing models of social preference make *different* predictions and can be directly compared. [s:009] [s:028]
- **Counterfactual:** Without this disentangled design, the tight fit of difference-aversion models to ultimatum-game data would persist unchallenged, because in those games inequality reduction and helpful sacrifice are confounded—every way to help also reduces inequality. [s:009] [s:010]

## 1. What Was the Problem?

Economic experiments consistently showed people sacrificing money to punish unfair behavior or share with strangers, yet researchers lacked a clear model of *why*. [s:008] Two competing families of "social preference" models existed: difference-aversion models (people hate payoff gaps) and social-welfare models (people want to increase total surplus, especially for the worst-off). [s:008] The problem was that existing experimental games could not tell these models apart, because in most games studied—especially ultimatum games—the only way to depart from self-interest was simultaneously to reduce inequality *and* to help the other person. [s:009] This confound meant that even if difference-aversion models fit the data, the fit might be an artifact of the restricted menu of games rather than evidence about true preferences. [s:009] Charness and Rabin needed a richer set of games where these motivations pull in opposite directions. [s:009]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was experimental design, not theory. [s:009] Nearly all prior tests relied on ultimatum and bargaining games where two confounds were "nearly universal": (1) any efficient helpful sacrifice also decreased inequality, and (2) any inequality-reducing sacrifice could be attributed to retaliation rather than pure distributional concern. [s:009] Because these confounds were baked into the games, difference-aversion models appeared to fit well—but only because their predictions happened to coincide with the only observable departures from self-interest. [s:009] The tight fit "may merely reflect the fact that in many of the games studied their predictions happen both to be the only way that subjects can depart from self-interest, and to be the same as the predictions of reciprocity." [s:009] Researchers were stuck calibrating models on a "manifestly misleading, menu of games" that could not discriminate between competing explanations. [s:014]

## 3. What Solution Worked

Charness and Rabin designed 29 games across 14 sessions (319 Barcelona participants, 148 Berkeley participants) that systematically varied whether helping was efficient, whether it increased or decreased inequality, and whether reciprocity motives were activated. [s:009] [s:022] They formalized a three-parameter utility model: $U_B = (\rho \cdot r + \sigma \cdot s + \theta \cdot q) \cdot \pi_A + (1 - \rho \cdot r - \sigma \cdot s - \theta \cdot q) \cdot \pi_B$, where $\rho$ governs concern when behind, $\sigma$ when ahead, and $\theta$ captures reciprocity. [s:015] Social-welfare preferences correspond to $1 \geq \rho \geq \sigma > 0$, meaning people always prefer Pareto improvements but care more about helping those who are worse off. [s:018] The key empirical finding: social-welfare preferences explained behavior in dictator games significantly better than difference-aversion or competitive preferences, with about half of subjects making inequality-increasing sacrifices when those sacrifices were efficient and inexpensive. [s:010] [s:034] [s:037]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Disentangle the confounds by game design.** Seven dictator games isolated distributional preferences from reciprocity by removing any strategic interaction, while 20 response games varied whether Player A's entry helped or hurt Player B and whether helping was compatible with different social-preference models. [s:028] [s:029]
2. **Embed all competing models in one utility function.** The parameters $\rho$, $\sigma$, and $\theta$ nest self-interest ($\rho = \sigma = 0$), competitive preferences ($\sigma \leq \rho \leq 0$), difference aversion, and social-welfare preferences ($1 \geq \rho \geq \sigma > 0$) as special cases, enabling direct comparison. [s:015] [s:017] [s:018]
3. **Test predictions where models diverge.** In Berk29, where B chooses between (750,400) and (400,400), about one-third of subjects exhibited difference aversion—the strongest such evidence in the data—but in Berk23, where rejecting (800,200) for (0,0) required Pareto damage, 0 of 36 B's chose to reject. [s:035]
4. **Show social welfare dominates.** Across all dictator games, social-welfare preferences explained a significantly higher proportion of choices than difference aversion or competitive preferences, with comparisons significant at approximately $p \approx .00$. [s:037] [s:034]
5. **Demonstrate reciprocity as a separate force.** Subjects withdrew willingness to sacrifice when others were unwilling to sacrifice, and sometimes punished unfair behavior—behavior that pure distributional models cannot capture but the $\theta$ parameter does. [s:002] [s:020]
6. **Confirm inequality-increasing sacrifice exists.** In Table IV, B's were less likely to cause Pareto damage when it decreased inequality than when it increased inequality, directly contradicting the strong link implied by difference-aversion models. [s:041]

## 5. Concrete Walkthrough / Core Equation

Consider the core utility function from [s:015]: $U_B = (\rho \cdot r + \sigma \cdot s + \theta \cdot q) \cdot \pi_A + (1 - \rho \cdot r - \sigma \cdot s - \theta \cdot q) \cdot \pi_B$. [d:toy_check] Let's instantiate a social-welfare preference case where $\rho = 0.7$, $\sigma = 0.3$, $\theta = 0$, and Player B is behind ($\pi_B < \pi_A$), so $r = 1$ and $s = 0$. [d:toy_check] With $\pi_A = 800$ and $\pi_B = 200$, B's utility weight on A's payoff is $\rho \cdot r + \sigma \cdot s = 0.7$, meaning B values A's payoff at 70% of their own. [d:toy_check] Now flip to the case where B is ahead ($\pi_B > \pi_A$), so $r = 0$ and $s = 1$, giving weight $\sigma = 0.3$—B still cares about A but less. [d:toy_check] This asymmetry ($\rho > \sigma$) captures the paper's finding that people are "particularly keen to help the person who is worst off." [s:018] [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from Charness-Rabin social-welfare case: 1 >= rho >= sigma > 0
rho, sigma, theta = 0.7, 0.3, 0.0

# Case 1: B is behind (pi_B < pi_A), so r=1, s=0, q=0
pi_A, pi_B = 800, 200
r, s, q = 1, 0, 0
weight_on_A_behind = rho * r + sigma * s + theta * q
U_B_behind = weight_on_A_behind * pi_A + (1 - weight_on_A_behind) * pi_B

# Case 2: B is ahead (pi_B > pi_A), so r=0, s=1, q=0
r, s, q = 0, 1, 0
weight_on_A_ahead = rho * r + sigma * s + theta * q
U_B_ahead = weight_on_A_ahead * pi_A + (1 - weight_on_A_ahead) * pi_B

# Verify: weight on A is higher when B is behind (rho=0.7) than ahead (sigma=0.3)
assert weight_on_A_behind == 0.7, "Weight behind must equal rho"
assert weight_on_A_ahead == 0.3, "Weight ahead must equal sigma"
assert weight_on_A_behind > weight_on_A_ahead, "Social-welfare: more concern when behind"
# Verify utility computation for Case 1
assert U_B_behind == 0.7 * 800 + 0.3 * 200, "Utility formula check"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The social-welfare model's explanatory power is strongest in dictator games where reciprocity is absent and $\theta = 0$ can be imposed. [s:032] [s:034] Across all B behavior in two-player games, social-welfare preferences explained 87% of choices (equal-weighted per game), compared to 73% for difference aversion and 67% for competitive preferences. [s:042] However, the model cannot explain Pareto-damaging behavior such as rejections in the ultimatum game, because social-welfare preferences assume people always prefer Pareto improvements. [s:018] The authors acknowledge this limitation and note that reciprocity (the $\theta$ parameter) is the natural alternative explanation for such behavior. [s:018] [s:020] The paper also cautions that it does not definitively disprove difference-aversion models—some subjects may exhibit difference aversion in certain circumstances, and Fehr and Schmidt argued that only 40% of subjects need be difference-averse to explain their phenomena. [s:016] The model's reliance on a linear utility form and the strategy method (rather than direct response) are further limitations the authors flag. [s:028] [s:030]
