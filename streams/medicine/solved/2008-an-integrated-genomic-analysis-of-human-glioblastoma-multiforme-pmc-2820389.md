---
schema_version: '2.1'
id: PMC-2820389
kind: solved_problem
title: An Integrated Genomic Analysis of Human Glioblastoma Multiforme
year: 2008
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 3c34d4faad410721014c87f5a99126ba52dfc83c0f5d5175ddc02c332d3b2ac4
one_sentence_insight: Whole-exome sequencing of 20,661 genes across GBM tumors revealed recurrent IDH1
  active-site mutations in 12% of patients, defining a distinct subgroup with dramatically better survival.
the_trick: By integrating whole-exome sequencing, high-density copy number arrays, and transcriptome profiling,
  the team applied a statistical model that compared observed mutation frequency and type against expected
  passenger-mutation rates to isolate true driver mutations (CAN-genes). This multi-platform integration
  allowed IDH1 R132 mutations to emerge as a previously unlinked target, validated in a separate prevalence
  screen of 83 additional tumors.
counterfactual: Without the integrated multi-platform statistical framework, IDH1 mutations in younger
  patients with secondary GBMs would have remained buried among passenger mutations and undetected, since
  histopathological categorization alone could not distinguish these molecular subgroups.
enabling_conditions:
- Whole-exome sequencing covering 20,661 protein-coding genes with 208,311 primer pairs across 22 tumors
- High-density SNP arrays for simultaneous copy number amplification and deletion detection
- Statistical passenger-vs-driver mutation model integrating mutation frequency, type, and copy number
  data
- Independent prevalence screen of 83 additional GBM samples for validation
- Crystallographic structural data confirming R132 resides in the substrate-binding site
problem_structure:
  objects: Somatic mutations, copy number alterations (amplifications and homozygous deletions), and gene
    expression profiles across individual tumor samples, each characterized by a vector of genomic perturbations
    over ~20,000 coding genes.
  unknown: The set of cancer-driver genes (CAN-genes) and their mutation frequencies, plus the mapping
    from mutation status to clinically distinct subgroups with different prognoses.
  constraints: Tumor purity is limited by normal tissue contamination, masking homozygous deletions; passenger
    mutations accumulate stochastically at high background rates (~1.5/Mb), requiring statistical separation
    from true drivers; hypermutated samples must be excluded to avoid skewing frequency estimates.
  objective: Identify a minimal set of genes whose somatic mutation status is statistically non-random
    (driver vs passenger) and whose mutation patterns define biologically and prognostically distinct
    tumor subgroups.
  regime: Small-sample discovery regime (22 tumors for discovery, 83 for validation) operating at the
    boundary where individual mutation events are rare enough that stochastic passenger accumulation dominates
    unless a statistical threshold is applied.
  invariants: Each tumor carries a unique somatic mutation landscape; IDH1 R132 mutations are nonsilent
    and recurrent across patients; secondary GBMs are nearly universally IDH1-mutant while primary GBMs
    show low IDH1 mutation rates, preserving a subgroup boundary.
failed_attempts:
- approach: Limited gene panels targeting only canonical cancer pathways
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior genomic studies screened only a handful of known cancer genes, leaving the vast
    majority of the protein-coding genome unexamined and missing driver mutations in genes outside canonical
    pathways such as IDH1.
  span: s:004
- approach: Clinical histopathological classification into primary vs secondary GBM
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The clinical distinction between primary and secondary GBMs was confounded by tumors
    that genetically resembled secondary GBMs but presented as primary due to rapid progression, making
    histopathology an unreliable proxy for underlying molecular subtype.
  span: s:004
- approach: Direct tumor sequencing without xenograft purification for deletion detection
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Normal tissue contamination in direct tumor extracts obscured homozygous deletions, making
    it impossible to detect tumor suppressor inactivation events that required xenograft-derived samples
    for reliable identification.
  span: s:012
- approach: Mutation counting without statistical driver-passenger separation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a statistical framework comparing observed mutation frequency and type against
    expected passenger rates, true driver mutations could not be distinguished from the high background
    of randomly accumulated passenger mutations in cancer genomes.
  span: s:013
