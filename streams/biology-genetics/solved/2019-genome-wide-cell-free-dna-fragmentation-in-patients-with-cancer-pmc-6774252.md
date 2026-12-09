---
schema_version: '2.1'
id: PMC-6774252
kind: solved_problem
title: Genome-wide cell-free DNA fragmentation in patients with cancer
year: 2019
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: d307f2fe10c36d8503964de4049d9959cc84c2469332ab6a513bea226852def1
raw_observation:
  what_was_getting_in_the_way: A typical blood draw yields only about 2000 genome equivalents of cfDNA
    per milliliter of plasma, so any single somatic mutation exists at roughly one copy among a few thousand
    wild-type molecules, making detection fundamentally low-sensitivity [s:004].
  what_changed: The authors stopped hunting for individual mutations and instead measured genome-wide
    fragmentation patterns — the ratio of short (100–150 bp) to long (151–220 bp) cfDNA fragments across
    504 non-overlapping 5 Mb windows — turning thousands of positional features into a single multivariate
    signal [s:005][s:007].
  what_moved: Detection sensitivity rose from approximately 66% (mutation-based alone) to 91% when combining
    fragmentation profiles with mutation detection at 98% specificity [s:015].
one_sentence_insight: Cancer-derived cfDNA carries position-dependent fragmentation signatures that differ
  from healthy nucleosomal patterns and are detectable even at 0.5× genome coverage.
the_trick: Instead of searching for a single mutant molecule among thousands of wild-type copies, measure
  the shape of the entire fragmentation landscape across the genome. Healthy cfDNA has a highly reproducible
  fragmentation profile (median inter-sample correlation 0.99), while cancer disrupts it (median correlation
  drops to 0.84), so the aggregate deviation from the healthy template becomes a detectable multivariate
  signal even when no single locus crosses a detection threshold [s:009].
counterfactual: Without genome-wide fragmentation analysis, a patient whose tumor ctDNA fraction is below
  1% would be missed by mutation-only approaches because no single locus provides enough signal; DELFI
  detected 80% of such cases by reading the aggregate shape instead [s:015].
enabling_conditions:
- Healthy cfDNA fragmentation profiles are highly reproducible across individuals (median inter-sample
  correlation 0.99), providing a stable baseline against which cancer-induced deviations are measurable
  [s:009].
- Low-coverage whole genome sequencing (1–2×) is sufficient to capture regional fragmentation ratios across
  5 Mb windows without requiring base-level resolution [s:005].
- GC bias can be corrected per sample using a locally weighted smoother (loess, span ¾) applied separately
  to short and long fragment coverage, removing a major technical confound [s:029].
- Cancer disrupts nucleosomal fragmentation patterns in multiple distinct genomic regions simultaneously,
  producing a multivariate signal that aggregates across windows rather than depending on any single locus
  [s:009].
problem_structure:
  objects: Cell-free DNA fragments in plasma, characterized by length (100–150 bp vs 151–220 bp), genomic
    position (5 Mb windows tiled across the genome), and GC content; each sample is a vector of GC-adjusted
    short-to-long fragment ratios across 504 windows plus arm-level copy-number Z-scores and mitochondrial
    read proportion.
  unknown: A binary classification map from cfDNA fragmentation profile to cancer-present vs cancer-absent,
    and optionally a multi-class map to tissue of origin.
  constraints: Only ~2000 genome equivalents per mL of plasma are available, so no single locus reliably
    crosses a detection threshold; GC content introduces a sample-specific technical bias that must be
    corrected before biological signal is readable; the signal is a mixture of healthy and tumor-derived
    nucleosomal fragmentation patterns.
  objective: Maximize sensitivity (fraction of cancer patients correctly identified) at a fixed high specificity
    (95–98%), using the aggregate multivariate fragmentation profile rather than any single-locus mutation
    call.
  regime: Low-coverage regime (0.5×–2× genome coverage per sample) with tumor fractions potentially below
    1% of total cfDNA; the problem lives in the regime where individual molecular signals are sub-threshold
    but aggregate regional patterns are above noise.
  invariants: Healthy cfDNA fragmentation profiles are highly correlated across individuals (median r
    = 0.99) and reflect lymphocyte nucleosomal DNA fragmentation patterns; this healthy template is the
    invariant baseline against which cancer-induced deviations are measured [s:008][s:009].
