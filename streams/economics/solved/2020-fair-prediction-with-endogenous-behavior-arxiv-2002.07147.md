---
schema_version: '2.1'
id: ARXIV-2002.07147
kind: solved_problem
title: Fair Prediction with Endogenous Behavior
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 08fc2e1525d47fcaf2076d928911cc5687a12b45f440ff2c4fdfcbba23342674
one_sentence_insight: When agents rationally respond to enforcement rules, equalizing
  false positive and false negative rates across groups minimizes crime, while equalizing
  predictive parity does not.
the_trick: Because the signal distributions depend only on guilt or innocence—not
  on group membership—the optimal policy sets the same threshold on the raw signal
  for every group, which automatically equalizes disincentives, FPR, and FNR across
  groups regardless of how outside-option distributions differ. This works because
  a common signal threshold conditions decisions only on information under the agent's
  control (their action), making the rule maximally effective at deterring crime.
counterfactual: Without endogenizing behavior, the optimal policy would instead use
  a common threshold on posterior beliefs, which equalizes PPV but conditions on group-level
  priors that agents cannot influence, distorting incentives without improving deterrence.
  The resulting policy fails to minimize the equilibrium crime rate because it ignores
  that base rates are themselves decision variables shaped by incentives.
enabling_conditions:
- Signal distributions are group-independent conditional on guilt or innocence status
- Agents are rational actors whose crime decisions respond endogenously to the adjudicator's
  classification rule
- The adjudicator's objective is explicitly welfare-based (minimizing total crime
  rate) rather than purely normative
- Outside-option distributions may differ across groups without breaking the common-threshold
  optimality result
problem_structure:
  objects: Two demographic groups of agents, each privately drawing a crime reward,
    punishment cost, and outside option. An adjudicator observes a noisy signal whose
    density depends only on guilt or innocence, not group. The adjudicator chooses
    a classification rule mapping signals to arrest probabilities.
  unknown: The optimal signal-to-decision mapping (threshold function) that minimizes
    the total equilibrium crime rate across all groups, accounting for endogenous
    behavioral responses.
  constraints: Signal densities are group-independent conditional on guilt/innocence.
    Agents commit crime if reward minus expected penalty exceeds their private outside
    option. The adjudicator cannot directly observe guilt, only a noisy signal.
  objective: Minimize the total crime rate across all groups, where each group's crime
    rate is the survivor function of its outside-option distribution evaluated at
    the marginal disincentive (TPR minus FPR).
  regime: Static partial-equilibrium setting with two groups, continuous signal space,
    and rational inattentive agents responding to marginal enforcement incentives.
  invariants: The marginal disincentive to commit crime for each group equals TPR
    minus FPR. Under group-independent signal distributions, the optimal policy equalizes
    disincentives, FPR, and FNR across groups automatically.
failed_attempts:
- approach: Exogenous-type fairness frameworks assuming agent types are fixed regardless
    of the decision rule
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Virtually all prior work assumed agent types were exogenously determined,
    ignoring that the base rate of crime is itself a decision variable shaped by incentives,
    so optimizing classification accuracy under this assumption leads to posterior-threshold
    rules that do not minimize the equilibrium crime rate.
  span: s:005
- approach: Normative fairness metrics disconnected from welfare consequences (e.g.,
    predictive parity, equalized odds treated as standalone goals)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Proposed fairness notions were motivated by ethical or normative
    grounds without evaluating how they interact with real objectives like minimizing
    crime, leaving practitioners unable to rank competing fairness metrics against
    any welfare criterion.
  span: s:005
- approach: Impossibility results showing equalizing FPR, FNR, and PPV simultaneously
    is impossible under mild conditions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The impossibility results left practitioners without guidance on
    which metric to prioritize because, without endogenizing behavior, there was no
    principled way to rank fairness notions against a welfare objective.
  span: s:033
- approach: Outcome tests based on common posterior thresholds to detect disparate
    treatment
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Identifying the marginal agent in each group is practically difficult
    due to the infra-marginality problem, making common-posterior-threshold outcome
    tests hard to implement in real adjudication settings.
  span: s:008
