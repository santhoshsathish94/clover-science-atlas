---
schema_version: '2.1'
id: ARXIV-2006.05113
kind: solved_problem
title: Human brain activity for machine attention
year: 2020
streams:
- neuroscience
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 64f83b60b7c832fc1220a9d52d59f1c95c3348ab9ae3345e6578f91e19026f69
one_sentence_insight: EEG power spectra recorded during human reading encode word-level
  cognitive load that, when reduced to scalar attention scores, can supervise a neural
  attention mechanism to improve relation extraction and NER.
the_trick: A Random Forest selects the most discriminative EEG electrodes per frequency
  band, each word's k-dimensional EEG embedding is max-pooled to a single scalar,
  normalized by the sentence maximum, and divided by a constant e=2 to flatten the
  distribution. These scalars serve as regression targets for a biLSTM's attention
  weights via squared-error loss in alternating training steps that do not update
  model parameters.
counterfactual: Without EEG supervision, the biLSTM attention learns purely from sentence-level
  labels and misses the word-level cognitive weighting that human readers naturally
  apply to relation-bearing words, yielding lower recall on relation detection benchmarks.
  Simply averaging across all electrodes instead of max-pooling also degrades performance
  due to information loss from diluting the strongest signal.
enabling_conditions:
- Simultaneous EEG and eye-tracking recordings aligned to individual words (ZuCo corpus,
  12 participants)
- Random Forest feature selection that preserves cognitive signal while eliminating
  session-specific noise (validated by 100% NR-vs-AR accuracy but chance-level session
  classification)
- Max-pooling rather than averaging to preserve the strongest electrode signal per
  word
- Division by constant e=2 to counteract peaky distribution of raw EEG attention scores
- Alternating training schedule that separates sentence-level classification loss
  from token-level EEG attention regression
problem_structure:
  objects: Word-aligned EEG power spectra (128 channels × 8 frequency bands), eye-tracking
    features (5 types), biLSTM hidden states, and scalar attention weight vectors
    per sentence.
  unknown: A mapping from raw high-dimensional EEG feature vectors to scalar attention
    supervision targets that improve a sequence model's word-level attention distribution
    for relation extraction and NER.
  constraints: Raw EEG space is 4200 dimensions per word (5 ET features × 8 bands
    × 105 electrodes), dominated by noise. Only theta, alpha, beta bands carry attentiveness
    signal (gamma dropped). Only TRT eye-tracking feature is retained. Session-specific
    artifacts must be eliminated while preserving cross-session cognitive signal.
  objective: Maximize recall and F1 on relation extraction (SemEval 2010, Wikipedia)
    and NER (Ontonotes 5.0) by supervising attention weights with human cognitive
    load signals.
  regime: 'Small-sample regime: 12 participants, single corpus (ZuCo), moderate sentence
    counts per benchmark. Feature reduction from 4200 to 15–90 dimensions per word
    is necessary before any downstream use.'
  invariants: The max-pooled EEG scalar per word is invariant to which specific electrodes
    are selected as long as the most discriminative ones are included. The normalized-then-scaled
    attention score always lies in [0, 0.5]. The session-classification accuracy remains
    at chance (~48.8%) regardless of k, confirming noise removal is robust.
failed_attempts:
- approach: Direct use of full 4200-dimensional raw EEG feature space (5 ET features
    × 8 frequency bands × 105 electrodes) as attention supervision
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The raw EEG feature space is enormous at 4200 dimensions per word,
    and most dimensions reflect noise unrelated to cognitive text processing, making
    direct use infeasible for attention supervision.
  span: s:006
- approach: Averaging across all k electrodes to produce a scalar attention score
    instead of max-pooling
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Simply averaging across all k electrodes to produce a scalar attention
    score led to notably worse results than max-pooling, likely due to information
    loss from averaging that dilutes the strongest discriminative signal.
  span: s:025
- approach: Using eye-tracking data or word frequency statistics from large corpora
    (e.g., British National Corpus) as attention supervision
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior attention supervision approaches used eye-tracking data or
    word frequency statistics, but these signals capture surface-level properties
    rather than the deeper cognitive processing that distinguishes relation-bearing
    words from filler words.
  span: s:035
