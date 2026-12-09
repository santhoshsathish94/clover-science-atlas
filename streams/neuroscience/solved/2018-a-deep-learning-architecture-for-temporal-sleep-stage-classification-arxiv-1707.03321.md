---
schema_version: '2.1'
id: ARXIV-1707.03321
kind: solved_problem
title: A Deep Learning Architecture for Temporal Sleep Stage Classification Using
  Multivariate and Multimodal Time Series
year: 2018
streams:
- neuroscience
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 412de9225ab03864501419ca2629b70585ef4da7db14ef14dfe71b7fb93ddba7
one_sentence_insight: A deep learning architecture learns end-to-end from raw multivariate
  Polysomnography signals for sleep stage classification without hand-crafted features
  or spectrograms, while exploiting temporal context.
the_trick: The first layer of the network learns linear spatial filters that exploit
  the array of sensors to increase the signal-to-noise ratio, producing virtual channels
  that play the same role as the unmixing matrix estimated by ICA algorithms. EEG
  and EOG are processed jointly in one pipeline while EMG, with different statistical
  and spectral properties, runs through a parallel pipeline, and both are concatenated
  before a final softmax classifier. For temporal context, the feature extractor is
  applied to each of the 2k+1 neighboring 30-second samples and the outputs are aggregated
  before classification.
counterfactual: Without the learned spatial filtering layer, the model would be restricted
  to a single pre-computed derivation such as Fz-Cz, losing the multivariate information
  that the EEG community has long exploited through linear spatial filters like PCA,
  ICA, Common Spatial Patterns, or beamforming to increase signal-to-noise ratio from
  a full array of sensors.
enabling_conditions:
- Multiple simultaneous sensor channels (EEG, EOG, EMG) available as raw multivariate
  time series
- AASM scoring convention fixing 30-second epochs and 128 Hz sampling rate
- Per-channel standardization to zero mean and unit variance to cope with covariate
  shift over long recordings
- Balanced sampling in minibatches to prevent the model from ignoring rare classes
  like N1
- Two-step training procedure allowing separate optimization of spatial features and
  temporal context
problem_structure:
  objects: Multivariate multimodal time series X ∈ ℝ^(C×T) representing 30-second
    Polysomnography segments with C channels (EEG, EOG, EMG) sampled at 128 Hz, plus
    temporal context windows of 2k+1 consecutive segments.
  unknown: A mapping from each 30-second multivariate signal segment to one of five
    discrete sleep stages (Wake, N1, N2, N3, REM), optionally conditioned on neighboring
    segments for temporal context.
  constraints: Classes are highly imbalanced (N1 is rare compared to N2), recording
    conditions vary over nearly 8 hours causing covariate shift, and transition rules
    between stages impose temporal dependencies that a purely per-window classifier
    ignores.
  objective: Maximize balanced accuracy and Cohen Kappa across all five sleep stage
    classes, with particular attention to per-class sensitivity for rare stages, evaluated
    via cross-validation on overnight polysomnography recordings.
  regime: Finite-sample regime with approximately 62 overnight records, each containing
    thousands of 30-second epochs, evaluated under 5-fold cross-validation with 41
    training and 10 testing records per fold.
  invariants: The relative amplitudes across frequency bands carry the discriminant
    information and are preserved by per-channel standardization; the AASM convention
    fixes epoch length at 30 seconds and the five-stage taxonomy is fixed.
failed_attempts:
- approach: Hand-crafted feature extraction (26 features per channel including band
    powers, ratios, spectral entropy, and higher-order statistics)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These features required a priori expert knowledge about the signals
    and events, limiting the model's ability to discover discriminant patterns not
    anticipated by domain experts, and the fixed feature set could not adapt to the
    full multivariate structure of the data.
  span: s:004
- approach: Univariate convolutional neural networks (Tsinalis et al. 2016, Supratak
    et al. 2017)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These approaches processed only a single EEG channel, discarding
    the multivariate information from the full sensor array that carries precious
    information for robustness against electrode removal or bad channels and that
    could improve predictive capacities.
  span: s:035
- approach: Single-derivation preprocessing (e.g., Fz-Cz) without learned spatial
    filtering
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Restricting the model to a single pre-computed derivation loses the
    multivariate information that the EEG community has long exploited through linear
    spatial filters like PCA, ICA, Common Spatial Patterns, or beamforming methods
    to increase the signal-to-noise ratio of an effect of interest from a full array
    of sensors.
  span: s:007