operator_interface:
  requires:
  - Signal likelihood distributions are group-invariant conditional on latent type
    (f(s|guilty) and f(s|innocent) identical across groups)
  - Agents' observable actions respond monotonically to the marginal detection probability
    (disincentive)
  - A single welfare objective (e.g., aggregate crime rate) is specified to rank fairness
    notions
  produces:
  - A decision rule that equalizes false positive rates, false negative rates, and
    marginal disincentives across all groups simultaneously
  - Proof that the equalized-disincentive rule minimizes the aggregate welfare objective
    under the stated assumptions
  conflicts_with:
  - Signal distributions differ across groups conditional on latent type (group-dependent
    noise)
  - Welfare objective requires equalizing posterior predictive values rather than
    minimizing aggregate action rate
  - Dynamic feedback loops where past decisions alter future outside-option distributions
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'When agents endogenously choose actions in response to a decision
    rule, the welfare-optimal rule sets a common threshold on the group-invariant
    raw signal, which automatically equalizes the marginal incentive gradient across
    groups without conditioning on group-level priors.

    '
  before_state: 'A population of agents with heterogeneous outside-option distributions
    across groups, each choosing actions based on private payoffs and a noisy signal;
    a decision-maker must select a classification policy that satisfies fairness constraints
    while optimizing a welfare objective.

    '
  obstacle: 'Multiple fairness metrics (equalized false positive rates, equalized
    false negative rates, equalized positive predictive values) are mutually incompatible
    under exogenous-type assumptions, and the exogenous-type framework provides no
    principled way to rank them against a welfare objective because it ignores that
    the base rate of the latent type is itself shaped by incentives.

    '
  transformation: 'Endogenize agent behavior by modeling each agent''s action as a
    rational response to the marginal detection probability (disincentive = TPR −
    FPR). Because the signal likelihood is group-invariant, the optimal policy applies
    the same threshold on the raw signal for every group, which equalizes disincentives,
    FPR, and FNR across groups and minimizes the aggregate action rate.

    '
  invariant_exploited: 'Group-invariance of the signal likelihood conditional on latent
    type: the likelihood ratio f(s|guilty)/f(s|innocent) is identical across groups,
    so the optimal threshold on the raw signal is group-independent and automatically
    equalizes the incentive gradient without needing group-level prior information.

    '
  cost_paid: 'Requires the strong assumption that signal distributions are group-invariant
    conditional on latent type; when signal quality or observation intensity differs
    across groups, the common-threshold rule is no longer optimal and the clean equalization
    result breaks down.

    '
  preconditions:
  - Signal likelihoods are group-invariant conditional on latent type
  - Agents' action choices respond monotonically to the marginal detection probability
  - A single aggregate welfare objective is specified to rank competing fairness notions
  failure_modes:
  - Group-dependent signal distributions (e.g., noisier observations for certain groups)
    break the common-threshold optimality
  - Dynamic settings where past decisions feed back into future outside-option distributions
    invalidate the static equilibrium characterization
  - Welfare objectives that require equalizing posterior predictive values (rather
    than minimizing aggregate action rate) are not served by the common-threshold
    rule
sources:
- id: ARXIV-2002.07147
  title: Fair Prediction with Endogenous Behavior
  url: https://arxiv.org/abs/2002.07147
solves:
- P-fair-prediction-with-endogenous-behavior
uses:
- bayes_optimal_signal_thresholding
- incentive_compatible_screening
- group_invariant_likelihood_ratio
breaks_obstacle:
- exogenous_type_assumption_blindness
- fairness_metric_impossibility_without_welfare_anchor
- infra_marginality_identification_problem
depends_on: []
combines_with:
- ARXIV-2510.20606
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 52.28
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-11
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** When agents endogenously choose whether to commit crime based on the decision rule they face, equalizing false positive and false negative rates across groups is the policy that minimizes overall crime rate, while equalizing positive predictive value is not aligned with this objective [s:002][s:006].
- **The Trick:** Because the signal distributions are group-independent (depending only on guilt/innocence, not group), the optimal policy sets the *same threshold on the raw signal* for every group, which automatically equalizes disincentives, FPR, and FNR across groups—regardless of how outside-option distributions differ [s:035][s:034].
- **Counterfactual:** If crime choices were exogenous (fixed base rates), the optimal policy would instead use a common threshold on *posterior beliefs*, which equalizes PPV but does *not* minimize crime when behavior responds to incentives [s:041][s:006].

