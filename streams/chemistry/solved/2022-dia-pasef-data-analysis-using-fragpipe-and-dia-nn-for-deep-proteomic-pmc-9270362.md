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
one_sentence_insight: Narrow 2D peak-picking in the (1/K0 × m/z) space with ion mobility-consistent
  neural-network scoring boosts dia-PASEF proteomic depth by up to 83%.
the_trick: DIA-NN scans a narrow 2D window in the (1/K0 × m/z) plane to find local
  maxima, then extracts chromatograms using tight mass and ion mobility thresholds
  centered on predicted values, discarding interfering co-eluting signals before they
  reach the neural-network classifier. FragPipe generates spectral libraries with
  lowess-aligned retention times and ion mobility values across fractionated runs,
  ensuring precursor matching is calibrated to the reference run.
counterfactual: Without 2D peak-picking, profile-based extraction integrates interfering
  signals from co-fragmented peptides across broad ion mobility windows, degrading
  sensitivity and specificity especially in fast gradients where retention-time separation
  is limited. The neural network then receives corrupted quality scores, capping protein
  identification depth well below what the instrument's clean dia-PASEF spectra could
  support.
enabling_conditions:
- timsTOF Pro instrument providing trapped ion mobility separation (PASEF) that stacks
  precursor isolation windows in the ion mobility dimension
- DIA-NN neural-network classifier architecture capable of consuming ion mobility-consistent
  quality scores
- FragPipe pipeline with MSFragger, Philosopher, and EasyPQP for generating spectral
  libraries with aligned retention times and ion mobility values
- Low sample amounts (10–200 ng HeLa digest) where interference from co-eluting peptides
  is proportionally more damaging
problem_structure:
  objects: 2D mass-spectrometry spectra indexed by (1/K0 ion mobility × m/z mass-to-charge
    ratio), each containing peaks from co-eluting peptide fragments; spectral libraries
    of precursor and fragment ions with predicted retention times and ion mobility
    values.
  unknown: The set of true peptide-spectrum matches (precursor identity, charge, retention
    time, and ion mobility) and their quantitative abundances across runs.
  constraints: Fast chromatographic gradients (5.6–21 min) limit peak capacity and
    increase co-elution; ion mobility separation provides an orthogonal dimension
    but requires tight gating to exploit; spectral library values must be aligned
    across fractionated runs via lowess regression; FDR must be controlled at 1% protein
    and peptide level.
  objective: Maximize the number of confidently identified and quantified proteins
    from low sample amounts under fast gradients while maintaining FDR ≤ 1%.
  regime: Low-input proteomics (10–200 ng HeLa digest) with fast microflow or nanoflow
    gradients on timsTOF Pro instruments; sample amounts and gradient speeds are at
    the lower bound where signal-to-interference ratio becomes the limiting factor.
  invariants: Each true peptide fragment has a consistent ion mobility (1/K0) value
    across its elution profile and across runs (after alignment); fragment ion signals
    from the same precursor co-elute with correlated chromatographic profiles; the
    mass-to-charge axis is calibrated and stable within a run.
failed_attempts:
- approach: OpenSWATH Mobi-DIK direct profile ion mobility extraction without 2D peak-picking
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Mobi-DIK extracted profile ion mobility data directly without exploiting
    the 2D structure, integrating signals across broad ion mobility windows and admitting
    interference from co-fragmented peptides that would otherwise be separable in
    the 1/K0 dimension, which corrupted peptide-spectrum match quality scores fed
    to downstream classifiers.
  span: s:009
- approach: Spectral libraries generated without retention-time and ion mobility alignment
    across fractionated runs
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Libraries generated without lowess-aligned retention times and ion
    mobility values across fractionated PASEF runs led to suboptimal precursor matching,
    because predicted values drifted relative to the reference run and could not be
    used for tight gating during chromatogram extraction.
  span: s:012