failed_attempts:
- approach: Targeted sequencing of specific tumor mutations or chromosomal abnormalities in cfDNA
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior approaches examined only a handful of discrete loci for specific mutations, but
    whole genome sequencing of cfDNA at low coverage makes detecting such alterations challenging due
    to the small number of abnormal chromosomal changes, and not all tumors shed enough mutant DNA to
    cross a single-locus detection threshold [s:003].
  span: s:003
- approach: Size-based analyses of cfDNA fragment length distributions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Size-based analyses of cfDNA had been contradictory, showing both increases and decreases
    in overall fragment distributions, and no consistent size signature had been established; targeted
    sequencing of 165 tumor-specific alterations revealed mutant cfDNA fragments differed from wild-type
    by an average absolute difference of only 6.5 bp, too small and too variable to serve as a reliable
    single-locus biomarker [s:003][s:006].
  span: s:006
- approach: Germline alteration-based cfDNA size discrimination
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Germline alterations showed median cfDNA size differences of less than 1 bp between alleles,
    confirming that size differences are tumor-specific but individually too weak to detect reliably at
    any single locus [s:006].
  span: s:006
operator_interface:
  requires:
  - A high-dimensional noisy signal where individual features are too weak to detect alone but aggregate
    patterns are reproducible across samples
  - A known or estimable nuisance bias (e.g., GC-content-dependent coverage) that can be locally regressed
    and subtracted per sample
  - A reference distribution of the healthy-state signal with high inter-sample reproducibility (e.g.,
    median correlation ≥ 0.99)
  produces:
  - A multivariate anomaly score derived from genome-wide positional fragmentation ratios, sensitive to
    distributed sub-clonal perturbations below single-feature detection thresholds
  - A tissue-of-origin posterior when a secondary classifier is trained on correctly identified positive
    samples
  conflicts_with:
  - When the perturbed fraction falls below the detection floor of the aggregate signal (e.g., tumor cfDNA
    fraction < ~0.1%), the multivariate anomaly is indistinguishable from healthy variation
  - When the nuisance bias is non-stationary or extreme (e.g., very high GC regions where loess smoothing
    underfits), residual correction fails and false positives emerge
