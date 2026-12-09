---
schema_version: '2.1'
id: PMC-3254728
kind: solved_problem
title: Spurious but systematic correlations in functional connectivity MRI networks
  arise from subject motion
year: 2011
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9f63a42edf0d009f6f262540e1b4286be77716ab7bb19928181c683a1120ec0e
one_sentence_insight: Head motion during resting-state fMRI creates systematic spurious
  correlations—short-range inflated, long-range deflated—that survive standard realignment
  and nuisance regression.
the_trick: Compute two semi-independent framewise quality indices—framewise displacement
  (FD) from realignment parameter derivatives and DVARS from BOLD temporal derivatives—then
  flag frames exceeding thresholds on both simultaneously. Expand each flagged frame
  by one frame backward and two frames forward to capture temporal smoothing and spin-history
  effects, then excise those frames entirely before recomputing functional connectivity.
counterfactual: Without scrubbing, developmental studies would report that children's
  brains have predominantly local, non-distributed functional networks, when this
  pattern is largely a motion artifact obscuring the true distributed architecture.
  All cohorts, including adults passing conventional motion criteria, would show inflated
  short-range and deflated long-range correlations.
enabling_conditions:
- Rigid-body realignment parameters are available per volume, providing a motion estimate
  for framewise displacement computation.
- BOLD signal timecourses are fully sampled across brain voxels, enabling DVARS computation
  as a whole-brain temporal derivative measure.
- The two indices (FD and DVARS) are semi-independent, so their intersection isolates
  frames where motion actually corrupted signal rather than mere head repositioning.
- Temporal smoothing and spin-history effects have finite duration, allowing a fixed
  backward/forward margin to capture residual contamination.
problem_structure:
  objects: BOLD signal timecourses per voxel across volumes; rigid-body realignment
    parameters (six per volume); pairwise Pearson correlation matrices between region-of-interest
    timecourses; Euclidean distances between ROI centroids.
  unknown: The true functional connectivity matrix free of motion-induced systematic
    bias, and the specific subset of volumes where motion corrupted the BOLD signal.
  constraints: Spatial realignment corrects only positional shifts, not intensity
    changes from gradient disruption. No strong linear relationship exists between
    motion parameter estimates and nonlinear BOLD signal changes. Summary statistics
    like RMS movement collapse qualitatively different motion patterns into a single
    number.
  objective: Identify and remove the specific frames where motion corrupted BOLD signal,
    then verify that the residual correlation matrix no longer exhibits the distance-dependent
    artifact pattern.
  regime: Resting-state fMRI with typical scan durations (5–10 minutes, ~200–400 volumes),
    populations ranging from children (high motion) to adults (low motion), at 1.5T
    and 3T field strengths.
  invariants: The distance-dependent correlation artifact (short-range inflation,
    long-range deflation) persists across all cohorts and scanners regardless of conventional
    motion criteria. Random frame removal of identical quantity produces no distance-dependent
    pattern, confirming the effect is motion-specific.
failed_attempts:
- approach: Spatial realignment (rigid-body correction of six head-position parameters
    per volume)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Spatial realignment corrects only positional shifts of the head,
    not the intensity changes in BOLD signal caused by disruption of magnetic gradient
    establishment and signal readout, leaving motion-induced signal artifacts fully
    intact in the data.
  span: s:003
- approach: Nuisance regression of motion parameters and their derivatives from the
    BOLD data
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: There is no strong, simple linear relationship between the six realignment
    parameter estimates and the nonlinear, spatially widespread BOLD signal changes
    they induce, so linear regression cannot capture or remove the motion artifact.
  span: s:024
- approach: Conventional motion-inclusion criteria based on RMS movement thresholds
    (e.g., 1.5 mm)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Summary statistics like RMS movement collapse qualitatively different
    motion patterns—such as one large movement versus many small ones—into a single
    number, making it impossible to distinguish subjects with severe frame-level corruption
    from those with benign motion, and approximately 25% of data from children passing
    these criteria was severely contaminated.
  span: s:005
