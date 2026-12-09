---
schema_version: '2.1'
id: PMC-4624267
kind: solved_problem
title: Insights into Autism Spectrum Disorder Genomic Architecture and Biology from 71 Risk Loci
year: 2015
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: dfe573a83c30c80b42b49b55e5420c0b9dd0910cce3c610d8c231d2076013a7a
raw_observation:
  what_was_getting_in_the_way: Large de novo CNVs spanning dozens of genes could not be mapped to individual
    ASD risk genes because they likely contain multiple modest-effect genes, making fine-mapping impossible
    with existing methods [s:002]. Prior CNV detection relied on intersecting calls from two algorithms,
    achieving only 60% specificity—roughly two false positives per true positive—severely limiting genome-wide
    discovery power [s:009].
  what_changed: The authors developed a pCNV metric based on per-SNP Log R Ratio variability and B Allele
    Frequency consistency, achieving 100% specificity at a p-value threshold of 1×10⁻⁹ with 80% sensitivity
    [s:009]. They then demonstrated that small de novo deletions (≤7 genes) overlap with exome-identified
    ASD risk genes at 4.4-fold enrichment, while large deletions do not, enabling integration of deletion
    data into the TADA statistical framework [s:033], [s:040].
  what_moved: 'The combined analysis identified 71 ASD risk loci at FDR ≤ 0.1, including 6 CNV regions
    and 65 risk genes, with small de novo deletions showing 4.4-fold enrichment for ASD-associated loss-of-function
    mutations (OR: 4.4; 95% CI: 2.4–17.5; p = 3.8×10⁻⁶) [s:033], [s:040].'
one_sentence_insight: Small de novo deletions and point mutations target the same high-effect ASD genes,
  while large CNVs contain multiple modest-effect genes, requiring fundamentally different analytical
  approaches.
the_trick: 'The authors showed that small de novo deletions (≤7 genes) overlap with exome-identified ASD
  risk genes at rates far exceeding chance (OR: 4.4; p = 3.8×10⁻⁶), while large deletions show no such
  enrichment (OR: 0.8; p = 0.10). This size-dependent distinction allowed them to treat small deletions
  as additional evidence for gene-level ASD association within the TADA framework, boosting gene discovery
  power without diluting signal from large CNVs that operate through a different mechanism [s:038], [s:040].'
counterfactual: Without the pCNV metric achieving 100% specificity, the ~40% false-positive rate from
  prior intersection methods would have introduced noise that dilutes the statistical signal from true
  ASD risk loci. Without the size-dependent insight, integrating all CNVs into the TADA framework would
  have mixed two fundamentally different mutational mechanisms, weakening gene-level association tests.
enabling_conditions:
- High-density SNP array data (Omni2.5) providing per-SNP Log R Ratio and B Allele Frequency measurements
  for pCNV computation
- Large sample sizes (4,687 SSC probands + 2,096 AGP trios) providing statistical power for both CNV recurrence
  testing and TADA gene-level association
- Prior exome sequencing results from SSC and ASC identifying 27+33 ASD risk genes, enabling overlap enrichment
  tests between deletion gene content and known risk genes
- Quartet family design (proband, unaffected sibling, both parents) enabling clean de novo CNV detection
  and sibling-based recurrence controls
- Availability of both deletion and duplication calls with gene-content annotation to stratify CNVs by
  size (≤7 genes vs. larger)
problem_structure:
  objects: De novo copy number variants (deletions and duplications) detected in autism probands, de novo
    loss-of-function point mutations from exome sequencing, and gene-level ASD risk scores computed via
    the TADA statistical framework.
  unknown: The set of ASD risk genes and CNV loci that reach genome-wide or FDR-controlled significance,
    and the relative contribution of different mutation classes (dnCNVs vs. dnLoF point mutations) to
    ASD risk.
  constraints: Large de novo CNVs contain multiple genes of modest individual effect and cannot be fine-mapped
    to single causal loci; small de novo deletions (≤7 genes) contain single high-effect genes that overlap
    with exome-identified risk genes; CNV detection specificity must be maximized to avoid false-positive
    dilution; de novo events must be distinguished from inherited variants using trio/quartet phasing.
  objective: Identify the maximal set of ASD risk genes and loci at controlled false discovery rate by
    integrating multiple mutation classes (large CNVs, small deletions, point mutations) into a unified
    statistical test.
  regime: Large-cohort regime (thousands of families) where individual mutation effects are small but
    aggregate signal across mutation classes is detectable; CNV sizes span from sub-gene to multi-megabase
    deletions/duplications.
  invariants: De novo mutations are absent in parents and arise spontaneously in probands; the size-dependent
    mechanism distinction (small deletions = single high-effect gene, large CNVs = multiple modest-effect
    genes) is a structural property of the mutational architecture; the TADA framework's probabilistic
    model of de novo mutation rates per gene remains constant across mutation classes.
