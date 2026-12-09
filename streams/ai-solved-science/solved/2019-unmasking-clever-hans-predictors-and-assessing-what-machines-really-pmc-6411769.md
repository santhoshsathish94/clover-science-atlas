---
schema_version: '2.1'
id: PMC-6411769
kind: solved_problem
title: Unmasking Clever Hans predictors and assessing what machines really learn
year: 2019
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 93b710e2aedd79141bd0b68d7be7c99b5eaad109a8965d598b6b0fd60e44d8f9
raw_observation:
  what_was_getting_in_the_way: Nonlinear ML models are black boxes — their internal decision-making is
    opaque, so even when test accuracy is high, nobody can tell whether the model learned the real concept
    or latched onto a spurious shortcut in the training data [s:005][s:008].
  what_changed: The authors applied Layer-wise Relevance Propagation (LRP) to produce per-pixel relevance
    heatmaps for individual predictions, then built Spectral Relevance Analysis (SpRAy) — a semi-automated
    spectral clustering pipeline over those heatmaps — to systematically catalogue every distinct prediction
    strategy a model uses across an entire dataset [s:010][s:028].
  what_moved: Instead of a single accuracy number, they identified four distinct strategies for classifying
    "horse" images (including two exploiting source tags), uncovered a nudging exploit in Atari Pinball,
    and discovered an unnoticed padding artifact in aeroplane classification — all invisible to test-set
    error alone [s:019][s:013][s:020].
one_sentence_insight: High accuracy does not guarantee valid problem-solving; clustering relevance heatmaps
  exposes whether a model uses genuine features or spurious shortcuts.
the_trick: Apply LRP backward propagation to decompose each prediction into input-level relevance scores,
  then run spectral clustering on the resulting heatmap matrix. Eigengaps in the eigenvalue spectrum reveal
  distinct (and potentially anomalous) prediction strategies without manual inspection.
counterfactual: Without SpRAy, the padding artifact in aeroplane classification survived manual inspection
  of all 20 PASCAL VOC classes and was only caught by the automated spectral analysis [s:023].
enabling_conditions:
- LRP conservation law holds — relevance scores sum exactly to the prediction, grounding attributions
  to input features
- Spectral clustering on heatmap matrix (not raw images) separates decision behaviors into distinct strategy
  clusters
- Eigengap in the eigenvalue spectrum provides an automated signal for the number of well-separated clusters
- Intervention testing (e.g., changing padding, removing source tags) can causally confirm that a discovered
  strategy is actually used
problem_structure:
  objects: A trained nonlinear ML model (DNN or Fisher Vector classifier), a dataset of input samples
    for a target class, and per-sample LRP relevance heatmaps reshaped to input dimensions.
  unknown: The set of distinct prediction strategies the model employs across the dataset, and which of
    those strategies are genuine versus spurious shortcuts.
  constraints: Nonlinear models assign different feature importances per data point, so no single global
    weight vector summarizes the decision process. LRP relevance scores must satisfy the conservation
    law (sum equals prediction). Heatmaps must be downsized to uniform shape for clustering to be tractable.
  objective: Identify and catalogue all distinct prediction strategies via spectral clustering of relevance
    heatmaps, using eigengap analysis to determine cluster count without manual labeling.
  regime: Post-hoc analysis regime on already-trained models over finite datasets (e.g., PASCAL VOC classes,
    Atari game episodes); not an asymptotic or online setting.
  invariants: LRP conservation law — relevance scores assigned to input features always sum to the network's
    scalar prediction, regardless of architecture depth or activation function.
failed_attempts:
- approach: Traditional global feature selection (single weight vector or importance ranking for an entire
    class)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Nonlinear models use different feature combinations per data point, making a single global
    explanation misleading — it cannot distinguish models that produce the same predictions via different
    internal strategies [s:004][s:009].
  span: s:004
- approach: Manual inspection of individual LRP relevance heatmaps across all samples
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Screening thousands of individual heatmaps by hand is laborious and does not scale —
    a padding artifact in aeroplane classification resisted manual inspection of all 20 PASCAL VOC classes
    before SpRAy caught it [s:017][s:023].
  span: s:017
