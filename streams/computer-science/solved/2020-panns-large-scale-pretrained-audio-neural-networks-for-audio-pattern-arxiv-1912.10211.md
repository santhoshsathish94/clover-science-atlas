---
schema_version: '2.1'
id: ARXIV-1912.10211
kind: solved_problem
title: 'PANNs: Large-Scale Pretrained Audio Neural Networks for Audio Pattern Recognition'
year: 2020
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 91173bc4094a8bd8e7c1b187b5163ffc7b5df06369ab8ee5c748d9f94a20bb46
one_sentence_insight: Training diverse CNNs on 1.9 million raw AudioSet clips with
  balanced sampling and a dual Wavegram-Logmel input achieves 0.439 mAP, surpassing
  prior systems.
the_trick: A one-dimensional CNN applied to raw waveforms produces a learned time-frequency
  representation called a Wavegram, which is concatenated along the channel dimension
  with a conventional hand-crafted log mel spectrogram, giving the network complementary
  frequency information from both learned and engineered features. Balanced sampling
  across all 527 classes prevents the model from overfitting to the most frequent
  classes in AudioSet's long-tailed distribution.
counterfactual: Without the Wavegram, one-dimensional CNNs operating directly on waveforms
  lack a frequency axis and cannot capture frequency patterns of sound events under
  different pitch shifts, failing to outperform log mel spectrogram systems. Without
  balanced sampling, training converges slowly and overfits to frequent classes like
  Speech while underfitting rare ones like Toothbrush.
enabling_conditions:
- Access to raw AudioSet waveforms (1.9 million clips, 527 classes) rather than pre-computed
  embedding features
- Balanced mini-batch sampling strategy that approximately equally samples clips from
  all 527 classes
- Data augmentation via mixup and SpecAugment to regularize training
- Sufficient compute (single Tesla V100 GPU, ~3 days) to train deep CNNs at scale
problem_structure:
  objects: Raw audio waveforms (10-second mono clips at 32 kHz), log mel spectrograms
    (1001×64 tensors), learned Wavegrams (time-frequency tensors from 1D CNNs), and
    multi-label binary target vectors over K=527 sound classes.
  unknown: A mapping from audio waveform to a multi-label probability vector indicating
    presence or absence of each of 527 sound classes, optimized for mean average precision.
  constraints: AudioSet has a long-tailed class distribution (classes range from tens
    to 900,000+ clips). Input is fixed at 10 seconds, mono, 32 kHz. Labels are multi-label
    binary (not mutually exclusive). Pre-computed embedding features are suboptimal
    compared to raw waveforms.
  objective: Minimize binary cross-entropy loss over K classes per clip, averaged
    across all clips, to maximize mean average precision (mAP) on audio tagging.
  regime: Large-scale supervised multi-label classification with ~1.9 million training
    samples across 527 highly imbalanced classes, operating in a regime where data
    diversity and sampling strategy dominate model capacity.
  invariants: Each clip is fixed at 10 seconds duration. The log mel spectrogram always
    has 64 mel bands and 100 frames per second (1001 time frames for 10 seconds).
    The Wavegram reduces 32 kHz audio to 100 frames per second via fixed stride/dilation
    ratios.
failed_attempts:
- approach: Systems relying on AudioSet's pre-computed embedding features instead
    of raw waveforms
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The released embedding features were extracted from a pretrained
    CNN and may not be an optimal representation for audio recordings, capping downstream
    performance at 0.314 mAP for Google's system.
  span: s:006
- approach: One-dimensional CNN systems operating directly on waveforms (DaiNet, LeeNet)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: One-dimensional CNNs lack a frequency axis and therefore cannot capture
    frequency patterns of sound events with different pitch shifts, failing to outperform
    log mel spectrogram systems.
  span: s:022
- approach: Transfer learning on smaller music datasets (Million Song Dataset, MagnaTagATune)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Transfer learning efforts were limited to smaller music-specific
    datasets and never leveraged AudioSet's full scale of 1.9 million clips across
    527 diverse sound classes, restricting generalizability.
  span: s:007
- approach: Training on AudioSet without balanced sampling strategy
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Without data balancing, CNN14's mAP dropped from 0.416 to 0.375 because
    the long-tailed class distribution caused overfitting to frequent classes and
    slow convergence on rare ones.
  span: s:042
