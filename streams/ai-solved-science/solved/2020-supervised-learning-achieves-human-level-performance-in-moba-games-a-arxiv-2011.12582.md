---
schema_version: '2.1'
id: ARXIV-2011.12582
kind: solved_problem
title: 'Supervised Learning Achieves Human-Level Performance in MOBA Games: A Case
  Study of Honor of Kings'
year: 2020
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: a2b56e12459361706efc21cd05665b529e5afd8d4265b193edbfa8ad4aa0dc94
one_sentence_insight: A purely supervised, end-to-end neural network trained on top-1%
  human gameplay can reach human-level MOBA performance without any reinforcement
  learning or self-play.
the_trick: The model decomposes micromanagement into a hierarchical multiclass classification
  (level-1 action type, level-2 execution detail) while simultaneously predicting
  macro-strategy intent labels (global map region, local positioning) as auxiliary
  multitask heads. Scene-based sampling segments gameplay into six tunable snippets—Push-Turret,
  Combat, Lane-Farm, Jungle-Farm, Return, Navigation—and balances their distributions
  by downsampling, ensuring rare but critical scenarios receive adequate training
  coverage.
counterfactual: Without scene-based sampling, rare scenes like jungle invasions are
  underrepresented and the model fails against strategies absent from the dominant
  data distribution. Without the auxiliary intent-label multitask loss, the micromanagement
  head lacks the macro-strategy signal needed to coordinate positioning with fine-grained
  actions, degrading team-level play.
enabling_conditions:
- Approximately 100 million training samples extracted from roughly 0.12 million games
  played by the top 1% of human players, filtered by a performance-score threshold.
- Multimodal input combining vector game-state features (gold difference, kill difference,
  game time) with image-like features from local view and minimap processed by convolutional
  networks.
- Scene-based data sampling that segments gameplay into six priority-ordered scene
  types and uniformly balances their distributions via downsampling.
- Move-label enhancement using position differences between consecutive frames rather
  than single-frame labels to reduce noise from random player movements.
- Attack-sample normalization ensuring equal representation of attacking processes
  across all heroes.
problem_structure:
  objects: 'A multimodal observation tuple per decision frame: vector features encoding
    game-state scalars (gold, kills, time), image-like features from a local viewport
    and a minimap, and a discrete map partitioned into a 24×24 grid for global intent
    targeting.'
  unknown: A joint policy mapping observations to (a) macro-strategy intent labels—global
    target region and local positioning—and (b) hierarchical micromanagement labels—level-1
    action type and level-2 execution detail (direction, target).
  constraints: Labels are derived from human demonstrations only; no simulated environment
    or reward signal is available. Training data is heavily imbalanced across scene
    types, requiring explicit rebalancing. The action space is discrete and multiclass,
    not continuous.
  objective: Minimize a weighted sum of cross-entropy losses over four prediction
    heads (level-1 action, level-2 action, global intent, local intent) to maximize
    agreement with expert human demonstrations.
  regime: 'Large-scale supervised regime: ~100M samples from ~120K expert games, operating
    in a fixed discrete action space with multimodal inputs, evaluated in real-time
    5v5 competitive matches.'
  invariants: The hierarchical decomposition (macro intent → micro action) and the
    scene-type taxonomy remain fixed across all heroes and game phases; the multitask
    loss structure and feature-encoding pipeline are shared end-to-end without per-hero
    or per-scene architectural changes.
failed_attempts:
- approach: Tencent HMS — phase-specific supervised macro-strategy model
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: HMS addressed only macro-strategy (predicting where to go on the
    map) using phase-specific supervised models but completely overlooked micromanagement
    (specific actions to take), making it impossible to function as a standalone system-level
    AI capable of executing fine-grained gameplay.
  span: s:013
- approach: OpenAI Five — deep reinforcement learning via self-play with scaled-up
    PPO for Dota 2
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: OpenAI Five's approach requires massive computational resources and
    a simulated environment for self-play, which is not always available; it did not
    demonstrate that pure supervised learning could simultaneously handle both macro-strategy
    and micromanagement in a unified end-to-end fashion for MOBA games.
  span: s:017