operator_interface:
  requires:
  - A two-dimensional signal space (spectral × mobility) where each target entity
    occupies a tight, predictable region in both dimensions
  - Reference library of expected entity coordinates (peak positions, widths, and
    cross-feature consistency profiles) from a prior high-quality run
  - Sufficient per-entity feature count (≥2 independent features per entity) to enable
    consistency-based scoring
  produces:
  - A set of entity identifications with quality scores reflecting multi-dimensional
    coordinate agreement against reference values
  - Interference-suppressed chromatographic traces where only signals within tight
    2D gating windows are retained
  conflicts_with:
  - Acquisition schemes where the second dimension has very different resolution or
    ramp characteristics than the calibration run, invalidating the fixed window size
  - Targets whose second-dimension coordinate drifts unpredictably beyond the calibrated
    tolerance window
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'A narrow-window 2D peak-picking operator that projects a dense two-dimensional
    signal space onto a sparse set of local maxima satisfying a weighted deviation
    threshold, then scores each candidate by multi-feature coordinate consistency
    against a reference library, suppressing off-manifold interference before classification.

    '
  before_state: 'A dense two-dimensional signal space (spectral axis × mobility axis)
    where each target entity occupies a tight region, but broad extraction windows
    integrate signals from many co-located non-target entities, producing high interference
    and degraded signal-to-noise in downstream scoring.

    '
  obstacle: 'Broad extraction windows in the second dimension admit interference from
    co-eluting non-target entities that are separable in the 2D space but are summed
    together by profile-based extraction, corrupting quality scores fed to downstream
    classifiers and capping identification depth—especially under fast acquisition
    where first-dimension separation is compressed.

    '
  transformation: '(1) Scan the 2D space with a narrow window defined by a weighted
    deviation inequality combining second-dimension deviation and scaled first-dimension
    deviation, retaining only local maxima that satisfy the threshold. (2) For each
    candidate entity, extract per-feature signals via binary search within tight mass
    and mobility bounds centered on reference-library coordinates. (3) Score each
    candidate by consistency of second-dimension coordinates across its multiple features,
    penalizing outlier features and deviation from reference values. (4) Feed consistency-augmented
    quality scores into a learned classifier.

    '
  invariant_exploited: 'Each target entity occupies a tight, predictable region in
    both dimensions simultaneously; non-target entities that overlap in one dimension
    are separable in the other, so the joint 2D coordinate acts as a low-cardinality
    signature that a narrow-window projection can isolate with high specificity.

    '
  cost_paid: 'The fixed-size 2D scanning window is calibrated to a specific acquisition
    scheme; if the second-dimension resolution changes (e.g., different ramp time),
    the window must be recalibrated or sensitivity degrades. Additionally, requiring
    ≥2 concordant features per entity means entities with fewer detectable features
    receive no consistency score and may be lost.

    '
  preconditions:
  - The signal space must be genuinely two-dimensional with the second dimension providing
    orthogonal separation of at least some co-eluting entities
  - A reference library with calibrated coordinates and expected inter-feature consistency
    profiles must exist from a prior high-quality acquisition
  - The second-dimension resolution must be stable enough that fixed tolerance windows
    remain valid across the acquisition batch
  failure_modes:
  - If the second-dimension resolution changes significantly (e.g., different ramp
    time), the fixed window size becomes mis-calibrated, admitting interference or
    rejecting true signals
  - If a target entity has only one detectable feature, multi-feature consistency
    scoring cannot be applied and the entity may be missed
  - If reference-library coordinates drift systematically (e.g., due to column aging),
    the tight gating windows reject true signals, reducing sensitivity
sources:
- id: PMC-9270362
  title: dia-PASEF data analysis using FragPipe and DIA-NN for deep proteomics of
    low sample amounts
  url: https://doi.org/10.1038/s41467-022-31492-0