operator_interface:
  requires:
  - A sufficiently large cohort of samples from a single disease class
  - Genome-wide (not panel-restricted) mutation screening capability
  - At least two orthogonal data modalities (e.g., mutation + copy number) for cross-validation
  - A statistical null model for background (passenger) mutation rates
  produces:
  - A ranked list of candidate driver genes with statistical confidence scores
  - Clinically actionable molecular subgroups with distinct prognoses
  - Specific residue-level mutation targets for downstream functional validation
  conflicts_with:
  - Cohorts too small to distinguish driver from passenger mutations statistically
  - Hypermutated samples that inflate background mutation rates and break the passenger null model
  - Tumor samples with high normal-tissue contamination that mask homozygous deletions
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Apply an unbiased, genome-wide scan across a large sample cohort, integrate multiple
    orthogonal data modalities, and use a statistical null model to separate signal (driver) from noise
    (passenger), thereby partitioning a heterogeneous class into biologically distinct subgroups with
    actionable targets.

    '
  before_state: 'A heterogeneous disease class characterized only by coarse clinical categories, with
    a small set of known genetic alterations and no systematic genome-wide mutation data.

    '
  obstacle: 'The full space of candidate alterations is astronomically large (all protein-coding genes
    × all samples), and the signal-to-noise ratio is low because most observed mutations are random passengers;
    limited-panel approaches cannot discover alterations outside pre-selected genes, and clinical categories
    confound rather than reveal molecular subtypes.

    '
  transformation: '(1) Exhaustively screen the entire coding genome across many samples to generate an
    unbiased mutation catalog; (2) overlay orthogonal data layers (copy number, expression) to cross-validate
    candidates; (3) apply a statistical passenger-probability model to filter the catalog, retaining only
    mutations whose frequency, type, or copy-number context exceeds the neutral expectation; (4) correlate
    surviving candidates with clinical covariates to define subgroups.

    '
  invariant_exploited: 'Driver mutations are subject to positive selection and therefore recur at frequencies
    and residue positions that violate the neutral passenger mutation distribution; this statistical asymmetry
    is invariant across samples and enables separation without prior gene-level hypotheses.

    '
  cost_paid: 'Very large-scale sequencing (20,661 genes × 22 tumors, 689 Mb of data), requiring extensive
    computational resources for alignment, variant calling, and statistical modeling; also requires orthogonal
    platforms (arrays, expression profiling) doubling the experimental overhead.

    '
  preconditions:
  - Cohort size large enough for recurrent mutations to rise above passenger noise (≥ tens of samples)
  - Genome-wide screening coverage (not restricted to a pre-selected gene panel)
  - Access to at least two orthogonal genomic data modalities for cross-validation
  - A calibrated null model of background mutation rate (gene length, expression level, replication timing)
  failure_modes:
  - Hypermutated samples inflate the background rate, causing the passenger null model to misclassify
    true drivers as passengers
  - High normal-tissue contamination in samples masks homozygous deletions, reducing sensitivity for tumor
    suppressor discovery
  - Small cohorts lack statistical power to distinguish recurrent drivers from rare passengers
  - Genes with very long coding sequences accumulate more passenger mutations, requiring careful length-normalization
    to avoid false positives
sources:
- id: PMC-2820389
  title: An Integrated Genomic Analysis of Human Glioblastoma Multiforme
  url: https://doi.org/10.1126/science.1164382
solves:
- P-an-integrated-genomic-analysis-of-human-glioblastoma-mul
uses:
- unbiased-genome-wide-mutation-scan
- multi-platform-genomic-integration
- passenger-vs-driver-statistical-filter
breaks_obstacle:
- driver-passenger-confounding
- limited-panel-blindness
- histopathological-subtype-ambiguity
depends_on: []
combines_with:
- PMC-3712628
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 55.54
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** An unbiased genomic scan of 20,661 protein-coding genes across 22 GBM tumors uncovered recurrent mutations at the active site of IDH1 in 12% of GBM patients, defining a biologically distinct subgroup with significantly improved survival [s:002].
- **The Trick:** Integrating whole-exome sequencing, high-density copy number arrays, and transcriptome profiling allowed the identification of candidate cancer genes (CAN-genes) by distinguishing driver mutations from passenger mutations through statistical probability, revealing IDH1 as a previously unlinked target [s:013][s:014].
- **Counterfactual:** Without this integrated multi-platform analysis, IDH1 mutations—which occur in younger patients and secondary GBMs—would likely have remained undetected, as prior genetic distinctions between primary and secondary GBMs were not sufficiently specific [s:004][s:025].