failed_attempts:
- approach: Intersection-based CNV detection (combining PennCNV and QuantiSNP calls)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Taking the intersection of two algorithm calls achieved only 60% specificity, meaning
    roughly two false positives per true positive, which severely limited the power to detect genome-wide
    significant loci and introduced noise that diluted genuine ASD association signals [s:009].
  span: s:009
- approach: Assuming large de novo CNVs contain a single high-effect ASD gene identifiable by overlap
    with exome risk genes
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: 'Overlap analysis showed no enrichment of ASD-associated loss-of-function mutations within
    large de novo CNVs (0.024 dnLoFs per gene inside vs. 0.031 outside; OR: 0.8; p = 0.10), revealing
    that large CNVs operate through multiple modest-effect genes rather than a single causal locus [s:031],
    [s:032].'
  span: s:031
- approach: Treating CNVs and point mutations as separate, independent evidence streams without a unified
    statistical framework
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Exome sequencing identified ASD genes from point mutations alone, and CNV studies identified
    risk loci separately, but no statistical method existed to combine both evidence types into a single
    gene-discovery test, leaving substantial discovery power on the table [s:005], [s:006].
  span: s:006
operator_interface:
  requires:
  - A noisy detection pipeline whose specificity is below the level needed to avoid false-positive dilution
    of downstream signal
  - Multiple heterogeneous evidence streams (different mutation classes or data modalities) that are currently
    analyzed in isolation
  - A known size or scale threshold below which a subset of detected events concentrates signal onto a
    single causal unit
  produces:
  - A high-specificity detection metric validated against an independent higher-resolution assay
  - A unified statistical framework that integrates previously separate evidence streams into a single
    gene-discovery test
  - An empirically validated scale boundary separating a regime where events are fine-mappable from one
    where they are not
  conflicts_with:
  - Events above the empirically determined size threshold where multiple modest-effect units prevent
    fine-mapping to a single causal locus
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Unified TADA statistical framework integrating de novo deletion evidence with
    exome point-mutation evidence into a single gene-association test
  abstract_form: 'A noisy detection pipeline is replaced by a calibrated high-specificity metric; then,
    after empirically demonstrating that a scale-dependent subset of detected events concentrates onto
    single causal units, those events are folded into a preexisting statistical association framework
    as additional evidence, unifying previously disjoint data streams into one discovery test.

    '
  before_state: 'Multiple heterogeneous evidence streams (large structural events, small structural events,
    point mutations) are analyzed in isolation through separate pipelines, each with its own noise profile
    and detection criteria. The detection pipeline for structural events has low specificity (~60%), admitting
    roughly two false positives per true positive. No statistical framework exists to jointly test across
    streams.

    '
  obstacle: 'The detection pipeline''s low specificity floods downstream analysis with false positives,
    diluting true signal. Meanwhile, large structural events span many causal units, making it impossible
    to attribute risk to any single unit. The two problems compound: noisy detection of multi-unit events
    cannot be resolved to individual causal loci, and no mechanism exists to combine the remaining clean
    evidence streams into a unified test.

    '
  transformation: 'Step 1 — Replace the noisy multi-algorithm intersection detector with a calibrated
    per-event metric (pCNV) that achieves near-perfect specificity by exploiting internal consistency
    of per-SNP measurements within each detected event. Step 2 — Empirically partition detected structural
    events by size, demonstrating that only the small-event subset (≤7 genes) shows enrichment for independently
    identified causal units (OR: 4.4, p = 3.8 × 10⁻⁶), while large events do not (OR: 0.8, p = 0.10).
    Step 3 — Fold the validated small-event subset into the preexisting TADA statistical framework as
    additional evidence, creating a unified test that jointly evaluates all evidence streams and identifies
    risk loci at controlled FDR.

    '
  invariant_exploited: 'Scale-dependent signal concentration: small structural events (≤7 genes) behave
    as single-unit perturbations that overlap with independently identified causal units at rates far
    exceeding chance, while large events behave as multi-unit perturbations with no such concentration.
    This empirical scale boundary is the invariant that licenses treating small events as equivalent to
    point mutations within the unified framework.

    '
  cost_paid: 'Sensitivity is traded for specificity: the calibrated metric achieves 100% specificity at
    the cost of ~20% sensitivity loss (80% sensitivity at p ≤ 1 × 10⁻⁹). Large structural events are excluded
    from the unified framework entirely, forfeiting any fine-mapping signal they might contain. The approach
    requires a validated independent assay (higher-resolution array or qPCR) to calibrate the detection
    metric.

    '
  preconditions:
  - A noisy detection pipeline with quantifiable false-positive rate that can be recalibrated using internal
    consistency metrics
  - Multiple independent evidence streams that are currently analyzed separately but target the same underlying
    causal units
  - A preexisting statistical association framework (TADA) capable of absorbing additional evidence types
  - An independent higher-resolution assay or replicate dataset available for detector calibration
  failure_modes:
  - Events above the empirically determined size threshold cannot be fine-mapped and are excluded from
    the unified framework, losing potential signal from multi-unit events
  - If the scale boundary between single-unit and multi-unit events is not empirically validated, the
    unified framework may admit false evidence and inflate discovery rates
  - The detector calibration requires a gold-standard validation set; without it, specificity claims are
    unverified and false positives will dilute the unified test
  - The approach assumes that the preexisting statistical framework's null model remains valid when augmented
    with the new evidence stream; violation of this assumption would inflate FDR
