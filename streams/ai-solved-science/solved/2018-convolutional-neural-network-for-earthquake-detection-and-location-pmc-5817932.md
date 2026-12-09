---
schema_version: '2.1'
id: PMC-5817932
kind: solved_problem
title: Convolutional neural network for earthquake detection and location
year: 2018
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: a890327340f15f0696799344dffe0f73681dcd58faeb36d578077076f1801791
one_sentence_insight: A deep convolutional neural network trained on raw three-channel
  seismograms detects earthquakes buried in noise and assigns them to geographic clusters,
  outperforming template matching in recall and speed.
the_trick: 'Replace the quadratic-cost waveform-similarity search with a learned compact
  representation: eight strided convolutional layers (stride 2, kernel size 3, 32
  channels each) progressively downsample and extract nonlinear local filters from
  raw waveforms. This bypasses the need to store and correlate against a growing library
  of template waveforms, reducing parameter count by four orders of magnitude versus
  full connectivity while enabling detection of nonrepeating events dissimilar to
  any stored template.'
counterfactual: Without learned filters, detection reverts to autocorrelation or template
  matching, which scale quadratically with the number of windows, require ever-larger
  template databases, and cannot detect nonrepeating events whose waveforms are dissimilar
  to any stored template.
enabling_conditions:
- High-seismicity region with sufficient labeled training events (e.g., Oklahoma with
  induced seismicity from wastewater injection)
- Dense seismic station coverage providing continuous three-channel waveform data
  at adequate sampling rate
- Availability of a reference catalog to partition earthquakes into geographic clusters
  via K-means for supervised training
- GPU hardware enabling fast training and inference on large volumes of continuous
  waveform windows
problem_structure:
  objects: Continuous three-channel seismic waveform recordings (100 Hz sampling),
    partitioned into fixed-length 10-second windows of 1000 samples × 3 channels,
    each labeled as noise or belonging to one of several geographic earthquake clusters.
  unknown: A classification map from each waveform window to either "noise" or one
    of K geographic clusters, simultaneously performing detection and epicentral location
    assignment.
  constraints: Seismic noise masks low-magnitude events; training data is heavily
    imbalanced (2709 event windows vs. 700,039 noise windows); location accuracy degrades
    sharply when cluster count increases beyond available training samples per class;
    waveform features span multiple frequency bands (P-waves, S-waves, coda).
  objective: Maximize recall and precision of earthquake detection while maintaining
    location accuracy across geographic clusters, subject to constant memory usage
    and sub-linear runtime scaling with data volume.
  regime: High-seismicity, well-instrumented regions with thousands of cataloged events
    and months to years of continuous recording; sample regime where labeled event
    windows number in the thousands and noise windows in the hundreds of thousands.
  invariants: The convolutional architecture maintains translation-equivariant feature
    extraction through weight sharing; the strided downsampling preserves a hierarchical
    receptive field structure where deeper layers capture progressively lower-frequency
    features; parameter count remains constant regardless of input data volume.
failed_attempts:
- approach: Autocorrelation (cross-correlation of seismograms against themselves)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Autocorrelation scales quadratically with the number of windows,
    requiring 9 days and 13 hours to analyze just 1 week of data, making it computationally
    infeasible for long continuous time series.
  span: s:004
- approach: Template matching (correlating curated representative templates against
    continuous data)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Detection capability depends directly on the number of stored templates,
    located events are restricted to template locations, and nonrepeating events whose
    waveforms are dissimilar to any stored template are completely missed.
  span: s:004
- approach: FAST (fingerprint-based growing template database method)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: FAST generates a growing template database during detection—approximately
    1 GB after just 2 days of continuous recording—causing memory and performance
    to degrade with data volume, and it still cannot detect nonrepeating events dissimilar
    to any stored template.
  span: s:030
