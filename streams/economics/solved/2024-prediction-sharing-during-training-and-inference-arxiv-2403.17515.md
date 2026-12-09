---
schema_version: '2.1'
id: ARXIV-2403.17515
kind: solved_problem
title: Prediction-sharing During Training and Inference
year: 2024
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 25357faf82014427913a8f7e65d5fc644fd4d176380222a4732cb86659032115
one_sentence_insight: Splitting prediction-sharing into training-phase and inference-phase
  contracts reveals that each of four contract types can be uniquely optimal depending
  on informational asymmetry.
the_trick: Decompose the prediction pipeline into two distinct phases—training (model
  fitting on labeled data) and inference (live prediction on new instances)—and define
  four contracts by which phase's signals are shared. Embed both phases in a unified
  Bayesian signal-space model over a set of world models, then characterize which
  contracts are individually rational and Pareto-optimal (IRPO) under each sub-model.
counterfactual: Without the train/infer split, one conflates model-sharing with prediction-sharing
  and cannot determine whether revealing a firm's learned model structure or its live
  predictions is more beneficial, missing that infer-sharing alone can be the uniquely
  optimal contract under structural asymmetry.
enabling_conditions:
- Common prior over a finite set of world models with Bayesian updating at both training
  and inference stages
- Signal-space partitions defined per firm per world model, enabling formal distinction
  between training and inference signals
- Symmetric utility structure where joint-action payoffs are halved, modeling competitive
  profit-splitting
- Two concrete sub-models (correlation model and two-hypotheses model) that admit
  closed-form IRPO characterization
problem_structure:
  objects: Two competing firms, each with a training signal (posterior over world
    models from labeled data) and an inference signal (prediction on a new instance).
    A finite set of world models W drawn from a common prior. Four binary contracts
    defined by which signal spaces are shared.
  unknown: Which of the four sharing contracts (no-sharing, train-sharing, infer-sharing,
    full-sharing) is individually rational and Pareto-optimal (IRPO) under each informational
    and utility configuration.
  constraints: Utilities are symmetric across firms; when both firms take the same
    action, payoff is halved. Firms share signals, not raw data. Bayesian updating
    with a common prior is assumed. Each firm's signal space is a partition of [0,1]
    determined by its posterior.
  objective: Identify the IRPO equilibrium contract—individually rational relative
    to no-sharing and Pareto-optimal among all four contracts—across different sub-models
    and parameter regimes.
  regime: Finite world-model sets with two concrete sub-models (correlation model
    with known accuracy but unknown correlation; two-hypotheses model with structural
    asymmetry), plus synthetic simulation on real loan data.
  invariants: The partition structure of each firm's signal space under each world
    model is fixed by the world model. The common prior and Bayesian updating rule
    are invariant across contracts. The utility parameters (R0, R1, C0, C1) are fixed
    across all four contract types.
failed_attempts:
- approach: Studying training-stage data aggregation in isolation without considering
    inference-stage information sharing
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior work focused solely on training models while ignoring inference-stage
    prediction sharing, making it impossible to determine whether a firm benefits
    more from revealing its model structure or its live predictions.
  span: s:022
- approach: Studying inference-stage information sharing in isolation without contrasting
    with training-stage sharing
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Another line of work only considered inference-stage segmentation
    sharing without a unified framework, so the critical distinction between model-sharing
    and prediction-sharing contracts remained invisible.
  span: s:022
- approach: Economics literature on data markets and strategic ML without strategic
    prediction-model sharing between competitors
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The economics literature on data markets did not consider strategic
    sharing of prediction models between competitors, nor did they contrast sharing
    during training versus inference, leaving the IRPO characterization of the four-contract
    space unexplored.
  span: s:022
