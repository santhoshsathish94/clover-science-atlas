---
schema_version: '2.1'
id: PMC-7005859
kind: solved_problem
title: Rapid and site-specific deep phosphoproteome profiling by data-independent acquisition without
  the need for spectral libraries
year: 2020
streams:
- chemistry
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e3c609db4160e71ef81b97e653a1eb849f00cab9c2b9046e3af00599f6894eea
raw_observation:
  what_was_getting_in_the_way: DIA co-fragments all peptides in a mass window, creating multiplexed spectra
    where fragment ions from different peptides overlap, making it impossible to tell which specific amino
    acid residue carries the phosphate without pre-existing spectral libraries [s:005].
  what_changed: The authors built a PTM-specific site localization algorithm that exploits full isotopic
    patterns, fragment ion intensities, mass accuracy, and chromatographic peak-shape correlation to calculate
    fractional site confidence scores directly from DIA data [s:016].
  what_moved: DIA achieved 2.8% site localization error rate versus 3.1% for DDA while identifying 153.8
    sites versus 108 from synthetic phosphopeptides, a 42% improvement in site coverage [s:020].
one_sentence_insight: Combining fragment ion evidence with chromatographic peak-shape correlation enables
  accurate site-specific phosphoproteomics in multiplexed DIA data without requiring spectral libraries.
the_trick: For each candidate phosphorylation site position, the algorithm calculates which fragment ions
  must contain the phosphate and which must not, then scores each fragment by feature quality, mass accuracy,
  and extracted-ion-chromatogram correlation with the precursor peak shape. The final site localization
  score sums all confirming fragment scores and subtracts all refuting fragment scores, producing a fractional
  confidence that can be thresholded. This turns the positional-isomer ambiguity into a simple additive
  scoring problem solvable on-the-fly without any library of known phosphosite positions.
counterfactual: Without this algorithm, DIA phosphoproteomics would require project-specific spectral
  libraries containing known phosphosite positions, limiting discovery of novel or low-abundance phosphorylation
  events [s:039]. The multiplexed DIA spectra would remain uninterpretable at the residue level, collapsing
  DIA's throughput advantage back to DDA-level site coverage.
enabling_conditions:
- DIA instrument settings optimized at NCE 28 for library recording and NCE 25 for analysis runs to maximize
  identification of differently charged precursors [s:011]
- 1 Th mass window overlap between adjacent windows to balance quantitative accuracy and identification
  count [s:011]
- Full isotopic patterns and short elution chromatograms available from DIA, providing extra information
  absent in DDA [s:016]
- On-the-fly enumeration of all possible phosphorylation site combinations for each modified peptide [s:018]
- Fragment scores incorporating feature quality, mass accuracy, and XIC correlation with targeted precursor
  peak shape [s:018]
problem_structure:
  objects: Tryptic phosphopeptides with multiple possible phosphorylation site positions (positional isomers),
    DIA multiplexed MS/MS spectra containing overlapping fragment ions from co-fragmented precursors,
    and b/y ion fragment series with associated isotopic patterns and chromatographic peak shapes.
  unknown: The specific amino acid residue (serine, threonine, or tyrosine) carrying the phosphate group
    on each identified phosphopeptide, expressed as a fractional site confidence score per candidate position.
  constraints: Fragment ions from different precursors overlap in DIA spectra; positional isomers produce
    nearly identical fragment masses differing only by which residue carries the phosphate; the number
    of candidate site combinations grows combinatorially with peptide length and number of phosphorylatable
    residues; fragment ions must be extracted from complex multiplexed backgrounds.
  objective: Maximize the number of correctly localized phosphorylation sites while keeping the site localization
    error rate below a defined confidence threshold (0.75 cutoff yielding ~2.8% error).
  regime: Complex proteomic digest samples analyzed by high-resolution mass spectrometry with DIA at 48
    mass windows, covering thousands of phosphopeptide precursors per run across multiple biological conditions.
  invariants: The peptide backbone sequence is fixed; fragment ions containing the phosphate must have
    a mass shift of +80 Da relative to unphosphorylated fragments; fragment ions before the phosphorylation
    site must NOT contain the phosphate; chromatographic elution profiles of co-eluting fragment ions
    correlate with the precursor peak shape.