operator_interface:
  requires:
  - A large demonstration dataset from an expert policy covering the target regime
  - A decomposable action space admitting a two-level hierarchy (coarse type + fine
    execution)
  - A scene or regime taxonomy that partitions the input distribution into identifiable
    segments
  - Multimodal input representation (vector features + spatial/grid features)
  produces:
  - A hierarchical policy achieving expert-level performance within the training distribution
  - Per-scene tunability allowing targeted fine-grained data augmentation for underrepresented
    regimes
  - Auxiliary intent predictions that provide macro-strategy signal to the micromanagement
    head
  conflicts_with:
  - Regimes where the expert demonstration distribution is absent or severely underrepresented
    (out-of-distribution tactics)
  - Domains requiring discovery of strategies beyond the demonstrated distribution
    (no self-play or exploration)
  - Action spaces that cannot be decomposed into a two-level hierarchy without loss
    of critical information
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reformulate a complex sequential decision problem as a hierarchical
    multiclass

    classification task with auxiliary intent heads, trained end-to-end via a

    multitask cross-entropy loss on expert demonstrations, with scene-based

    subsampling to balance regime coverage.

    '
  before_state: 'A sequential decision problem with coupled strategic (macro) and
    tactical

    (micro) sub-decisions, where prior approaches either address only one level

    or require a simulated environment for self-play reinforcement learning.

    '
  obstacle: 'No unified representation exists that jointly encodes strategic intent
    and

    fine-grained actions from demonstration data alone; macro-only or micro-only

    models fail as standalone systems, and RL-based approaches demand

    computationally expensive simulated environments that may be unavailable.

    '
  transformation: '(1) Decompose the action space into a two-level hierarchy (coarse
    action type

    + fine execution detail). (2) Construct auxiliary intent labels at global and

    local granularity from observed expert behavior. (3) Feed all labels and

    multimodal features into a single end-to-end network with a multitask

    cross-entropy loss combining all prediction heads. (4) Segment the input

    distribution into scene types and balance via downsampling to ensure

    adequate coverage of rare but critical regimes.

    '
  invariant_exploited: 'The additive decomposition of a multitask cross-entropy loss:
    each prediction

    head''s gradient is independent given shared feature encoding, so auxiliary

    macro-strategy heads regularize the shared representation without interfering

    with the primary micromanagement objective, enabling joint optimization of

    coupled sub-decisions through a single loss surface.

    '
  cost_paid: 'Requires a large curated expert demonstration dataset (on the order
    of 10^8

    samples from ~10^5 games); manual scene taxonomy design and per-scene

    downsampling; inability to discover strategies outside the demonstrated

    distribution, necessitating manual identification and targeted data collection

    for novel adversarial tactics.

    '
  preconditions:
  - Expert demonstration data covering the target decision regime with sufficient
    volume and diversity
  - Action space decomposable into a two-level hierarchy (type + execution) without
    information loss
  - Existence of a scene or regime taxonomy that partitions the input distribution
    into semantically meaningful segments
  - Multimodal input representation available (at least one vector feature set and
    one spatial/grid feature set)
  failure_modes:
  - Out-of-distribution adversarial tactics absent from or underrepresented in the
    training distribution cause systematic failure until targeted data is collected
    and the model is fine-tuned
  - Inability to discover novel strategies beyond the expert demonstration distribution
    (no exploration or self-play mechanism)
  - Scene taxonomy mis-specification leads to residual imbalance in critical regimes,
    degrading performance in those segments
  - Two-level action decomposition may lose inter-level dependencies if fine-grained
    execution choices are strongly coupled to strategic context in ways not captured
    by the auxiliary intent heads
sources:
- id: ARXIV-2011.12582
  title: 'Supervised Learning Achieves Human-Level Performance in MOBA Games: A Case
    Study of Honor of Kings'
  url: https://arxiv.org/abs/2011.12582