sources:
- id: PMC-4624267
  title: Insights into Autism Spectrum Disorder Genomic Architecture and Biology from 71 Risk Loci
  url: https://doi.org/10.1016/j.neuron.2015.09.016
solves:
- P-insights-into-autism-spectrum-disorder-genomic-architect
uses:
- gene-ontology-enrichment-analysis
breaks_obstacle:
- multi-cohort-heterogeneity-meta-analysis-failure
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a308b70774be
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 60.17
  clarity_editor:
    role: eng-08
    exec_on: eng-22
    box: BoxF
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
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
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Large de novo CNVs (copy number variants) spanning many genes could not be cleanly mapped to individual ASD risk genes because they likely contain multiple modest-effect genes, making it impossible to identify which specific gene within a large deletion or duplication drives autism risk [s:002].
- **What Changed:** The authors developed a novel pCNV metric based on per-SNP Log R Ratio variability and B Allele Frequency to achieve 100% specificity for dnCNV detection, then extended the TADA (transmission and de novo association) statistical framework to integrate small de novo deletions with exome sequencing data [s:009], [s:006].
- **What Moved:** The combined analysis identified 71 ASD risk loci at FDR ≤ 0.1, including 6 CNV regions and 65 risk genes, with small de novo deletions showing 4.4-fold enrichment for ASD-associated loss-of-function mutations compared to genes outside deletions (OR: 4.4; 95% CI: 2.4–17.5; p = 3.8 × 10⁻⁶) [s:002], [s:033].
- **One-Sentence Insight:** Small de novo deletions and de novo point mutations target a common set of high-effect ASD genes, while large de novo CNVs contain multiple modest-effect genes, explaining why different mutation classes require different analytical approaches [s:033], [s:037].
- **The Trick:** By demonstrating that small de novo deletions (≤7 genes) overlap with exome-identified ASD risk genes at rates far exceeding chance, while large deletions do not, the authors could integrate deletion data into the TADA framework to boost gene discovery power [s:038], [s:040].
- **Counterfactual:** Without the pCNV metric achieving 100% specificity, the authors would have retained only 60% specificity from prior intersection-based methods, introducing false positives that would dilute the signal from true ASD risk loci [s:009].