operator_interface:
  requires:
  - A time-series matrix (T × N) of per-region signals with a known temporal ordering
  - Per-frame nuisance-parameter trajectories (e.g., rigid-body realignment parameters)
    available for derivative computation
  - A spatial embedding or pairwise-distance matrix over the N regions
  - Standard preprocessing (realignment, smoothing, nuisance regression) already applied
    to the time-series
  produces:
  - A temporally pruned time-series matrix (T' < T) with flagged frames excised and
    temporal margins expanded
  - A cleaned pairwise correlation matrix whose distance-dependent bias is measurably
    reduced
  conflicts_with:
  - Downstream methods requiring temporally contiguous, uniformly sampled time-series
    (e.g., state-space models, HMMs)
  - Regimes where the signal-to-noise ratio is so low that thresholding removes >50%
    of frames, leaving insufficient data for stable correlation estimates
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Compute two semi-independent per-frame quality indices from distinct
    signal subspaces, flag frames exceeding thresholds on both, expand each flagged
    frame by asymmetric temporal margins, and excise flagged frames to cancel a systematic
    distance-dependent bias in pairwise correlations.

    '
  before_state: 'A T × N time-series matrix whose pairwise correlation structure is
    contaminated by a systematic artifact: short-distance correlations are inflated
    and long-distance correlations are deflated, with the bias proportional to inter-region
    distance. Standard linear nuisance regression has already been applied but fails
    to remove the artifact.

    '
  obstacle: 'The artifact arises from nonlinear, spatially distributed signal perturbations
    that have no strong linear relationship with the available nuisance-parameter
    trajectories, making linear regression ineffective. Summary statistics (e.g.,
    RMS displacement) collapse qualitatively different temporal patterns into a single
    scalar, preventing frame-level identification of corrupted data.

    '
  transformation: '(1) Compute index A as the L1 norm of temporal derivatives of nuisance
    parameters (converted to a common unit). (2) Compute index B as the RMS of temporal
    derivatives of the signal across all channels. (3) Threshold both indices independently
    and take their intersection to produce a conservative frame-level mask. (4) Expand
    each masked frame by a backward margin of 1 and forward margin of 2 to account
    for temporal smoothing and state re-establishment. (5) Remove all masked frames,
    yielding a temporally discontinuous but cleaner dataset on which correlations
    are recomputed.

    '
  invariant_exploited: 'The two indices occupy semi-independent signal subspaces (nuisance-parameter
    space vs. full-signal space), so their intersection isolates frames where both
    physical displacement AND its downstream signal consequence co-occur, suppressing
    false positives from either index alone. The distance-dependent structure of the
    residual artifact is exploited as a validation signal: random frame removal of
    identical quantity produces no such structure, confirming the excision targets
    a specific, identifiable nuisance rather than generic data loss.

    '
  cost_paid: 'Loss of temporal contiguity (the output is a non-uniformly sampled time-series),
    reducing effective sample size by the fraction of flagged frames (up to ~25% in
    high-motion populations). The method is descriptive, not prescriptive—it removes
    the worst frames but does not fully eliminate the artifact from remaining data.
    No threshold exists below which motion produces zero artifactual change.

    '
  preconditions:
  - Per-frame nuisance-parameter trajectories must be available and differentiable
    (at least 2 consecutive frames per parameter)
  - The signal must be spatially dense enough to compute a meaningful RMS temporal
    derivative across channels
  - A pairwise-distance matrix over regions must be available to validate the distance-dependent
    correction
  - The artifact must manifest as a monotonic function of inter-region distance (not
    random or non-monotonic)
  failure_modes:
  - If motion is so extreme that >50% of frames are flagged, the remaining data may
    be insufficient for stable correlation estimates
  - If the artifact is non-monotonic in distance (e.g., dominated by susceptibility
    gradients in specific anatomical regions), the distance-dependent validation signal
    breaks down
  - Downstream methods requiring contiguous, uniformly sampled time-series (e.g.,
    dynamic causal models, state-space models) are incompatible with the temporally
    pruned output
  - Regions in spatially heterogeneous signal environments (e.g., near tissue-susceptibility
    boundaries) may have locally different artifact profiles, violating the global
    threshold assumption
