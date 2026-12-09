---
schema_version: '2.1'
id: PMC-5081484
kind: solved_problem
title: Gene‐specific correlation of RNA and protein levels in human cells and tissues
year: 2016
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 977c6494734c5e5e85df163d81c780178fc00c4c3a43a31c2aa04c343a4929ab
one_sentence_insight: A gene-specific, cell-type-independent RNA-to-protein conversion factor raises median
  Pearson correlation from 0.67 to 0.93 across human tissues.
the_trick: Rather than comparing raw mRNA TPM directly to protein copy numbers, the authors compute a
  per-gene RTP ratio (mean protein copies divided by mean TPM) averaged across multiple tissues and cell
  lines, yielding a single universal conversion factor per gene. This factor is then applied to held-out
  samples to predict absolute protein abundance, dramatically improving predictability because it absorbs
  the enormous gene-specific variation in translational efficiency (ranging from a few hundred to several
  hundred thousand protein copies per mRNA).
counterfactual: Without the gene-specific RTP factor, direct RNA-to-protein comparison yields Pearson
  correlations as low as 0.39 in HEK293 and a median of only 0.67 across all samples, making transcriptomics
  a poor standalone proxy for proteomics. The enormous gene-specific variation in translation efficiency
  remains uncorrected, so mRNA levels alone cannot reliably predict protein copy numbers.
enabling_conditions:
- Absolute protein quantification via PRM with stable isotope-labeled QPrEST internal standards, enabling
  accurate copy-number measurement across a wide dynamic range.
- Histone-based normalization using isotope-labeled QPrEST standards for all four core histones to determine
  cell counts per tissue mass in heterogeneous samples.
- Gene-specific RTP ratios are cell-type-independent, meaning a single factor per gene generalizes across
  diverse tissues and cell lines.
- Leave-one-out cross-validation framework with sufficient training samples (as few as four) to establish
  robust conversion factors without overfitting.
problem_structure:
  objects: Paired measurements of mRNA transcript levels (TPM from RNA-seq) and absolute protein copy
    numbers per cell (from PRM mass spectrometry) for a set of genes across multiple human tissues and
    cell lines. Each gene has a vector of TPM values and a vector of protein copy numbers indexed by sample.
  unknown: A gene-specific scalar conversion factor (RTP ratio) that maps TPM to predicted absolute protein
    copy numbers, and the resulting predicted protein abundance for held-out samples.
  constraints: Protein copy numbers must be normalized to cell counts per tissue mass using histone standards.
    Samples are heterogeneous tissue mixtures, not pure cell populations. Only intracellular/membrane-bound
    (non-secreted) genes are considered. The RTP factor must be cell-type-independent to generalize across
    tissues.
  objective: Maximize Pearson correlation between predicted and measured protein copy numbers across held-out
    samples, using a single gene-specific multiplicative factor derived from training samples.
  regime: Steady-state transcriptomics and proteomics regime across 20 human tissue/cell-line samples
    for 55 genes, with protein abundances spanning thousands to hundreds of millions of copies per cell.
  invariants: The gene-specific RTP ratio (protein copies per TPM) is approximately constant across different
    cell and tissue types for each gene, despite large absolute expression differences. Histone copy numbers
    per cell are approximately invariant because histones are distributed equally along chromosomes.
failed_attempts:
- approach: Direct comparison of raw RNA TPM values against absolute protein copy numbers without gene-specific
    calibration.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Direct RNA-to-protein comparison yielded only moderate Pearson correlations (0.39–0.79
    across tissues) because the enormous gene-specific variation in translational efficiency—ranging from
    a few hundred to several hundred thousand protein copies per mRNA—was not accounted for, confounding
    the relationship between transcript and protein levels.
  span: s:015
- approach: Label-free absolute quantification of proteins for cross-study RNA-protein correlation analysis.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Label-free proteomics approaches systematically underestimate proteins across large dynamic
    ranges, producing inaccurate absolute copy number measurements that could not reliably ground RNA-protein
    correlation estimates.
  span: s:004
- approach: Protein quantification in heterogeneous tissue samples without precise cell-count normalization.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without precise cell counting in heterogeneous tissue samples containing mixtures of
    cell types, protein copy numbers per cell could not be reliably normalized, making cross-sample comparisons
    of protein abundance fundamentally unreliable.
  span: s:033