operator_interface:
  requires:
  - A high-dimensional noisy signal space (≥1000 dims per token) with a known binary
    or multi-class cognitive/task label per token
  - A labeled training set sufficient to fit a feature-importance selector (e.g.,
    Random Forest) that separates signal from noise
  - A downstream model with an explicit per-token attention or weighting mechanism
    that accepts scalar regression targets
  produces:
  - Per-token scalar attention scores in [0, 1/e] derived from max-pooled, normalized,
    and scaled high-dimensional features
  - A reduced feature set (O(k·m) dims) that preserves task-discriminative signal
    while eliminating session-specific noise (near-chance accuracy on nuisance classification)
  conflicts_with:
  - Downstream models without an explicit per-token attention mechanism to receive
    scalar supervision targets
  - Tasks where the discriminative signal is uniformly distributed across tokens (no
    word-level cognitive load variation)
  - Domains where no parallel signal-label corpus exists for fitting the feature-importance
    selector
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'Project a high-dimensional noisy signal per token through importance-weighted
    feature selection, max-pool to a scalar, and use the scalar as an auxiliary regression
    target to supervise a model''s internal attention weights without updating model
    parameters during the auxiliary step.

    '
  before_state: 'A sequence of tokens, each associated with a high-dimensional noisy
    feature vector (thousands of dimensions from multiple sensors, frequency bands,
    and modalities), and a downstream sequence model whose per-token attention weights
    are learned only from sentence-level labels.

    '
  obstacle: 'The raw feature space per token is dominated by noise dimensions unrelated
    to the target signal, making direct use infeasible; averaging across all dimensions
    to reduce to a scalar destroys discriminative information; sentence-level supervision
    alone cannot teach the model which individual tokens carry the signal.

    '
  transformation: '(1) Bin frequency sub-bands into coarser bands and discard bands
    unrelated to the target signal. (2) Retain only the single most comprehensive
    modality feature per token. (3) Fit an ensemble importance selector (e.g., Random
    Forest) to identify the top-k most discriminative channels per band, reducing
    dimensionality from thousands to O(k·m). (4) Max-pool each token''s reduced vector
    to a scalar, normalize by sentence maximum, and divide by a constant to control
    peakiness. (5) Use these scalars as regression targets for the model''s attention
    weights via squared-error loss in alternating optimization steps that do not update
    model parameters.

    '
  invariant_exploited: 'The task-discriminative signal is concentrated in a sparse
    subset of channels (selectable by importance ranking), while nuisance variance
    (e.g., session-specific artifacts) is spread uniformly across channels; max-pooling
    preserves the strongest per-token signal rather than diluting it through averaging,
    exploiting the fact that the most informative channel dominates for each token.

    '
  cost_paid: 'Requires a labeled parallel corpus (token-aligned signal + task labels)
    to fit the importance selector; the optimal number of selected channels k and
    frequency band must be tuned per task; the scalar bottleneck discards cross-channel
    correlation structure; the constant divisor e is a heuristic hyperparameter with
    no principled derivation.

    '
  preconditions:
  - Token-aligned high-dimensional signal recordings exist with associated per-token
    or per-sentence task labels
  - The discriminative signal is concentrated in a sparse subset of channels identifiable
    by supervised feature importance
  - The downstream model exposes an explicit per-token attention or weighting mechanism
    that can receive scalar regression targets
  - Sufficient labeled data exists to fit the feature-importance selector without
    overfitting to session-specific noise
  failure_modes:
  - When the discriminative signal is spread across many channels rather than concentrated
    in a sparse subset, importance-based selection discards too much signal
  - When the parallel signal-label corpus is too small, the importance selector overfits
    to session-specific noise, degrading generalization
  - When the downstream model lacks an explicit per-token attention mechanism, the
    scalar supervision targets have no natural injection point
  - When the optimal k and frequency band vary significantly across tasks, a single
    configuration underperforms, requiring per-task tuning that may not generalize
sources:
- id: ARXIV-2006.05113
  title: Human brain activity for machine attention
  url: https://arxiv.org/abs/2006.05113
solves:
- P-human-brain-activity-for-machine-attention
uses:
- random-forest-feature-importance-selection
- max-pooling-dimension-reduction
- auxiliary-loss-alternating-optimization
breaks_obstacle:
- high-dimensional-noise-obstruction
- surface-signal-insufficiency
depends_on:
- id: PMC-6576955
  span: s:049
- id: PMC-4461038
  span: s:049
- id: PMC-5999559
  span: s:049