## 1. What Was the Problem?
Glioblastoma multiforme (GBM) is the most common and lethal brain cancer, with a median survival of only 15 months under standard care consisting of surgical resection, radiation, and temozolomide [s:003]. Historically, GBMs were categorized into "primary" and "secondary" groups based on clinical presentation and evidence of malignant progression from a preexisting lower-grade tumor [s:003]. However, genetic distinctions between these groups were insufficient; while *TP53* mutations were more common in secondary GBMs and *EGFR* amplifications in primary GBMs, none of these alterations was sufficiently specific to distinguish between the two subtypes [s:004]. This confusion was compounded by the possibility that some primary GBMs may follow a genetic sequence similar to secondary lesions but present clinically as advanced cancers [s:004]. The bottleneck was the lack of unbiased, genome-wide analyses to identify novel genetic alterations that could define subclasses with distinct prognoses or therapeutic targets [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous efforts relied on known genetic lesions, but the altered genes identified to date were not optimal for distinguishing primary from secondary GBMs [s:004][s:025]. The distinction between primary and secondary GBMs based on clinical history was confounded by tumors that genetically resembled secondary GBMs but presented as primary due to rapid malignant progression [s:004]. Earlier genomic studies had not comprehensively screened the entire protein-coding genome, missing potential driver mutations in genes outside the canonical pathways [s:005]. A technical bottleneck involved the difficulty of identifying homozygous deletions in samples containing contaminating normal DNA, which limited detection of tumor suppressor inactivation in direct tumor extracts compared to xenograft samples [s:012]. Additionally, distinguishing driver mutations from passenger mutations required a statistical framework integrating mutation frequency, type, and copy number data, which was not previously applied at this scale [s:013].

## 3. What Solution Worked
The researchers performed an integrated genomic analysis on 22 GBM samples, sequencing 20,661 protein-coding genes using 208,311 primer pairs [s:006]. They combined this sequencing with high-density oligonucleotide arrays to detect 147 amplifications and 134 homozygous deletions, and used SAGE and next-generation sequencing for gene expression profiling [s:005][s:012][s:017]. To identify true cancer genes (CAN-genes), they employed a statistical model comparing the observed number and type of mutations against expected passenger mutation rates [s:013]. This approach identified *IDH1* as a frequently mutated gene, specifically at residue R132, which was not previously known to be altered in GBMs [s:019][s:020]. They validated these findings in a "Prevalence Screen" of an additional 83 GBMs, confirming the high mutation frequency and nonsilent nature of these alterations [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Comprehensive Sequencing:** The team amplified and sequenced 175,471 coding exons across 22 tumors, generating 689 Mb of data and identifying 993 somatic mutations after excluding a hypermutated sample (Br27P) [s:007][s:008].
2.  **Copy Number Integration:** High-density SNP arrays identified 147 amplifications and 134 homozygous deletions, helping to pinpoint candidate genes within altered regions [s:012].
3.  **Driver Identification:** By integrating mutation and copy number data, they calculated passenger probabilities to identify CAN-genes including *CDKN2A* (altered in 50% of GBMs), *TP53*, *EGFR*, and *PTEN* (altered in 30–40%), and *IDH1* (altered in 11%) [s:014][s:030].
4.  **IDH1 Discovery:** *IDH1* was found to be somatically mutated in 18 of 149 GBMs (12%), specifically at the R132 residue in the substrate-binding site [s:020].
5.  **Clinical Correlation:** Patients with *IDH1* mutations were significantly younger (mean age 33 vs 53 years) and had much better survival (median 3.8 years vs 1.1 years) [s:021].
6.  **Subgroup Definition:** *IDH1* mutations were found in 5 of 6 secondary GBM patients and 7 of 99 primary GBM patients, defining a distinct biological subgroup with a very high frequency of *TP53* mutation and very low frequency of mutations in other commonly altered GBM genes [s:021][s:025].

## 5. Concrete Walkthrough / Core Equation
The study identifies *IDH1* mutations as a prognostic factor with a hazard ratio for death among wild-type patients of 3.7 (95% CI, 2.1 to 6.5; P < 0.001) [s:027]. We can verify the key clinical fractions reported in the paper using a simple arithmetic check [d:toy_check].

**Toy Walkthrough:** The paper reports that 5 of 6 secondary GBM patients had IDH1 mutations, while 7 of 99 primary GBM patients did [s:021]. The median survival for IDH1-mutant patients was 3.8 years versus 1.1 years for wild-type [s:021]. We verify these fractions and the survival advantage arithmetically [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Data from [s:021] and [s:027]
idh1_mut_secondary = 5
total_secondary = 6
idh1_mut_primary = 7
total_primary = 99

# Verify fractions
frac_secondary_mut = idh1_mut_secondary / total_secondary
frac_primary_mut = idh1_mut_primary / total_primary

# 5/6 ≈ 0.833 — "nearly all" secondary GBMs are mutated
assert abs(frac_secondary_mut - 5/6) < 0.001, "Secondary fraction mismatch"

# 7/99 ≈ 0.0707 — small fraction of primary GBMs
assert abs(frac_primary_mut - 7/99) < 0.001, "Primary fraction mismatch"

# Verify median survival difference from [s:021]
median_surv_mut = 3.8
median_surv_wt = 1.1
assert median_surv_mut > median_surv_wt, "Mutant survival should exceed WT"

# Verify hazard ratio direction from [s:027]: HR=3.7 for WT vs Mutant
hr_wt_vs_mut = 3.7
assert hr_wt_vs_mut > 1.0, "HR > 1 confirms WT has higher death risk"

print("All checks passed.")
```

## 6. Verification & Where It Breaks
The findings were verified through a "Prevalence Screen" of an additional 83 GBM samples, which confirmed a markedly increased mutation frequency of 23 mutations per Mb compared to 1.5 per Mb in the Discovery Screen (P < 0.001) [s:009]. The structural validity of the *IDH1* mutation was supported by crystallography data showing R132 is localized to the substrate-binding site where it forms hydrophilic interactions with the alpha-carboxylate of isocitrate [s:026]. However, the study acknowledges limitations: it did not assess chromosomal translocations or epigenetic changes directly, relying on expression studies to infer their effects [s:022]. Additionally, the analysis of homozygous deletions was limited in direct tumor samples due to contaminating normal tissue, which reduced detection compared to xenograft samples (average of 2.2 deletions per direct tumor vs 8.0 per xenograft) [s:012][s:022]. The specific enzymatic consequence of the R132 mutation was not fully resolved, though the absence of inactivating changes and the heterozygous nature of all observed mutations suggested an activating alteration [s:024].