- approach: Decision-similarity methods (e.g., cross-validation AP scores) for whole-dataset characterization
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These methods could not distinguish models that produce the same predictions via different
    internal strategies, because they never grounded predictions back to input features [s:021].
  span: s:021
- approach: Preferring linear models for interpretability at the cost of accuracy
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Scientists preferred linear models for interpretability even at the cost of accuracy,
    because nonlinear methods offered no window into the decision process — sacrificing model capability
    for transparency [s:005].
  span: s:005
operator_interface:
  requires:
  - A differentiable or decomposable predictive model whose output can be attributed backward to input
    features via a conservation law
  - A dataset with enough samples per class to produce a statistically meaningful heatmap matrix for spectral
    clustering
  - Input features representable as a fixed-dimensional array (e.g., pixel grid) so relevance maps can
    be reshaped and compared
  produces:
  - A partition of the dataset into clusters of distinct prediction strategies, each cluster represented
    by a characteristic relevance heatmap
  - An eigengap-based diagnostic flagging atypical or anomalous strategy clusters without manual inspection
  conflicts_with:
  - Models where backward attribution is undefined or violates the conservation law (e.g., non-differentiable
    discrete models without a surrogate)
  - Tasks where the input representation is too heterogeneous to reshape relevance maps into a uniform
    shape for clustering
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Decompose each prediction of a black-box system into per-input-feature relevance scores
    via a conservation-law backward pass, then apply spectral clustering over the resulting relevance-map
    matrix to automatically catalogue and flag distinct internal decision strategies, including spurious
    ones invisible to aggregate performance metrics.

    '
  before_state: 'A predictive model achieves high aggregate performance on a benchmark, but its internal
    decision logic is opaque: different inputs may be resolved by entirely different feature-based strategies,
    and aggregate metrics cannot distinguish genuine from spurious strategies.

    '
  obstacle: 'Nonlinear models assign different feature importances per instance, so no single global explanation
    exists; manual inspection of per-instance explanations does not scale, and anomalous strategies hide
    within high aggregate accuracy undetected.

    '
  transformation: '(1) Apply a conservation-law backward propagation rule through the model to produce
    per-input-feature relevance scores for every sample, reshaped into a heatmap matrix. (2) Downsize
    and normalize heatmaps to uniform shape. (3) Run spectral clustering on the heatmap matrix. (4) Identify
    distinct strategy clusters via eigengap analysis of the eigenvalue spectrum, flagging atypical clusters.

    '
  invariant_exploited: 'Conservation law: relevance scores assigned to input features sum exactly to the
    model''s scalar prediction, guaranteeing that the backward pass is a faithful decomposition of the
    forward computation rather than an arbitrary projection.

    '
  cost_paid: 'One backward pass per sample (computationally cheap relative to training); dimensionality
    reduction of heatmaps introduces a resolution cutoff that may merge fine-grained strategy differences;
    spectral clustering requires choosing a similarity kernel and cluster count, though eigengap heuristics
    reduce this to semi-automated.

    '
  preconditions:
  - The model must support a backward attribution rule satisfying a conservation or completeness axiom
    (relevance scores sum to prediction)
  - The dataset must contain enough samples per target class to yield a heatmap matrix with meaningful
    spectral structure
  - Input features must be representable as a fixed-dimensional array so relevance maps can be reshaped
    to uniform shape for pairwise comparison
  failure_modes:
  - Post-hoc attribution reveals which features the model attends to but not why those features carry
    the weights they do, so causal mechanism remains partially opaque
  - Spectral clustering identifies strategy clusters but does not by itself label a cluster as valid or
    anomalous; human judgment is still required for the final semantic interpretation
  - If the model's spurious strategy is highly correlated with the genuine strategy in feature space,
    the eigengap may be too small to separate them, and the anomaly remains hidden
sources:
- id: PMC-6411769
  title: Unmasking Clever Hans predictors and assessing what machines really learn
  url: https://doi.org/10.1038/s41467-019-08987-4
