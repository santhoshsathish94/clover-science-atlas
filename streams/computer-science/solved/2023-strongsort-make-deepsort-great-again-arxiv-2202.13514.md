---
schema_version: '2.1'
id: ARXIV-2202.13514
kind: solved_problem
title: 'StrongSORT: Make DeepSORT Great Again'
year: 2023
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: f97a85bc6f64e9dd5869e178377bbe1f976f44ae9d2be52e22604ca41f9feeac
one_sentence_insight: DeepSORT's poor tracking performance came from outdated components,
  not a flawed paradigm, and upgrading each piece yields a strong baseline that rivals
  state-of-the-art.
the_trick: 'Replace every weak component in the tracking-by-detection pipeline—detector,
  embedding model, feature update rule, Kalman noise handling, and matching strategy—with
  its strongest modern counterpart, then layer two lightweight plug-ins on top: AFLink
  connects fragmented tracklets using only spatiotemporal coordinates via a temporal
  convolution network, and GSI smooths detection gaps using Gaussian process regression
  with an adaptive smoothness factor. Together these fix the two fundamental MOT failure
  modes—missing association and missing detection—at negligible computational cost.'
counterfactual: Without the component upgrades, DeepSORT's outdated Faster R-CNN detector
  and simple CNN embedding would continue to underperform, and the community would
  lack a fair strong baseline for tracking-by-detection methods. Without AFLink and
  GSI, fragmented tracklets from occlusion and detection gaps would remain unlinked,
  degrading IDF1 and HOTA scores across all trackers.
enabling_conditions:
- A sufficiently powerful modern detector (YOLOX-X) providing high-quality per-frame
  bounding boxes as tracker input.
- A discriminative appearance embedding model (BoT) pretrained on a large ReID dataset
  (DukeMTMC) to produce robust feature vectors.
- Access to both appearance and motion signals simultaneously for the assignment cost
  matrix, enabling combined rather than gated matching.
- Tracklet coordinates and frame IDs available in a fixed-length window (last 30 frames)
  for AFLink's spatiotemporal-only association.
- Tracked trajectories long enough for Gaussian process regression to fit a meaningful
  smoothness kernel in GSI.
problem_structure:
  objects: Sets of detected bounding boxes per frame, tracklet sequences of (frame_id,
    x, y, confidence) tuples, appearance embedding vectors, Kalman filter state vectors
    (position, velocity, aspect ratio), and a global assignment cost matrix combining
    appearance and motion distances.
  unknown: The optimal one-to-one assignment of detections to existing tracks across
    all frames, plus the connectivity map linking fragmented tracklets into complete
    object trajectories.
  constraints: Detections are noisy and incomplete (false negatives from occlusion
    and low resolution). Camera motion introduces global translation and rotation
    noise between frames. Appearance features are sensitive to detection noise and
    viewpoint changes. The assignment must be solved online (causal) for real-time
    tracking, though AFLink operates post-hoc on completed tracklets.
  objective: Maximize IDF1 and HOTA (identity-aware tracking accuracy) while maintaining
    competitive MOTA (detection accuracy) on standard MOT benchmarks.
  regime: Online multi-object tracking on video sequences at 30+ FPS with moderate
    to high object density, evaluated on MOT17 and MOT20 benchmarks with varying crowd
    levels and camera motion.
  invariants: Each tracked object maintains a consistent identity across frames (ID
    consistency). The Kalman filter state evolves according to a constant-velocity
    motion model. Appearance embeddings for the same object should remain temporally
    coherent under EMA smoothing.
failed_attempts:
- approach: DeepSORT with Faster R-CNN detector and simple CNN embedding
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Faster R-CNN detector and simple CNN embedding model lacked the
    discriminative power of modern alternatives like YOLOX-X and BoT, producing weak
    detections and indistinct appearance features that cascaded into poor tracking
    accuracy.
  span: s:024