operator_interface:
  requires:
  - Fixed-length input windows of multi-channel sequential data with consistent sampling
    rate
  - Labeled training set with sufficient examples per class (≥ ~100 per geographic
    cluster for reliable location accuracy)
  - Normalized input channels (zero-mean, peak-amplitude-scaled) to stabilize gradient
    descent
  produces:
  - Constant-size learned filter bank (independent of input volume or number of target
    classes)
  - Per-window posterior probability distribution over K classes (noise + K−1 signal
    clusters)
  - O(N) inference cost for N input windows, with memory footprint independent of
    N
  conflicts_with:
  - Regions with very low event density where labeled training examples per class
    fall below ~50, causing location accuracy to collapse
  - Tasks requiring exact waveform reconstruction or sub-sample timing precision beyond
    the network's temporal resolution
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'A deep stack of strided convolutional layers learns a compact, constant-size
    nonlinear filter bank from labeled examples, replacing a quadratic-cost template-similarity
    search with a single amortized forward pass whose parameter count is independent
    of the volume of input data or the number of target instances.

    '
  before_state: 'A growing library of stored reference templates (or pairwise similarity
    matrix) must be correlated against each new input window; detection cost scales
    as O(N × T) where N is the number of templates and T is the number of input windows,
    and the template library grows without bound as new instances are discovered.

    '
  obstacle: 'Similarity-based detection scales quadratically with the number of candidate
    templates and input windows, and is fundamentally blind to instances whose signatures
    are dissimilar to any stored template, making both computational cost and recall
    grow unfavorably with data volume.

    '
  transformation: 'Train a multi-layer strided convolutional network (stride > 1,
    shared weights across spatial positions) end-to-end on labeled input windows to
    learn a hierarchy of nonlinear local filters that progressively downsample the
    input into a fixed-dimensional latent representation, then classify via a softmax
    head; at inference time, a single forward pass through the learned filter bank
    replaces all template correlation.

    '
  invariant_exploited: 'Translation-equivariant weight sharing: the same local filter
    is applied at every spatial position, reducing the parameter count from O(T_in
    × C_in × T_out × C_out) for a fully connected layer to O(K × C_in × C_out) for
    a kernel of size K, a reduction of several orders of magnitude that prevents overfitting
    on scarce labeled data.

    '
  cost_paid: 'Requires a labeled training set with sufficient examples per class;
    location (cluster assignment) accuracy degrades sharply when the number of classes
    increases relative to available training samples (e.g., drops to ~22% at 50 clusters
    with ~40 samples per class). The learned filters are task-specific and do not
    transfer without retraining on a new domain.

    '
  preconditions:
  - Input data must be segmentable into fixed-length multi-channel windows with consistent
    sampling
  - A labeled training set must exist with enough examples per class to learn discriminative
    filters (practically ≥ ~100 per class)
  - Input channels must be normalizable to comparable amplitude scales
  failure_modes:
  - In low-event-density regimes with very few labeled examples per class, the learned
    representation collapses and cluster-assignment accuracy approaches chance level
  - The method cannot detect event types entirely absent from the training distribution
    (no zero-shot generalization to unseen waveform morphologies)
  - Temporal resolution is bounded by the stride and kernel size of the deepest layers;
    sub-window event timing requires post-processing outside the classifier
sources:
- id: PMC-5817932
  title: Convolutional neural network for earthquake detection and location
  url: https://doi.org/10.1126/sciadv.1700578
solves:
- P-convolutional-neural-network-for-earthquake-detection-an
uses:
- amortized_neural_inference
breaks_obstacle:
- quadratic-template-scaling-in-similarity-search
depends_on: []
combines_with:
- ARXIV-1411.4038
provenance:
  memory_snapshot_sha: 1f715cdecb31
  domain_engineer:
    role: eng-02
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 59.5
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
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
    exec_on: eng-12
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A deep convolutional neural network trained on raw three-channel seismograms can detect earthquakes buried in noise and assign them to geographic clusters, outperforming template-matching methods in both recall and speed while requiring only a compact, constant-size parameter set instead of a perpetually growing template library [s:001][s:005][s:030].
- **The Trick:** Replace the quadratic-cost waveform-similarity search with a learned compact representation: eight strided convolutional layers (stride 2, kernel size 3, 32 channels each) progressively downsample and extract nonlinear local filters from raw waveforms, bypassing the need to store and correlate against a growing library of template waveforms [s:005][s:034][s:035].
- **Counterfactual:** Without learned filters, detection reverts to autocorrelation or template matching, which scale quadratically with the number of windows, require ever-larger template databases, and cannot detect nonrepeating events whose waveforms are dissimilar to any stored template [s:004][s:022][s:030].

