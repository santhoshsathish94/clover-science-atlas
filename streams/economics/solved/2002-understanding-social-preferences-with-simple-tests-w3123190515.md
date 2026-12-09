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
one_sentence_insight: People are far more motivated to increase total social welfare—especially helping
  the worst-off—than to reduce payoff differences between themselves and others.
the_trick: Design a wide array of 29 simple games (467 participants, 1697 decisions) that deliberately
  break the confound between inequality reduction and Pareto-improving sacrifice, which had been universal
  in prior experiments. By including games where inequality-increasing sacrifice is possible and where
  reciprocity cannot be aroused (dictator games), the design isolates which social preferences actually
  drive behavior.
counterfactual: Without this design, difference-aversion models would have continued to appear validated
  simply because every prior game made inequality reduction the only available way to depart from self-interest,
  making it impossible to distinguish genuine inequality aversion from social-welfare concern or reciprocity.
enabling_conditions:
- Experimental games that allow both inequality-reducing and inequality-increasing sacrifice, breaking
  the confound present in all prior designs
- Dictator games with no strategic interaction, eliminating reciprocity as a confound and isolating pure
  distributional preferences
- A simple linear two-person utility model with separable parameters for behind-advantage status and misbehavior,
  enabling clean model comparison
- Large sample across 29 games and 14 sessions providing enough variation to statistically discriminate
  between competing preference models
problem_structure:
  objects: Two-person strategic games with monetary payoff vectors (π_A, π_B), a linear utility function
    over payoffs parameterized by weights on own-payoff, behind-status, ahead-status, and misbehavior
    indicators, and a set of 29 game structures varying in efficiency, distribution, and strategic interaction.
  unknown: The true parameter ranges (ρ, σ, θ) governing each subject's social preferences—specifically
    whether ρ ≥ σ > 0 (social-welfare) or σ < 0 (difference-aversion) best explains observed choices.
  constraints: Every prior game confounded inequality aversion with social-welfare concern and reciprocity;
    only games where Pareto-improving sacrifice also reduces inequality were available, making the two
    models observationally equivalent in existing data.
  objective: Identify which family of social-preference models (difference-aversion vs. social-welfare
    vs. reciprocity) best fits observed behavior across a maximally diverse set of simple games, using
    likelihood-based model comparison.
  regime: Finite-sample experimental regime with 467 participants making 1697 decisions across 29 two-person
    games; no asymptotic assumptions, relying on statistical significance of model-fit comparisons.
  invariants: The linear utility specification U_B = w_A·π_A + w_B·π_B with w_A + w_B = 1 holds across
    all games; Pareto-improving moves are always preferred under social-welfare preferences by construction;
    reciprocity enters only through the misbehavior indicator q.
failed_attempts:
- approach: Difference-aversion models (e.g., Fehr-Schmidt) fitted to existing experimental games
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Every existing experiment confounded inequality aversion with social-welfare concern
    and reciprocity, because the games studied only allowed efficient helpful sacrifice that decreased
    inequality and only tested behavior when no motive for retaliation was aroused, making difference-aversion
    predictions indistinguishable from alternative explanations.
  span: s:009
- approach: Ultimatum-game rejection interpretations as evidence of inequality aversion
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: When subjects rejected unfair offers in ultimatum games, it was impossible to tell whether
    they were truly averse to inequality or were motivated by reciprocity, since both forces predict the
    same behavior in that game structure.
  span: s:009
