---
schema_version: '2.1'
id: PMC-9270362
kind: solved_problem
title: dia-PASEF data analysis using FragPipe and DIA-NN for deep proteomics of low
  sample amounts
year: 2022
streams:
- chemistry
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 1419486e822d5fe2b96ae3670b3167f1c66274e49ed46850f37509a7ee2e845b
one_sentence_insight: Narrow 2D peak-picking in the ion-mobility × mass-to-charge
  plane, combined with mobility-consistency scoring via deep neural networks, boosts
  proteomic depth by up to 83% in dia-PASEF experiments.
the_trick: A 2D-peak-picking algorithm scans the (1/K0 × m/z) plane with a tight window
  to locate local maxima, then extracts chromatograms by keeping only peaks whose
  ion mobility and mass fall within strict thresholds of spectral-library reference
  values. Fragments whose observed mobility deviates from the library prediction are
  penalized during scoring, and these consistency features feed into an ensemble of
  deep neural network classifiers that assign confidence to each peptide-spectrum
  match.
counterfactual: Without 2D-peak-picking and mobility-aware extraction, broad profile-based
  integration captures noise and co-isolated contaminants alongside true fragment
  signals, degrading signal-to-noise precisely when fast gradients compress retention-time
  separation. The result is a systematic undercount of low-abundance peptides, with
  substantially fewer proteins identified especially below 50 ng injection.
enabling_conditions:
- timsTOF Pro instrument providing the ion-mobility (1/K0) dimension alongside m/z
  and retention time
- Spectral libraries with aligned 1/K0 reference values generated via FragPipe from
  fractionated DDA-PASEF data
- DIA-NN TIMS module capable of consuming mobility-aligned libraries and running neural-network
  ensemble scoring
- Lowess-based non-linear retention-time alignment to iRT scale for cross-run library
  compatibility
problem_structure:
  objects: Peptide fragment ions represented as points in a three-dimensional space
    (retention time × 1/K0 ion mobility × m/z), with spectral libraries encoding expected
    precursor and fragment properties including aligned mobility values.
  unknown: The set of confidently identified and quantified peptides and proteins,
    along with their abundances, from noisy dia-PASEF mass-spectrometry frames.
  constraints: Each fragment ion must have a consistent 1/K0 mobility value matching
    its spectral-library reference; co-eluting peptides produce overlapping signals
    in the compressed retention-time dimension; signal intensity scales with injection
    amount (10–200 ng range); false-discovery rate must remain calibrated across species-mixture
    benchmarks.
  objective: Maximize the number of correctly identified proteins (proteomic depth)
    while maintaining calibrated FDR, by suppressing interference from co-isolated
    and co-eluting peptides through tight 2D peak selection and mobility-consistency
    scoring.
  regime: Fast microflow gradients (5.6–93 min) with low sample injection (10–200
    ng HeLa digest), where low peak capacity and low signal intensity compound to
    degrade identification rates.
  invariants: Each peptide's ion mobility (1/K0) is a physicochemical constant independent
    of chromatographic conditions; retention times are alignable to an iRT scale across
    runs; the mass-to-charge ratio of a fragment is fixed for a given peptide sequence
    and charge state.
failed_attempts:
- approach: Profile-based extraction in OpenSWATH (broad integration of 1/K0 × m/z
    space without discriminating interfering signals)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Broad integration of the ion-mobility × mass-to-charge plane captured
    noise and co-isolated contaminant signals alongside true fragment peaks, making
    it impossible to distinguish genuine fragment ions from interference from co-eluting
    peptides, especially under fast gradients where retention-time separation was
    compressed.
  span: s:009
- approach: Spectral libraries without aligned 1/K0 ion-mobility reference values
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The spectral libraries lacked aligned ion-mobility reference values,
    so downstream scoring had no mobility baseline against which to penalize fragments
    with anomalous mobilities, leaving a critical discriminative dimension entirely
    unused.
  span: s:012
- approach: Existing dia-PASEF workflow under fast gradients and low injection amounts
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: At injection amounts below 50 ng and gradient lengths as short as
    5.6 minutes, the combination of low peak capacity and low signal intensity pushed
    the existing workflow past its effective operating regime, producing a systematic
    undercount of low-abundance peptides that the broad-extraction method could not
    recover.
  span: s:016