solves:
- P-supervised-learning-achieves-human-level-performance-in-
uses:
- hierarchical-multiclass-classification
- multitask-auxiliary-head-loss
- scene-based-balanced-subsampling
- multimodal-feature-concatenation
breaks_obstacle:
- macro-micro-decoupling-in-sequential-decision
- class-imbalance-in-rare-critical-regimes
- reliance-on-self-play-or-simulated-environment
depends_on: []
combines_with:
- W2981852735
- ARXIV-2602.05083
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 55.74
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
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
- **One-Sentence Insight:** A purely supervised-learning pipeline—training a multimodal, multitask neural network on historical human gameplay—can reach human-level performance in 5v5 MOBA games without any reinforcement learning or self-play, provided macro-strategy and micromanagement are modeled jointly in an end-to-end architecture [s:003].
- **The Trick:** Hierarchical multiclass classification with multiview intent labels (global + local) as auxiliary tasks feeding into a micromanagement head, combined with scene-based data sampling that segments gameplay into tunable snippets (Push-Turret, Combat, Lane-Farm, Jungle-Farm, Return, Navigation) [s:008][s:028].
- **Counterfactual:** Without the scene-based sampling and the auxiliary intent-label multitask loss, the model would struggle to balance rare but critical scenes (e.g., jungle invasions) and would lack the macro-strategy signal needed to coordinate micromanagement, as evidenced by the AI's initial failure against jungle-invading strategies [s:040].

## 1. What Was the Problem?
MOBA games like Honor of Kings are 5v5 real-time strategy competitions where each player controls one hero, making decisions about both macro-strategy ("where to go on the map") and micromanagement ("what to do" at that location) [s:004][s:005]. The complexity is high: heroes grow stronger by killing enemies, pushing turrets, and farming creeps, while teams must coordinate to destroy the enemy's main structure [s:004]. Building an AI that can play at a human-competitive level in this setting had seen very limited methodological exploration [s:005]. The core challenge was to simultaneously learn both the strategic positioning and the fine-grained action execution from data alone, without hand-coding game rules or relying on reinforcement learning from self-play [s:003][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The existing MOBA AI efforts fell into two camps, each with a critical gap. Tencent's HMS model addressed only macro-strategy—predicting where to go on the map—using phase-specific supervised models, but completely overlooked micromanagement (specific actions to take), making it impossible to function as a standalone system-level AI [s:013]. OpenAI Five tackled Dota 2 with deep reinforcement learning via self-play and scaled-up PPO, but this approach requires massive computational resources and a simulated environment for self-play, which is not always available [s:017]. Neither approach demonstrated that pure supervised learning could simultaneously handle both macro-strategy and micromanagement in a unified end-to-end fashion for MOBA games [s:009][s:013]. The bottleneck was the lack of a representation that could jointly encode strategic intent and fine-grained actions from human demonstration data alone.

