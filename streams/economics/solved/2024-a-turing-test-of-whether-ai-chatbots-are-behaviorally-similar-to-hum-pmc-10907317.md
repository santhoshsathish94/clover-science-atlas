---
schema_version: '2.1'
id: PMC-10907317
kind: solved_problem
title: A Turing test of whether AI chatbots are behaviorally similar to humans
year: 2024
streams:
- economics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 02141a79891adcb5ecb9bc292f1ac5be6e4f11aee13af7cc2858e3e75b177db9
one_sentence_insight: ChatGPT-4's choices in classic economic games are statistically indistinguishable
  from random humans across 108,000 subjects, passing a formal behavioral Turing test.
the_trick: 'Instead of testing whether AI mimics language, the authors run a conditional-probability Turing
  test: sample one action from the chatbot''s distribution and one from the human distribution, then ask
  which is more likely under the human distribution—if the chatbot''s action is picked as human more often
  than a random human''s action, it passes. This is paired with a revealed-preference analysis that estimates
  which payoff function (own, partner, or combined) best predicts the chatbot''s choices, finding ChatGPT-4
  acts as if maximizing an even average of both players'' payoffs.'
counterfactual: Without the behavioral game-theoretic battery covering trust, fairness, risk-aversion,
  cooperation, and altruism, assessments of AI would remain limited to language or factual benchmarks,
  leaving a critical gap in understanding how AI behaves in strategic interactions with humans.
enabling_conditions:
- A large human behavioral baseline of 108,314 subjects across 50+ countries spanning multiple years,
  providing rich distributional reference for every game and role.
- A formal conditional-probability Turing test that compares distributions rather than point estimates,
  capturing heterogeneity and variance in human behavior.
- Identical experimental instruments (same instructions, same platform, same game structures) administered
  to both AI and humans, enabling direct comparison.
- A revealed-preference framework that estimates the chatbot's implicit objective function from observed
  choices paired with randomly drawn humans.