solves:
- P-dia-pasef-data-analysis-using-fragpipe-and-dia-nn-for-de
uses:
- narrow-window-2d-peak-gating
- multi-feature-consistency-scoring
breaks_obstacle:
- co-eluting-interference-in-broad-extraction-windows
- fast-gradient-peak-capacity-ceiling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2b4d335703c6
  domain_engineer:
    role: eng-12
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 57.22
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A two-dimensional peak-picking algorithm in the (1/K0 × m/z) space combined with neural-network scoring of ion mobility consistency boosts dia-PASEF proteomic depth by up to 83% compared to previous work [s:002].
- **The Trick:** Instead of extracting full profile ion mobility data, DIA-NN scans a narrow 2D window to find local maxima, then extracts chromatograms using tight mass and ion mobility thresholds around expected values, discarding interfering signals before they reach the neural network classifier [s:009][s:010].
- **Counterfactual:** Without 2D peak-picking, profile-based extraction (as in OpenSWATH's Mobi-DIK) integrates interfering signals from co-eluting peptides, degrading sensitivity especially in fast gradients where retention-time separation is limited [s:009][s:018].

## 1. What Was the Problem?
High-throughput proteomics demands deep protein identification from low sample amounts under fast chromatographic gradients, but fast gradients limit peak capacity and increase signal interference between co-eluting peptides [s:004]. The dia-PASEF acquisition method on timsTOF Pro instruments uses ion mobility separation to reduce interferences and gain 2–5× in sensitivity by stacking precursor isolation windows in the ion mobility dimension [s:005]. However, existing software for analyzing dia-PASEF data—specifically the Mobi-DIK module in OpenSWATH—extracted profile ion mobility data directly without exploiting the 2D structure of the data, leaving significant sensitivity and specificity on the table [s:009]. The bottleneck was not the instrument but the computational analysis: prior workflows could not fully capitalize on the clean spectra that dia-PASEF produces, especially for fast experiments (e.g., 5.6-min Evosep One gradients) and low injection amounts (10–200 ng HeLa digest) [s:014][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The original dia-PASEF workflow used OpenSWATH's Mobi-DIK module, which performed direct extraction of "profile" ion mobility data without a 2D peak-picking step [s:009]. This approach integrated signals across broad ion mobility windows, admitting interference from co-fragmented peptides that would otherwise be separable in the 1/K0 dimension [s:010]. Additionally, spectral libraries were not optimized for ion mobility compatibility—libraries generated without alignment of retention times and ion mobility values across fractionated runs led to suboptimal precursor matching [s:012]. The combined effect was a ceiling on protein identification depth: for the Evosep One 200 SPD method, the original workflow quantified far fewer proteins than the new approach, which achieved 5323 unique proteins on average from 200 ng HeLa digest with a 5.6-min gradient—an 83% gain [s:017]. The bottleneck was fundamentally a signal-processing limitation: without narrow 2D scanning windows and ion mobility-consistent scoring, interfering signals corrupted peptide-spectrum match quality scores fed to downstream classifiers [s:011].

## 3. What Solution Worked
The solution comprises two integrated components: (1) a TIMS module in DIA-NN implementing 2D peak-picking and ion mobility-aware chromatogram extraction with neural-network scoring, and (2) an optimized FragPipe workflow for generating spectral libraries with aligned retention times and ion mobility values from fractionated PASEF data [s:006][s:024]. The 2D peak-picking algorithm scans the (1/K0 × m/z) space with a narrow window defined by ion mobility tolerance (in TOF scans) and mass tolerance (2 mass bins), summing signals only within a weighted deviation threshold [s:030]. Chromatogram extraction then queries each precursor/fragment m/z against every spectrum using binary search, selecting only peaks within the mass tolerance and an automatically determined ion mobility window centered on predicted values [s:032]. The FragPipe library generation uses MSFragger for peptide identification, Philosopher for FDR filtering at 1% protein and peptide level, and EasyPQP for consensus spectrum generation with lowess-aligned retention times and ion mobility values [s:026][s:028]. Together, these components yielded 28–56% improvement in protein numbers for nanoflow experiments and 83% for fast Evosep One gradients [s:016][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **2D peak-picking:** DIA-NN identifies local maxima in the (1/K0 × m/z) spectrum by summing signals within a narrow scanning window; the ion mobility tolerance is set to 10[frame scan range/900]/[frame 1/K0 range] TOF scans, and mass tolerance to 2 mass bins [s:030]. Only peaks satisfying [ion mobility deviation] + 2[mass deviation][frame scan range/900]/[frame 1/K0 range] < ion mobility tolerance are summed, ensuring interference from adjacent peptides is excluded at the earliest processing stage [s:030].
2. **Chromatogram extraction:** For each precursor and fragment ion, binary search locates peaks within mass tolerance bounds in each spectrum; peaks within the ion mobility window (automatically calibrated against library values) are selected, and the highest-intensity peak is reported [s:032]. This tight gating discards outlier fragments whose ion mobility deviates from the expected value [s:008].
3. **Ion mobility-consistent scoring:** Candidate peaks featuring signals from at least two fragments are scored based on consistency of ion mobility values across fragments; outlier fragments receive lower scores even if their elution profiles correlate well, and deviation from the reference library 1/K0 value further penalizes matches [s:011].
4. **Neural network classification:** The resulting quality scores—including ion mobility agreement metrics—are fed into an ensemble of deep neural networks that distinguish true from false peptide-spectrum matches, leveraging DIA-NN's existing classifier architecture [s:008][s:011].
5. **Optimized spectral library generation:** FragPipe builds libraries from 24 fractionated DDA PASEF runs using MSFragger (20 ppm tolerance, strict trypsin, up to 2 missed cleavages), Philosopher filtering at 1% FDR, and EasyPQP consensus generation with lowess-aligned retention times and ion mobility values aligned to a reference run [s:026][s:028].
6. **Combined performance:** Each core TIMS algorithm contributed independently—2D peak-picking, ion mobility window chromatogram extraction, and IM-based scoring together yielded 849–1177 extra proteins in Evosep experiments, while the FragPipe library contributed 598–740 extra identifications [s:018].

## 5. Concrete Walkthrough / Core Equation
Consider the 2D peak-picking scanning window criterion from [s:030]. The window sums a peak only if: `[ion mobility deviation from window center] + 2 × [mass deviation] × [frame scan range / 900] / [frame 1/K0 range] < ion mobility tolerance`. We construct a toy example with fixed parameters to verify this inequality discriminates a true signal peak from an interfering peak. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Fixed parameters from the 2D scanning window formula [s:030]
frame_scan_range = 100       # TOF scans per frame (toy value)
frame_1K0_range = 1.1        # 1/K0 range per frame (toy value)
im_tolerance = 10 * (frame_scan_range / 900) / frame_1K0_range  # ≈ 1.0101

# Weighted deviation formula: im_dev + 2 * mass_dev * (frame_scan_range/900) / frame_1K0_range
# The multiplier for mass_dev is: 2 * (100/900) / 1.1 ≈ 0.2020

# True peak: small IM deviation, mass deviation within 2 bins
im_dev_true = 0.05
mass_dev_true = 1
weighted_dev_true = im_dev_true + 2 * mass_dev_true * (frame_scan_range / 900) / frame_1K0_range
# = 0.05 + 0.2020 ≈ 0.2520

# Interfering peak: large IM deviation, mass deviation within 2 bins
im_dev_interf = 0.9
mass_dev_interf = 1
weighted_dev_interf = im_dev_interf + 2 * mass_dev_interf * (frame_scan_range / 900) / frame_1K0_range
# = 0.9 + 0.2020 ≈ 1.1020

# Assert: true peak passes (0.2520 < 1.0101), interfering peak fails (1.1020 >= 1.0101)
assert weighted_dev_true < im_tolerance, "True peak should pass the window"
assert weighted_dev_interf >= im_tolerance, "Interfering peak should be rejected"
```

The true peak with small ion mobility deviation (0.05) and mass deviation within 2 bins passes the threshold, while the interfering peak with large ion mobility deviation (0.5) is correctly rejected by the same formula, demonstrating how the narrow window excludes co-eluting contaminants at the earliest processing stage [d:toy_check].

## 6. Verification & Where It Breaks
The workflow was validated across multiple benchmarks: nanoflow gradients (95-min, 10–100 ng HeLa), Evosep One microflow (5.6–21 min, 200 ng), and timsTOF Pro 2 with 93-min gradients [s:014][s:017][s:021]. On timsTOF Pro 2, the workflow quantified 8962 proteins from 200 ng HeLa digest in a single injection—a +93% gain over first-generation timsTOF Pro performance—and 7442 proteins from 10 ng [s:021]. Quantification precision showed median CVs not exceeding 11% across all datasets, with 3.1% for nanoflow 25% cycle 100 ng injections and below 8% for the fast 200 SPD Evosep One method [s:022]. FDR validation using a human–Arabidopsis two-species benchmark confirmed that reported FDR values are conservative [s:019]. However, the 2D scanning window size in the ion mobility dimension is fixed regardless of ramp time; the authors note that too low or too high ramp times might significantly affect ion mobility resolution, meaning future acquisition schemes with different ramp times might benefit from further optimization of the window size [s:031]. Additionally, one benchmark file suffered data corruption (frames from 55,877 onwards discarded), which may have slightly depressed reported results [s:035].