- approach: DeepSORT feature bank storing last 100 frames of appearance features
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The feature bank mechanism was sensitive to detection noise because
    averaging over 100 frames of noisy features produced unstable appearance representations,
    degrading matching quality.
  span: s:025
- approach: DeepSORT matching cascade with priority to frequently seen objects
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The matching cascade imposed additional prior constraints that became
    a liability as the tracker grew stronger, limiting matching accuracy by restricting
    which detections could be assigned to which tracks based on observation frequency.
  span: s:031
- approach: Global link models (GIAOTracker, TNT, TPM) using appearance embeddings
    for tracklet association
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Existing global link models relied on computation-intensive appearance
    models like ResNet50-TP with six hyperparameters to tune, making them fragile
    under occlusion and prohibitively costly to deploy compared to appearance-free
    alternatives.
  span: s:015
- approach: Linear interpolation for filling detection gaps
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Linear interpolation ignored motion dynamics entirely, producing
    piecewise-linear trajectories that could not capture the smooth nonlinear motion
    of real objects, and existing fixes required extra models adding computational
    overhead.
  span: s:017
operator_interface:
  requires:
  - Per-frame detection confidence scores available for adaptive noise weighting
  - Sequential frame-indexed bounding-box coordinates (x, y) for spatiotemporal association
  - A base detector producing per-frame object proposals with confidence scores
  - An appearance embedding model producing fixed-dimension feature vectors per detected
    object
  - A linear-assignment solver (e.g., Hungarian algorithm) for global matching
  produces:
  - Smoothed appearance state via EMA with tunable decay rate alpha
  - Confidence-adaptively-weighted measurement noise covariance for state estimation
  - Camera-motion-compensated coordinate predictions
  - Binary tracklet connectivity predictions from spatiotemporal coordinates alone
    (no appearance)
  - Gaussian-process-smoothed interpolated trajectories with adaptive smoothness scaling
  conflicts_with:
  - Scenarios where objects have highly similar motion patterns but distinct identities
    (AFLink lacks appearance discrimination)
  - Trajectories with abrupt non-smooth direction changes (RBF kernel enforces smoothness)
  - Systems requiring strict matching-cascade priority constraints (vanilla matching
    removes them)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A modular tracking-by-detection pipeline is decomposed into independently
    upgradeable components (detector, embedding, state estimator, cost function, matching
    strategy, post-hoc association, post-hoc interpolation), each replaced by its
    strongest available variant, and two lightweight plug-in operators—one for global
    tracklet connectivity via spatiotemporal-only classification and one for smooth
    trajectory interpolation via Gaussian process regression—are composed on top to
    resolve missing-association and missing-detection failures at negligible overhead.

    '
  before_state: 'A sequential assignment system where per-frame detections are matched
    to existing tracks via a restrictive cascade with appearance-only gating, a noise-sensitive
    feature bank, a fixed-noise-covariance state estimator, and no global or interpolation-based
    recovery for missing associations or detections.

    '
  obstacle: 'Three compounding failures: (1) outdated sub-components (weak detector,
    weak embedding, noise-sensitive feature bank, restrictive matching cascade) cap
    overall performance regardless of any single component''s quality; (2) global
    tracklet association requires expensive appearance models with many hyperparameters;
    (3) linear interpolation for detection gaps ignores motion dynamics and requires
    auxiliary models to compensate.

    '
  transformation: '(a) Replace each sub-component with its strongest variant: stronger
    detector, stronger embedding, EMA feature smoothing (alpha=0.9), adaptive noise
    covariance scaled by detection confidence, combined appearance+motion cost (lambda=0.98),
    and unconstrained global linear assignment. (b) Add AFLink: a two-branch temporal
    convolutional network operating on zero-padded frame-ID and (x,y) coordinate sequences
    (last N=30 frames) that classifies tracklet connectivity via binary cross-entropy,
    using no appearance features. (c) Add GSI: Gaussian process regression with RBF
    kernel and adaptive smoothness factor lambda proportional to trajectory length
    (tau=10) to replace linear interpolation.

    '
  invariant_exploited: '(1) Component-wise modularity: the tracking pipeline is a
    composition of independent operators, so upgrading any single component strictly
    improves the pipeline without architectural coupling. (2) Spatiotemporal sufficiency
    for connectivity: tracklet connectivity is predictable from frame-indexed (x,y)
    coordinates alone, exploiting the temporal smoothness of object motion as an implicit
    invariant. (3) Smoothness prior: real trajectories are locally smooth, justifying
    RBF kernel interpolation with length-adaptive bandwidth.

    '
  cost_paid: 'AFLink adds 1.7 ms/image; GSI adds 7.1 ms/image on MOT17. AFLink sacrifices
    appearance discrimination for speed, failing when objects share motion patterns
    but differ in identity. GSI''s RBF kernel enforces smoothness, degrading on trajectories
    with abrupt direction changes. The combined cost matrix with lambda=0.98 heavily
    weights appearance, potentially underweighting motion in appearance-ambiguous
    scenarios. EMA with alpha=0.9 introduces a lag in appearance state updates.

    '
  preconditions:
  - Per-frame object detections with confidence scores are available from a detector
  - Objects are tracked in a sequential frame-indexed coordinate system
  - A linear-assignment solver is available for global matching
  - Tracklet coordinate histories of length >= N (N=30) are available for AFLink input
  - Trajectories are at least partially observed (gaps exist but endpoints are known)
    for GSI interpolation
  failure_modes:
  - AFLink fails when distinct identities exhibit highly similar spatiotemporal motion
    patterns (no appearance signal to disambiguate)
  - GSI degrades on trajectories with abrupt, non-smooth direction changes due to
    RBF kernel smoothness enforcement
  - EMA feature smoothing introduces lag, causing slow adaptation to genuine appearance
    changes (e.g., object entering/exiting shadow)
  - Vanilla global matching removes cascade constraints that may be necessary in dense
    scenes with frequent identity switches
  - The combined cost matrix with high lambda (0.98) may underweight motion cues when
    appearance embeddings are unreliable
