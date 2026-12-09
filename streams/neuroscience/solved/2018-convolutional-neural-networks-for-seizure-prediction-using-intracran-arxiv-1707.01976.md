---
schema_version: '2.1'
id: ARXIV-1707.01976
kind: solved_problem
title: Convolutional neural networks for seizure prediction using intracranial and
  scalp electroencephalogram
year: 2018
streams:
- neuroscience
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 81b71705a30216890eb09c12a5b009fcbd93ea063790c869b6359a8223735105
one_sentence_insight: A standard 2-D CNN fed with STFT spectrograms of raw EEG automatically
  learns discriminative seizure-prediction features, eliminating per-patient handcrafted
  feature engineering.
the_trick: Converting 30-second EEG windows into 2-D STFT matrices (time × frequency)
  lets convolutional filters simultaneously capture joint time-frequency dynamics
  across channels, so the network learns its own features instead of relying on expert-crafted
  ones. A k-of-n post-processing rule (k=8, n=10) then suppresses isolated false alarms
  by requiring sustained positive predictions before raising an alert.
counterfactual: Without the STFT-to-image conversion and automatic feature extraction,
  the system would require per-patient optimization of 44+ features and 91 classifiers,
  making it infeasible to generalize across patients or datasets. Each new patient
  would demand a bespoke feature-engineering pipeline with no guarantee the optimal
  combination transfers.
enabling_conditions:
- STFT spectrogram representation converts raw EEG into a 2-D image-like matrix suitable
  for standard CNN convolutional filters
- Multi-channel 3-D convolution kernels (n × 5 × 5) capture spatial channel relationships
  alongside temporal-frequency dynamics
- Subject-specific sliding-window step S balances interictal-to-preictal class ratios
  up to 15.9:1 during training
- k-of-n post-processing rule (k=8, n=10) suppresses isolated false alarms without
  complex Kalman filtering
- Leave-one-out cross-validation protocol enables honest per-patient evaluation without
  data leakage
problem_structure:
  objects: Multichannel EEG time-series (intracranial or scalp), segmented into 30-second
    windows and represented as 2-D STFT spectrograms with time and frequency axes.
  unknown: A binary map from each EEG window to preictal or interictal state, plus
    a derived alarm signal indicating imminent seizure onset within a 30-minute prediction
    horizon.
  constraints: Severe class imbalance (interictal-to-preictal ratio up to 15.9:1);
    power line noise at 50 or 60 Hz must be excluded; scalp EEG contains substantially
    more noise than intracranial EEG; maximum recording duration per patient is approximately
    3 days.
  objective: Maximize seizure sensitivity while minimizing false prediction rate per
    hour, using a single uniform pipeline across all patients and EEG modalities without
    per-patient tuning.
  regime: Small-sample, per-patient regime with typically fewer than 10 seizures per
    patient, evaluated via leave-one-out cross-validation across heterogeneous datasets
    (Freiburg iEEG, CHB-MIT sEEG, Kaggle iEEG).
  invariants: The same CNN architecture, preprocessing pipeline, and hyperparameters
    are applied uniformly across all patients and datasets; only the sliding-window
    step S is adjusted per subject for class balancing.
failed_attempts:
- approach: Handcrafted spectral power features with SVM classifiers optimized per
    patient
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Each patient required careful optimization of feature sets, classifiers,
    and hyperparameters; one method used 44 features and 91 cost-sensitive linear
    SVM classifiers to search for optimal combinations per patient, making the approach
    impractical for generalization to new patients.
  span: s:007
- approach: Multi-method feature extraction combining 6 different feature extraction
    methods and 3 machine learning algorithms
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Methods claiming 100% sensitivity relied on 6 different feature extraction
    methods and 3 machine learning algorithms, creating an explosion of hyperparameter
    combinations that could not be reliably tuned for new patients arriving unpredictably
    in clinical settings.
  span: s:007
- approach: Wavelet energy and fuzzy rule-based feature engineering with per-patient
    optimization
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Different patients required different features, different classifiers,
    and different hyperparameters, meaning no single feature engineering pipeline
    could generalize; the optimal feature combination for one patient provided no
    guarantee of working for another or even for future data from the same patient.
  span: s:007