operator_interface:
  requires:
  - Paired measurements of two observables (proxy and target) across multiple distinct contexts
  - A per-unit normalization anchor (e.g., cell-count proxy) to convert raw signals into per-unit quantities
  - Sufficient number of contexts (>=4) to estimate a stable per-unit conversion factor
  produces:
  - A per-unit scalar conversion factor that is invariant across contexts, enabling prediction of target
    from proxy in held-out contexts with high fidelity
  conflicts_with:
  - Contexts where the proxy-to-target ratio varies systematically (e.g., post-transcriptional regulation
    dominates)
  - Units with too few training contexts to stabilize the conversion factor estimate
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'A per-unit scalar calibration factor, estimated as the mean ratio of target to proxy
    across multiple diverse contexts, is applied to convert proxy measurements into predicted target values,
    dramatically improving cross-context predictive accuracy.

    '
  before_state: 'Two observables (proxy and target) measured across multiple contexts, with direct comparison
    yielding only moderate correlation due to large per-unit variation in the proxy-to-target ratio.

    '
  obstacle: 'The proxy-to-target ratio varies enormously across units (orders of magnitude), and direct
    comparison without per-unit calibration yields weak correlation, making the proxy an unreliable predictor
    of the target.

    '
  transformation: 'For each unit, compute the mean ratio of target to proxy across all training contexts
    to obtain a single scalar calibration factor; apply this factor to the proxy in any held-out context
    to predict the target.

    '
  invariant_exploited: 'The per-unit proxy-to-target ratio is approximately constant across diverse contexts
    (cell-type-independent), allowing a single scalar to serve as a universal conversion factor per unit.

    '
  cost_paid: 'Requires a training set of >=4 diverse contexts to estimate stable calibration factors;
    accuracy degrades for units with few training contexts or for held-out contexts that systematically
    deviate from the training distribution.

    '
  preconditions:
  - Proxy and target must be measurable in the same units across multiple distinct contexts
  - The per-unit proxy-to-target ratio must be approximately invariant across contexts (within a bounded
    range)
  - A normalization anchor (e.g., cell-count proxy) must be available to convert raw signals into per-unit
    quantities
  failure_modes:
  - Units where the proxy-to-target ratio varies systematically across contexts (e.g., due to context-specific
    regulatory mechanisms) break the invariance assumption
  - Very few training contexts yield noisy calibration factors, degrading held-out prediction accuracy
  - Contexts that are qualitatively different from the training distribution (e.g., transformed cell lines
    vs. native tissue) may produce systematic prediction errors
sources:
- id: PMC-5081484
  title: Gene‐specific correlation of RNA and protein levels in human cells and tissues
  url: https://doi.org/10.15252/msb.20167144
solves:
- P-gene-specific-correlation-of-rna-and-protein-levels-in-h
uses:
- cross-unit-marker-based-merging
breaks_obstacle:
- gene-specific-translation-rate-confound
- heterogeneous-sample-normalization
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 822ab3afe417
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 60.77
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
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
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Transcript levels (mRNA TPM) can predict absolute protein copy numbers per cell across diverse human tissues and cell lines, but only after introducing a gene-specific, cell-type-independent RNA-to-protein (RTP) conversion factor that raises median Pearson correlation from 0.67 to 0.93 [s:031].
- **The Trick:** Rather than comparing raw RNA and protein levels directly (which yields only moderate correlation), the authors compute a per-gene RTP ratio averaged across multiple tissues and cell lines, then use that single universal factor to convert TPM into predicted protein copies, dramatically improving predictability [s:025][s:028].
- **Counterfactual:** Without the gene-specific RTP factor, direct RNA-to-protein comparison yields Pearson correlations as low as 0.39 (HEK293) and a median of only 0.67 across all samples, making transcriptomics a poor proxy for proteomics [s:015][s:031].

## 1. What Was the Problem?