## 1. What Was the Problem?

Policymakers and regulators want algorithms in consequential domains (criminal justice, lending, hiring) to satisfy fairness constraints, but multiple fairness notions exist that are mutually incompatible [s:003]. The COMPAS case illustrated this: ProPublica demanded parity in false positive and false negative rates across racial groups, while Northpointe argued their algorithm satisfied predictive parity (equal PPV) [s:004]. Prior impossibility results showed these metrics cannot all hold simultaneously under mild conditions [s:004].

The deeper bottleneck was that the existing literature assumed agent types—such as whether someone commits a crime—are *exogenously fixed*, unaffected by the decision rule itself [s:005]. In reality, individuals respond to incentives: if a policy makes punishment more likely, some agents will deter from crime. The distribution of outside options (e.g., legal employment opportunities) differs across demographic groups, creating heterogeneous behavioral responses [s:012]. No prior framework connected fairness metrics to the *equilibrium crime rate* that results when agents rationally respond to the adjudicator's rule [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The existing fairness literature suffered from two critical blind spots. First, proposed fairness notions were disconnected from real economic and social consequences—they were motivated by ethical/normative grounds without evaluating how they interact with objectives like minimizing crime [s:005]. Second, and more fundamentally, virtually all prior work assumed agent types were exogenously determined [s:005]. Under this assumption, optimizing classification accuracy leads to a common posterior threshold rule, but this ignores that the base rate of crime itself is a decision variable shaped by incentives [s:006].

The impossibility results (equalizing FPR, FNR, and PPV simultaneously is impossible) left practitioners without guidance on which metric to prioritize [s:033]. Without endogenizing behavior, there was no principled way to rank fairness notions against a welfare objective. Outcome tests based on common posterior thresholds were also practically difficult to implement due to the infra-marginality problem—identifying the marginal agent in each group is hard [s:008].

## 3. What Solution Worked

The paper models agents as rational actors whose crime decisions respond endogenously to the adjudicator's classification rule [s:006]. Each agent compares the net benefit of crime (reward minus expected penalty) against a private outside option. The adjudicator's objective is to minimize the total crime rate across all groups [s:013].

The key result (Theorem 1) shows that the optimal policy—the one minimizing overall crime—sets the same threshold on the raw signal for each group, which equivalently equalizes false positive rates, false negative rates, and the marginal disincentive to commit crime across groups [s:034]. This is *not* the same as equalizing posterior thresholds or PPV. The intuition: using a common signal threshold means decisions depend only on information under the agents' control (their action), not on group-level priors that agents cannot influence, making the rule maximally effective at deterring crime [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model setup:** Agents in two groups each privately draw a crime reward, punishment cost, and outside option. They commit crime if reward minus expected penalty exceeds outside option [s:027]. The adjudicator observes a noisy signal whose distribution depends only on guilt/innocence, not group [s:025].

2. **Disincentive equals TPR minus FPR:** The marginal disincentive to commit crime for group *g* equals $\text{TPR}_g - \text{FPR}_g$, which is the probability gap between being caught given guilt versus innocence [s:029].

3. **Crime rate is decreasing in disincentive:** Each group's crime rate equals the survivor function of the outside-option distribution evaluated at the disincentive threshold—higher disincentive means fewer agents find crime worthwhile [s:035].

4. **Optimal policy maximizes disincentive identically across groups:** Since signal distributions are group-independent, the optimal $\beta_g(s)$ is the same function for all groups (set to 1 where $f_{\text{crime}}(s) \geq f_{\text{innocent}}(s)$), yielding identical disincentives, FPR, and FNR [s:035].

5. **Why posterior thresholds fail:** A common posterior threshold uses group-specific priors (which reflect different equilibrium crime rates) to set different signal thresholds. This conditions on group-level information agents cannot control, distorting incentives without improving deterrence [s:015][s:041].

## 5. Concrete Walkthrough / Core Equation