operator_interface:
  requires:
  - Raw temporal signal (e.g., waveform) available for learned representation extraction
  - A hand-crafted or analytic fixed-basis representation (e.g., spectrogram) computable
    from the same signal
  - A large-scale labeled dataset with long-tailed class distribution spanning many
    categories
  - A CNN or hierarchical convolutional backbone capable of processing multi-channel
    2-D inputs
  produces:
  - A pretrained feature extractor whose learned embeddings transfer to downstream
    classification tasks with minimal fine-tuning
  - A dual-channel input representation combining learned and hand-crafted frequency-time
    features
  - Balanced mini-batch sampling protocol yielding class-agnostic convergence on long-tailed
    data
  conflicts_with:
  - Systems restricted to pre-computed embedding features rather than raw signal input
  - Tasks where the hand-crafted representation is unavailable or ill-suited to the
    signal domain
  - Extremely small training sets where balanced sampling is infeasible due to absent
    rare classes
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: complementary_dual_channel_representation_fusion
  abstract_form: 'A learned temporal-to-time-frequency representation (extracted by
    a 1-D convolutional stack from raw sequential input) is concatenated along the
    channel dimension with a fixed hand-crafted time-frequency representation, yielding
    a richer dual-channel input that a downstream convolutional backbone processes
    for multi-label classification.

    '
  before_state: 'A raw sequential signal (1-D in time) and a fixed hand-crafted time-frequency
    representation, each providing only a partial view of the signal''s structure;
    the learned representation alone lacks an explicit frequency axis, and the hand-crafted
    representation alone may miss signal-specific patterns not captured by the fixed
    basis.

    '
  obstacle: '(1) Pre-computed embedding features from a prior model are a suboptimal,
    lossy representation of the raw signal, bottlenecking downstream performance.
    (2) Purely temporal 1-D convolutions lack a frequency axis and cannot capture
    pitch-shifted or frequency-localized patterns. (3) Long-tailed class distributions
    cause gradient dominance by frequent classes, leading to overfitting on head classes
    and underfitting on tail classes.

    '
  transformation: 'Apply a stack of dilated 1-D convolutions to the raw waveform to
    produce a learned time-frequency tensor (the "Wavegram"), then concatenate this
    tensor with the fixed log-mel spectrogram along the channel axis. Feed the concatenated
    dual-channel tensor into a 2-D CNN backbone with batch normalization, ReLU, average
    pooling, and global max+mean pooling. Train with balanced mini-batch sampling
    (approximately equal clips per class) and data augmentation (mixup interpolation
    and spectral masking) to regularize.

    '
  invariant_exploited: 'Complementary information invariance: the learned representation
    captures signal-specific temporal-frequency patterns (including pitch-shifted
    events) that the fixed basis cannot, while the fixed basis provides a stable,
    interpretable frequency decomposition that the learned representation may underfit
    on rare classes. Concatenation along channels preserves both views without destructive
    interference.

    '
  cost_paid: 'Requires raw signal storage and on-the-fly feature extraction (higher
    I/O and preprocessing cost than using pre-computed embeddings). The dual-channel
    input doubles the channel dimension of the first convolutional layer, increasing
    parameter count and compute. Balanced sampling reduces effective batch diversity
    per class for head classes, potentially slowing convergence on abundant classes.
    Training on ~1.9 M clips for 600 k iterations on a single GPU takes ~3 days.

    '
  preconditions:
  - Raw sequential signal is accessible (not only pre-computed embeddings)
  - A meaningful fixed-basis time-frequency decomposition exists for the signal domain
  - A large-scale labeled dataset with sufficient clips per class to support balanced
    sampling
  - The downstream task shares sufficient distributional overlap with the pretraining
    distribution for transfer to be beneficial
  failure_modes:
  - When only pre-computed embedding features are available (no raw signal), the learned
    representation branch cannot be constructed, collapsing the dual-channel advantage
  - When the fixed hand-crafted representation is a poor basis for the signal domain
    (e.g., wrong frequency resolution), the complementary information assumption breaks
    and the hand-crafted channel adds noise
  - When the class distribution is extremely long-tailed and rare classes have too
    few examples, balanced sampling cannot equalize and tail-class performance remains
    poor
  - When the signal has no meaningful time-frequency structure (e.g., purely static
    or scalar signals), both representation branches are uninformative
sources:
- id: ARXIV-1912.10211
  title: 'PANNs: Large-Scale Pretrained Audio Neural Networks for Audio Pattern Recognition'
  url: https://doi.org/10.1109/taslp.2020.3030497