operator_interface:
  requires:
  - A multi-dimensional signal space (at least two orthogonal axes) where each true
    signal occupies a tight, predictable neighborhood around a reference value on
    each axis
  - A pre-built reference library containing aligned coordinates (e.g., retention
    time, mobility) for each target signal, enabling deviation-based scoring
  - A detection instrument capable of resolving signals along all reference axes simultaneously
  produces:
  - A denoised set of signal identifications with per-signal confidence scores derived
    from multi-axis deviation consistency
  - Quantified abundance estimates per target with suppressed contributions from off-reference
    co-signals
  conflicts_with:
  - When the reference library coordinates are unaligned or drifted across runs, deviation-based
    scoring penalizes true signals and the operator degrades below broad-integration
    baseline
  - When the scanning window is fixed but the instrument's resolution along one axis
    changes (e.g., different ramp times), the window becomes mismatched to the actual
    signal spread
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Project a multi-dimensional signal onto a narrow neighborhood around
    each known reference coordinate, discarding off-reference components that act
    as structured interference, then score each retained signal by its multi-axis
    deviation consistency through a learned classifier.

    '
  before_state: 'A multi-dimensional signal space (e.g., mass-to-charge × ion mobility)
    where each target signal is expected near a known reference coordinate, but broad
    integration windows capture co-located nuisance signals from other sources, degrading
    signal-to-noise ratio.

    '
  obstacle: 'Under compressed separation conditions (short acquisition time, low sample
    quantity), the density of nuisance signals in the multi-dimensional space increases,
    and broad integration windows cannot distinguish true signal from interference
    because they admit all co-located components equally.

    '
  transformation: '(1) Scan the multi-dimensional space with a narrow window (defined
    by a combined deviation threshold on each axis) to identify local-maximum peaks,
    selecting only the best representative per neighborhood. (2) For each target,
    extract its signal trace by retaining only peaks falling within an automatically
    determined window centered on the reference coordinate on every axis. (3) Score
    each candidate by comparing observed coordinates to reference coordinates; feed
    deviation features into an ensemble of neural-network classifiers to assign confidence.
    (4) Generate the reference library itself via cross-run alignment (non-linear
    time alignment + coordinate alignment) so that reference values are consistent
    across experiments.

    '
  invariant_exploited: 'True signals occupy a tight, predictable neighborhood around
    their reference coordinates in every measured dimension simultaneously; nuisance
    signals from co-located sources have independent coordinate distributions, so
    the joint multi-axis proximity constraint acts as a soft orthogonalization—projecting
    out the nuisance subspace by restricting to the low-dimensional manifold where
    true signals concentrate.

    '
  cost_paid: 'Fixed-width scanning windows may exclude true signals whose coordinates
    drift beyond the threshold (false negatives); the narrow window trades sensitivity
    for specificity. Neural-network scoring adds inference cost and requires training
    data. Cross-run alignment assumes coordinate stability across experiments, which
    may break under large batch effects.

    '
  preconditions:
  - A reference library with aligned coordinates on each measured axis exists for
    all targets of interest
  - The instrument resolves signals along all reference axes with sufficient precision
    that true-signal spread is narrower than the scanning window
  - Nuisance signals have coordinate distributions that are approximately independent
    of the target signal coordinates (so the joint proximity filter is informative)
  failure_modes:
  - When reference coordinates drift or are unaligned across runs, the narrow window
    systematically excludes true signals, collapsing identification rate below the
    broad-integration baseline
  - When the instrument's resolution along one axis changes between library generation
    and measurement (e.g., different ramp times), the fixed window becomes mismatched
    to the actual signal spread, causing either excessive interference admission or
    excessive true-signal rejection
  - When the number of co-located nuisance signals is so high that even the narrow
    window admits many, the deviation-scoring step becomes the bottleneck and confidence
    scores degrade toward random
sources:
- id: PMC-9270362
  title: dia-PASEF data analysis using FragPipe and DIA-NN for deep proteomics of
    low sample amounts
  url: https://doi.org/10.1038/s41467-022-31492-0