operator_interface:
  requires:
  - Multichannel input array X ∈ ℝ^(C×T) with C ≥ 2 sensors per modality, enabling
    non-trivial linear spatial mixing
  - Per-channel standardization (zero mean, unit variance) applied independently to
    each channel to cope with covariate shift across recording conditions
  - Fixed-length input windows (e.g., 30 s segments) with uniform sampling rate, so
    that convolution kernel lengths and pooling strides are calibrated to the signal
    bandwidth
  - Multiple modalities with heterogeneous statistical properties must be pre-assigned
    to separate processing pipelines before concatenation
  produces:
  - A fixed-dimensional feature vector Z ∈ ℝ^D encoding discriminative spectral-spatial
    content from all channels, suitable for a downstream softmax or linear classifier
  - When temporal context k > 0 is enabled, an augmented feature vector of dimension
    D(2k+1) aggregating representations from 2k+1 neighboring windows
  - A probability distribution over C classes on the simplex Δ^{C-1} via the final
    softmax layer
  conflicts_with:
  - Single-channel (C=1) input degenerates the spatial filtering layer to a scalar
    rescaling, nullifying the multivariate advantage
  - Joint end-to-end training of spatial filters and temporal classifier is precluded
    by the two-step freeze-then-classify procedure; fully joint optimization would
    require different architecture
  - Variable-length or irregularly-sampled input violates the fixed-window convolution
    and pooling geometry
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'A multistage neural pipeline that replaces hand-crafted feature
    extraction with end-to-end learned representations: a learned linear spatial mixing
    layer produces virtual channels from a multichannel input, hierarchical convolutional
    blocks extract local spectral features, parallel pipelines for heterogeneous signal
    modalities are concatenated, and a final softmax maps the aggregated representation
    to a categorical posterior.

    '
  before_state: 'A multichannel input array X ∈ ℝ^(C×T) per modality, where discriminative
    information is distributed across channels and time but no explicit feature decomposition
    has been computed; class labels are imbalanced with rare classes at risk of being
    never predicted.

    '
  obstacle: 'Hand-crafted feature extraction requires domain-specific a priori knowledge
    about which spectral bands, statistics, and channel derivations are discriminative,
    and univariate single-channel processing discards the multivariate spatial information
    that linear spatial filters (ICA, PCA, CSP) have long been used to exploit for
    signal-to-noise ratio improvement.

    '
  transformation: '(1) Per-channel standardization rescales each channel to zero mean
    and unit variance, preserving relative spectral amplitude ratios. (2) A time-independent
    linear spatial filter (2D valid convolution with kernels of shape (C,1)) produces
    C virtual channels via a learned square mixing matrix, amortizing the role of
    ICA/PCA unmixing. (3) Two convolution blocks (each: 8 kernels of length 64, stride
    1, ReLU, max-pool of size 16) hierarchically extract and downsample local spectral
    features. (4) Dropout (25%) regularizes the feature representation. (5) Parallel
    pipelines for distinct modality groups are concatenated into a joint feature vector
    Z ∈ ℝ^D. (6) For temporal context, Z is computed over 2k+1 neighboring windows
    and aggregated into ℝ^{D(2k+1)}. (7) A final softmax layer maps the aggregated
    vector to a probability distribution over C classes. Training uses balanced minibatch
    sampling (~20% per class) and a two-step procedure: first train the feature extractor
    without temporal context, then freeze it and train the temporal softmax classifier.

    '
  invariant_exploited: 'The relative amplitude ratios across frequency bands within
    each channel are invariant to per-channel rescaling, so standardization does not
    destroy discriminant spectral information; the linear spatial mixing matrix spans
    the same subspace as classical unmixing (ICA/PCA), allowing the network to learn
    data-driven virtual channels that maximize signal-to-noise ratio for the downstream
    task without explicit source separation.

    '
  cost_paid: 'The two-step training procedure (freeze feature extractor, then train
    temporal classifier) sacrifices joint end-to-end optimization of spatial and temporal
    features; balanced sampling during training requires knowledge of class frequencies
    and may distort the learned prior; the fixed 30 s window and sampling rate calibrate
    the model to a specific scoring convention, limiting transferability to different
    temporal resolutions; temporal context (k > 0) requires zero-padding at record
    boundaries, introducing edge artifacts.

    '
  preconditions:
  - At least C ≥ 2 channels per modality to enable non-trivial spatial filtering
  - Fixed-length input windows with uniform sampling rate so that kernel lengths and
    pooling strides are well-defined
  - Modalities with heterogeneous statistical properties must be separable into distinct
    processing pipelines before concatenation
  - Class frequency distribution must be estimable to implement balanced minibatch
    sampling
  failure_modes:
  - Single-channel input (C=1) collapses the spatial filter to a scalar gain, eliminating
    the multivariate advantage and reducing to a univariate convolutional model
  - Severe covariate shift that alters relative spectral amplitude ratios (not just
    per-channel scale) violates the invariance assumption of standardization
  - The two-step freeze-then-classify training may underperform joint optimization
    when spatial and temporal features are strongly interdependent
  - Extreme class imbalance even with balanced sampling can destabilize training if
    rare classes have insufficient samples for meaningful gradient updates
  - Variable-length or irregularly-sampled input breaks the fixed convolution and
    pooling geometry, requiring architectural modification