solves:
- P-unmasking-clever-hans-predictors-and-assessing-what-mach
uses:
- layerwise_relevance_conservation_propagation
- spectral_clustering_of_relevance_maps
breaks_obstacle:
- opaque_nonlinear_decision_strategies
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 157717517ef8
  domain_engineer:
    role: eng-02
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 63.39
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Nonlinear ML models are black boxes — their internal decision-making is opaque, so even when test accuracy is high, nobody can tell whether the model learned the real concept or latched onto a spurious shortcut in the training data [s:005][s:008].
- **What Changed:** The authors applied Layer-wise Relevance Propagation (LRP) to produce per-pixel relevance heatmaps for individual predictions, then built Spectral Relevance Analysis (SpRAy) — a semi-automated spectral clustering pipeline over those heatmaps — to systematically catalogue every distinct prediction strategy a model uses across an entire dataset [s:010][s:028].
- **What Moved:** Instead of a single accuracy number, they identified four distinct strategies for classifying "horse" images (including two exploiting source tags), uncovered a nudging exploit in Atari Pinball, and discovered an unnoticed padding artifact in aeroplane classification — all invisible to test-set error alone [s:019][s:013][s:020].
- **One-Sentence Insight:** High accuracy does not guarantee valid problem-solving; clustering relevance heatmaps exposes whether a model uses genuine features or spurious shortcuts [s:002][s:014].
- **The Trick:** Apply LRP backward propagation to decompose each prediction into input-level relevance scores, then run spectral clustering on the resulting heatmap matrix — eigengaps in the eigenvalue spectrum reveal distinct (and potentially anomalous) prediction strategies without manual inspection [s:026][s:030].
- **Counterfactual:** Without SpRAy, the padding artifact in aeroplane classification survived manual inspection of all 20 PASCAL VOC classes and was only caught by the automated spectral analysis [s:023].

## 1. What Was the Problem?