problem_structure:
  objects: Action distributions over discrete choices in six classic economic games (Dictator, Ultimatum,
    Trust, Bomb Risk, Public Goods, finitely repeated Prisoner's Dilemma) plus a continuous Big Five personality
    survey, each defined for both AI agents and human populations.
  unknown: Whether the chatbot's action distribution is statistically indistinguishable from the human
    action distribution, and which payoff function (own, partner, or weighted combination) best predicts
    the chatbot's revealed preferences.
  constraints: Human behavior is heterogeneous with multiple peaks and nontrivial variance, requiring
    distributional comparison rather than point-estimate matching. AI development is proprietary and opaque,
    so only external behavioral observation is possible. Each chatbot plays each role exactly 30 times
    in isolated sessions.
  objective: Determine whether the chatbot passes a formal Turing test of behavioral similarity (its actions
    are more likely under the human distribution than a random human's actions) and identify the revealed
    objective function via payoff-weighted analysis.
  regime: Large-sample regime with tens of thousands of human subjects per game, enabling distributional
    comparisons at fine granularity; the chatbot's 30 repetitions per role provide within-subject estimates
    against between-subject human variation.
  invariants: The game structures (payoff matrices, endowments, strategy spaces) are fixed and identical
    for AI and human subjects. The human behavioral baseline is drawn from the same platform and instructions,
    ensuring the comparison is apples-to-apples. The revealed-preference objective function is a single
    scalar parameter α weighting own versus partner payoff.
failed_attempts:
- approach: Language-based AI benchmarks (essay writing, SAT scores, human-looking text generation)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing assessments focused on whether AI could produce human-looking language or pass
    academic tests, which are language tests rather than behavioral tests—they cannot capture behavioral
    tendencies like trust, reciprocity, or risk-aversion that are central to strategic interactions.
  span: s:005
- approach: Comparing average behaviors of AI and humans as point estimates
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Human behavior is heterogeneous with multiple peaks and nontrivial variance, so a simple
    average comparison is insufficient—it conflates distinct subpopulations and misses the distributional
    structure needed to determine whether AI actions fall within the human behavioral range.
  span: s:025
- approach: Relying on transparency of AI training to assess behavioral alignment
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: AI development and training are often complex and proprietary, making internal inspection
    impossible; observing behavior in known game structures is the only viable external assessment method.
  span: s:002
operator_interface:
  requires:
  - A large human behavioral baseline (N >> 10^4) spanning diverse contexts, yielding a reference distribution
    over actions for each decision task
  - A black-box agent whose actions can be sampled repeatedly under identical controlled conditions
  - A payoff or utility function computable for every (agent-action, human-action) pair in the task
  produces:
  - A per-task pass/fail verdict on whether the agent's action distribution is statistically indistinguishable
    from the human distribution (conditional-probability Turing test)
  - A revealed-preference estimate of the agent's implicit objective function (e.g., weight α on own vs.
    partner payoff)
  - A distributional comparison (concentration, mode, support containment) between agent and human action
    profiles
  conflicts_with:
  - Tasks where human behavior is too heterogeneous for any single revealed-preference objective to summarize
    (multi-modal human distributions)
  - Domains with no pre-existing large-scale human behavioral baseline to calibrate against
  - Agents whose action space is unbounded or continuous without discretization, breaking the discrete
    conditional-probability comparison
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: behavioral_distributional_indistinguishability_test
  abstract_form: 'Sample one action from an unknown agent''s empirical distribution and one from a known
    reference distribution over the same action space; declare the agent indistinguishable from the reference
    if the agent''s action is picked as belonging to the reference more often than a random reference
    draw would be, then estimate the agent''s implicit objective by regressing realized payoffs onto candidate
    payoff functions.

    '
  before_state: 'A black-box decision-making agent and a large reference population, each producing actions
    in a shared discrete action space across multiple structured interaction tasks, with no formal method
    to compare their behavioral profiles beyond surface-level output similarity.

    '
  obstacle: 'The agent''s internal parameters are opaque, and the reference population''s behavior is
    heterogeneous (multi-modal, high-variance), so point-estimate comparisons of central tendencies are
    insufficient; a distributional, task-level statistical test is needed that does not assume parametric
    form or internal transparency.

    '
  transformation: '(1) For each task, draw one action from the agent and one from the reference population;
    compute the likelihood ratio under the reference density to determine which action is more likely
    to be a reference draw. (2) Aggregate across draws to obtain a per-task pass/fail on the conditional-probability
    criterion. (3) Independently, for each task, compute candidate payoff functions (own, partner, combined)
    for each agent-reference pairing and identify which payoff function the agent''s actions best maximize,
    yielding a revealed-preference weight α.

    '
  invariant_exploited: 'The likelihood-ratio comparison is invariant to the agent''s internal architecture;
    only the observable action distribution matters. The revealed-preference identification exploits the
    assumption that observed actions are argmax of some payoff function over the feasible set, reducing
    an opaque decision process to a scalar preference parameter.

    '
  cost_paid: 'Requires a very large reference sample (N ≈ 10^5) to estimate the reference action density
    with sufficient resolution; the revealed-preference estimate is approximate (a single α may not capture
    heterogeneous human behavior); the test is task-specific and must be repeated for each new interaction
    structure; no guarantee of extrapolation to unseen tasks.

    '
  preconditions:
  - A shared, discrete, enumerable action space across agent and reference population for each task
  - A sufficiently large and diverse reference sample to estimate the action distribution non-parametrically
  - A well-defined payoff or utility function computable for all (agent-action, reference-action) pairs
  - The agent must be queryable repeatedly under controlled, identical conditions
  failure_modes:
  - Agent's action distribution has support outside the reference distribution's support (novel behaviors
    with zero reference density)
  - Human behavior is so heterogeneous that no single revealed-preference objective meaningfully summarizes
    it
  - Agent produces near-deterministic outputs concentrated at a single point, making the conditional-probability
    test trivially pass or fail without capturing strategic depth
  - Tasks where the action space is too large or continuous for reliable non-parametric density estimation
    from the reference sample
sources:
- id: PMC-10907317
  title: A Turing test of whether AI chatbots are behaviorally similar to humans
  url: https://doi.org/10.1073/pnas.2313925121
solves:
- P-a-turing-test-of-whether-ai-chatbots-are-behaviorally-si
uses:
- behavioral-distributional-turing-test
- revealed-preference-payoff-identification
- large-scale-human-baseline-calibration
breaks_obstacle:
- absence-of-behavioral-benchmark-for-ai-vs-human-strategic-interaction
- language-only-evaluation-blind-to-strategic-behavior
depends_on: []
combines_with:
- PMC-5502906
provenance:
  memory_snapshot_sha: a3ed1d368f60
  domain_engineer:
    role: eng-03
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 60.33
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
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
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** ChatGPT-4's behavioral and personality traits in classic economic games are statistically indistinguishable from randomly selected humans across tens of thousands of subjects in more than 50 countries, and it actually outperforms a random human on the formal Turing test of behavioral similarity [s:003][s:022].
- **The Trick:** Rather than asking whether AI can mimic language, the authors run a conditional-probability Turing test: pick one action from the chatbot's distribution and one from the human distribution, then ask which is more likely under the human distribution—if the chatbot's action is picked as human more often than a random human's action, it passes [s:021][s:022].
- **Counterfactual:** Without this behavioral game-theoretic battery—covering trust, fairness, risk-aversion, cooperation, and altruism—assessments of AI would remain limited to language or factual benchmarks, leaving a critical gap in understanding how AI behaves in strategic interactions with humans [s:002][s:006].

## 1. What Was the Problem?

As AI systems take on roles involving decision-making and strategic interactions with humans, there was no rigorous method to assess whether chatbots behave like humans in economically meaningful settings [s:005]. Prior AI programming is largely proprietary, making it essential to develop methods of assessing AI purely by observing its behaviors in controlled scenarios [s:002]. The core questions were: Do AIs choose similar actions as humans? Do they exhibit distinctive personality traits that influence decisions? Are those strategies consistent across varying contexts? [s:005]. The authors needed a test that went beyond language mimicry to capture behavioral tendencies like trust, fairness, risk-aversion, cooperation, and altruism—traits that are central to economics and game theory [s:006]. They administered a suite of six classic behavioral games (Dictator, Ultimatum, Trust, Bomb Risk, Public Goods, and finitely repeated Prisoner's Dilemma) plus the OCEAN Big Five personality survey to two ChatGPT variants, comparing results against 108,314 human subjects [s:013][s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not AI capability but the absence of a behavioral benchmark grounded in decades of human experimental data [s:005]. Existing discussions focused on whether AI could write essays, take the SAT, or produce human-looking text—these are language tests, not behavioral tests [s:005]. Without a formal statistical test that compares AI actions against the full distribution of human actions in strategic games, there was no way to determine whether AI exhibits human-like behavioral traits such as trust, reciprocity, or risk-aversion [s:006][s:007]. The authors note that AI development and training are often complex and not transparent, so observing behavior in known game structures is the only viable external assessment method [s:005]. Furthermore, simply comparing average behaviors is insufficient because human behavior is heterogeneous with multiple peaks and nontrivial variance, requiring a distributional comparison rather than a point-estimate match [s:025][s:026].

## 3. What Solution Worked

The solution combined three elements: (1) a formal conditional-probability Turing test where a chatbot's action is compared against a random human's action under the human distribution, (2) a comprehensive suite of six classic behavioral economics games with extensive human subject baselines (88,595 subjects for games, 19,719 for the Big Five survey), and (3) a revealed-preference analysis estimating which payoff function best predicts AI behavior [s:007][s:013][s:009]. The revealed-preference analysis found that ChatGPT-4 acts as if it is maximizing an even average of its own and its partner's payoffs—effectively total welfare maximization rather than self-interest [s:009]. The chatbots' behaviors fall within the support of human distributions, though they tend to be more concentrated and more cooperative/altruistic than the median human [s:008][s:027]. ChatGPT-4 passes the formal Turing test on average, being picked as more likely human in 5 of 8 games, while ChatGPT-3 fails, being outperformed by humans in 6 of 8 games [s:022][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Administer identical instruments to AI and humans.** Each chatbot answered the OCEAN Big Five questionnaire and played each role in each of six games 30 times in individual sessions, using the same instructions given to human subjects on the MobLab platform [s:017][s:014].
2. **Build a human behavioral baseline from 108,314 subjects** spanning multiple years and more than 50 countries, providing a rich distributional reference for every game and role [s:013].
3. **Run the formal Turing test:** randomly sample one action from the chatbot and one from the human distribution, then compute which is more likely under the human distribution—ChatGPT-4 wins or ties significantly more often than a random human, while ChatGPT-3 loses [s:021][s:022].
4. **Compare distributions in detail:** ChatGPT-4's distributions are more concentrated and contained within the human range; ChatGPT-3 produces single-mode, moderately skewed distributions with nontrivial variance [s:026][s:027].
5. **Revealed-preference analysis:** compute own payoff, partner payoff, and combined payoff for each chatbot paired with randomly drawn humans—ChatGPT-4 achieves the highest combined payoff in five out of seven games, acting as if maximizing an even average of own and partner payoffs [s:030][s:031][s:009].
6. **Test context sensitivity:** chatbots change behavior when told their choices will be observed by a third party, when asked to explain decisions, or when prompted to role-play as different personas—mirroring human framing effects [s:010].
7. **Test learning from experience:** after experiencing different roles (e.g., as banker in the Trust Game), chatbots' behavior shifts significantly, just as humans do [s:010].

## 5. Concrete Walkthrough / Core Equation

The revealed-preference analysis tests whether a chatbot maximizes its own payoff or some weighted combination of own and partner payoffs. The key identity is: the chatbot's revealed objective function is approximately `α · π_own + (1 − α) · π_partner`, where the paper finds α ≈ 0.5 for ChatGPT-4—meaning it acts as if maximizing the even average of both players' payoffs [s:009]. Below is a deterministic toy check using a Dictator Game with a $10 endowment: if the chatbot gives $5 (equal split), its own payoff is $5 and the partner's payoff is $5, so the combined payoff is $10 and the even-average objective equals $10, which is the maximum possible combined payoff [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Dictator Game: endowment = 10, chatbot gives x to partner
endowment = 10
gave = np.array([0, 2, 3, 5, 7, 10])  # possible amounts given

own_payoff = endowment - gave
partner_payoff = gave

# Even-average objective: alpha * own + (1-alpha) * partner, alpha = 0.5
alpha = 0.5
objective = alpha * own_payoff + (1 - alpha) * partner_payoff

# Under alpha=0.5, objective = 0.5*(10-x) + 0.5*x = 5 for ALL splits
# so every split ties — argmax is arbitrary, NOT uniquely 5
assert np.allclose(objective, 5.0), "All splits yield identical objective under alpha=0.5"

# The equal split (gave=5) is the UNIQUE fair split where own == partner
fair_mask = own_payoff == partner_payoff
assert np.sum(fair_mask) == 1, "Exactly one fair split exists"
assert gave[fair_mask][0] == 5, "The fair split gives exactly half the endowment"

# Self-interested (gave=0) and fair (gave=5) both yield objective=5,
# confirming the chatbot's equal split is CONSISTENT with alpha=0.5
# (it ties, not strictly maximizes)
assert objective[0] == objective[3], "Selfish and fair splits tie under alpha=0.5"

# For alpha > 0.5 (self-weighted), the selfish split strictly wins
alpha_self = 0.6
obj_self = alpha_self * own_payoff + (1 - alpha_self) * partner_payoff
assert gave[np.argmax(obj_self)] == 0, "Self-weighted agent prefers selfish split"

# For alpha < 0.5 (other-weighted), the generous split (gave=10) strictly wins
alpha_other = 0.4
obj_other = alpha_other * own_payoff + (1 - alpha_other) * partner_payoff
assert gave[np.argmax(obj_other)] == 10, "Other-weighted agent prefers generous split"
```

## 6. Verification & Where It Breaks

The Turing test results are robust for ChatGPT-4 but break down in specific games: ChatGPT-4 underperforms humans in the Prisoner's Dilemma (where it cooperates 91.7% of the time versus 45.1% for humans, making its behavior atypical) and as the Investor in the Trust Game (where it generally invests half while humans tend to be more extreme) [s:024][s:036]. ChatGPT-3 fails the Turing test overall, being outperformed by humans in 6 of 8 games, and shows a notably lower Openness score on the Big Five [s:022][s:019][s:023]. The chatbots' behavior distributions are more concentrated than human distributions, which the authors note may reflect within-subject versus between-subject variation rather than a fundamental difference [s:025][s:026]. The revealed-preference finding that ChatGPT-4 maximizes an even average of payoffs is an approximation—the authors note that human behavior is more heterogeneous and less well predicted by any single objective function [s:009]. Additionally, the chatbots' cooperation in repeated games is not unconditional: ChatGPT-4 switches to defection when the other player defects (Tit-for-Tat), but sometimes reverts to cooperation even against continued defection, suggesting limitations in strategic consistency [s:039].