## 1. What Was the Problem?
Induced seismicity in Central United States, particularly Oklahoma, surged dramatically due to wastewater injection, producing thousands of small-to-moderate earthquakes that traditional catalogs missed [s:002][s:003]. Between 2008 and 2017, nine earthquakes of magnitude greater than 5.0 might have been triggered by nearby disposal wells [s:003]. The volume of continuous seismic data grew exponentially, creating a need for efficient algorithms to reliably detect and locate earthquakes from raw waveforms [s:002]. Most existing detection methods were designed for moderate and large earthquakes and tended to miss low-magnitude events masked by seismic noise [s:003]. The Oklahoma Geological Survey cataloged only 2021 events in the Guthrie, OK region from February 2014 to November 2016, but ConvNetQuake detected more than 17 times that number, revealing a massive hidden population of small earthquakes critical for seismic hazard assessment [s:002][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Traditional waveform-similarity methods like autocorrelation detect repeating earthquakes by cross-correlating seismograms, but they scale quadratically with the number of windows and become computationally infeasible for long continuous time series [s:004]. Template matching reduces cost by correlating a curated set of representative templates against continuous data, but detection capability depends directly on the number of templates, and located events are restricted to the locations of matching templates [s:004]. FAST, a fingerprint-based method, generates a growing database of templates during detection—approximately 1 GB after just 2 days of continuous recording—causing memory and performance to degrade with data volume [s:030]. Critically, all similarity-based methods fail on nonrepeating events whose waveforms are dissimilar to any stored template, making them blind to genuinely new earthquake sequences [s:022]. Autocorrelation required 9 days and 13 hours to analyze just 1 week of data, while FAST took 48 minutes—both orders of magnitude slower than the neural approach [s:016][s:028].

## 3. What Solution Worked
ConvNetQuake casts earthquake detection as a supervised classification problem: a deep convolutional neural network takes a 10-second, three-channel raw waveform window (1000 samples × 3 channels at 100 Hz) and predicts either "seismic noise" or one of six geographic clusters [s:008][s:013][s:034]. The architecture uses eight convolutional layers with 32 filters each, stride-2 downsampling, and kernel size 3, followed by a fully connected layer outputting class scores via softmax [s:034][s:035][s:037][s:038]. Training uses 702,748 windows (2709 event windows and 700,039 noise windows) with L2-regularized cross-entropy loss (λ = 10⁻³) and batched stochastic gradient descent with balanced batches of 64 noise and 64 event windows [s:011][s:040][s:041][s:042]. The network learns a compact representation through nonlinear local filters optimized during training, eliminating the need for template storage and enabling generalization to unseen, nonrepeating earthquake waveforms [s:005][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Data preparation:** Continuous three-channel waveform data from stations GS.OK027 and GS.OK029 is divided into monthly streams, normalized by subtracting the mean and dividing by peak amplitude per channel, then cut into 10-second windows labeled as earthquake (from OGS catalog) or noise [s:009][s:010][s:011].
2. **Class structure:** Earthquakes are partitioned into six geographic clusters via K-means on epicenter locations, yielding seven classes (0 = noise, 1–6 = geographic areas), turning detection and location into a single classification task [s:008].
3. **Convolutional feature extraction:** Eight strided convolutional layers (stride 2, kernel 3, 32 channels) progressively downsample the input by a factor of 2 per layer, with deeper layers developing exponentially increasing receptive fields that capture low-frequency features like P-waves, S-waves, and seismic coda [s:034][s:035][s:036].
4. **Parameter efficiency through weight sharing:** A connection between layers Z1 (500×32) and Z2 (250×32) requires only 3072 parameters with convolution versus 128,000,000 with full connectivity—a four-orders-of-magnitude reduction that prevents overfitting on scarce labeled data [s:039].
5. **Classification head:** After flattening Z8 into a 128-feature vector, a fully connected layer computes class scores, and softmax converts them to a normalized probability distribution interpretable as a posterior over classes [s:037][s:038].
6. **Training optimization:** L2-regularized cross-entropy loss with λ = 10⁻³ is minimized via batched SGD (batch size 128, balanced 64 noise + 64 event windows), cycling until loss improvement stops [s:040][s:041][s:042].
7. **Generalization mechanism:** Because the network learns nonlinear local filters rather than storing templates, it recognizes earthquake signals dissimilar to training examples—demonstrated by detecting template T2 events that template matching completely missed, even at low SNR [s:005][s:020][s:022].

## 5. Concrete Walkthrough / Core Equation
Let us verify the parameter count advantage of strided convolution versus full connectivity between two layers, as stated in the paper. Consider layer Z1 with shape (500, 32) and layer Z2 with shape (250, 32), connected by a convolutional kernel of size 3 [s:039]. The convolutional parameter count is kernel_size × in_channels × out_channels = 3 × 32 × 32 = 3072, while a fully connected connection would require 500 × 32 × 250 × 32 = 128,000,000 parameters [s:039]. We verify this exact arithmetic identity below. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Layer dimensions from the paper [s:039]
# Z1: 500 time-steps x 32 channels, Z2: 250 time-steps x 32 channels
# Kernel size = 3, stride = 2

in_channels = 32
out_channels = 32
kernel_size = 3

# Convolutional parameter count: kernel_size * in_channels * out_channels
conv_params = kernel_size * in_channels * out_channels
assert conv_params == 3072, f"Expected 3072, got {conv_params}"

# Fully connected parameter count: t1 * in_channels * t2 * out_channels
t1, t2 = 500, 32 * 250 * 32  # intermediate product for clarity
fc_params = t1 * in_channels * 250 * out_channels
assert fc_params == 128_000_000, f"Expected 128000000, got {fc_params}"

# Verify the four-orders-of-magnitude ratio stated in the paper
ratio = fc_params / conv_params
assert ratio > 10_000, "Should be at least four orders of magnitude"

# Verify strided conv output length using ceiling formula:
# ceil((500 - 3) / 2) + 1 = ceil(248.5) + 1 = 249 + 1 = 250
output_len = -(-(500 - kernel_size) // 2) + 1  # ceiling division
assert output_len == 250, f"Expected 250, got {output_len}"

print("All assertions passed: convolutional parameter efficiency confirmed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
On the test set (July 2014), ConvNetQuake achieved 100% recall (detected all 209 cataloged events), 94.8% precision (116 false positives out of 2111 true positives), and 74.5% location accuracy across six geographic clusters—compared to a 16.7% chance baseline [s:014][s:015]. When applied to 1 month of continuous data, it detected 4225 additional events beyond the OGS catalog, with autocorrelation confirming 3949 as genuine [s:023]. Runtime for 1 week of data was 1 minute and 1 second—approximately 13,500 times faster than autocorrelation and 48 times faster than FAST—with constant 500 kB memory usage versus FAST's growing ~1 GB database [s:016][s:028][s:030]. The method generalizes to nonrepeating events: on synthetic tests with an unseen template T2, ConvNetQuake detected events at SNR ≥ 7 dB where template matching failed entirely [s:020][s:021]. However, the approach is limited by training data requirements—location accuracy drops to 22.5% with 50 clusters (only ~40 training samples per class), making it ill-suited for areas of low seismicity or recent instrumentation [s:016][s:031]. The method excels in well-instrumented, high-seismicity regions like Oklahoma, geothermal systems, and subduction zones [s:032].