- approach: Multi-resolution N-gram and correlation dimension features with SVM
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Handcrafted features such as correlation dimension, Lyapunov exponents,
    and multi-resolution N-grams captured only narrow aspects of the EEG signal, and
    achieving good sensitivity and low false prediction rate required careful per-patient
    tuning that could not transfer across patients or datasets.
  span: s:003
operator_interface:
  requires:
  - Raw sequential signal convertible to a 2-D time-frequency matrix via a sliding-window
    spectral transform
  - Labeled temporal segments with known class boundaries (pre-event vs. baseline)
  - Class-imbalance ratio quantifiable to set per-instance oversampling step size
  produces:
  - Per-window binary classification with automatically learned hierarchical spatiotemporal
    features
  - Post-processed alarm stream with suppressed isolated false positives via k-of-n
    temporal consensus
  conflicts_with:
  - Regimes where the discriminative signal is non-stationary over the recording duration
    (requires recalibration)
  - Tasks requiring per-instance feature interpretability or explicit feature attribution
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: learned_representation_replacement
  abstract_form: 'A sliding-window spectral transform maps a 1-D sequential signal
    into a 2-D time-frequency matrix, enabling a hierarchical convolutional network
    to automatically learn discriminative features that replace per-instance handcrafted
    feature engineering, followed by a k-of-n temporal consensus rule that suppresses
    isolated false positives.

    '
  before_state: 'A 1-D sequential signal with a binary classification task where the
    optimal feature extraction pipeline is instance-dependent, requiring per-instance
    optimization of feature sets and classifier hyperparameters to achieve acceptable
    sensitivity and false-positive rates.

    '
  obstacle: 'No single handcrafted feature engineering pipeline generalizes across
    instances; each instance demands different features, different classifiers, and
    different hyperparameters, making a unified automated pipeline infeasible.

    '
  transformation: '(1) Apply a sliding-window spectral transform to convert each fixed-length
    1-D signal segment into a 2-D time-frequency matrix (dimension-preserving in information
    content, changing the representational geometry). (2) Feed the 2-D matrices into
    a multi-block convolutional network with batch normalization, ReLU activations,
    max pooling, and dropout to learn hierarchical features automatically. (3) Apply
    a k-of-n majority-vote temporal consensus rule over consecutive per-window predictions
    to suppress isolated false alarms while preserving sustained true detections.

    '
  invariant_exploited: 'Local stationarity of the signal within short windows: joint
    time-frequency patterns that discriminate the target class are captured by local
    convolutional filters, and the temporal persistence of true events (vs. sporadic
    noise) allows a k-of-n consensus threshold to separate sustained signals from
    isolated false positives.

    '
  cost_paid: 'Spectral leakage and time-frequency resolution trade-off inherent to
    the sliding-window spectral transform; computational cost of training a multi-block
    convolutional network; latency of n consecutive windows before the k-of-n rule
    can raise an alarm; sensitivity loss from requiring k-of-n consensus rather than
    single-window detection.

    '
  preconditions:
  - Signal segments of fixed length can be converted to 2-D time-frequency matrices
    via a sliding-window spectral transform
  - The discriminative pre-event state persists over multiple consecutive windows
    (not sub-window transients)
  - Class imbalance ratio is quantifiable to set per-instance oversampling parameters
  - Power-line or artifact frequency bands are known and can be excluded from the
    spectral representation
  failure_modes:
  - Discriminative signal characteristics drift over the recording duration, requiring
    recalibration of the learned features
  - Pre-event state is too brief (fewer than k consecutive windows) for the k-of-n
    consensus to trigger, causing missed detections
  - Recording duration is too short to capture periodic or circadian patterns that
    could improve prediction
  - Spectral transform parameters (window size, frequency resolution) are poorly matched
    to the signal's characteristic timescales
sources:
- id: ARXIV-1707.01976
  title: Convolutional neural networks for seizure prediction using intracranial and
    scalp electroencephalogram
  url: https://doi.org/10.1016/j.neunet.2018.04.018