solves:
- P-panns-large-scale-pretrained-audio-neural-networks-for-a
uses:
- dual-representation-channel-concatenation
- balanced-class-sampling
breaks_obstacle:
- suboptimal-pretrained-embedding-bottleneck
- long-tailed-class-distribution-overfitting
- missing-frequency-axis-in-temporal-convolutions
depends_on: []
combines_with:
- W2095705004
provenance:
  memory_snapshot_sha: 7e33d2573fea
  domain_engineer:
    role: eng-01
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 59.11
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Training a wide range of convolutional neural networks (CNNs, ResNets, MobileNets) on the large-scale AudioSet dataset of 1.9 million clips with a balanced sampling strategy and a novel Wavegram-Logmel-CNN dual-input architecture achieves a mean average precision (mAP) of 0.439 on AudioSet tagging, outperforming the previous state-of-the-art system at 0.392 and Google's system at 0.314 [s:008].
- **The Trick:** The Wavegram-Logmel-CNN combines a learned time-frequency representation (the Wavegram, extracted by a one-dimensional CNN from raw waveforms) with a hand-crafted log mel spectrogram along the channel dimension, giving the network complementary information from both time-domain and frequency-domain features [s:023][s:025].
- **Counterfactual:** Without the Wavegram, one-dimensional CNNs operating directly on waveforms failed to outperform log mel spectrogram systems because they lack a frequency axis and cannot capture frequency patterns of sound events with different pitch shifts [s:022].

## 1. What Was the Problem?