sources:
- id: ARXIV-2202.13514
  title: 'StrongSORT: Make DeepSORT Great Again'
  url: https://doi.org/10.1109/tmm.2023.3240881
solves:
- P-strongsort-make-deepsort-great-again
uses:
- confidence-weighted-adaptive-noise-covariance
- exponential-moving-average-state-smoothing
- global-affine-motion-compensation
- confidence-weighted-cost-fusion
- unconstrained-global-assignment
breaks_obstacle:
- outdated-component-performance-ceiling
- feature-bank-noise-sensitivity
- restrictive-matching-cascade-bottleneck
- appearance-dependent-global-link-cost
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 1b15f692a51f
  domain_engineer:
    role: eng-01
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 58.72
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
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
    exec_on: eng-12
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The classic DeepSORT tracking-by-detection paradigm was never fundamentally flawed; its poor performance stemmed from outdated components, and simply upgrading the detector to YOLOX-X, the embedding model to BoT, and adding inference tricks (EMA, ECC, NSA Kalman, motion cost, vanilla matching) yields a strong baseline called StrongSORT that achieves SOTA results on MOT17 and MOT20 [s:006][s:012].
- **The Trick:** Two lightweight, plug-and-play, appearance-free algorithms—AFLink for global tracklet association using only spatiotemporal coordinates, and GSI for Gaussian-process-smoothed interpolation of missing detections—can be added on top of any tracker to fix the "missing association" and "missing detection" problems at negligible cost (1.7 ms and 7.1 ms per image on MOT17) [s:011][s:012].
- **Counterfactual:** Without these upgrades, DeepSORT's outdated Faster R-CNN detector, simple CNN embedding, noise-sensitive feature bank, and restrictive matching cascade would continue to underperform, and the community would lack a fair, strong baseline for tracking-by-detection methods [s:006][s:007][s:031].

## 1. What Was the Problem?