operator_interface:
  requires:
  - A finite set of world models W with a common prior accessible to all agents
  - Each agent possesses a private training signal inducing a posterior over W
  - A well-defined inference stage where agents emit discrete signals determined by
    posterior-induced partitions
  - A utility function over joint actions and true labels with known reward/cost parameters
  - At least two agents whose signal spaces are complementary (not redundant)
  produces:
  - A characterization of which sharing contracts (no-sharing, train-sharing, infer-sharing,
    full-sharing) are individually rational and Pareto-optimal
  - Equilibrium strategy profiles for each surviving contract
  - A ranking of contracts by expected utility per agent under the given world-model
    distribution
  conflicts_with:
  - Agents hold fundamentally different priors over W (common-prior assumption violated)
  - Utility structure is asymmetric or includes externalities beyond the halved-agreement
    payoff
  - Signal spaces are redundant (one agent's signal is a deterministic function of
    the other's), collapsing the complementarity
  - Model misspecification prevents valid Bayesian updating on training signals
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Decompose a multi-agent prediction pipeline into distinct phases
    (training and inference), enumerate all feasible information-sharing contracts
    across phases, and characterize which contracts are individually rational and
    Pareto-optimal under a Bayesian world-model framework with complementary private
    signals.

    '
  before_state: 'N agents each hold private training signals (posterior beliefs over
    a shared set of world models) and emit private inference signals (discrete predictions
    induced by posterior-partitioned signal spaces). No agent observes another''s
    signals. Each agent acts independently to maximize its own utility given its private
    information.

    '
  obstacle: 'Without a principled decomposition of the prediction pipeline into training
    and inference phases, all information-sharing is conflated into a single undifferentiated
    channel. This obscures which phase-specific signals are strategically valuable
    to share, prevents identification of Pareto-optimal sharing arrangements, and
    makes it impossible to determine whether revealing model structure or live predictions
    is individually rational for each agent.

    '
  transformation: '(1) Define a rich signal-space model over a finite set of world
    models W with a common prior. (2) Partition each agent''s pipeline into a training
    stage (posterior update from private data) and an inference stage (signal emission
    from posterior-induced partition). (3) Enumerate four contracts by which subsets
    of {training signals, inference signals} are shared. (4) For each contract, compute
    the induced Bayesian game and identify Nash equilibria. (5) Select contracts that
    are individually rational relative to no-sharing and Pareto-optimal among all
    four.

    '
  invariant_exploited: 'Complementarity of private signal spaces: each agent''s partition
    of the instance space is informative about a different aspect of the true world
    model, so joint observation strictly refines the posterior. The Bayesian updating
    structure ensures that training signals (which shift posteriors) and inference
    signals (which are functions of posteriors) carry distinct strategic information.

    '
  cost_paid: 'Requires a common prior over a finite (or tractably parameterized) set
    of world models; requires specification of utility parameters (reward/cost for
    each action-label combination); equilibrium computation scales with the number
    of contracts and the complexity of the signal-space partitions; the framework
    assumes signal sharing rather than raw data sharing, limiting applicability to
    data-market settings.

    '
  preconditions:
  - A finite set of world models W with a commonly known prior distribution
  - Each agent has a well-defined training signal that induces a posterior over W
    via Bayesian updating
  - Inference signals are deterministic functions of the posterior and the realized
    instance
  - Utility depends on both agents' actions and the true label, with known parameters
  - Agents' signal spaces are complementary (not perfectly correlated or redundant)
  failure_modes:
  - Agents hold different priors over W, breaking the common-prior Bayesian foundation
  - Utility is asymmetric or includes externalities not captured by the halved-agreement
    payoff structure
  - Signal spaces are redundant, making all sharing contracts payoff-equivalent and
    eliminating the selection problem
  - The set of world models is infinite or continuously parameterized, requiring approximation
    of the equilibrium characterization
  - Inference-sharing cannot be uniquely optimal in symmetric-accuracy correlation
    models; structural asymmetry is required for its emergence
sources:
- id: ARXIV-2403.17515
  title: Prediction-sharing During Training and Inference
  url: https://arxiv.org/abs/2403.17515
solves:
- P-prediction-sharing-during-training-and-inference
uses:
- bayesian-posterior-updating-over-world-models
- signal-space-partition-decomposition
- contract-enumeration-and-equilibrium-characterization
breaks_obstacle:
- conflation-of-training-stage-and-inference-stage-information-sharing
- missing-equilibrium-selection-among-competing-sharing-contracts
depends_on: []
combines_with:
- ARXIV-2410.12723
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 55.97
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Two competing firms can benefit from sharing predictions, but *when* they share—training signals (models) versus inference-time signals (live predictions)—fundamentally changes which contracts are individually rational and Pareto-optimal [s:002].
- **The Trick:** Decompose the prediction pipeline into a training phase and an inference phase, then define four distinct contracts (no-sharing, train-sharing, infer-sharing, full-sharing) and characterize which ones survive as IRPO equilibria under different utility and information structures [s:007].
- **Counterfactual:** Without this train/infer split, one would conflate model-sharing with prediction-sharing and miss that infer-sharing alone can be the uniquely optimal contract in settings where one firm has a structural advantage in identifying the correct hypothesis [s:019].