- id: PMC-6981278
  span: s:049
- id: W1974975426
  span: s:049
combines_with: []
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 61.34
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-14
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
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** EEG power spectra recorded during human reading encode word-level cognitive load signals that, when extracted and reduced to scalar attention scores, can supervise a neural network's attention mechanism to improve relation extraction and named entity recognition [s:024][s:041].
- **The Trick:** Use a Random Forest to select the most discriminative EEG electrodes per frequency band, max-pool each word's $k$-dimensional EEG embedding to a single scalar, normalize and divide by a constant $e=2$, then feed these scalars as auxiliary supervision targets into a biLSTM's attention weights via squared-error loss without updating model parameters [s:027][s:028][s:034].
- **Counterfactual:** Without EEG supervision, the biLSTM attention learns purely from sentence-level labels and misses the word-level cognitive weighting that human readers naturally apply to relation-bearing words, yielding lower recall on relation detection benchmarks [s:041][s:036].

## 1. What Was the Problem?

Neural sequence models for relation extraction and named entity recognition lack a principled way to learn which words in a sentence deserve more attention during classification [s:032]. Human readers exhibit measurable differences in EEG power spectra depending on cognitive load—specifically, annotation reading (AR) tasks that require relation detection produce significantly higher EEG power in left temporal cortex electrodes compared to normal reading (NR) [s:017][s:010]. The challenge was to extract these word-level cognitive signals from raw EEG recordings (128 channels across 8 frequency bands, yielding 4200 features per word) and convert them into a format usable as supervision for a neural attention mechanism [s:006][s:024]. The ZuCo corpus provided simultaneous eye-tracking and EEG recordings of 12 English speakers reading sentences under different cognitive tasks, giving neural activity aligned to individual words [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The raw EEG feature space is enormous: 5 eye-tracking features × 8 frequency domains × 105 electrodes = 4200 dimensions per word [s:006]. Most of these dimensions reflect noise unrelated to cognitive text processing, making direct use infeasible [s:006]. Simply averaging across all $k$ electrodes to produce a scalar attention score led to notably worse results than max-pooling, likely due to information loss from averaging [s:025]. Prior attention supervision approaches used eye-tracking data or word frequency statistics from large corpora like the British National Corpus, but these signals capture surface-level properties rather than the deeper cognitive processing that distinguishes relation-bearing words from filler words [s:035][s:042]. The bottleneck was finding a dimensionality reduction pipeline that preserved cognitive signal while removing session-specific noise and irrelevant electrode activity [s:008][s:018].

## 3. What Solution Worked

The solution proceeds in three stages: (1) aggressive but principled EEG feature reduction, (2) scalar attention score computation, and (3) alternating training of a biLSTM where EEG data supervises attention weights without updating model parameters [s:032][s:034]. Feature reduction involved binning 8 frequency domains into 4 bands, dropping $\gamma$ (related to emotionality, not attentiveness) to keep $\theta$, $\alpha$, $\beta$, then selecting only TRT (total reading time) as the eye-tracking feature, reducing from 4200 to $1 \times 3 \times k$ dimensions [s:012][s:013]. A Random Forest with 100 trees identified the $k$ most informative electrodes per frequency band, where $k \in [5, 15, 30]$ [s:014][s:016]. For attention supervision, each word's $k$-dimensional EEG vector was max-pooled to a scalar, normalized by the sentence maximum, then divided by $e=2$ to reduce peakiness [s:027][s:028]. These scalars served as regression targets for the attention weights via squared-error loss, while sentence-level labels trained the classification head separately [s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **EEG recording and alignment:** Simultaneous ET and EEG recordings from 12 participants reading sentences under NR and AR tasks provide word-aligned neural signals across 105 electrodes and 8 frequency bands [s:002][s:005].
2. **Dimensionality reduction — frequency binning:** The 8 sub-bands are averaged into 4 general bands ($\theta$: 4–8 Hz, $\alpha$: 8.5–13 Hz, $\beta$: 13.5–30 Hz, $\gamma$: 30.5–49.5 Hz), then $\gamma$ is dropped since it relates to emotionality rather than attentiveness, leaving $m=3$ [s:012].
3. **Dimensionality reduction — ET feature selection:** Only TRT is retained ($n=1$) because KDE and $t$-test bootstrapping showed power spectra are highly correlated across ET features, and TRT covers all activity related to a word [s:013].
4. **Electrode selection via Random Forest:** A 100-tree Random Forest (bootstrap=False) identifies the $k$ most predictive electrodes per frequency band for distinguishing NR from AR, reducing total features to $1 \times 3 \times k \in [15, 45, 90]$ [s:014][s:016].
5. **Validation that noise is removed:** The reduced features achieve 100% accuracy classifying NR vs. AR on the test set (at $k=15$) but only ~48.8% on session classification (chance level), confirming cognitive signal is preserved while session-specific noise is eliminated [s:021][s:022].
6. **Scalar attention score computation:** For each word $t$ in sentence $i$, take $\max(\mathbf{x}_t)$ across $k$ electrodes, normalize by sentence maximum, then divide by $e=2$ [s:028][s:029].
7. **Alternating training:** The biLSTM alternates between main-task updates (sentence-level cross-entropy on classification) and EEG-supervised attention updates (token-level squared error between EEG scores $\mathbf{a}_t^i$ and model attention $\widehat{\mathbf{a}}_t^i$) without updating model parameters during EEG steps [s:032][s:034].
8. **Results:** On SemEval 2010, the best EEG-augmented model ($30k$ AR $\theta$) outperforms all baselines with improved recall; on Wikipedia, $5k$ NR $\theta$ achieves the best F1 score [s:041][s:042].

## 5. Concrete Walkthrough / Core Equation

Consider a sentence with 4 words, each represented by a $k=3$-dimensional EEG embedding (one value per selected electrode in a single frequency band). The core equation computes attention scores through max-pooling, normalization, and scaling [s:028]:

$$\mathbf{a}_t = \frac{\max(\mathbf{x}_t) / \max_t(\max(\mathbf{x}_t))}{e}$$

where $e = 2$ [s:029]. Below is a deterministic verification:

```python
# [d:toy_check]
import numpy as np

# Toy EEG embeddings: 4 words, k=3 electrodes each
X = np.array([
    [0.3, 0.7, 0.2],  # word 1
    [0.1, 0.4, 0.9],  # word 2
    [0.5, 0.6, 0.3],  # word 3
    [0.2, 0.8, 0.4],  # word 4
])

e = 2  # constant from [s:029]

# Step 1: max-pool across electrodes per word
max_pooled = X.max(axis=1)  # [0.7, 0.9, 0.6, 0.8]

# Step 2: normalize by sentence maximum
sentence_max = max_pooled.max()  # 0.9
normalized = max_pooled / sentence_max  # [0.778, 1.0, 0.667, 0.889]

# Step 3: divide by e=2
attention_scores = normalized / e  # [0.389, 0.5, 0.333, 0.444]

# Verify: all scores in [0, 0.5], max is exactly 0.5
assert np.all(attention_scores >= 0) and np.all(attention_scores <= 0.5)
assert attention_scores[1] == 0.5  # word 2 has highest EEG power
assert np.isclose(attention_scores[0], 0.7 / 0.9 / 2)
assert np.isclose(attention_scores[2], 0.6 / 0.9 / 2)
assert np.isclose(attention_scores[3], 0.8 / 0.9 / 2)
```

The max-pooling step preserves the strongest electrode signal per word rather than diluting it through averaging, which the authors found critical for performance [s:025]. The division by $e=2$ counteracts the peaky distribution of raw EEG attention scores [s:027].

## 6. Verification & Where It Breaks

The approach was validated on three benchmarks: SemEval 2010 relation detection, Wikipedia relation extraction, and Ontonotes 5.0 NER [s:035][s:036]. On SemEval 2010, the best EEG-augmented model ($30k$ AR $\theta$) achieved recall of 65.29% versus 63.21% for the baseline, with similar precision [s:041][s:036]. On Wikipedia, $5k$ NR $\theta$ achieved F1 of 60.74% versus 54.67% baseline [s:042][s:036]. The session-classification sanity check (48.8% accuracy, near chance) confirms the features capture cognitive signal rather than temporal artifacts [s:021][s:022]. However, the approach has limitations: it relies on only 12 participants' EEG data from a single corpus (ZuCo), the optimal $k$ and frequency band vary by dataset and task, and the BNC word-frequency baseline remains competitive on Wikipedia where word frequencies correlate strongly with entity importance [s:042]. The method also requires simultaneous EEG-ET recordings during training, which limits scalability to domains without such corpora [s:002].