operator_interface:
  requires:
  - A set of decision environments where at least one environment permits Pareto-improving actions that
    increase inequality (breaking the confound)
  - A linear or parametric utility family with separable weights on own-payoff, others-payoff, and a reciprocity
    indicator
  - Environments with no strategic interaction (dictator-type) to isolate distributional preferences from
    reciprocity
  produces:
  - A parameterized preference model whose weights are identified by comparative fit across a diverse
    game set rather than a single confounded game
  - A clear separation between distributional-preference parameters and reciprocity parameters
  conflicts_with:
  - Environments where all available actions simultaneously reduce inequality and increase total surplus
    (confound persists)
  - Settings where Pareto-damaging behavior dominates and the model assumes strict Pareto-improvement
    preference
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Design a diverse set of simple strategic environments that orthogonally vary which behavioral
    predictions are available, then fit a linear utility model with separable distributional and reciprocity
    parameters to identify which motivational forces actually drive observed choices.

    '
  before_state: 'A population of agents whose choices in existing environments are consistent with multiple
    competing motivational models, because every available action simultaneously reduces inequality and
    increases surplus, making the two motives observationally equivalent.

    '
  obstacle: 'All existing decision environments confound two distinct motivational forces—inequality reduction
    and surplus maximization—because the only available departures from self-interest happen to decrease
    inequality, so no single environment can discriminate between competing explanations.

    '
  transformation: 'Construct a wide array of simple games (spanning both cooperative and strategic settings)
    that deliberately include environments where inequality-increasing sacrifice is possible and environments
    with no strategic interaction, then parameterize a linear utility function with separate weights for
    helping-behind, helping-ahead, and reciprocity, and compare model fit across the full game set.

    '
  invariant_exploited: 'The algebraic structure of a linear utility function with indicator-conditioned
    weights allows each motivational parameter to be isolated by selecting environments where specific
    parameters are the only ones that can explain departures from self-interest.

    '
  cost_paid: 'Requires a large number of distinct experimental environments (29 games, 467 participants)
    to achieve statistical discrimination between models; individual games remain underpowered, and the
    simple linear parameterization of reciprocity is acknowledged as crude.

    '
  preconditions:
  - At least one environment must permit Pareto-improving actions that increase inequality (otherwise
    the confound is unbroken)
  - At least one environment must lack strategic interaction (otherwise reciprocity cannot be separated
    from distributional preference)
  - The utility family must be linear enough that parameter ranges map cleanly onto distinct behavioral
    predictions
  failure_modes:
  - When all available actions are Pareto-improving and inequality-reducing simultaneously, the design
    cannot discriminate between social-welfare and difference-aversion motives
  - When Pareto-damaging behavior is common, the model's assumption that agents always prefer Pareto improvements
    fails, and reciprocity alone cannot fully explain the pattern
  - When the population is heterogeneous with a minority exhibiting a different preference structure,
    aggregate fit comparisons may mask the minority model
sources:
- id: W3123190515
  title: Understanding Social Preferences with Simple Tests
  url: https://doi.org/10.1162/003355302760193904
solves:
- P-understanding-social-preferences-with-simple-tests
uses:
- confound-breaking-experimental-design
- linear-utility-parameterization
- multi-game-comparative-fit
breaks_obstacle:
- confounded-inequality-reduction-vs-social-welfare
- retaliation-motive-entangled-with-distributional-preference
depends_on: []
combines_with:
- ARXIV-2511.11157
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 55.31
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** People are far more motivated to increase total social welfare—especially helping the worst-off—than to reduce payoff differences between themselves and others, a finding that overturns the dominant "difference-aversion" models of social preferences. [s:002]
- **The Trick:** Design a wide array of simple games (29 games, 467 participants, 1697 decisions) that deliberately break the confound between inequality reduction and Pareto-improving sacrifice, which had been universal in prior experiments. [s:009]
- **Counterfactual:** Without this design, difference-aversion models would have continued to appear validated simply because every prior game made inequality reduction the only available way to depart from self-interest. [s:009]

## 1. What Was the Problem?
Economic experiments consistently showed people departing from self-interest, inspiring formal models of "social preferences." [s:002] Two competing families of models emerged: "difference-aversion models" assumed players are motivated to reduce differences between their payoffs and others' payoffs, while "social-welfare models" assumed people like to increase social surplus, caring especially about helping those who are worst off. [s:008] The critical problem was that every existing experiment confounded these two motivations: the games studied only allowed efficient helpful sacrifice that decreased inequality, and only when a motive for retaliation was not aroused. [s:009] This meant the tight fit of difference-aversion models might merely reflect the fact that in many games studied, their predictions happened to be the only way subjects could depart from self-interest, and to be the same as predictions of reciprocity. [s:009] Researchers needed a more discerning examination that could separate these competing explanations. [s:009]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was experimental design, not theory. [s:009] Nearly all prior games confounded two things: they only allowed inequality-reducing sacrifice (not inequality-increasing sacrifice), and they only tested behavior when no motive for retaliation was aroused. [s:009] This meant that when subjects rejected unfair offers in ultimatum games, it was impossible to tell whether they were truly averse to inequality or were motivated by reciprocity. [s:009] The tight fit of difference-aversion models may merely reflect the fact that in many of the games studied, their predictions happened both to be the only way that subjects can depart from self-interest, and to be the same as the predictions of reciprocity. [s:009] Without games that disentangle these forces, the field could not distinguish between genuine inequality aversion and other motivations like social-welfare concern or reciprocity. [s:009]