solves:
- P-dia-pasef-data-analysis-using-fragpipe-and-dia-nn-for-de
uses:
- narrow-window-2d-peak-picking
- reference-anchored-signal-windowing
- neural-network-ensemble-scoring
- cross-run-alignment-and-consensus
breaks_obstacle:
- broad-integration-interference-under-compressed-separation
- unaligned-reference-dimensions-block-deviation-scoring
depends_on:
- id: ARXIV-1801.04130
  span: s:036
- id: ARXIV-1809.06170
  span: s:036
- id: ARXIV-1207.0225
  span: s:036
- id: PMC-3943160
  span: s:036
combines_with:
- PMC-6447622
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 53.41
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By scanning the two-dimensional (1/K0 × m/z) space with a narrow window to pick peaks and scoring fragment-ion mobility consistency through deep neural networks, proteomic depth in dia-PASEF experiments increases by up to 83% compared to previous work [s:002][s:010].
- **The Trick:** The 2D-peak-picking algorithm confines signal integration to a tight neighborhood around each fragment ion's apex in the combined ion-mobility and mass-to-charge plane, discarding outlier fragments whose mobility deviates from the reference library value, thereby suppressing interferences from co-eluting peptides [s:008][s:s:011].
- **Counterfactual:** Without 2D-peak-picking and the ion-mobility-aware chromatogram extraction, the profile-based extraction method (as in OpenSWATH) yields substantially fewer identifications, especially under short gradients where retention-time separation is limited and interference dominates [s:018][s:019].