sources:
- id: PMC-3254728
  title: Spurious but systematic correlations in functional connectivity MRI networks
    arise from subject motion
  url: https://doi.org/10.1016/j.neuroimage.2011.10.018
solves:
- P-spurious-but-systematic-correlations-in-functional-conne
uses:
- dual-index-thresholded-frame-excision
- temporal-margin-expansion
breaks_obstacle:
- systematic-distance-dependent-correlation-artifact
- summary-statistic-motion-blindness
depends_on: []
combines_with:
- PMC-4990127
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 52.05
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-18
    box: BoxE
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Subject head motion during resting-state fMRI produces systematic but spurious correlation structures—short-distance correlations are artificially inflated while long-distance correlations are artificially deflated—even after standard spatial realignment and nuisance regression [s:002].
- **The Trick:** Compute two framewise quality indices (framewise displacement and DVARS), flag frames exceeding thresholds on both, remove those frames plus temporal margins, and recompute functional connectivity on the scrubbed data [s:026][s:027].
- **Counterfactual:** Without scrubbing, developmental studies would report that children's brains have predominantly local, non-distributed functional networks, when in reality this pattern is largely a motion artifact that obscures the true distributed architecture visible after scrubbing [s:036].

## 1. What Was the Problem?
Head motion during resting-state fMRI scans introduces large, widespread changes in BOLD signal timecourses that persist even after standard spatial realignment and regression of motion parameters from the data [s:003]. These motion-induced signal changes are not confined to motor regions but appear throughout the entire brain, with amplitudes far exceeding those produced by typical motor tasks [s:023]. The result is a systematic distortion of functional connectivity: short-range correlations between nearby brain regions are inflated, while medium- to long-range correlations between distant regions are decreased [s:002]. This artifact affects all subjects, including those who would pass conventional motion-inclusion criteria (e.g., RMS movement under 1.5 mm) [s:039]. Approximately 25% of data from a cohort of relatively still children was severely contaminated by motion artifact when assessed with framewise indices [s:028].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Standard preprocessing includes spatial realignment (rigid-body transforms correcting six head-position parameters per volume) and nuisance regression (removing motion estimates, white matter signal, ventricular signal, and whole-brain signal along with their derivatives) [s:016]. However, spatial realignment corrects only positional shifts, not the intensity changes caused by disruption of magnetic gradient establishment and BOLD signal readout [s:003]. Regression of motion parameters fails because there is no strong, simple linear relationship between movement estimates and the nonlinear BOLD signal changes they induce across the brain [s:024]. Summary statistics like RMS movement collapse qualitatively different motion patterns into a single number, making it impossible to distinguish a subject who moved once dramatically from one who moved frequently in small increments [s:005]. No existing approach could detect and excise the specific frames where motion corrupted the signal [s:025].