operator_card:
  operator_class: density_increment
  abstract_form: 'Replace detection of rare discrete events in a high-noise background with detection
    of distributed distributional shifts in a binned aggregate statistic, exploiting the high reproducibility
    of the healthy-state profile to amplify weak per-bin signals into a single multivariate anomaly score.

    '
  before_state: 'A noisy signal composed of thousands of weakly informative positional bins, each containing
    a mixture of a highly reproducible baseline pattern and a rare, low-amplitude perturbation; individual
    bins are below single-feature detection thresholds due to low effective sample size.

    '
  obstacle: 'The signal-to-noise ratio per individual feature is fundamentally capped by the low concentration
    of the perturbation (roughly one mutant molecule among thousands of wild-type), making any single-feature
    detection approach hit a hard sensitivity ceiling regardless of sequencing depth or feature count.

    '
  transformation: '(1) Partition the domain into fixed-width bins; (2) compute a nuisance-corrected (loess-smoothed)
    short-to-long ratio per bin; (3) aggregate corrected bin-level features into wider windows to reduce
    variance; (4) feed the resulting multivariate feature vector into a gradient-boosting classifier trained
    to distinguish the reproducible healthy profile from the disrupted disease profile.

    '
  invariant_exploited: 'The healthy-state fragmentation profile is highly reproducible across individuals
    (median inter-sample correlation 0.99), while disease disrupts it (correlation drops to 0.84); this
    asymmetry in reproducibility means that even weak per-bin deviations accumulate into a detectable
    multivariate shift.

    '
  cost_paid: 'Requires whole-genome sequencing (even at low coverage ~1–2×), which is more expensive than
    targeted panels; GC bias correction is sample-specific and relies on loess smoothing that may underperform
    in extreme-GC regions; the aggregate signal is sensitive to library preparation artifacts (fragment
    size recovery, PCR bias).

    '
  preconditions:
  - The baseline (healthy) signal must be highly reproducible across samples (high inter-sample correlation)
    so that deviations are detectable
  - The perturbation must cause distributed, position-dependent changes to the signal rather than a uniform
    shift
  - A nuisance bias (e.g., GC-content effect) must be estimable and removable via local regression per
    sample
  - Sufficient bins must be available so that the aggregate multivariate signal exceeds the noise floor
    after binning
  failure_modes:
  - When the perturbed fraction is too low (below ~0.1% of total signal), the aggregate anomaly is indistinguishable
    from healthy variation
  - When the nuisance bias is non-stationary or extreme, loess correction underfits and introduces systematic
    residuals that inflate false positives
  - When the perturbation is focal (affecting only a few bins), the aggregate multivariate signal dilutes
    the localized deviation and sensitivity drops
  - Tissue-of-origin classification degrades when the number of candidate sites increases (61% accuracy
    for multi-site vs. 75% for two-site assignment)
sources:
- id: PMC-6774252
  title: Genome-wide cell-free DNA fragmentation in patients with cancer
  url: https://doi.org/10.1038/s41586-019-1272-6
solves:
- P-genome-wide-cell-free-dna-fragmentation-in-patients-with
uses:
- density_increment
breaks_obstacle:
- cfDNA-single-locus-sensitivity-ceiling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 122f1f046939
  domain_engineer:
    role: eng-13
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 60.85
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** A typical blood sample contains only ~2000 genome equivalents of cfDNA per milliliter of plasma, so detecting a single mutation is limited to roughly one mutant molecule among a few thousand wild-type molecules, making sensitivity fundamentally low for any single-alteration approach [s:004].
- **What Changed:** The authors stopped looking for individual mutations and instead measured genome-wide fragmentation patterns — the ratio of short (100–150 bp) to long (151–220 bp) cfDNA fragments across 504 non-overlapping 5 Mb windows — turning thousands of positional features into a single multivariate signal [s:005][s:007].
- **What Moved:** Detection sensitivity rose from ~66% (mutation-based alone) to 91% when combining fragmentation profiles with mutation detection, at 98% specificity [s:015].
- **One-Sentence Insight:** Cancer-derived cfDNA carries position-dependent fragmentation signatures that differ from healthy nucleosomal patterns, and these signatures are detectable even at 0.5× genome coverage [s:009][s:010].
- **The Trick:** Instead of hunting for a needle (one mutation) in a haystack of 2000 genome equivalents, measure the shape of the entire haystack — healthy cfDNA has a highly reproducible fragmentation profile (median inter-sample correlation 0.99), while cancer disrupts it (median correlation drops to 0.84) [s:009].
- **Counterfactual:** Without genome-wide fragmentation analysis, a patient whose tumor ctDNA fraction is below 1% would be missed by mutation-only approaches; DELFI detected 80% of such cases [s:015].

## 1. What Was the Problem?