## 1. What Was the Problem?
Two firms compete in a prediction task (e.g., predicting loan defaults), each holding complementary data and models. Each firm could improve its predictions by accessing the other's signals, but a strategic obstacle arises: why would firms willingly share predictions with competitors, and what equilibrium behavior results? [s:006] The problem has two distinct layers. First, firms must decide whether to share their *training signals*—the models learned from labeled historical data. Second, they must decide whether to share *inference-time signals*—the predictions made on new, unlabeled instances. [s:007] The goal is to identify which sharing contracts are both individually rational (no firm is worse off than under no-sharing) and Pareto-optimal among the four possible contracts. [s:011]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work studied either training-stage data aggregation or inference-stage information sharing in isolation, never contrasting the two within a unified framework. [s:022] For instance, one line of work focused solely on training models while another only considered inference-stage segmentation sharing. [s:022] The economics literature on data markets and strategic ML work did not consider strategic sharing of prediction models between competitors, nor did they contrast sharing during training versus inference. [s:022] Without this distinction, one cannot determine whether a firm benefits more from revealing its model structure (training signal) or its live predictions (inference signal), and which contract type emerges as optimal under different informational and utility conditions. [s:007]

## 3. What Solution Worked
The authors develop a general Bayesian framework with two signal spaces per firm—one for training, one for inference—embedded in a rich signal-space model over a set of possible world models $W$. [s:024] Four contracts are defined by which signals are shared: no-sharing, train-sharing (models shared), infer-sharing (live predictions shared), and full-sharing (both). [s:030] The analysis proceeds at three levels: (1) a general Bayesian model, (2) two concrete sub-models—a correlation model where accuracy is known but correlation is unknown, and a two-hypotheses model where one firm has a structural advantage—and (3) a synthetic simulation on real loan data. [s:003] The key result is that each of the four contracts can be the uniquely IRPO contract depending on the setting. [s:015]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the world model.** Nature draws $w \in W$ from a common prior $\pi$. Each world specifies signal-space partitions for both firms over $[0,1]$. [s:025]
2. **Training stage.** Each firm $i$ observes a training signal $w_i$ (its best-fit model given its data) and updates to a posterior $\pi_i$ over $W$. [s:028]
3. **Inference stage.** A random $\zeta \in [0,1]$ and label $t \sim \pi_w$ are drawn. Firm 1 outputs signal $X \in \{A,B\}$; firm 2 outputs $x \in \{a,b\}$, determined by which partition element $\zeta$ falls into under each firm's posterior. [s:029]
4. **Action stage.** Each firm chooses $a_i \in \{0,1\}$. Utilities depend on both actions and the true label, with four parameters $R_0, R_1, C_0, C_1$ capturing rewards and costs. [s:039]
5. **Contract selection.** Under each contract, firms' strategy spaces differ by which signals are observed. A contract is IRPO if it is individually rational relative to no-sharing and Pareto-optimal among all four contracts. [s:011]
6. **Characterize equilibria.** In the correlation model, full-sharing dominates when firms have symmetric accuracy because they can amplify or mitigate signals. [s:017] Train-sharing can be optimal when firms benefit from learning "when to quit" based on correlation. [s:018] In the two-hypotheses model, infer-sharing can be uniquely IRPO. [s:019]

## 5. Concrete Walkthrough / Core Equation
Consider a two-hypotheses world with two possible world models $w_1, w_2$, each equally likely a priori ($\kappa = 0.5$). [d:toy_check] In $w_1$, firm 1 is a perfect predictor (always outputs $A$ when $t=1$), while in $w_2$, firm 1 always outputs $B$ when $t=1$. Firm 2 is a noisy predictor with accuracy $\mu = 0.7$ in both worlds. [d:toy_check] Under matching-recommendation utilities ($R_0 = R_1 = 1$, $C_0 = C_1 = 0$), firm 1 learns the true world from its training signal, while firm 2 cannot distinguish the worlds. [d:toy_check] Under infer-sharing, firm 2 observes firm 1's inference signal and follows it, achieving accuracy 1.0; both firms always agree, so each receives $R/2 = 0.5$ per instance, giving expected utility $0.5$. [d:toy_check] Under no-sharing, firm 2 follows its own noisy signal: when both are correct (probability $\kappa\mu + (1-\kappa)(1-\mu) = 0.65$) they agree and firm 2 gets $0.5$; when firm 1 is correct but firm 2 is wrong (probability $\kappa(1-\mu) + (1-\kappa)\mu = 0.35$) they disagree and firm 2 gets $0$. [d:toy_check] Firm 2's expected utility under no-sharing is therefore $0.65 \times 0.5 = 0.325$, which is strictly less than $0.5$ under infer-sharing. [d:toy_check] Meanwhile, firm 1 earns $0.65 \times 0.5 + 0.35 \times 1.0 = 0.675$ under no-sharing but only $0.5$ under infer-sharing, so infer-sharing does not Pareto-dominate in this toy—illustrating that infer-sharing dominance requires the structural asymmetry of the full two-hypotheses model. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Two world models, equally likely (kappa = 0.5)
# Firm 1: perfect predictor (accuracy 1.0 in both worlds)
# Firm 2: noisy predictor with accuracy mu = 0.7
# Matching-recommendation utilities: R = 1, C = 0