Audio pattern recognition encompasses tasks such as audio tagging, acoustic scene classification, music classification, speech emotion classification, and sound event detection [s:003]. Prior to this work, systems were built on specific datasets with limited durations and were not designed to recognize a wide range of sound classes [s:002][s:010]. While computer vision and natural language processing had benefited from pretraining on large-scale datasets like ImageNet and Wikipedia, systems trained on large-scale audio datasets remained limited [s:005]. The AudioSet dataset, containing over 5,000 hours of audio recordings with 527 sound classes, was a milestone, but it released only embedding features extracted from a pretrained CNN rather than raw audio, and those embedding features may not be an optimal representation for audio recordings, which may limit system performance [s:006]. The core problem was therefore how to build a system that could leverage the full scale and diversity of AudioSet to learn generalizable audio representations [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Three bottlenecks blocked progress. First, prior audio tagging systems relied on embedding features released with AudioSet rather than raw waveforms, and those embedding features may not be an optimal representation for audio recordings, limiting downstream performance [s:006]. Second, previous one-dimensional CNN systems operating directly on waveforms (such as DaiNet and LeeNet) had not outperformed systems trained with log mel spectrograms because they were not designed to capture frequency information — there is no frequency axis in one-dimensional CNN systems, so they cannot capture frequency patterns of a sound event with different pitch shifts [s:022]. Third, AudioSet has a long-tailed class distribution: some classes like "Speech" and "Music" have over 900,000 clips while others like "Toothbrush" have only tens, and without a data balancing strategy, a PANN would overfit to frequent classes and underfit to rare ones [s:026]. Transfer learning efforts were also limited to smaller music datasets like Million Song Dataset and MagnaTagATune, never leveraging AudioSet's full scale [s:007].

## 3. What Solution Worked

The authors proposed PANNs — a family of pretrained audio neural networks trained on raw AudioSet waveforms with 1.9 million clips across 527 sound classes [s:008]. They investigated 6-, 10-, and 14-layer CNNs, 22-, 38-, and 54-layer ResNets, and MobileNetV1/V2 variants, all using log mel spectrograms as input [s:012][s:016][s:017]. The key architectural innovation is the Wavegram-Logmel-CNN: a one-dimensional CNN applied to raw waveforms produces a Wavegram (a learned time-frequency representation with both time and frequency axes), which is concatenated along the channel dimension with the conventional log mel spectrogram [s:023][s:025]. This dual-input design captures both learned and hand-crafted frequency information. Training uses a balanced sampling strategy to address the long-tailed class distribution and data augmentation via mixup and SpecAugment [s:026][s:027]. The best PANN achieves an mAP of 0.439 on AudioSet tagging [s:008], and PANNs transfer effectively to acoustic scene classification, general audio tagging, music classification, and speech emotion classification [s:008][s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Raw waveform ingestion:** Download 1,934,187 (94%) of AudioSet training clips, pad to 10 seconds, convert to monophonic, and resample to 32 kHz [s:035].
2. **Log mel spectrogram extraction:** Apply STFT with a Hamming window of size 1024 and hop size 320 samples (yielding 100 frames per second), then apply 64 mel filter banks with cutoff frequencies of 50 Hz to 14 kHz, producing a log mel spectrogram of shape 1001×64 for a 10-second clip [s:036].
3. **Wavegram extraction:** Apply a one-dimensional CNN to the raw waveform starting with a convolutional layer of filter length 11 and stride 5, followed by three convolutional blocks with dilations of 1 and 2 and downsampling stride 4, reducing 32 kHz audio to 32,000/5/4/4/4 = 100 frames per second, then reshape the output into a tensor with time and frequency axes [s:024].
4. **Channel concatenation:** Concatenate the Wavegram and log mel spectrogram along the channel dimension to form the dual-input representation for the Wavegram-Logmel-CNN [s:025].
5. **CNN backbone processing:** Process the combined input through convolutional blocks (each with two 3×3 convolutional layers, batch normalization, ReLU, and 2×2 average pooling), followed by global pooling that sums averaged and maximized vectors, then an extra fully-connected layer to extract embedding features [s:012][s:013].
6. **Balanced sampling:** Approximately equally sample audio clips from all 527 sound classes to form each mini-batch, preventing overfitting to frequent classes [s:026].
7. **Data augmentation:** Apply mixup (interpolating inputs and targets of two clips via a Beta-distributed λ) and SpecAugment (frequency and time masking on the log mel spectrogram) during training [s:027][s:028][s:029].
8. **Training:** Optimize binary cross-entropy loss with Adam at learning rate 0.001, batch size 32, for 600k iterations on a single Tesla-V100-PCIE-32GB over approximately 3 days [s:014][s:036].
9. **Transfer:** For new tasks, either freeze the PANN as a feature extractor or fine-tune all parameters except the final fully-connected layer [s:033][s:034].

## 5. Concrete Walkthrough / Core Equation

The core loss function for training a PANN is binary cross-entropy over K sound classes for N training clips [s:014]. We verify a concrete instance of this loss with a tiny fixed example. Consider K=3 classes, N=2 clips, where clip 1 has true labels [1, 0, 1] and predicted probabilities [0.9, 0.2, 0.8], and clip 2 has true labels [0, 1, 1] and predicted probabilities [0.3, 0.7, 0.6]. The binary cross-entropy loss for each clip is the mean over classes of −[y·log(p) + (1−y)·log(1−p)], and the total loss is the average over clips [s:014].

```python
# [d:toy_check]
import numpy as np

# Two audio clips, K=3 classes
y = np.array([[1, 0, 1],
              [0, 1, 1]], dtype=float)
p = np.array([[0.9, 0.2, 0.8],
              [0.3, 0.7, 0.6]], dtype=float)

# Binary cross-entropy per element: -[y*log(p) + (1-y)*log(1-p)]
eps = 1e-12
bce = -(y * np.log(p + eps) + (1 - y) * np.log(1 - p + eps))

# Mean over classes per clip, then mean over clips
clip_losses = bce.mean(axis=1)          # shape (2,)
total_loss = clip_losses.mean()         # scalar

# Manual check for clip 1: classes (1,0,1)
# class0: -log(0.9) ≈ 0.10536
# class1: -log(1-0.2) = -log(0.8) ≈ 0.22314
# class2: -log(0.8) ≈ 0.22314
# mean ≈ 0.18388
assert abs(clip_losses[0] - 0.18388) < 1e-3, f"Clip 1 loss mismatch: {clip_losses[0]}"
assert total_loss > 0, "Loss must be positive"
```

## 6. Verification & Where It Breaks

The CNN14 system achieves an mAP of 0.416 with data balancing, higher than 0.375 without data balancing [s:042], confirming that balanced sampling is critical for the long-tailed AudioSet distribution. The best Wavegram-Logmel-CNN achieves an mAP of 0.439, surpassing the previous state-of-the-art DeepRes system at 0.392 and Google's embedding-based system at 0.314 [s:008][s:039]. Class-wise AP varies dramatically: "Music" and "Speech" achieve APs over 0.80, while "Inside, small" with 70,159 training clips achieves only 0.19, and "Hoot" with just 106 clips achieves 0.86, showing that AP is usually not correlated with the number of training clips [s:040]. The approach breaks down or underperforms in scenarios where: (1) one-dimensional CNNs without a frequency axis are used alone, as they cannot capture pitch-shifted frequency patterns [s:022]; (2) training proceeds without data balancing, causing slow convergence and overfitting to frequent classes [s:042]; or (3) systems rely solely on AudioSet's pre-computed embedding features rather than raw waveforms, which may not be an optimal representation [s:006]. Transfer to new tasks works via either frozen feature extraction or full fine-tuning, with fine-tuning generally preferred for maximum performance [s:033][s:034].