failed_attempts:
- approach: Standard DIA relying on pre-recorded spectral libraries containing reference fragment ion
    patterns for identified peptides
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Building spectral libraries for phosphoproteomics requires extensive prior DDA experiments,
    and even with libraries the multiplexed DIA spectra make it impossible to distinguish positional isomers
    that differ only in which residue carries the phosphate group [s:023].
  span: s:023
- approach: Data-dependent acquisition (DDA) sequentially isolating single precursors before fragmentation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: DDA systematically misses low-abundance peptides because it sequentially selects precursors,
    achieving poor reproducibility across replicates and requiring days or weeks of measurements to analyze
    just a few cellular conditions with sufficient depth [s:010].
  span: s:010
- approach: Library-free direct DIA (dDIA) without spectral libraries
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Library-free direct DIA performs well but is inferior to library-based DIA, lacking the
    reference fragment ion patterns needed for confident identification and quantification [s:039].
  span: s:039
operator_interface:
  requires:
  - A multiplexed observation channel where multiple candidate sources contribute overlapping signals
    within a shared measurement window
  - A known set of candidate hypotheses (site positions) that are mutually exclusive and enumerable
  - Fragment-level evidence signals (mass, intensity, co-elution correlation) that differ in their diagnostic
    power for each hypothesis
  - A scoring function that can distinguish confirming from refuting evidence per hypothesis
  produces:
  - Fractional confidence scores for each candidate hypothesis, enabling threshold-based filtering at
    defined error rates
  - Site-specific assignments from multiplexed observations without requiring pre-existing reference libraries
  conflicts_with:
  - When candidate hypotheses produce identical fragment signatures (degenerate isobars), the scoring
    function cannot discriminate and error rates become unbounded
  - When co-elution correlation is unavailable (e.g., single-shot measurements), the chromatographic filtering
    dimension collapses and only mass/intensity evidence remains
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: evidence_weighted_hypothesis_discrimination
  abstract_form: 'Enumerate mutually exclusive candidate hypotheses over a discrete combinatorial space,
    score each by summing confirming evidence minus refuting evidence weighted by signal quality and co-occurrence
    correlation, then select the hypothesis whose score exceeds a calibrated confidence threshold.

    '
  before_state: 'A multiplexed observation channel in which signals from multiple candidate sources are
    co-registered within a shared measurement window, making it impossible to attribute any individual
    signal to a specific source without a pre-existing reference library.

    '
  obstacle: 'The combinatorial space of candidate hypotheses grows with the number of possible modification
    positions, and the multiplexed observation provides no direct one-to-one mapping from observed signals
    to individual hypotheses—each observed signal is a superposition of contributions from multiple candidates,
    and positional isomers produce nearly identical observable signatures.

    '
  transformation: 'For each candidate hypothesis, enumerate all diagnostic evidence elements that would
    be present (confirming) or absent (refuting) under that hypothesis. Score each evidence element by
    a weighted function of its intrinsic quality, measurement accuracy, and temporal co-occurrence correlation
    with the target signal. Compute the net hypothesis score as the sum of confirming scores minus the
    sum of refuting scores, then normalize to a fractional confidence and apply a threshold.

    '
  invariant_exploited: 'The partition structure of fragment evidence: for any pair of mutually exclusive
    hypotheses, every diagnostic evidence element is either confirming for exactly one hypothesis and
    refuting for the other, creating a strict sign-alternating evidence pattern that accumulates additively
    in favor of the true hypothesis.

    '
  cost_paid: 'Combinatorial enumeration cost scales with the number of candidate positions per entity;
    requires a reference library (or equivalent prior knowledge of candidate sequences) to define the
    hypothesis space; scoring accuracy degrades when evidence elements have low mass accuracy or poor
    co-elution correlation, requiring a confidence threshold cutoff (0.75) that trades sensitivity for
    precision.

    '
  preconditions:
  - Candidate hypotheses must be enumerable from a known set of entity sequences with discrete modification
    positions
  - Each hypothesis must produce a distinguishable set of diagnostic evidence elements (at least some
    fragments unique to each hypothesis)
  - Evidence elements must have measurable quality metrics (mass accuracy, intensity, temporal correlation)
    that correlate with diagnostic reliability
  - A calibration set with known ground-truth assignments must be available to set the confidence threshold
  failure_modes:
  - Degenerate isobars where two hypotheses produce identical fragment mass patterns cause the scoring
    function to assign equal scores, making discrimination impossible regardless of evidence quality
  - When co-elution correlation is unavailable or uninformative (e.g., co-eluting isobars), the temporal
    filtering dimension collapses and only weaker mass/intensity evidence remains
  - At very low signal-to-noise ratios, the confirming-minus-refuting score difference between the true
    and competing hypotheses falls below the confidence threshold, causing false negatives
  - The requirement for a pre-existing reference library means entirely novel entity types outside the
    library cannot be scored at all