## 1. What Was the Problem?
High-throughput proteomics demands fast chromatographic gradients and low sample amounts, but these conditions create severe analytical challenges: peptide separation in the retention-time dimension is compressed, leading to signal interferences from co-fragmented peptides [s:004]. The dia-PASEF acquisition method on timsTOF Pro instruments adds an ion mobility dimension to reduce such interferences and boost sensitivity by a factor of 2–5 through "stacking" precursor isolation windows [s:005]. However, the existing computational pipeline for analyzing dia-PASEF data—specifically the profile-based extraction in OpenSWATH—did not fully exploit the ion mobility information, leaving significant proteomic depth on the table [s:009]. The bottleneck was especially acute for fast microflow gradients (e.g., 5.6-min Evosep One runs) and low injection amounts (10–200 ng), where low peak capacity and low signal intensity compound to degrade identification rates [s:014][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The original dia-PASEF workflow extracted ion mobility data as "profile" spectra, integrating broad regions of the 1/K0 × m/z space without discriminating against interfering signals from other peptides [s:009]. This broad integration captured noise and co-isolated contaminants alongside true fragment signals, degrading the signal-to-noise ratio precisely when it mattered most—under fast gradients with limited chromatographic resolution [s:010]. Furthermore, the spectral libraries used were not optimized for ion mobility: they lacked aligned 1/K0 reference values, preventing downstream scoring from penalizing fragments with anomalous mobilities [s:012]. The result was a systematic undercount of low-abundance peptides, with the previous workflow quantifying substantially fewer proteins than the proteome complexity warranted, particularly at injection amounts below 50 ng [s:016].

## 3. What Solution Worked
The solution comprises two integrated components. First, a 2D-peak-picking algorithm replaces profile extraction: it scans the (1/K0 × m/z) plane with a narrow window to find local maxima, then extracts chromatograms by selecting only peaks within tight mass and ion-mobility thresholds from expected library values [s:009][s:030]. Second, peptide-spectrum match scoring incorporates ion mobility consistency: fragments whose observed 1/K0 deviates from the reference library value receive lower scores, and these scores feed into an ensemble of deep neural networks for confidence assignment [s:011]. Third, optimized spectral libraries are generated via FragPipe from fractionated DDA-PASEF data, with retention times aligned to an iRT scale and ion mobility values aligned across runs, producing libraries directly compatible with DIA-NN's TIMS module [s:012][s:028]. Together, these advances yield 28–56% more proteins in nanoflow experiments and an 83% gain in fast Evosep One runs [s:016][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **2D-peak-picking** identifies local maxima in the (1/K0 × m/z) spectrum by summing signals within a narrow scanning window defined by a maximum ion mobility tolerance (in TOF scans) and a maximum m/z tolerance of 2 mass bins, selecting only the best representative peak from adjacent candidates [s:030].
2. **Chromatogram extraction** queries each precursor and fragment m/z against every spectrum using binary search, then retains only peaks falling within an automatically determined ion mobility window centered on the predicted 1/K0 value from the spectral library [s:032].
3. **Ion mobility scoring** compares observed fragment 1/K0 values to the reference library value; outlier fragments (e.g., signals from co-eluting peptides) are penalized, and the resulting consistency scores are fed into deep neural network classifiers [s:008][s:011].
4. **Spectral library generation** in FragPipe uses MSFragger for peptide identification, Philosopher for FDR filtering at 1% protein and peptide level, and EasyPQP for consensus spectrum generation with non-linear retention time alignment (lowess to iRT scale) and cross-run ion mobility alignment [s:026][s:027][s:028].
5. **Neural network scoring** in DIA-NN's ensemble distinguishes true from false signals, leveraging the ion mobility deviation features alongside other quality metrics to assign confidence scores to precursor-spectrum matches [s:009][s:011].
6. **Benchmarking** confirms that each core TIMS algorithm contributes independently: 2D-peak-picking, ion-mobility-windowed extraction, and mobility-based scoring together yield 849–1177 extra proteins, while the FragPipe library adds 598–740 more [s:018].

## 5. Concrete Walkthrough / Core Equation
Consider the 2D-peak-picking scanning window criterion from [s:030]. The algorithm sums signals within a window where a combined deviation metric must stay below the ion mobility tolerance. Specifically, a peak at position (Δm/z, Δ1/K0) from the window center is included only if:

$$|\Delta(1/K_0)| + 2 \cdot |\Delta m/z| \cdot \frac{\text{frame\_scan\_range}}{900} \cdot \frac{1}{\text{frame\_1K0\_range}} < \text{IM\_tolerance}$$

[d:toy_check] Let's verify this inequality with concrete numbers. Suppose `frame_scan_range = 900`, `frame_1K0_range = 1.0`, and `IM_tolerance = 10`. A peak at Δ(1/K0) = 3.0 and Δ(m/z) = 2.0 gives a combined deviation of 3.0 + 2 × 2.0 × (900/900) × (1/1.0) = 3.0 + 4.0 = 7.0, which is less than 10, so the peak is included. A peak at Δ(1/K0) = 8.0 and Δ(m/z) = 3.0 gives 8.0 + 6.0 = 14.0 > 10, so it is excluded.

```python
# [d:toy_check]
import numpy as np

frame_scan_range = 900
frame_1K0_range = 1.0
IM_tolerance = 10

def within_window(delta_1K0, delta_mz):
    combined = abs(delta_1K0) + 2 * abs(delta_mz) * (frame_scan_range / 900) / frame_1K0_range
    return combined < IM_tolerance

# Peak at (3.0, 2.0): combined = 3 + 4 = 7 < 10 → included
assert within_window(3.0, 2.0) == True
# Peak at (8.0, 3.0): combined = 8 + 6 = 14 > 10 → excluded
assert within_window(8.0, 3.0) == False
# Boundary: (6.0, 2.0): combined = 6 + 4 = 10, not < 10 → excluded
assert within_window(6.0, 2.0) == False
```

This confirms the exact algebraic threshold from the paper's scanning window formula [s:030].

## 6. Verification & Where It Breaks
The workflow was validated through multiple independent benchmarks. A two-species human–yeast (S. cerevisiae) spiking experiment confirmed quantification accuracy: 3178 valid A:B ratios were reported for the low-concentration sample B (15 ng yeast), with median CVs across all datasets not exceeding 11% [s:022][s:023]. FDR calibration was verified against a human–Arabidopsis (A. thaliana) two-species library, confirming that reported FDR values are conservative across all Evosep gradient lengths [s:019][s:037]. On timsTOF Pro 2, the workflow quantified 8962 proteins from 200 ng HeLa digest in a single 93-min injection—a +93% gain over first-generation timsTOF Pro performance [s:021]. However, the 2D scanning window size in the ion mobility dimension is fixed regardless of ramp time, and the authors note that too low or too high ramp times might significantly affect ion mobility resolution, meaning future acquisition schemes may require window size optimization [s:031]. Additionally, one benchmark file suffered data corruption (frames from 55,877 onward discarded), which may have slightly depressed reported results [s:035].