sources:
- id: ARXIV-1707.03321
  title: A Deep Learning Architecture for Temporal Sleep Stage Classification Using
    Multivariate and Multimodal Time Series
  url: https://doi.org/10.1109/tnsre.2018.2813138
solves:
- P-a-deep-learning-architecture-for-temporal-sleep-stage-cl
uses:
- learned-linear-spatial-filtering
- hierarchical-convolutional-feature-extraction
- parallel-modality-pipeline-concatenation
- temporal-context-aggregation
- balanced-minibatch-sampling
breaks_obstacle:
- hand-crafted-feature-engineering-bottleneck
- univariate-channel-information-loss
- class-imbalance-suppression
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e6e6a188e132
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 62.86
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-12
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A deep learning architecture for temporal sleep stage classification can learn end-to-end from raw multivariate and multimodal Polysomnography signals without computing spectrograms or extracting hand-crafted features, while exploiting the temporal context of each 30 s window of data [s:002].
- **The Trick:** The first layer of the network learns linear spatial filters that exploit the array of sensors to increase the signal-to-noise ratio, producing virtual channels that play the same role as the unmixing matrix estimated by ICA algorithms, and the last layer feeds the learned representation to a softmax classifier [s:015][s:002].
- **Counterfactual:** Without the learned spatial filtering layer, the model would be restricted to a single pre-computed derivation such as Fz-Cz, losing the multivariate information that the EEG community has long exploited through linear spatial filters like PCA/ICA, Common Spatial Patterns, or beamforming methods to increase the signal-to-noise ratio of an effect of interest from a full array of sensors [s:007][s:042].