Consider two groups with identical signal distributions but different outside-option distributions. Let $f_c(s)$ and $f_i(s)$ be the signal densities for criminals and innocents. Suppose $f_c(s) = s$ on $[0,1]$ and $f_i(s) = 2(1-s)$ on $[0,1]$. The optimal threshold is where $f_c(s^*) = f_i(s^*)$, giving $s^* = 2/3$ [d:toy_check].

Both groups use threshold $s^* = 2/3$. Then $\text{TPR} = \int_{2/3}^1 s\,ds = 5/18$ and $\text{FPR} = \int_{2/3}^1 2(1-s)\,ds = 1/9$. The disincentive equals $\text{TPR} - \text{FPR} = 5/18 - 2/18 = 3/18 = 1/6$ for *both* groups, regardless of their outside-option distributions [d:toy_check].

If instead we used a common posterior threshold (say posterior = 0.5), the threshold would differ by group because priors differ, breaking disincentive equalization [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Signal densities: f_c(s) = s, f_i(s) = 2*(1-s) on [0,1]
# Optimal threshold: f_c(s*) = f_i(s*) => s* = 2*(1-s*) => s* = 2/3
s_star = 2.0 / 3.0

# Analytical values
TPR_analytical = 5.0 / 18.0   # integral of s from 2/3 to 1 = [s^2/2] = 1/2 - 2/9
FPR_analytical = 1.0 / 9.0    # integral of 2(1-s) from 2/3 to 1 = [-(1-s)^2] = 1/9
disincentive_analytical = 1.0 / 6.0  # TPR - FPR = 5/18 - 2/18 = 3/18

# Numerical integration via fixed trapezoidal rule on a dense grid
s_grid = np.linspace(s_star, 1.0, 100000)
f_c_grid = s_grid
f_i_grid = 2.0 * (1.0 - s_grid)

# Trapezoidal rule: sum of (f[i]+f[i+1])/2 * dx
dx = s_grid[1] - s_grid[0]
TPR_numeric = np.sum((f_c_grid[:-1] + f_c_grid[1:]) / 2.0) * dx
FPR_numeric = np.sum((f_i_grid[:-1] + f_i_grid[1:]) / 2.0) * dx
disincentive_numeric = TPR_numeric - FPR_numeric

# Verify optimal threshold: f_c(s*) == f_i(s*)
assert abs(s_star - 2.0 * (1.0 - s_star)) < 1e-10, "Threshold not optimal"

# Assert numerical matches analytical within tolerance
assert abs(TPR_numeric - TPR_analytical) < 1e-6, f"TPR mismatch: {TPR_numeric} vs {TPR_analytical}"
assert abs(FPR_numeric - FPR_analytical) < 1e-6, f"FPR mismatch: {FPR_numeric} vs {FPR_analytical}"
assert abs(disincentive_numeric - disincentive_analytical) < 1e-6, f"Disincentive mismatch: {disincentive_numeric} vs {disincentive_analytical}"

# Both groups share the same threshold, so disincentive is identical across groups
# (signal distributions are group-independent by assumption)
print(f"Optimal threshold: {s_star:.6f}")
print(f"TPR: {TPR_numeric:.6f} (analytical: {TPR_analytical:.6f})")
print(f"FPR: {FPR_numeric:.6f} (analytical: {FPR_analytical:.6f})")
print(f"Disincentive: {disincentive_numeric:.6f} (analytical: {disincentive_analytical:.6f})")
```

## 6. Verification & Where It Breaks

The core result holds under the baseline assumption that signal distributions are group-independent (conditional on guilt/innocence) [s:025]. When signal quality differs across groups—for example, if police observe minority agents at lower rates or signals are noisier for certain groups—the optimal policy structure changes and equalizing FPR/FNR may no longer be optimal without additional assumptions [s:019].

The paper extends to heterogeneous observation rates (police inspection intensity) following Persico (2002), showing results continue to hold qualitatively [s:018]. However, with group-dependent signal distributions, the relationship between the optimal solution and fairness notions depends on the specific structure of those distributions [s:019]. The endogenous base rate also enables a new fairness notion—equalizing crime rates across groups—which is ill-defined when base rates are exogenous [s:020]. The framework does not address dynamic settings where past decisions affect future outside options, nor does it model strategic manipulation of signals.