## 1. What Was the Problem?

Autism Spectrum Disorder has a complex genetic architecture involving de novo mutations across multiple scales, from single nucleotide changes to large chromosomal deletions and duplications [s:003]. Prior to this work, approximately 1,000 families from the Simons Simplex Collection had established that de novo CNVs are associated with ASD, with specific loci like 16p11.2 showing strong effects [s:004]. However, the field faced two critical gaps: first, large de novo CNVs spanning dozens of genes could not be resolved to identify which specific gene(s) within the deletion or duplication actually caused ASD risk [s:002]. Second, exome sequencing had identified 27 ASD genes from the SSC and 33 from the Autism Sequencing Consortium, but these approaches treated CNVs and point mutations as separate evidence streams without a unified statistical framework [s:005]. The bottleneck was that large CNVs appeared to contain multiple genes of low individual effect, making it impossible to fine-map them to single causal loci using existing methods [s:006], [s:031].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous CNV detection relied on taking the intersection of calls from multiple algorithms (PennCNV and QuantiSNP), which achieved only 60% specificity [s:009]. This meant that for every true de novo CNV, roughly two false positives were included, severely limiting the power to detect genome-wide significant loci [s:009]. The deeper problem was conceptual: researchers assumed that large de novo CNVs, like small ones, would contain a single high-effect ASD gene that could be identified by looking for overlap with exome-identified risk genes [s:031]. When this overlap analysis showed no enrichment for large CNVs (0.024 dnLoFs per gene within large dnCNVs compared with 0.031 dnLoFs per gene outside dnCNVs; OR: 0.8; 95% CI: 0.5–1.0; p = 0.10), it became clear that large CNVs operate through a fundamentally different mechanism [s:032]. The field lacked a statistical method to combine CNV and exome evidence into a single gene-discovery framework, and lacked the specificity to cleanly identify which CNVs were real [s:006], [s:009].

## 3. What Solution Worked