solves:
- P-convolutional-neural-networks-for-seizure-prediction-usi
uses:
- stft-spectrogram-representation
- convolutional-hierarchical-feature-extraction
- majority-vote-temporal-consensus
breaks_obstacle:
- per-instance-handcrafted-feature-engineering
- class-imbalance-in-temporal-signal-classification
depends_on: []
combines_with:
- ARXIV-1411.4038
provenance:
  memory_snapshot_sha: 041e0fa68a99
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 62.17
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A standard 2-D convolutional neural network fed with Short-Time Fourier Transform (STFT) spectrograms of raw EEG can automatically extract discriminative features for seizure prediction, eliminating the need for patient-specific handcrafted feature engineering [s:002][s:008].
- **The Trick:** Converting 30-second EEG windows into 2-D STFT matrices (time × frequency) allows convolutional filters to simultaneously capture joint time-frequency dynamics, while a $k$-of-$n$ post-processing rule ($k=8$, $n=10$) suppresses isolated false alarms without complex Kalman filtering [s:012][s:018].
- **Counterfactual:** Without the STFT-to-image conversion and automatic feature extraction, the system would require per-patient optimization of 44+ features and 91 classifiers, making it infeasible to generalize across patients or datasets [s:007][s:008].

## 1. What Was the Problem?
Drug-resistant epilepsy patients need reliable seizure prediction systems that can issue warnings before seizures, enabling them to take precautions or receive neural stimulation [s:002]. The core challenge is that existing methods achieved high sensitivity and low false prediction rates only by heavily handcrafting feature extraction tailored to each individual patient and dataset [s:002][s:007]. For example, one approach used 44 features and 91 cost-sensitive linear SVM classifiers to search for optimal feature combinations per patient, achieving 100% sensitivity and less than 0.05/h false prediction rate [s:007]. However, these approaches cannot guarantee that the optimal combination will work for a new patient or even with future data from the same patient [s:007]. The problem is therefore not just prediction accuracy but **generalizability**: finding a single method that works across intracranial EEG (iEEG), scalp EEG (sEEG), and multiple patients without per-patient tuning [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior seizure prediction methods relied on handcrafted feature extraction from EEG signals—spectral power, correlation dimension, Lyapunov exponents, wavelet energy, fuzzy rules, and multi-resolution N-grams [s:003][s:004][s:005][s:006]. Each feature set required careful per-patient optimization to achieve good sensitivity and low false prediction rate [s:007]. For instance, one method achieved 98.3% sensitivity and 0.29/h FPR on the Freiburg dataset using SVM with nine frequency bands, but another method achieving 90.95% sensitivity and 0.06/h FPR required optimizing feature sets per patient [s:004][s:005]. The bottleneck was that **no single feature engineering pipeline generalized**: different patients required different features, different classifiers, and different hyperparameters [s:007]. Methods claiming 100% sensitivity used 6 different feature extraction methods and 3 machine learning algorithms, making them impractical for clinical deployment where new patients arrive unpredictably [s:007]. The field needed an approach that could automatically learn discriminative features from raw EEG without expert-crafted pipelines [s:008].

## 3. What Solution Worked
The authors applied a convolutional neural network (CNN) directly to STFT-transformed EEG windows, requiring only power line noise removal as preprocessing [s:008][s:012]. The CNN architecture uses three convolution blocks—each with batch normalization, a convolution layer with ReLU activation, and max pooling—followed by two fully-connected layers with sigmoid activation and dropout at rate 0.5 [s:016]. The first convolution block uses sixteen 3-dimensional kernels of size $n \times 5 \times 5$ (where $n$ is the number of EEG channels) with stride $1 \times 2 \times 2$; the next two blocks use 32 and 64 kernels with $3 \times 3$ kernel size and stride $1 \times 1$ [s:016][s:017]. To handle class imbalance (interictal-to-preictal ratio up to 15.9:1), extra preictal samples are generated by sliding a 30-second window at step $S$ chosen per subject to balance classes [s:014]. A $k$-of-$n$ analysis ($k=8$, $n=10$) post-processes predictions to suppress isolated false alarms [s:018]. This single pipeline was applied uniformly across Freiburg iEEG (13 patients), CHB-MIT sEEG (13 patients), and Kaggle iEEG datasets [s:008][s:009][s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **STFT preprocessing:** Raw 30-second EEG windows are converted to 2-D STFT matrices with frequency and time axes, removing power line noise at 50 Hz (Freiburg) or 60 Hz (CHB-MIT) by excluding specific frequency bands [s:012].
2. **CNN feature extraction:** Three convolution blocks automatically learn spatiotemporal features from the STFT spectrograms—first block captures local patterns with $n \times 5 \times 5$ kernels, subsequent blocks build hierarchical representations with $3 \times 3$ kernels [s:016][s:017].
3. **Class balancing:** During training, overlapping windows are slid across preictal signals at subject-specific step $S$ to match interictal sample counts, addressing imbalance ratios up to 15.9:1 [s:014].
4. **Leave-one-out cross-validation:** For each patient with $N$ seizures, $(N-1)$ are used for training and 1 for validation, repeated $N$ times; interictal segments are split into $N$ parts correspondingly [s:020].
5. **Post-processing:** A $k$-of-$n$ rule requires at least $k=8$ positive predictions out of $n=10$ consecutive 30-second windows before raising an alarm, reducing isolated false positives [s:018].
6. **Evaluation:** Sensitivity and FPR are computed with SOP = 30 min and SPH = 5 min; a correct prediction requires seizure onset after SPH and within SOP [s:019][s:020].

## 5. Concrete Walkthrough / Core Equation
Consider the $k$-of-$n$ post-processing rule that converts raw per-window CNN predictions into a final alarm decision [d:toy_check]. Suppose we have 10 consecutive 30-second prediction windows, and the CNN outputs a binary prediction for each: 1 means "preictal detected," 0 means "interictal." The alarm rises only if at least $k=8$ of $n=10$ predictions are positive [s:018]. Below is a deterministic verification that the $k$-of-$n$ rule correctly suppresses isolated false alarms while preserving sustained true alarms [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

def k_of_n_alarm(predictions, k=8, n=10):
    """Alarm rises if at least k of n consecutive predictions are positive."""
    assert len(predictions) >= n, "Need at least n predictions"
    alarms = []
    for i in range(len(predictions) - n + 1):
        window = predictions[i:i+n]
        alarms.append(1 if np.sum(window) >= k else 0)
    return alarms

# Case 1: Isolated false alarm (2 spurious positives among 10)
pred_false = np.array([0,0,1,0,0,0,0,0,0,0])
alarm_false = k_of_n_alarm(pred_false, k=8, n=10)
assert alarm_false[0] == 0, "Isolated false alarm should be suppressed"

# Case 2: Sustained true alarm (9 positives among 10)
pred_true = np.array([1,1,1,1,1,1,1,1,1,0])
alarm_true = k_of_n_alarm(pred_true, k=8, n=10)
assert alarm_true[0] == 1, "Sustained true alarm should pass"

# Case 3: Borderline (exactly 8 positives)
pred_border = np.array([1,1,1,1,1,1,1,1,0,0])
alarm_border = k_of_n_alarm(pred_border, k=8, n=10)
assert alarm_border[0] == 1, "Exactly k positives should trigger alarm"
```

This demonstrates that the $k$-of-$n$ rule with $k=8$, $n=10$ effectively filters out sporadic false positives while maintaining sensitivity to sustained preictal patterns [s:018][d:toy_check].

## 6. Verification & Where It Breaks
The method was validated on three datasets using leave-one-out cross-validation with SOP = 30 min and SPH = 5 min [s:020][s:021]. On the Freiburg iEEG dataset (13 patients), the approach achieved 81.4% sensitivity (48 out of 59 seizures predicted) with FPR of 0.06/h using only power line noise removal [s:021]. On the CHB-MIT sEEG dataset (13 patients), it achieved 81.2% sensitivity with higher FPR of 0.16/h, which is reasonable since scalp EEG is noisier than intracranial EEG [s:021]. On the Kaggle dataset, overall sensitivity was 75% with FPR of 0.21/h [s:021]. Statistical significance was tested against an unspecific random predictor: the method significantly outperformed random prediction for all Freiburg patients except Pat14, all CHB-MIT patients except Pat9, and 4 out of 5 canines plus Pat1 in the Kaggle dataset [s:028]. Compared to prior work achieving 98.3% sensitivity and 0.29/h FPR on Freiburg [s:004], this method yields lower sensitivity (89.8% in benchmark comparison) but better FPR (0.17/h), with the critical advantage of using the same feature engineering across all patients [s:024]. The method breaks down for patients whose seizure characteristics change over time, requiring recalibration [s:029], and cannot yet leverage time-of-day patterns due to limited recording duration (maximum 3 days per patient) [s:030].