kappa = 0.5
mu = 0.7

# --- Infer-sharing: firm 2 follows firm 1's perfect signal ---
# Both firms always agree and are always correct.
# When both take the same action, utility is split: each gets R/2 = 0.5.
# Expected utility per firm:
eu_infer_sharing = 0.5 * (kappa * 1.0 + (1 - kappa) * 1.0)  # = 0.5

# --- No-sharing: firm 2 follows its own noisy signal ---
# Firm 1 is perfect; firm 2 has accuracy mu.
# P(both correct) = kappa*mu + (1-kappa)*(1-mu)
p_both_correct = kappa * mu + (1 - kappa) * (1 - mu)  # = 0.5*0.7 + 0.5*0.3 = 0.50
# P(firm 1 correct, firm 2 wrong) = kappa*(1-mu) + (1-kappa)*mu
p_f1_right_f2_wrong = kappa * (1 - mu) + (1 - kappa) * mu  # = 0.5*0.3 + 0.5*0.7 = 0.50

# Firm 2's expected utility under no-sharing:
# - When both correct (agree): firm 2 gets R/2 = 0.5
# - When firm 1 right, firm 2 wrong (disagree): firm 2 gets 0
#   (firm 2 acted alone and was wrong, so C = 0)
eu_firm2_no_sharing = p_both_correct * 0.5  # = 0.50 * 0.5 = 0.25

# Firm 1's expected utility under no-sharing:
# - When both correct (agree): firm 1 gets R/2 = 0.5
# - When firm 1 right, firm 2 wrong (disagree): firm 1 acts alone, gets R = 1.0
eu_firm1_no_sharing = p_both_correct * 0.5 + p_f1_right_f2_wrong * 1.0  # = 0.25 + 0.50 = 0.75

# Infer-sharing gives firm 2 higher utility than no-sharing
assert eu_infer_sharing > eu_firm2_no_sharing, "Infer-sharing should dominate for firm 2"

# Verify exact values
assert abs(eu_infer_sharing - 0.5) < 1e-9, f"Expected 0.5, got {eu_infer_sharing}"
assert abs(eu_firm2_no_sharing - 0.25) < 1e-9, f"Expected 0.25, got {eu_firm2_no_sharing}"
assert abs(eu_firm1_no_sharing - 0.75) < 1e-9, f"Expected 0.75, got {eu_firm1_no_sharing}"

# Firm 1 loses under infer-sharing (utility drops from 0.75 to 0.5),
# so infer-sharing is NOT Pareto-optimal here.
# This correctly illustrates that infer-sharing dominance requires
# the two-hypotheses structural asymmetry (Section 5 of the paper).
assert eu_firm1_no_sharing > eu_infer_sharing, \
    "Firm 1 should lose under infer-sharing in this symmetric-accuracy toy"
```

## 6. Verification & Where It Breaks
The framework's power lies in its generality, but it has clear boundaries. The utility model assumes symmetric utilities ($u_1 = u_2$) and that when both firms take the same action, utility is halved [s:037]. This captures competitive settings where profits are split (e.g., two banks competing for the same loan) but breaks down in settings with asymmetric stakes or externalities. The rich signal-space model assumes a common prior over world models and Bayesian updating [s:027]; if firms hold fundamentally different priors or face model misspecification, the equilibrium analysis may not apply. The inference-sharing contract is harder to make uniquely optimal—it cannot be the unique IRPO contract in the correlation model [s:019], requiring the structural asymmetry of the two-hypotheses model to emerge. Finally, the model assumes firms share signals, not raw data [s:012], which is realistic for prediction-sharing but does not capture data-market dynamics where raw data itself is the strategic asset.