## 3. What Solution Worked
The authors designed a simple linear two-person model of preferences where Player B's utility is a weighted sum of her own payoff and A's payoff, with weights depending on whether A is ahead or behind and whether A has misbehaved. [s:015] The key formula is U_B = (ρ·r + σ·s + θ·q)·π_A + (1 − ρ·r − σ·s − θ·q)·π_B, where r = 1 if B is behind, s = 1 if B is ahead, and q = −1 if A misbehaved. [s:015] Social-welfare preferences correspond to 1 ≥ ρ ≥ σ > 0, meaning people always prefer Pareto improvements but care more about helping those who are behind. [s:018] Difference-aversion models correspond to σ < 0, meaning people dislike being ahead of others. [s:017] Reciprocity is captured by θ > 0, which reduces both ρ and σ when A has misbehaved. [s:020] The experimental design then used 29 games across 14 sessions with 467 participants to test which parameter ranges best explain observed behavior. [s:009]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Break the confound by designing games where inequality-increasing sacrifice is possible.** About half of subjects made inequality-increasing sacrifices when these were efficient and inexpensive, which social-welfare preferences predict but difference aversion cannot explain. [s:010] [s:011]
2. **Isolate distributional preferences from reciprocity using seven dictator games.** In these games, no strategic interaction exists, so reciprocity cannot be aroused. Social-welfare preferences far outperformed all other models in explaining behavior here. [s:034]
3. **Test reciprocity through response games where B's choice follows A's move.** Subjects withdraw willingness to sacrifice when others are unwilling to sacrifice, and sometimes punish unfair behavior, confirming reciprocity as a distinct force. [s:002]
4. **Compare model fit across all games.** Social-welfare preferences explained behavior significantly better than difference aversion or competitive preferences, with comparisons significant at p ≈ .00 when treating observations as independent. [s:037]
5. **Show that Pareto-damaging behavior is rare and not strongly linked to inequality reduction.** B's engaged in Pareto-damaging behavior only 17 percent of the time, and were actually less likely to cause Pareto damage when it decreased inequality than when it increased inequality. [s:041]

## 5. Concrete Walkthrough / Core Equation
Consider a toy example with two players. [d:toy_check] Player B faces a choice between (π_A, π_B) = (800, 200) and (400, 400). Here B is behind in the first option (π_B < π_A, so s = 1, r = 0) and tied in the second (r = 0, s = 0). Under social-welfare preferences (ρ = 0.5, σ = 0.3, θ = 0), B's utility for option 1 is 0.3·800 + 0.7·200 = 380, and for option 2 is 0·800 + 1·400 = 400, so B prefers the equal split. Under difference aversion (ρ = −0.2, σ = −0.5, θ = 0), B's utility for option 1 is −0.5·800 + 1.5·200 = −100, and for option 2 is 1·400 = 400, so B also prefers equality here—but the models diverge when B is ahead and must sacrifice to reduce inequality. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def utility_B(pi_A, pi_B, rho, sigma, theta, q):
    r = 1 if pi_B > pi_A else 0
    s = 1 if pi_B < pi_A else 0
    weight_A = rho * r + sigma * s + theta * q
    weight_B = 1 - weight_A
    return weight_A * pi_A + weight_B * pi_B

# Social-welfare: 1 >= rho >= sigma > 0
rho_sw, sigma_sw, theta_sw = 0.5, 0.3, 0.0
# B is behind: (800, 200) vs tied (400, 400)
u1_sw = utility_B(800, 200, rho_sw, sigma_sw, theta_sw, 0)
u2_sw = utility_B(400, 400, rho_sw, sigma_sw, theta_sw, 0)
assert u1_sw == 0.3*800 + 0.7*200  # = 380
assert u2_sw == 400.0
assert u2_sw > u1_sw  # prefers equal split

# B is ahead: (200, 800) vs (400, 400) — sacrifice to reduce inequality
u3_sw = utility_B(200, 800, rho_sw, sigma_sw, theta_sw, 0)
u4_sw = utility_B(400, 400, rho_sw, sigma_sw, theta_sw, 0)
assert u3_sw == 0.5*200 + 0.5*800  # = 500
assert u4_sw == 0.3*400 + 0.7*400  # = 400
assert u3_sw > u4_sw  # social-welfare: keep advantage (Pareto-efficient)
```
[d:toy_check]

## 6. Verification & Where It Breaks
The paper's evidence is strong but not definitive. [s:014] The authors explicitly state they do not believe the paper establishes definitively that previous interpretations of non-self-interested behavior have been wrong. [s:014] Some subjects do exhibit difference-averse behavior in certain circumstances, and Fehr and Schmidt argued that only 40 percent of subjects need be difference-averse to explain the phenomena they explain, which is arguably consistent with the data. [s:016] The model also cannot explain Pareto-damaging behavior such as rejections in the ultimatum game, since social-welfare preferences assume people always prefer Pareto improvements. [s:018] Reciprocity (θ > 0) is the natural alternative explanation for such behavior, but the paper's simple parameterization of reciprocity is acknowledged as crude. [s:020] The authors note that their analysis clarifies confounds in previous research rather than conclusively disproving difference-aversion models. [s:014] The broader claim is that once we examine a wider array of simpler, more diagnostic games, social-welfare preferences provide a better fit than difference-aversion models. [s:013]