## 3. What Solution Worked
JueWu-SL formulates MOBA game AI as a hierarchical multiclass classification problem solved by a deep convolutional and fully connected neural network with multimodal features [s:008]. The model takes vector features (game states like gold difference, kill difference, game time) and image-like features (extracted from local view and minimap) as input [s:026]. It produces two types of output: auxiliary intent labels (global and local) that encode macro-strategy, and hierarchical action labels (level-1 action type + level-2 execution detail) that encode micromanagement [s:018][s:021]. The intent predictions are fed as auxiliary features into the action prediction head via a multitask loss combining cross-entropy terms for all four outputs [s:027]. Training data comes from approximately 100 million samples extracted from about 0.12 million games played by the top 1% of human players, filtered by a performance score threshold [s:035]. Scene-based sampling segments gameplay into six scene types and balances them by downsampling, enabling targeted tuning per scene [s:028][s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Multiview intent labels** are constructed from player behavior: global intent identifies the next target region (map divided into a 24×24 grid) where continuous attacking occurs; local intent captures finer-grained positioning [s:020].
2. **Hierarchical action labels** decompose micromanagement into level-1 (action type: move, normal attack, skill 1–3, summons, return base) and level-2 (execution detail: direction for move, target for attack) [s:021].
3. **Multimodal feature extraction** combines vector features (11 grouped parts fed through FC layers) with image-like features from local view and minimap processed by convolutional networks [s:026][s:027].
4. **Multitask architecture** concatenates all encoded features (vector, global image, local image, global intent softmax, local intent softmax) into a final hidden layer, then maps to separate prediction heads for each task [s:027].
5. **Scene-based sampling** segments games into six priority-ordered scenes (Push-Turret, Combat, Lane-Farm, Jungle-Farm, Return, Navigation), then uniformly balances scene distributions by downsampling to ensure adequate training coverage [s:028][s:032].
6. **Move sample enhancement** defines move direction labels as the difference between consecutive positions rather than single-frame labels, reducing noise from random player movements [s:032].
7. **Attack sample normalization** ensures equal representation of attacking processes across all heroes, which dramatically improves target selection quality [s:034].

## 5. Concrete Walkthrough / Core Equation
The core mathematical relation is the multitask loss function, which is a weighted sum of cross-entropy losses over four prediction heads: level-1 action, level-2 action, global intent, and local intent [s:027]. Let us construct a toy example with a simplified 3-class level-1 action (move, attack, skill), a 2-class global intent (jungle, lane), and corresponding predictions and ground-truth labels. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def cross_entropy(pred_probs, label):
    """Compute cross-entropy loss for a single sample."""
    return -np.log(pred_probs[label] + 1e-12)

# Toy setup: 3-class level-1 action, 2-class global intent
# Predicted probabilities (softmax outputs)
p0 = np.array([0.7, 0.2, 0.1])   # level-1 action: move, attack, skill
pm1 = np.array([0.3, 0.7])        # global intent: jungle, lane

# Ground-truth labels
ya0 = 0   # true action is "move"
ybl = 1   # true global intent is "lane"

# Weights from the multitask loss
wa0 = 1.0
wbl = 1.0

# Compute weighted cross-entropy (simplified: only action + global intent terms)
loss = wa0 * cross_entropy(p0, ya0) + wbl * cross_entropy(pm1, ybl)

# Verify: loss should be positive and decomposable
assert loss > 0, "Loss must be positive"
assert abs(loss - (wa0 * (-np.log(0.7)) + wbl * (-np.log(0.7)))) < 1e-9, \
    "Multitask loss equals weighted sum of per-head cross-entropies"

# Verify that a better prediction (higher prob on correct class) yields lower loss
p0_better = np.array([0.9, 0.05, 0.05])
loss_better = wa0 * cross_entropy(p0_better, ya0) + wbl * cross_entropy(pm1, ybl)
assert loss_better < loss, "Better prediction should yield lower loss"
```

The assertion confirms that the multitask loss decomposes as a weighted sum of per-head cross-entropies, exactly as described in the paper's formulation where $\mathcal{L}(\hat{p}, y) = w_{a0}\text{CE}(p_0, y_{a0}) + w_{a1}\text{CE}(p_{a1}, y_{a1}) + w_{bg}\text{CE}(p_{m+1}, y_{bg}) + w_{bl}\text{CE}(p_{m+2}, y_{bl})$ [s:027]. [d:toy_check]

## 6. Verification & Where It Breaks
JueWu-SL was tested in standard 5v5 matches against High King-level human players (the highest rank in Honor of Kings, requiring 50 stars) [s:011][s:035]. The AI dominantly won the first five matches, demonstrating strong micromanagement and team collaboration including multi-agent coordination such as shield protection and skill-combo ambushes [s:040][s:038][s:039]. However, the system was defeated in Games 5 and 6 when human teams adopted a jungle-invading opening strategy that the AI had not adequately trained for [s:040]. The fix was straightforward: dividing the jungle region into home and opponent halves, extracting scene-specific data for home-jungle fights, and fine-tuning the model—after which the AI won the next four consecutive games [s:040]. In a live-broadcast match against a semi-professional team on December 22, 2018, the AI won by pushing from the middle lane with a team kill count of 12-to-12, 6-to-4 turrets destroyed, and 38.9k-to-35.6k team gold [s:041]. The key vulnerability is that the purely supervised approach cannot discover novel strategies beyond the distribution of human gameplay data; it breaks when opponents employ tactics absent from or underrepresented in the training set, requiring manual scene identification and targeted data collection to patch [s:040][s:032].