Machine learning models achieve high accuracy on benchmarks like PASCAL VOC image classification and Atari games, yet their internal reasoning remains opaque because nonlinear models assign different feature importances to different data points, unlike linear models where a single weight vector applies globally [s:004][s:005]. This black-box character means a model can score well on a test set while relying on spurious correlations — the "Clever Hans" phenomenon from psychology — such as a source tag in training images or a game-physics exploit [s:008]. Standard performance metrics (test error, game reward) are oblivious to this distinction: they cannot tell whether a model learned the intended concept or merely found a shortcut that happens to work in the training distribution [s:002][s:014]. The problem is acute because these models are increasingly deployed in science and industry, where undetected spurious strategies could lead to wrong conclusions or unsafe behavior [s:003][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Traditional feature selection identifies which features matter for an entire class or dataset, but nonlinear models use different feature combinations per data point, making a single global explanation misleading [s:004][s:009]. Scientists often preferred linear models for interpretability even at the cost of accuracy, because nonlinear methods offered no window into the decision process [s:005]. Explanation methods like LRP could produce per-instance relevance heatmaps, but screening thousands of individual heatmaps by hand is laborious and does not scale — the authors found that a padding artifact in aeroplane classification resisted manual inspection of all 20 PASCAL VOC classes before SpRAy caught it [s:017][s:023]. Prior whole-dataset characterization methods based on decision similarity (e.g., cross-validation AP scores) could not distinguish models that produce the same predictions via different internal strategies, because they never grounded predictions back to input features [s:021].

## 3. What Solution Worked

The authors built a two-layer solution. First, they used Layer-wise Relevance Propagation (LRP), which decomposes a network's output prediction into a vector of input-feature scores by applying a backward propagation rule through every layer, satisfying a conservation law that the relevance scores sum to the prediction [s:025][s:026]. Second, they introduced Spectral Relevance Analysis (SpRAy): a four-step pipeline that (1) computes LRP relevance maps for all samples of a target class, (2) downsizes them to uniform shape, (3) runs spectral clustering on the heatmap matrix, and (4) identifies distinct prediction strategies via eigengap analysis of the eigenvalue spectrum [s:030]. SpRAy operates on heatmaps rather than raw images, so it clusters decision behaviors, not visual appearances [s:031]. Applied to PASCAL VOC horse images, SpRAy automatically identified four strategies — two genuine (horse+rider, wooden hurdles) and two spurious (source tags in portrait and landscape orientation) [s:019]. Applied to a fine-tuned DNN for aeroplane classification, it uncovered a padding artifact that manual inspection had missed [s:020][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **LRP backward pass:** Starting from the network output f(x), relevance is propagated backward through each layer using a rule based on neuron contributions z_{ij} (depending on activation a_i and weight w_{ij}), producing a relevance vector R = (R_1, …, R_d) over input pixels that sums to the prediction [s:026][s:025].
2. **Per-instance heatmap generation:** Each relevance vector is reshaped to the input dimensions, yielding a heatmap showing which pixels drove the prediction — e.g., a Fisher Vector classifier's heatmap focused on a source tag rather than the horse itself [s:012][s:007].
3. **Downsizing and normalization:** Relevance maps are reduced in dimensionality and made uniform in shape and size to accelerate clustering and make it statistically tractable [s:030].
4. **Spectral clustering on heatmaps:** A spectral cluster analysis groups the heatmap matrix into clusters, each representing a distinct prediction strategy the model employs [s:030][s:028].
5. **Eigengap identification:** A strong increase between successive eigenvalues (an eigengap) signals well-separated clusters, including atypical or anomalous strategies — for example, large eigengaps for aeroplane images revealed the padding artifact [s:030][s:020].
6. **Validation by intervention:** Changing the padding procedure for aeroplane images had a strong effect on the DNN's output, confirming the padding artifact was causally used by the model [s:020].
7. **Cross-domain confirmation:** In Atari Pinball, LRP heatmaps showed the DNN ignoring flippers entirely and exploiting the nudging threshold to score infinitely — a loophole invisible to the reward metric alone [s:013][s:014].

## 5. Concrete Walkthrough / Core Equation

The core LRP conservation law states that relevance scores R_i assigned to input features must sum to the network's prediction f(x) [s:025]. For a simple two-layer linear network with ReLU activation, the propagation rule distributes each neuron's relevance proportionally to the product of its activation and weight. Below is a deterministic numpy check verifying that LRP relevance scores sum exactly to the prediction for a two-neuron linear layer feeding a single output. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Two input features, two hidden ReLU neurons, one linear output
x = np.array([1.0, 2.0])                          # input features
W1 = np.array([[0.5, 0.3],                         # layer 1 weights (2x2)
               [0.2, 0.7]])
b1 = np.array([0.0, 0.0])
W2 = np.array([1.0, 1.0])                          # layer 2 weights (1x2)

# Forward pass
a1 = np.maximum(W1 @ x + b1, 0.0)                  # ReLU hidden activations
f_x = W2 @ a1                                       # scalar prediction

# LRP backward pass (z^+ rule for ReLU)
# Relevance at hidden layer: R_j = W2_j * a_j / sum(W2 * a) * f_x
denom = np.sum(W2 * a1)
R_hidden = W2 * a1 / denom * f_x

# Propagate to input: R_i = sum_j (W1_{j,i} * x_i / sum_k(W1_{j,k} * x_k)) * R_hidden_j
R_input = np.zeros(2)
for j in range(2):
    if a1[j] > 0:  # only active neurons propagate
        contrib = W1[j] * x / np.sum(W1[j] * x)
        R_input += contrib * R_hidden[j]

# Conservation check: relevance scores must sum to prediction
assert np.isclose(np.sum(R_input), f_x), f"LRP conservation violated: {np.sum(R_input)} != {f_x}"
```

## 6. Verification & Where It Breaks

The authors validated SpRAy by intervention: changing the padding procedure for aeroplane images caused a strong change in the DNN's output, confirming the model was causally relying on the padding artifact rather than genuine aeroplane features [s:020]. For the Fisher Vector classifier on horse images, removing the source tag removed the ability to classify the image as a horse, and inserting the tag on a car image flipped the classification to horse — direct causal proof of the Clever Hans strategy [s:007]. In Atari Pinball, the nudging exploit was confirmed by observing that the DNN never used flippers and instead moved the ball to a high-scoring switch by nudging the table, a behavior that would break if the game were updated to prevent excessive nudging [s:013][s:016]. The method's limitation is that SpRAy identifies clusters of prediction strategies but does not by itself determine which strategy is "correct" — human judgment is still needed to label a cluster as valid or anomalous [s:019][s:023]. Additionally, LRP explanations are post-hoc attributions, not causal mechanistic accounts of the network's computation, so they reveal what features the model attends to but not necessarily why those features are weighted as they are [s:025][s:009].