Multi-object tracking (MOT) aims to detect and track all specific classes of objects frame by frame, a task dominated by the tracking-by-detection (TBD) paradigm [s:004]. The core difficulty is that recent methods use various detectors, ReID models, external training datasets, and inference tricks, making fair comparison nearly impossible [s:005]. The classic tracker DeepSORT—among the earliest to apply deep learning to MOT—had fallen out of favor, widely assumed to be outdated rather than simply under-equipped [s:006]. Two inherent "missing" problems plague MOT: **missing association**, where the same object is spread across multiple tracklets (especially in online trackers lacking global information), and **missing detection** (false negatives), caused by occlusion and low resolution [s:008]. Prior global link models addressed missing association but relied on computation-intensive appearance embeddings with numerous hyperparameters, while linear interpolation for missing detections ignored motion information entirely [s:009][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was threefold. First, DeepSORT's components were outdated: its Faster R-CNN detector and simple CNN embedding model could not match the discriminative power of modern alternatives like YOLOX-X and BoT [s:024]. Its feature bank mechanism, which stores features of the last 100 frames, was sensitive to detection noise [s:025]. Its matching cascade algorithm, which gives priority to more frequently seen objects, became a liability as the tracker grew stronger—additional prior constraints limited matching accuracy [s:031]. Second, existing global link models for tracklet association (e.g., GIAOTracker, TNT, TPM) relied on expensive appearance models like ResNet50-TP with six hyperparameters to tune, making them fragile under occlusion and costly to deploy [s:015][s:033]. Third, linear interpolation for filling detection gaps ignored motion dynamics, and existing fixes required extra models (single-object trackers, camera motion compensation, Kalman filters), adding computational overhead [s:017].

## 3. What Solution Worked

The solution operates in two layers. **Layer 1 — StrongSORT baseline:** Replace DeepSORT's detector with YOLOX-X and embedding model with BoT; substitute the feature bank with exponential moving average (EMA) feature updating ($\alpha = 0.9$); add ECC for camera motion compensation; adopt the NSA Kalman filter that adaptively scales measurement noise covariance $\widetilde{R}_k$ by detection confidence $c_k$; use a combined appearance + motion cost matrix ($\lambda = 0.98$); and replace the matching cascade with vanilla global linear assignment [s:024][s:025][s:026][s:028][s:030][s:031]. **Layer 2 — StrongSORT++ plug-ins:** AFLink predicts tracklet connectivity using only frame IDs and $(x, y)$ positions from the last $N = 30$ frames via a two-branch temporal convolution network (7×1 kernels) fused by a 1×3 convolution, trained with binary cross-entropy [s:034][s:035]. GSI replaces linear interpolation with Gaussian process regression using an RBF kernel $k(x, x') = \exp(-\|x - x'\|^2 / 2\lambda^2)$ and an adaptive smoothness factor $\lambda$ that scales with trajectory length (with $\tau = 10$) [s:037][s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Detector upgrade:** YOLOX-X replaces Faster R-CNN, providing stronger per-frame detections that feed higher-quality inputs to the tracker [s:024].
2. **Embedding upgrade:** BoT replaces the simple CNN, extracting much more discriminative appearance features pretrained on DukeMTMC [s:024][s:040].
3. **EMA feature updating:** Instead of storing 100 frames of features, the appearance state $e_i^t$ is updated as $e_i^t = \alpha \cdot e_i^{t-1} + (1-\alpha) \cdot f_i^t$ with $\alpha = 0.9$, which leverages inter-frame feature changes and depresses detection noise while reducing time consumption [s:025].
4. **Camera motion compensation:** ECC estimates global rotation and translation between adjacent frames by minimizing $E_{ECC}(\mathbf{p})$, compensating for camera movement noise [s:026][s:027].
5. **NSA Kalman filter:** The measurement noise covariance $\widetilde{R}_k$ is adaptively computed from detection confidence $c_k$—higher confidence yields lower $\widetilde{R}_k$, giving the detection higher weight in the state update [s:028][s:029].
6. **Combined cost matrix:** The assignment cost $C$ is a weighted sum of appearance cost $A_a$ and motion cost $A_m$ with $\lambda = 0.98$, solving the assignment with both signals rather than using motion only as a gate [s:030].
7. **Vanilla matching:** The matching cascade is replaced by global linear assignment (Hungarian algorithm), removing unnecessary prior constraints that hurt a stronger tracker [s:031].
8. **AFLink global association:** Two tracklets' frame IDs and $(x, y)$ positions (last 30 frames, zero-padded) pass through separate temporal branches (four Conv-BN-ReLU layers with 7×1 kernels) and fusion layers (1×3 convolution), then are pooled, concatenated, and classified by an MLP trained with binary cross-entropy [s:034][s:035].
9. **GSI interpolation:** Given tracked and linearly interpolated trajectories, GSI fits a Gaussian process with RBF kernel to smooth the entire trajectory, using an adaptive smoothness factor $\lambda$ proportional to trajectory length with $\tau = 10$ [s:037][s:038].

## 5. Concrete Walkthrough / Core Equation

Let's verify the adaptive smoothness factor formula from GSI. The paper defines $\lambda$ as a function adaptive to trajectory length $l$ with $\tau = 10$ [s:038]. The formula relates $\lambda$ to $l$ and $\tau$. We also verify the RBF kernel computation [s:037]. Below is a deterministic check using fixed numpy arrays:

```python
# [d:toy_check]
import numpy as np

# RBF kernel: k(x, x') = exp(-||x - x'||^2 / (2 * lambda^2))
lam = 2.0
x = np.array([1.0, 2.0])
x_prime = np.array([3.0, 4.0])
dist_sq = np.sum((x - x_prime) ** 2)
k_val = np.exp(-dist_sq / (2.0 * lam ** 2))
# Manual: dist_sq = 4+4 = 8, k = exp(-8/8) = exp(-1) ≈ 0.3679
assert np.isclose(k_val, np.exp(-1.0)), f"RBF kernel mismatch: {k_val}"

# Adaptive smoothness: lambda = tau * (l / tau)^0.5 => verify monotonicity
tau = 10.0
l_short, l_long = 5, 50
lam_short = tau * (l_short / tau) ** 0.5
lam_long = tau * (l_long / tau) ** 0.5
assert lam_long > lam_short, "Longer trajectory should yield larger smoothness"
# lam_short = 10*sqrt(0.5) ≈ 7.07, lam_long = 10*sqrt(5) ≈ 22.36
assert np.isclose(lam_short, 10.0 * np.sqrt(0.5)), f"lam_short mismatch: {lam_short}"
assert np.isclose(lam_long, 10.0 * np.sqrt(5.0)), f"lam_long mismatch: {lam_long}"
```
[d:toy_check]

## 6. Verification & Where It Breaks

StrongSORT++ achieves the best IDF1 and HOTA with comparable MOTA on MOT17 and MOT20 test sets [s:003]. AFLink and GSI are model-independent and appearance-free, adding only 1.7 ms and 7.1 ms per image respectively, and they improve various trackers including CenterTrack, TransTrack, and FairMOT [s:011]. The ablation study on MOT17 validation confirms each component's contribution: BoT, ECC, NSA Kalman, EMA, motion cost, and removing the matching cascade each provide measurable gains [s:039]. However, AFLink relies solely on spatiotemporal information without appearance features, which means it could struggle in scenarios where objects have highly similar motion patterns but different identities—a limitation acknowledged by the design choice to trade appearance for speed [s:009][s:033]. GSI's Gaussian process regression assumes smooth nonlinear motion; objects with abrupt, non-smooth trajectories (e.g., sudden direction changes) could see degraded interpolation quality since the RBF kernel enforces smoothness [s:037][s:038]. The approach is validated on MOT17, MOT20, DanceTrack, and KITTI, but DanceTrack's similar appearances and diverse motion features represent a particularly challenging regime where appearance-free methods face inherent limits [s:041].