sources:
- id: PMC-7005859
  title: Rapid and site-specific deep phosphoproteome profiling by data-independent acquisition without
    the need for spectral libraries
  url: https://doi.org/10.1038/s41467-020-14609-1
solves:
- P-rapid-and-site-specific-deep-phosphoproteome-profiling-b
uses:
- fragment-ion-evidence-scoring
- chromatographic-correlation-filtering
- combinatorial-hypothesis-enumeration
breaks_obstacle:
- multiplexed-signal-site-ambiguity
- library-dependency-for-localization
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 793f2c835813
  domain_engineer:
    role: eng-12
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 58.73
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Data-independent acquisition (DIA) co-fragments all peptides in a mass window, creating multiplexed spectra that make it difficult to localize phosphorylation sites on specific amino acid residues without pre-existing spectral libraries [s:005].
- **What Changed:** The authors developed a PTM-specific site localization algorithm for DIA that uses full isotopic patterns, fragment ion intensities, mass accuracy, and chromatographic correlation to calculate fractional site confidence scores [s:016].
- **What Moved:** DIA achieved 2.8% site localization error rate compared to 3.1% for DDA while identifying 153.8 sites versus 108 sites from synthetic phosphopeptides, with 40% higher site coverage [s:020].
- **One-Sentence Insight:** Combining fragment ion evidence with chromatographic peak shape correlation enables accurate site-specific phosphoproteomics in multiplexed DIA data without requiring spectral libraries [s:018].
- **The Trick:** Calculate site localization scores by summing all confirming fragment matches and subtracting all refuting fragment matches, weighted by feature quality, mass accuracy, and XIC correlation [s:018].
- **Counterfactual:** Without this algorithm, DIA would require project-specific spectral libraries containing known phosphosite positions, limiting discovery of novel or low-abundance phosphorylation events [s:039].