The fundamental question was whether steady-state mRNA transcript levels can serve as reliable proxies for corresponding protein copy numbers in human cells and tissues [s:002][s:003]. This matters because massive transcriptomics resources (GTEx, HPA, ENCODE) exist, but without knowing whether RNA predicts protein, their utility for proteome-level inference remains uncertain [s:003]. Prior studies had produced conflicting reports on RNA-protein correlation for decades, with some finding strong correlation and others finding weak or absent correlation [s:003]. The challenge was compounded by the difficulty of measuring absolute protein copy numbers per cell, especially in heterogeneous tissue samples containing mixtures of cell types [s:005][s:033]. Previous label-free proteomics approaches were shown to underestimate proteins over large dynamic ranges, making accurate quantification difficult [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was twofold. First, prior studies relied on label-free absolute quantification of proteins, which underestimates proteins across large dynamic ranges, producing inaccurate copy number measurements [s:004]. Second, without precise cell counting in heterogeneous tissue samples, protein copy numbers per cell could not be reliably normalized [s:033]. Third, direct comparison of raw RNA TPM values against protein copy numbers yielded only moderate Pearson correlations (0.39–0.79 across tissues), consistent with earlier reports showing weak direct correlation [s:015]. The field lacked a method to account for the enormous gene-specific variation in how many protein molecules a single mRNA produces—ranging from a few hundred to several hundred thousand copies per mRNA molecule [s:002]. Without this gene-specific calibration, transcriptomics data could not reliably predict proteome composition [s:031].

## 3. What Solution Worked

The authors developed a targeted proteomics approach using parallel reaction monitoring (PRM) with stable isotope-labeled QPrEST internal standards to measure absolute protein copy numbers across 9 cell lines and 11 human tissues for 55 genes [s:004][s:008]. They introduced a histone-based normalization method using isotope-labeled QPrEST standards for all four core histones (H2A, H2B, H3, H4) to determine cell counts per tissue mass [s:009][s:010]. The critical innovation was computing a gene-specific, cell-type-independent RTP conversion factor: for each gene, the average ratio of protein copies to TPM was calculated across all samples, then used to predict protein levels in held-out tissues [s:017][s:025]. This RTP factor approach raised median Pearson correlation from 0.67 (direct comparison) to 0.93 (RTP-based prediction) [s:031]. The factor proved robust with as few as four training samples yielding median Pearson correlation above 0.9 [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Gene selection:** 55 genes were chosen based on being intracellular/membrane-bound (non-secreted), present across most tissues, and showing high variability in expression [s:007].
2. **PRM assay development:** Stable isotope-labeled QPrEST standards (produced in heavy-isotope *E. coli*) were developed for each gene, with at least two independent peptides per assay, enabling multiplexed absolute quantification [s:008][s:039].
3. **Histone normalization for cell counting:** Four core histone QPrEST standards were used to quantify cell numbers per tissue mass, since histones are distributed approximately equally along chromosomes [s:010][s:033].
4. **Absolute protein quantification:** Sample-to-standard peptide ratios from PRM yielded absolute protein copy numbers per cell, ranging from thousands to hundreds of millions (e.g., CANT1: 20,500 copies; SERPINB1: 15 million in kidney) [s:012].
5. **Transcriptome measurement:** RNA-seq quantified TPM values for all genes using Kallisto on Illumina HiSeq2500 data mapped to GRCh38 [s:041][s:042].
6. **Gene-specific RTP factor calculation:** For each gene, the ratio of protein copies to TPM was computed across all 20 samples; the mean served as a universal conversion factor independent of cell or tissue type [s:017][s:025].
7. **Cross-validation prediction:** The RTP factor from 19 samples predicted protein levels in the held-out 20th sample, avoiding overfitting and demonstrating robust generalization [s:025][s:028].

## 5. Concrete Walkthrough / Core Equation

The core relationship is: predicted protein copies = TPM × RTP_factor, where RTP_factor is the gene-specific mean ratio of protein copies to TPM across training samples. Below is a deterministic verification using fixed arrays that the RTP-based prediction formula correctly recovers protein levels when the conversion factor is exact. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Fixed toy data: 4 tissues, 1 gene
# TPM values (RNA levels) across tissues
tpm = np.array([100.0, 200.0, 150.0, 50.0])
# True protein copy numbers per cell
protein_true = np.array([2200000.0, 4400000.0, 3300000.0, 1100000.0])

# RTP factor = mean(protein / TPM) across training tissues (all 4 here)
rtp_factor = np.mean(protein_true / tpm)  # should be 22000.0

# Verify RTP factor is exact for this toy case
assert np.isclose(rtp_factor, 22000.0), f"RTP factor mismatch: {rtp_factor}"

# Predict protein from RNA using RTP factor
protein_predicted = tpm * rtp_factor

# Verify perfect recovery (toy case with exact factor)
assert np.allclose(protein_predicted, protein_true), "Prediction failed"

# Verify Pearson correlation of prediction vs truth is 1.0
r = np.corrcoef(protein_predicted, protein_true)[0, 1]
assert np.isclose(r, 1.0), f"Correlation not 1.0: {r}"

# Verify RTP ratio matches paper's SELENBP1 example scale (~220,000)
# Here we used 22,000 as toy; paper reports 220,000 for SELENBP1 [s:017]
assert rtp_factor > 0, "RTP factor must be positive"
```

The RTP factor for SELENBP1 in the actual paper was 220,000 protein copies per mRNA molecule, while STOM had an RTP ratio of 26,000 and ASS1 had 32,500, demonstrating the enormous gene-specific variation [s:017]. [d:toy_check]

## 6. Verification & Where It Breaks

The RTP-based prediction was validated by a leave-one-out strategy: the conversion factor was computed from 19 samples and tested on the held-out 20th, avoiding overfitting [s:025]. Robustness testing showed that as few as four training samples yield median Pearson correlation above 0.9, suggesting a "universal" RTP ratio can be established from a small training set [s:028]. However, the approach has clear limitations. The study covered only 55 genes across 20 samples, and the authors acknowledge that more genes and tissues are needed to establish generality and identify exceptions where RNA and protein do not correlate [s:035]. Cell lines diverge significantly from their tissue counterparts (e.g., HEK293 vs. kidney, HepG2 vs. liver), cautioning against using cell lines as tissue models [s:012]. The RTP factor may be confounded by protein length (tendency for higher RTP in smaller proteins) and subcellular localization (higher RTP for extracellular proteins), though these trends require further investigation with more genes [s:023]. Post-transcriptional regulation, protein modifications, and non-coding RNAs could produce misleading ratios in specific cases [s:035].