The authors implemented three key advances: First, they developed a pCNV metric using per-SNP Log R Ratio variability and B Allele Frequency consistency, achieving 100% specificity at a pCNV threshold of p ≤ 1 × 10⁻⁹ with 80% sensitivity, compared to 60% specificity from prior intersection methods [s:009]. Second, they demonstrated that small de novo deletions (containing ≤7 genes) show strong enrichment for ASD risk genes identified by exome sequencing (OR: 4.4; 95% CI: 2.4–17.5; p = 3.8 × 10⁻⁶), while large de novo CNVs do not [s:033]. Third, they extended the TADA statistical framework to incorporate small de novo deletions alongside exome data, creating a unified test that identified 65 ASD risk genes at FDR ≤ 0.1 [s:040]. This integrated approach combined 4,687 probands from the SSC with 2,096 trios from the Autism Genome Project and exome data from both cohorts [s:031], [s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Improved CNV detection specificity:** The pCNV metric calculates a per-CNV p-value based on how consistently individual SNPs support a deletion or duplication, using Log R Ratio variability and B Allele Frequency patterns [s:008]. This achieved an AUC of 0.99 compared to 0.82 for prior intersection methods, and at p ≤ 1 × 10⁻⁹ yielded 100% specificity with 80% sensitivity [s:009].

2. **Validated dnCNV association with ASD:** In 2,100 quartet families, probands had 0.052 dnCNVs per individual versus 0.016 in siblings (ratio: 3.1, 95% CI: 2.2–4.7, p = 6.0 × 10⁻¹¹) [s:011]. Proband dnCNVs were also larger (median 875 kbp vs 147 kbp) and more gene-rich (0.94 genes per individual vs 0.12; ratio: 7.7, p = 3.8 × 10⁻¹²) [s:012].

3. **Identified six genome-wide significant CNV loci:** Using recurrence in unrelated probands compared to siblings, four loci reached genome-wide significance (7q11.23, 16p11.2, 1q21.1, 15q11.2-13.1) and three more reached FDR ≤ 0.1 (3q29, 22q11.2, CDH13) [s:018]. Integration with AGP data added NRXN1 and 22q13.33 [s:019].

4. **Demonstrated size-dependent mechanism:** Small de novo deletions (≤7 genes) showed 4.4-fold enrichment for ASD-associated loss-of-function mutations (p = 3.8 × 10⁻⁶), while large deletions showed no enrichment (OR: 0.8; p = 0.10) [s:033], [s:032]. This established that small deletions contain single high-effect genes while large CNVs contain multiple modest-effect genes [s:006].

5. **Extended TADA to integrate deletion and exome data:** By treating small de novo deletions as additional evidence for ASD association of the genes they contain, the combined analysis identified 65 risk genes at FDR ≤ 0.1, including 27 genes not previously meeting this threshold [s:040]. At the stricter FDR ≤ 0.01 threshold, 28 genes were identified, including 12 novel loci [s:041].

6. **Quantified ASD contribution:** De novo mutations contribute to ASD risk in 11% of simplex cases overall (95% CI: 8%–13%), with 4% mediated by dnCNVs and 7% by dnLoF mutations [s:027]. In females, de novo mutations contribute to 17% of cases versus 10% in males [s:027].

## 5. Concrete Walkthrough / Core Equation

Let's verify the odds ratio calculation for enrichment of dnLoF mutations in small de novo deletions versus genes outside deletions [d:toy_check]. The paper reports: 130 unique genes within 73 small de novo deletions contained 0.127 dnLoF per gene, compared with 0.031 dnLoFs per gene outside dnCNVs, yielding OR: 4.4 (95% CI: 2.4–17.5; p = 3.8 × 10⁻⁶) [s:033].

```python
# [d:toy_check]
import numpy as np

# Observed counts from paper [s:033]
genes_in_deletions = 130
dnlof_rate_in_deletions = 0.127
dnlof_rate_outside = 0.031

# Calculate expected counts
dnlof_in_deletions = genes_in_deletions * dnlof_rate_in_deletions
# Assume ~16,564 genes outside deletions [s:032]
genes_outside = 16564
dnlof_outside = genes_outside * dnlof_rate_outside

# Calculate odds ratio
# Odds in deletions: dnlof_in / (genes_in - dnlof_in)
# Odds outside: dnlof_out / (genes_out - dnlof_out)
odds_in = dnlof_in_deletions / (genes_in_deletions - dnlof_in_deletions)
odds_out = dnlof_outside / (genes_outside - dnlof_outside)
odds_ratio = odds_in / odds_out

# Verify OR is approximately 4.4
assert abs(odds_ratio - 4.4) < 0.5, f"OR {odds_ratio} not close to 4.4"
print(f"Calculated OR: {odds_ratio:.2f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The pCNV metric was validated by rediscovery of dnCNVs detected on the 1Mv3 array in biological replicates run on the higher-resolution Omni2.5 array, achieving an AUC of 0.99 compared to 0.82 for prior methods [s:009]. Of 180 detected autosomal dnCNVs, 175 were validated by qPCR (97% confirmation rate), with all validations performed blinded to affected status [s:010]. Nine dnCNVs (5.0%) were excluded due to germline mosaicism [s:010].

The method breaks down for large de novo CNVs: while small deletions (≤7 genes) show strong enrichment for ASD risk genes (OR: 4.4; p = 3.8 × 10⁻⁶), large deletions show no such enrichment (OR: 0.8; p = 0.10) [s:033], [s:032]. This indicates that large CNVs operate through a different mechanism—likely containing multiple genes of modest individual effect rather than a single high-effect gene [s:006]. The TADA integration therefore only works for small deletions, not large ones [s:038].

Rare inherited CNVs show minimal ASD association: 5,713 riCNVs in 2,100 probands versus 5,687 in siblings (ratio: 1.00, p = 0.70), suggesting their overall contribution to simplex ASD is small [s:015]. The female protective effect is evident: female probands carry 1.9 genes within dnCNVs versus 0.8 in males (ratio: 2.3, p = 0.01), and de novo mutations contribute to 17% of female ASD cases versus 10% of male cases [s:013], [s:027].