## 1. What Was the Problem?
Sleep stage classification is an important preliminary exam in the diagnosis of sleep disorders such as insomnia or sleep apnea, traditionally performed by a sleep expert who assigns to each 30 s of signal a sleep stage based on visual inspection of EEG, EOG, ECG, and EMG signals [s:002][s:003]. Under the AASM rules, 5 stages are identified: Wake (W), Rapid Eye Movements (REM), Non REM1 (N1), Non REM2 (N2), and Non REM3 (N3) [s:003]. From a statistical machine learning perspective, the problem is an imbalanced multi-class prediction problem where sleep stages such as N1 are rare compared to N2 stages [s:005]. When learning a predictive algorithm with very imbalanced classes, the resulting system tends to never predict the rarest classes [s:005]. A second challenge concerns transition rules: a predictive model might take into account neighboring time segments to increase its performance, which is referred to as temporal sleep stage classification [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
State-of-the-art automatic approaches fell into two categories: methods relying on hand-crafted features designed with expert knowledge, and methods learning feature representations from transformed data or raw signals with convolutional neural networks [s:004]. Hand-crafted feature approaches extracted 26 features per channel including power and relative power in 5 frequency bands (δ, θ, α, σ, β), power ratios between bands, spectral entropy, and statistics such as mean, variance, skewness, kurtosis, and 75% quantile [s:032]. These features required a priori knowledge about the signals and events [s:004]. Meanwhile, existing convolutional approaches like Tsinalis et al. 2016 processed only univariate time series (a single EEG signal), and Supratak et al. 2017 also used a single-channel feature extractor [s:035][s:037]. Although multiple modalities (EEG, EOG, EMG) are used by human experts for sleep scoring, they were seldom considered by automatic systems [s:007]. The multivariate nature of EEG data carries precious information that can improve robustness against electrode removal or bad channels and improve predictive capacities [s:007].

## 3. What Solution Worked
The proposed architecture has three key features: linear spatial filtering to estimate virtual channels, convolutive layers to capture spectral features, and separate pipelines for EEG/EOG and EMG respectively [s:013]. For each modality, the first layer learns linear spatial filters that exploit the array of sensors to increase the signal-to-noise ratio, and the last layer feeds the learned representation to a softmax classifier [s:002]. EEG and EOG time series are processed jointly since these modalities are comparable in magnitudes and both measure electric potential up to a few hundreds of microvolts on the surface of the scalp, while EMG time series with different statistical and spectral properties are processed in a parallel pipeline [s:017]. For temporal context (k > 0), the feature extractor Z is applied to each of the 2k+1 neighboring samples and the outputs are aggregated into a vector of size D(2k+1) before feeding the final softmax classifier [s:021]. The model was trained with balanced sampling in minibatches of size 128 with approximately 20% of samples from each class, using the Adam optimizer with learning rate α = 0.001 [s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Input preparation:** Each 30 s segment X ∈ ℝ^(C×T) is standardized individually per channel to zero mean and unit variance, coping with covariate shift from varying recording conditions over nearly 8 hours, and this operation only rescales frequency powers without altering their relative amplitudes where discriminant information lies [s:029].
2. **Spatial filtering (Layer 1):** A time-independent linear operation outputs virtual channels via linear combination of original input channels, implemented as a 2D valid convolution with kernels of shape (C, 1), where the number of virtual channels equals the number of input channels making it a square matrix multiplication [s:015].
3. **Dimension permutation:** After the linear spatial filtering, dimensions are permuted to prepare for temporal convolution [s:016].
4. **Two convolution blocks:** Each block convolves its input with 8 estimated kernels of length 64 with stride 1 (~0.5 s of record), applies ReLU non-linearity, then reduces along the time axis with max pooling of size 16 without overlap [s:016].
5. **Dropout:** The output of the two convolution blocks passes through a dropout layer that randomly prevents updates of 25% of its output neurons at each gradient step [s:016].
6. **Pipeline concatenation:** EEG/EOG and EMG pipeline outputs are concatenated to form the feature space of dimension D before being fed into a final layer with 5 neurons and a softmax non-linearity [s:018][s:019].
7. **Temporal distribution (k > 0):** The feature extractor Z is applied to each of the 2k+1 neighboring 30 s samples, and the 2k+1 outputs are aggregated into a vector of size D(2k+1) fed to the final softmax classifier [s:021][s:022].
8. **Two-step training:** First, the multivariate network feature extractor Z_t is trained without temporal context (k=0); then the weights are frozen and the final softmax classifier is trained with aggregated features [s:025].

## 5. Concrete Walkthrough / Core Equation
The core equation is the softmax classifier output: given a pre-activation vector a ∈ ℝ^5, the predicted probability vector p ∈ 𝒴 is computed as p_i = exp(a_i) / Σ_{j=1}^{5} exp(a_j) [s:018]. Below is a deterministic numpy verification of this identity for a fixed pre-activation vector, confirming that the output sums to 1 and lies on the probability simplex 𝒴 = {y ∈ ℝ^5_+ : Σ y_i = 1} [s:009].

```python
# [d:toy_check]
import numpy as np

# Fixed pre-activation vector for 5 sleep stages: W, N1, N2, N3, REM
a = np.array([0.5, -1.0, 2.0, -0.5, 0.3])

# Compute softmax: p_i = exp(a_i) / sum_j exp(a_j)
exp_a = np.exp(a)
p = exp_a / np.exp(a).sum()

# Verify p lies on the probability simplex
assert np.allclose(p.sum(), 1.0), "Softmax output must sum to 1"
assert np.all(p >= 0), "All probabilities must be non-negative"

# Verify the formula element-wise
for i in range(5):
    assert np.isclose(p[i], np.exp(a[i]) / np.exp(a).sum()), \
        f"Mismatch at index {i}"

# Verify argmax corresponds to stage N2 (index 2, highest pre-activation)
assert np.argmax(p) == 2, "Highest pre-activation should map to highest probability"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The proposed approach was benchmarked on the publicly available MASS dataset session 3, corresponding to 62 night records (61 after removing record 01-03-0034 due to preprocessing issues), each containing 20 EEG channels, 2 EOG channels, and 3 EMG channels [s:027]. Cross-validation was used with 5 random splits of 41 training, 10 validation, and 10 testing records, ensuring no record appeared in both training and testing sets [s:030]. The proposed approach trained on Fz-A2, Cz-A2 channels obtained higher classification performance than other feature extractors trained on the Fz-Cz derivation, including its univariate counterpart, while having a very low number of parameters and run time at training and prediction time [s:042]. Performance was evaluated using Accuracy, Balanced Accuracy, Cohen Kappa, F1 score, and per-class metrics including Precision, Sensitivity, and Specificity [s:041]. The approach relies on balanced sampling during training to cope with imbalanced classes, and the temporal context (k > 0) requires zero padding at the beginning and end of each night record [s:023][s:028]. The model's reliance on a fixed 30 s window and 128 Hz sampling rate means it is calibrated to the AASM scoring convention, and the two-step training procedure freezes the feature extractor before training the temporal classifier, which may limit joint optimization of spatial and temporal features [s:025][s:028].