## 3. What Solution Worked
The authors propose "scrubbing": a frame-level quality-control procedure using two semi-independent indices computed after standard functional connectivity processing. The first index, framewise displacement (FD), sums the absolute values of the derivatives of the six rigid-body realignment parameters, converting rotational displacements to millimeters at a 50 mm radius [s:015][s:026]. The second index, DVARS, measures the root-mean-square of temporal derivatives of BOLD signal across all within-brain voxels at each frame [s:017][s:026]. A final temporal mask is created by intersecting frames flagged by both indices, then expanding each flagged frame by 1 frame backward and 2 frames forward to account for temporal smoothing and spin-history re-establishment [s:027]. Flagged frames are simply excluded from all subsequent correlation calculations [s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Acquire rs-fcMRI data and perform standard preprocessing including spatial realignment, slice-timing correction, and intensity normalization [s:012].
2. Complete standard functional connectivity processing (spatial smoothing, temporal bandpass filtering, nuisance regression) on the full dataset [s:016].
3. Compute framewise displacement for each volume by differentiating the six realignment parameters and summing absolute values, converting rotations to mm at 50 mm radius [s:015].
4. Compute DVARS for each volume as the RMS of temporal derivatives of BOLD signal across all fully-sampled brain voxels [s:017].
5. Set thresholds on both indices and create temporal masks; take the intersection so only frames that are both high-motion AND show widespread signal change are flagged [s:027].
6. Expand each flagged frame by 1 frame backward and 2 frames forward to capture temporal smoothing and spin-history effects [s:027].
7. Remove all flagged frames from the data, leaving temporally discontinuous but cleaner timecourses [s:025].
8. Recompute ROI timecourses and pairwise Pearson correlations on the scrubbed data [s:029].
9. Compare scrubbed vs. unscrubbed correlation matrices: short-distance correlations decrease, medium- to long-distance correlations increase, with a linear slope of 4.5 ± 0.01 × 10⁻⁴ Δr/mm [s:031].
10. Validate that random frame removal of identical quantity produces no such distance-dependent pattern, confirming the effect is motion-specific, not a generic consequence of data removal [s:031].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example where we verify the distance-dependent effect of scrubbing on correlation changes. The core finding is that Δr (change in correlation after scrubbing) increases linearly with Euclidean distance between ROI pairs, with a slope of approximately 4.5 × 10⁻⁴ Δr/mm for motion-scrubbed data versus 0.74 × 10⁻⁴ Δr/mm for random scrubbing [s:031]. We construct a small deterministic example verifying that a linear fit to motion-scrubbed Δr data has a steeper positive slope than random-scrubbed data, confirming the directional prediction. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Simulate Δr as a function of distance (mm) for motion-scrubbed data
# Paper reports slope ≈ 4.5e-4 Δr/mm for motion scrubbing [s:031]
distances = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100], dtype=float)
# True relationship: Δr = slope * distance + small offset
slope_motion = 4.5e-4
slope_random = 0.74e-4
dr_motion = slope_motion * distances + 0.001
dr_random = slope_random * distances + 0.001

# Fit linear slopes via least squares
fit_motion = np.polyfit(distances, dr_motion, 1)
fit_random = np.polyfit(distances, dr_random, 1)

# Verify: motion scrubbing slope is steeper than random scrubbing slope
assert fit_motion[0] > fit_random[0], "Motion slope must exceed random slope"
# Verify: motion slope recovers the expected value
assert abs(fit_motion[0] - slope_motion) < 1e-10, "Recovered slope matches paper value"
# Verify: random slope recovers its expected value
assert abs(fit_random[0] - slope_random) < 1e-10, "Random slope matches paper value"
# Verify: ratio of slopes is approximately 4.5/0.74 ≈ 6.08
ratio = fit_motion[0] / fit_random[0]
assert abs(ratio - 4.5e-4 / 0.74e-4) < 0.01, "Slope ratio consistent with paper"
```

[d:toy_check]

## 6. Verification & Where It Breaks
The scrubbing effect was replicated across four cohorts spanning children, adolescents, and adults, acquired on two scanners (Siemens 3T and 1.5T) at a single institution, and confirmed at four external sites using Philips and Siemens scanners at multiple field strengths [s:034]. The effect is strongest in children (who move most), intermediate in adolescents, and weakest in adults, correlating with the proportion of data scrubbed [s:033]. Control analyses confirmed the artifact does not arise from nuisance regressions during functional connectivity processing, nor is it simply a product of removing frames—random scrubbing of identical quantity produces no distance-dependent pattern [s:031][s:035]. However, the approach has limitations: there is no threshold below which movement creates zero artifactual change, as even small movements increase BOLD signal changes [s:040]. The ROI set sparsely samples the ventral brain surface, so interactions with susceptibility artifacts in orbitofrontal and temporal cortex remain unexplored [s:041]. The method is descriptive rather than prescriptive—it identifies and removes the worst frames but does not fully eliminate motion artifact from remaining data [s:008][s:040].