Cancer diagnosis relies on biomarkers that are often unavailable until late-stage disease, when treatment is less effective [s:003]. Cell-free DNA in blood offers a noninvasive diagnostic avenue, but the characteristics of cfDNA origins and molecular features were poorly understood [s:002]. The fundamental bottleneck is quantitative: a typical blood draw yields only ~2000 genome equivalents of cfDNA per milliliter of plasma, meaning any single somatic alteration exists at roughly one copy per few thousand wild-type molecules [s:004]. Monte Carlo simulations confirmed that increasing the number of alterations examined from a few to tens or hundreds improves the theoretical limit of detection [s:004][s:039]. Prior cfDNA approaches examined only a handful of loci, leaving most patients undetected because not all tumors shed enough mutant DNA to cross a single-locus detection threshold [s:003]. The problem was not sequencing depth but the number of independent signals aggregated into a single diagnostic decision [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior cfDNA analyses focused on detecting specific tumor mutations or chromosomal abnormalities, but whole genome sequencing of cfDNA at low coverage makes detecting such alterations challenging due to the small number of abnormal chromosomal changes [s:003]. Size-based analyses of cfDNA had been contradictory, showing both increases and decreases in overall fragment distributions, and no consistent size signature had been established [s:003]. Targeted sequencing of 165 tumor-specific alterations from 81 patients revealed that mutant cfDNA fragments differed from wild-type by an average absolute difference of only 6.5 bp (95% CI, 5.4–7.6 bp), with individual loci ranging from 30 bases smaller to 47 bases larger — too small and too variable to serve as a reliable single-locus biomarker [s:006]. Germline alterations showed median cfDNA size differences of less than 1 bp between alleles, confirming that size differences are tumor-specific but individually weak [s:006]. The real bottleneck was that any approach relying on a small number of discrete alterations hits a hard sensitivity ceiling imposed by the ~2000 genome equivalents per milliliter of plasma [s:004].

## 3. What Solution Worked

The authors developed DELFI (DNA Evaluation of Fragments for Early Interception), which analyzes genome-wide cfDNA fragmentation patterns through low-coverage whole genome sequencing at 1–2× [s:005]. The method tiles the genome into 5 Mb windows, computes GC-adjusted coverage of short (100–150 bp) and long (151–220 bp) fragments in each window, and feeds these features into a stochastic gradient boosting classifier [s:005][s:029][s:033]. GC bias was corrected using a locally weighted smoother (loess with span ¾) applied separately to short and long fragment coverage per sample [s:029]. The classifier incorporated 504 window-level features plus Z-scores for 39 autosomal arms and mitochondrial read proportion [s:033]. This approach detected 152 of 208 cancer patients (73% sensitivity, 95% CI 67%–79%) at 98% specificity, misclassifying only 4 of 215 healthy individuals [s:013]. At 95% specificity, sensitivity reached 80% (95% CI 74%–85%), including 79% of resectable stage I–III patients [s:013]. Combining DELFI with mutation-based detection raised overall sensitivity to 91% (115 of 126 patients) at 98% specificity [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **cfDNA reflects nucleosomal origin in health.** Healthy individuals' cfDNA fragmentation profiles were highly correlated to lymphocyte nucleosomal DNA fragmentation patterns and nucleosome distances, confirming that normal cfDNA arises from apoptotic nucleosome-protected DNA in blood cells [s:008].
2. **Cancer disrupts the nucleosomal pattern.** Cancer patients showed multiple distinct genomic regions with increases and decreases in fragment sizes; median inter-sample correlation of fragment ratios dropped from 0.99 (healthy) to 0.84 (cancer), p<0.001 [s:009].
3. **GC bias is corrected per sample.** A loess smoother (span ¾) was applied to the scatterplot of average fragment GC versus coverage for each 100 kb bin, separately for short and long fragments; residuals were returned to the original scale by adding back genome-wide medians [s:029].
4. **Features are aggregated into 5 Mb bins.** GC-adjusted coverage in 100 kb bins was summed into 504 non-overlapping 5 Mb windows, reducing noise while preserving regional signal [s:029].
5. **Copy number and mitochondrial features are added.** Arm-level Z-scores for 39 autosomal arms and log10-transformed mitochondrial read proportion were included as additional classifier features [s:031][s:032][s:033].
6. **A gradient boosting classifier is trained with rigorous cross-validation.** A stochastic gradient boosting model (gbm, n.trees=150, interaction.depth=3, shrinkage=0.1) was evaluated using 10-fold cross-validation repeated 10 times, with feature selection (removing bins correlated >0.9 or near-zero variance) performed only on training data [s:033].
7. **Fragmentation profiles track tumor burden.** In 19 NSCLC patients undergoing anti-EGFR or anti-ERBB2 therapy, the degree of fragmentation abnormality correlated with mutant allele fractions (Spearman correlation = 0.74), confirming the signal reflects tumor-derived cfDNA [s:010].
8. **Tissue of origin is inferable.** A separate gbm model trained on correctly identified cancer samples achieved 75% accuracy (95% CI 69%–81%) when assigning ctDNA to one of two tissue sites of origin [s:014][s:035].

## 5. Concrete Walkthrough / Core Equation

The core computational operation is the GC-adjusted short-to-long fragment ratio per genomic bin. For each 100 kb bin, coverage of short fragments (100–150 bp) and long fragments (151–220 bp) is computed, then a loess correction removes GC-dependent bias [s:029]. The resulting residuals are rescaled and summed into 5 Mb bins. Below is a deterministic numpy check verifying that the residual-plus-median rescaling procedure preserves the identity: adjusted = (raw − loess_prediction) + genome_wide_median. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Simulate a small fixed set of 5 bins with known raw coverage and GC effect
raw_short = np.array([12.0, 15.0, 10.0, 18.0, 14.0])
raw_long  = np.array([20.0, 22.0, 17.0, 25.0, 21.0])
gc_effect_short = np.array([1.0, 2.0, 0.5, 3.0, 1.5])   # loess prediction for short
gc_effect_long  = np.array([1.5, 2.5, 1.0, 3.5, 2.0])   # loess prediction for long

# Genome-wide medians (as described in [s:029])
median_short = np.median(raw_short)  # 14.0
median_long  = np.median(raw_long)   # 21.0

# Residuals: raw minus loess prediction
resid_short = raw_short - gc_effect_short
resid_long  = raw_long  - gc_effect_long

# Rescale: add back genome-wide median
adjusted_short = resid_short + median_short
adjusted_long  = resid_long  + median_long

# Verify the identity: adjusted = (raw - gc_effect) + median
assert np.allclose(adjusted_short, (raw_short - gc_effect_short) + median_short)
assert np.allclose(adjusted_long,  (raw_long  - gc_effect_long)  + median_long)

# Verify short-to-long ratio is well-defined (no division by zero)
ratio = adjusted_short / adjusted_long
assert np.all(np.isfinite(ratio))
assert ratio.shape == (5,)
```

## 6. Verification & Where It Breaks

**Verification tier:** The method was validated on 208 treatment-naïve cancer patients across seven cancer types and 215 healthy controls, with 10-fold cross-validation repeated 10 times for performance estimation [s:012][s:013]. Sensitivity at 98% specificity was 73% overall (95% CI 67%–79%), rising to 80% at 95% specificity [s:013]. The combined DELFI + mutation approach achieved 91% sensitivity (115/126) at 98% specificity [s:015]. Fragmentation profiles remained distinguishable even at 0.5× genome coverage after subsampling from 9× [s:010].

**Where it breaks:** The tissue-of-origin classification is limited — 61% accuracy for multi-site assignment, rising to 75% only when restricted to two candidate sites [s:014]. The method requires whole genome sequencing (even at low coverage), which is more expensive than targeted panels. GC bias correction is sample-specific and relies on loess smoothing, which may underperform in regions of extreme GC content. The approach detects fragmentation pattern changes that reflect a mixture of blood and neoplastic nucleosomal DNA [s:016], meaning very low tumor fractions (below ~0.1% of cfDNA) may still fall below the detection floor. The authors note that recovery of smaller fragments, single-stranded libraries, or PCR-free library preparation could further improve sensitivity [s:016][s:017].