## 1. What Was the Problem?
Quantitative phosphoproteomics enables large-scale study of cell signaling networks, but traditional data-dependent acquisition (DDA) methods hit fundamental throughput limits [s:004]. DDA sequentially selects precursor ions for fragmentation, meaning it systematically misses low-abundance peptides and achieves poor reproducibility across replicates [s:010]. The majority of successful phosphoproteomics studies require days or weeks of LC-MS/MS measurements to analyze just a few cellular conditions with sufficient depth [s:004]. DIA emerged as an alternative that co-fragments all peptides within predefined mass-to-charge windows, systematically measuring all peptide ions regardless of intensity and overcoming DDA's precursor selection problem [s:005]. However, DIA's multiplexed fragment ion spectra require elaborate deconvolution algorithms, and critically, localizing phosphorylation sites to specific amino acid residues in DIA data remained unsolved [s:005]. Without accurate site localization, DIA phosphoproteomics cannot pinpoint which specific serine, threonine, or tyrosine residue is phosphorylated—a critical requirement for understanding kinase signaling networks and identifying functional phosphorylation events [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck in DIA phosphoproteomics is that co-fragmentation of multiple precursors creates complex, multiplexed MS/MS spectra where fragment ions from different peptides overlap [s:005]. Standard DIA software relies on pre-recorded spectral libraries that contain reference fragment ion patterns for identified peptides, but building these libraries for phosphoproteomics requires extensive prior DDA experiments [s:023]. Even with libraries, the multiplexed nature of DIA means that fragment ions must be extracted from complex backgrounds, and positional isomers (phosphopeptides differing only in which residue carries the phosphate group) produce nearly identical fragment masses [s:010]. DDA avoids this problem by isolating single precursors before fragmentation, but this sequential approach sacrifices throughput and reproducibility [s:010]. The authors identified that DIA actually provides additional information unavailable in DDA—specifically, full isotopic patterns for fragment ions and the ability to generate short elution chromatograms that correlate with targeted precursor peak shapes [s:016]. This extra information could theoretically enable accurate site localization, but no algorithm existed to exploit it [s:016].

## 3. What Solution Worked
The authors developed a PTM-specific site localization algorithm integrated into the Spectronaut DIA analysis pipeline [s:016]. The algorithm starts by detecting and classifying all potential peak groups for each peptide precursor, then enumerates all possible phosphorylation site combinations on-the-fly [s:018]. For each candidate site combination, the algorithm calculates unique fragment masses and matches them to individual site candidates, annotating each fragment as either confirming or refuting a specific site [s:018]. The final site localization score is calculated by summing all candidate scores that support a site and subtracting all fragments that refute it, with individual fragment scores incorporating feature quality, mass accuracy, and XIC correlation [s:018]. This approach achieves a fractional site confidence score for each site combination, enabling systematic filtering at defined confidence thresholds [s:018]. The authors validated this algorithm on synthetic phosphopeptides with known site localization, demonstrating 2.8% error rate at a 0.75 confidence cutoff—comparable to DDA analyzed with MaxQuant (3.1% error rate) but with 42% higher site coverage [s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Optimize DIA instrument settings:** Record spectral libraries at normalized collision energy (NCE) of 28 and analyze DIA runs at NCE of 25 for charge state 2, maximizing identification of differently charged precursors [s:011].
2. **Optimize mass window overlap:** Use 1 Th overlap between adjacent mass windows to balance quantitative accuracy and number of identifications [s:011].
3. **Detect and classify peak groups:** For each peptide precursor in the spectral library, identify all potential peak groups in the DIA data [s:018].
4. **Enumerate site candidates:** For each modified peptide, generate all possible phosphorylation site combinations on-the-fly [s:018].
5. **Calculate fragment masses:** Using combined site information, compute all unique fragment masses for each site candidate [s:018].
6. **Match fragments to sites:** Match calculated fragment masses to observed peaks, annotating each as confirming or refuting a specific site candidate [s:018].
7. **Score individual fragments:** Calculate fragment scores incorporating feature quality, mass accuracy, and XIC correlation with the targeted precursor peak shape [s:018].
8. **Calculate site localization scores:** Sum all candidate scores supporting a site and subtract all fragments refuting the site [s:018].
9. **Apply confidence threshold:** Calculate fractional site confidence score for each site combination and filter at 0.75 cutoff for Class I sites [s:018], [s:020].
10. **Quantify phosphopeptides:** Extract quantitative information from DIA data using peptide-centric analysis with library-based extraction recovery rates [s:010].
11. **Calculate stoichiometry:** Adapt 3D multiple regression model to label-free DIA data, integrating phosphopeptide, non-phosphorylated peptide, and protein intensities across multiple conditions [s:029].
12. **Validate on synthetic standards:** Test algorithm on 200 human tryptic phosphopeptides with known localization spiked into yeast background at 1×, 10×, 100×, and 1000× concentrations [s:019].

## 5. Concrete Walkthrough / Core Equation
Consider a tryptic phosphopeptide "AAAAPSK" with 5 possible phosphorylation sites (positions 4, 5, 6, 7, 8). The b-ion series fragments at each peptide bond, producing fragments like "AAAAP" (b5) and "AAAAPS" (b6) [d:toy_check]. If position 5 is phosphorylated, b5 through b8 will contain the phosphate, while b1-b4 will not. The algorithm calculates: confirming fragments = fragments containing the phosphate (b5, b6, b7, b8), refuting fragments = fragments NOT containing the phosphate but observed in the spectrum (b1, b2, b3, b4). For a competing hypothesis where position 6 is phosphorylated, b6-b8 confirm while b1-b5 refute. The site localization score for position 5 is: (sum of confirming fragment scores) - (sum of refuting fragment scores). If b5-b8 have scores [0.9, 0.85, 0.8, 0.75] and b1-b4 have scores [0.1, 0.15, 0.2, 0.25], then score(position 5) = (0.9 + 0.85 + 0.8 + 0.75) - (0.1 + 0.15 + 0.2 + 0.25) = 3.3 - 0.7 = 2.6 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Hypothesis 1: phosphorylation at position 5
# b5-b8 confirm (contain the phosphate), b1-b4 refute (do not contain it)
confirming_1 = np.array([0.9, 0.85, 0.8, 0.75])   # b5, b6, b7, b8
refuting_1   = np.array([0.1, 0.15, 0.2, 0.25])    # b1, b2, b3, b4

# Hypothesis 2: phosphorylation at position 6
# b6-b8 confirm, b1-b5 refute (b5 does NOT contain position 6)
confirming_2 = np.array([0.85, 0.8, 0.75])         # b6, b7, b8
refuting_2   = np.array([0.9, 0.15, 0.2, 0.25, 0.3])  # b1, b2, b3, b4, b5

# Site localization score = sum(confirming) - sum(refuting)
score_1 = np.sum(confirming_1) - np.sum(refuting_1)   # 3.30 - 0.70 = 2.60
score_2 = np.sum(confirming_2) - np.sum(refuting_2)   # 2.40 - 1.80 = 0.60

# Position 5 must score higher than position 6
assert score_1 > score_2, "Position 5 should score higher than position 6"
assert np.isclose(score_1, 2.6), f"Score for position 5 should be 2.6, got {score_1}"
assert np.isclose(score_2, 0.6), f"Score for position 6 should be 0.6, got {score_2}"
```

## 6. Verification & Where It Breaks
The authors validated their DIA phosphoproteomics workflow through multiple rigorous benchmarks [s:019]. First, they tested site localization accuracy on a library of 200 synthetic human phosphopeptides with known site positions, spiked into yeast background at varying concentrations (1×, 10×, 100×, 1000×) [s:019]. The DIA algorithm achieved 2.8% error rate at a 0.75 confidence cutoff, comparable to DDA's 3.1% error rate, but identified 153.8 sites on average versus 108 for DDA—a 42% improvement [s:020]. Critically, DIA maintained high identification rates across all dilutions, while DDA performance degraded significantly at low concentrations [s:020]. Second, they benchmarked quantification accuracy using mixed-species samples with controlled yeast-to-HeLa phosphopeptide ratios (0.25:1, 0.5:1, 1.5:1, 2:1) [s:013]. DIA achieved the highest precision and accuracy at all ratios tested, with mean squared error combining both positive bias and variance [s:014]. Third, they applied the method to a biological EGF signaling experiment in RPE1 cells treated with MEK inhibitors, identifying 13,934 phosphorylation sites with DIA versus 12,454 with DDA [s:024]. The method correctly identified known EGF-dependent AKT and ERK activation motifs, demonstrating biological validity [s:026]. However, the authors note limitations: optimal performance requires project-specific spectral libraries, which demand additional experimental effort [s:038]. Library-free direct DIA (dDIA) performs well but is inferior to library-based DIA [s:039]. Additionally, current DIA still samples only a few percent of the ion beam even with 48 windows, suggesting room for instrument improvements [s:039].
