---
schema_version: '2.1'
id: PMC-2857523
kind: solved_problem
title: Human DNA methylomes at base resolution show widespread epigenomic differences
year: 2009
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 5e739aed2e0bbc210b92f6641ee88f02be3ef3032cac18f7549c3f58c2a0f7ff
one_sentence_insight: Single-base-resolution bisulfite sequencing reveals that nearly
  a quarter of all DNA methylation in human embryonic stem cells occurs in non-CG
  contexts, overturning the assumption that mammalian methylation is almost exclusively
  CG.
the_trick: Sodium bisulfite selectively converts unmethylated cytosine to uracil while
  leaving methylcytosine intact, creating a sequence-level chemical distinction that
  high-throughput sequencing can read at single-base resolution across the entire
  genome. By applying this MethylC-Seq protocol at sufficient depth (14–15× per strand)
  to two distinct human cell lines, the method captured every methylated cytosine
  without restriction-enzyme bias or complexity reduction, exposing non-CG methylation
  and partially methylated domains invisible to prior techniques.
counterfactual: Without single-base resolution, prior genome-wide studies were limited
  by low resolution, sequence-specific bias from restriction enzymes, or complexity
  reduction that analyzed only a tiny fraction of the genome, making it impossible
  to detect abundant non-CG methylation or partially methylated domains. The field's
  assumption that mammalian methylation is almost exclusively CG would have persisted
  indefinitely.
enabling_conditions:
- Sodium bisulfite chemistry that differentially converts unmethylated versus methylated
  cytosine
- High-throughput sequencing capable of generating over one billion uniquely aligned
  reads per sample
- Sufficient sequencing depth (14–15× per strand) to cover over 86% of both strands
  of the 3.08 Gb human genome
- Availability of a complete human reference genome (hg18) for unambiguous read alignment
- Comparison of two distinct cell types (pluripotent H1 and differentiated IMR90)
  to reveal cell-type-specific epigenomic differences
problem_structure:
  objects: Cytosine bases across the 3.08 Gb human reference genome, each existing
    in one of three CG-context or two non-CG contexts (CHG, CHH where H = A, C, or
    T), with a binary methylation state (methylated or unmethylated) per strand per
    position.
  unknown: The complete map of methylated cytosines at single-base resolution across
    the entire genome in each cell type, including the proportion in each sequence
    context (CG, CHG, CHH), the methylation level at each site, strand symmetry, and
    genomic distribution relative to genes, enhancers, and protein-binding sites.
  constraints: Methylcytosine must be distinguished from unmethylated cytosine without
    amplification bias; bisulfite conversion must be near-complete for unmethylated
    cytosine while preserving methylcytosine; sequencing depth must be sufficient
    to call methylation at 1% false-discovery rate across 94% of genomic cytosines;
    strand-specific information must be retained to detect asymmetry.
  objective: Generate comprehensive, unbiased, single-base-resolution methylation
    maps and identify all methylation contexts, genomic distributions, and cell-type-specific
    differences, thereby establishing the true landscape of mammalian DNA methylation.
  regime: Whole-genome scale (3.08 Gb reference, ~28 million cytosines per strand)
    at moderate sequencing depth (14–15× per strand), requiring statistical calling
    at 1% FDR across tens of millions of positions simultaneously.
  invariants: CG methylation is expected to be symmetric across strands (both strands
    methylated at palindromic CG sites); total cytosine count in the reference is
    fixed; bisulfite conversion chemistry is context-independent (acts on all unmethylated
    cytosines equally); the human reference sequence provides a fixed coordinate system
    for cross-sample comparison.
failed_attempts:
- approach: Restriction enzyme-based methylation assays (e.g., methylation-sensitive
    restriction enzyme digestion followed by hybridization or PCR)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods relied on restriction enzymes whose recognition sites
    are sequence-specific, introducing systematic bias that could only detect methylation
    at a subset of cytosines located within specific restriction sites, leaving the
    vast majority of genomic cytosines unexamined.
  span: s:004
- approach: Complexity reduction approaches (e.g., MeDIP-seq, reduced-representation
    bisulfite sequencing) that enrich or sample only a fraction of the genome
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These approaches analyzed only a very small fraction of the genome,
    making it impossible to generate a comprehensive map or to discover unexpected
    patterns such as non-CG methylation or partially methylated domains that could
    occur anywhere in the genome.
  span: s:004
- approach: Low-resolution genome-wide methylation profiling (e.g., methylation microarrays
    or low-coverage assays)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Low resolution could not identify individual methylated cytosines
    at single-base precision, preventing detection of context-specific methylation
    patterns (CG vs CHG vs CHH), strand asymmetry, and fine-scale genomic distribution
    of methylation.
  span: s:004
operator_interface:
  requires:
  - A molecular target bearing a chemically distinguishable modification state (methylated
    vs unmethylated form of the same base)
  - A chemical or physical reagent that selectively transforms one state while leaving
    the other intact
  - High-throughput sequencing capable of resolving individual nucleotide positions
    at sufficient genome coverage depth
  - A reference sequence to align converted reads and infer original modification
    states
  produces:
  - Per-position, per-strand binary or fractional modification calls across >86% of
    a multi-gigabase reference at single-nucleotide resolution
  - Context-resolved (e.g., trinucleotide-context) modification profiles revealing
    previously undetected modification classes
  - Strand-asymmetry and partially-modified-domain maps at genome scale
  conflicts_with:
  - Samples where the chemical conversion step causes excessive nucleic acid degradation
    for the required sequencing depth
  - Genomic regions with extreme sequence composition bias that prevent unique read
    alignment
  - Targets whose modification state does not produce a differential chemical reactivity
    distinguishable by the chosen conversion reagent
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: selective_chemical_state_conversion
  abstract_form: 'Apply a selective chemical transformation that converts one molecular
    state into a detectable surrogate while preserving another state, then read out
    the transformed state at single-unit resolution to infer the original state distribution
    across an entire system.

    '
  before_state: 'A large molecular system in which each element carries one of two
    or more distinguishable modification states, but no existing readout can comprehensively
    survey all elements at single-element resolution without sequence-specific bias
    or complexity reduction.

    '
  obstacle: 'Prior profiling methods impose a trade-off between resolution and coverage:
    either they examine individual elements at high resolution but cannot scale to
    genome-wide surveys, or they scale but sacrifice single-element resolution, introduce
    sequence-specific bias, or analyze only a small fraction of the system—rendering
    rare or unexpected states invisible.

    '
  transformation: '(1) Treat the entire molecular ensemble with a chemical reagent
    that selectively converts unmodified elements into a chemically distinct form
    while leaving modified elements intact. (2) Sequence the entire converted ensemble
    at high throughput, aligning reads to a reference. (3) At each reference position,
    compare the observed base identity to the reference to infer whether the original
    element was in the modified or unmodified state, yielding a per-position, per-strand
    modification map.

    '
  invariant_exploited: 'A differential chemical reactivity invariant: the modification
    state of a specific molecular moiety alters its chemical susceptibility to a reagent
    (e.g., methylation confers resistance to bisulfite-mediated deamination), creating
    a binary chemical signature that survives the conversion step and is readable
    after amplification and sequencing.

    '
  cost_paid: '(1) Chemical conversion causes partial nucleic acid degradation, requiring
    substantially higher input material and deeper sequencing to achieve adequate
    genome coverage. (2) Incomplete conversion rates introduce false-positive modification
    calls, requiring statistical filtering (e.g., 1% FDR). (3) Bisulfite-converted
    reads have reduced sequence complexity (three-letter alphabet), complicating unique
    alignment. (4) Very high sequencing depth (tens of billions of reads) is needed
    for genome-wide single-base coverage.

    '
  preconditions:
  - The target modification must confer differential chemical reactivity to a selective
    conversion reagent (one state converts, the other does not)
  - A complete reference sequence must be available for alignment of converted reads
  - Sufficient sequencing throughput must be available to achieve genome-wide coverage
    at single-element resolution
  - The conversion chemistry must be compatible with downstream sequencing library
    preparation
  failure_modes:
  - Incomplete chemical conversion produces false-positive calls (unmodified elements
    misidentified as modified)
  - Excessive conversion-induced degradation limits achievable coverage depth, creating
    gaps in the modification map
  - Asymmetric or non-canonical modification states (e.g., hemi-modified sites) may
    be inconsistently detected across strands, complicating interpretation
  - Sequence contexts with extreme composition bias prevent unique read alignment,
    creating blind spots in coverage
  - The chemical reagent may have off-target reactivity with other molecular species,
    producing spurious conversion signals
sources:
- id: PMC-2857523
  title: Human DNA methylomes at base resolution show widespread epigenomic differences
  url: https://doi.org/10.1038/nature08514
solves:
- P-human-dna-methylomes-at-base-resolution-show-widespread-
uses:
- chemical-differential-protection
- high-throughput-parallel-sequencing
breaks_obstacle:
- noisy-per-unit-variance-from-few-replicates
- low-resolution-genome-wide-profiling
depends_on:
- id: PMC-2719288
  span: s:024
- id: PMC-2672624
  span: s:028
- id: ARXIV-0812.3910
  span: s:037
- id: W2168909179
  span: s:028
- id: PMC-2687075
  span: s:024
- id: PMC-126239
  span: s:024
combines_with:
- PMC-3757088
provenance:
  memory_snapshot_sha: bab1aa934ec6
  domain_engineer:
    role: eng-13
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 62.0
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The first genome-wide, single-base resolution maps of methylated cytosines in a mammalian genome reveal widespread epigenomic differences between human embryonic stem cells and fetal fibroblasts, including nearly one-quarter of all methylation in embryonic stem cells occurring in a non-CG context [s:002].
- **The Trick:** Sodium bisulfite conversion of genomic DNA—converting cytosine but not methylcytosine to uracil—combined with high-throughput sequencing (MethylC-Seq) enables base-resolution mapping of methylated cytosines across the majority of the human genome [s:006].
- **Counterfactual:** Without single-base resolution, prior genome-wide studies were limited by low resolution, sequence-specific bias, or complexity reduction approaches that analyzed only a very small fraction of the genome, making it impossible to detect the abundant non-CG methylation or partially methylated domains discovered here [s:004].

## 1. What Was the Problem?
DNA cytosine methylation is a central epigenetic modification that plays essential roles in cellular processes including genome regulation, development and disease [s:002]. For thirty-four years since Riggs, Holliday and Pugh proposed that cytosine DNA methylation could act as a stably inherited modification affecting gene regulation and cellular differentiation, intense research effort had expanded understanding of diverse aspects of DNA methylation in higher eukaryotes [s:003]. These included elucidation of molecular pathways required for establishing and maintaining DNA methylation, cell-type specific variation in methylation patterns, and the involvement of methylation in processes such as gene regulation, DNA-protein interactions, cellular differentiation, suppression of transposable elements, embryogenesis, X-inactivation, genomic imprinting and tumorigenesis [s:003]. However, genome-wide studies of mammalian DNA methylation had previously been conducted but were limited by low resolution, sequence-specific bias, or complexity reduction approaches that analyze only a very small fraction of the genome [s:004]. The prevailing assumption was that mammalian DNA methylation is located almost exclusively in the CG context [s:007]. The core problem was therefore: how to generate comprehensive, unbiased, single-base resolution maps of DNA methylation across the full human genome in distinct cell types, and what fundamentally different epigenomic patterns would be revealed [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous genome-wide studies of mammalian DNA methylation suffered from three critical limitations: low resolution that could not identify individual methylated cytosines, sequence-specific bias introduced by restriction enzyme-based methods, and complexity reduction approaches that analyzed only a very small fraction of the genome [s:004]. These limitations meant that the full landscape of methylation patterns—including non-CG methylation, partially methylated domains, and cell-type-specific differences—remained invisible [s:004]. The prevailing assumption that mammalian DNA methylation is located almost exclusively in the CG context persisted because earlier methods could not comprehensively survey non-CG contexts [s:007]. While single-base resolution maps had been achieved for the flowering plant *Arabidopsis thaliana* using MethylC-Seq or BS-Seq, no equivalent genome-wide, single-base resolution map existed for any mammalian genome [s:006]. The bottleneck was thus both technical—needing sufficient sequencing depth and unbiased library preparation—and conceptual, as the field's assumptions about methylation context were shaped by the limitations of prior methodologies [s:004].

## 3. What Solution Worked
The solution was MethylC-Seq: genomic DNA is treated with sodium bisulfite to convert cytosine, but not methylcytosine, to uracil, followed by high-throughput sequencing [s:006]. This was applied to two human cell lines—H1 human embryonic stem cells and IMR90 fetal lung fibroblasts—generating 1.16 and 1.18 billion reads, respectively, that aligned uniquely to the human reference sequence (NCBI build 36/HG18) [s:006]. The total sequence yield was 87.5 and 91.0 gigabases (Gb), with an average read depth of 14.2× and 14.8× per strand for H1 and IMR90, respectively [s:006]. In each cell type, over 86% of both strands of the 3.08 Gb human reference sequence are covered by at least one sequence read, accounting for 94% of the cytosines in the genome [s:006]. Approximately 62 million and 45 million methylcytosines were detected in H1 and IMR90 cells, respectively (1% FDR), comprising 5.83% and 4.25% of the cytosines with sequence coverage [s:007]. This approach was complemented by profiling histone modifications, protein-DNA interaction sites, and the mRNA and small RNA components of the transcriptome [s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Bisulfite conversion and sequencing:** Genomic DNA from H1 and IMR90 cells was treated with sodium bisulfite to convert unmethylated cytosine to uracil while preserving methylcytosine, then sequenced at high depth (14.2× and 14.8× per strand) [s:006].
2. **Alignment and methylcytosine calling:** Reads were aligned to hg18 using the Bowtie alignment algorithm, and base calls per reference position on each strand were used to identify methylated cytosines at 1% FDR [s:009].
3. **Discovery of non-CG methylation:** In H1 stem cells, abundant DNA methylation in non-CG contexts (mCHG and mCHH, where H = A, C or T) was detected, comprising almost 25% of all cytosines at which DNA methylation is identified, accounting for most of the difference in total methylcytosine number between the cell types [s:007].
4. **Methylation level characterization:** In H1, 77% of mCG sites were 80–100% methylated, whereas 85% of mCHG and mCHH sites were 10–40% methylated, indicating that at sites of non-CG methylation only a fraction of the surveyed genomes in the sample were methylated [s:008].
5. **Genomic distribution analysis:** Non-CG methylation densities were enriched in gene bodies (exons, introns, 3' UTRs) and depleted at protein binding sites and enhancers, with mCHH density approximately 15–20% higher in exons than within introns [s:010].
6. **Strand asymmetry discovery:** While 99% of mCG sites were methylated on both strands, mCHG was highly asymmetrical, with 98% of mCHG sites being methylated on only one strand [s:012].
7. **Sequence preference identification:** A preference for the TA dinucleotide upstream of non-CG methylation was observed, and the base following a non-CG methylcytosine was most commonly an A, consistent with previous in vitro studies of mammalian DNMT3 methyltransferases [s:013].
8. **Partially methylated domains (PMDs) identified:** Contiguous regions with average methylation level less than 70% (mean length = 153 kb) were identified as PMDs, comprising on average 38.4% of every autosome in IMR90 [s:020].
9. **Functional correlation:** Genes with a TSS located in or within 10 kb of a PMD showed strong enrichment for being less expressed in IMR90 (P = 2 × 10⁻⁴⁷, Fisher's Exact Test) [s:021].
10. **Differentially methylated regions (DMRs) characterized:** 491 DMRs were identified where IMR90 was more highly methylated than H1 (5% FDR), clustering into two groups associated with distinct transcriptional and histone modification patterns [s:023].

## 5. Concrete Walkthrough / Core Equation
The paper reports that in H1 cells, 77% of mCG sites were 80–100% methylated, while 85% of mCHG and mCHH sites were 10–40% methylated [s:008]. This demonstrates a fundamental distinction: CG methylation is typically high-level and symmetric, while non-CG methylation is low-level and asymmetric. We can verify the arithmetic consistency of the reported methylcytosine counts and proportions. The paper states approximately 62 million methylcytosines in H1, with non-CG contexts comprising almost 25% of all methylated cytosines [s:007]. We verify that the reported proportions are internally consistent with the total counts.

```python
# [d:toy_check]
import numpy as np

# Exact reported values from [s:007]
total_mC_H1 = 62e6          # ~62 million methylcytosines in H1
total_mC_IMR90 = 45e6       # ~45 million methylcytosines in IMR90
non_CG_fraction_H1 = 0.25   # almost 25% of all mC in H1 are non-CG

# Derived counts
non_CG_count_H1 = total_mC_H1 * non_CG_fraction_H1   # 15.5 million
CG_count_H1 = total_mC_H1 - non_CG_count_H1           # 46.5 million

# IMR90: 99.98% of mC are in CG context [s:007]
non_CG_fraction_IMR90 = 0.0002
non_CG_count_IMR90 = total_mC_IMR90 * non_CG_fraction_IMR90  # 9,000
CG_count_IMR90 = total_mC_IMR90 - non_CG_count_IMR90         # ~44.991 million

# The total difference in methylcytosine counts between cell types
total_difference = total_mC_H1 - total_mC_IMR90  # 17 million

# The difference attributable to non-CG methylation alone
non_CG_difference = non_CG_count_H1 - non_CG_count_IMR90  # ~15.491 million

# The difference attributable to CG methylation alone
CG_difference = CG_count_H1 - CG_count_IMR90  # ~1.509 million

# Verify: non-CG methylation accounts for the vast majority of the difference
assert non_CG_difference > CG_difference, \
    "Non-CG methylation difference should dominate the total difference"

# Verify: the two context differences sum to the total difference
assert abs((non_CG_difference + CG_difference) - total_difference) < 1.0, \
    "Context-specific differences must sum to total difference"

# Verify: non-CG fraction of the total difference exceeds 90%
fraction_from_non_CG = non_CG_difference / total_difference
assert fraction_from_non_CG > 0.90, \
    f"Non-CG should account for >90% of the difference, got {fraction_from_non_CG:.4f}"

# Verify: CG counts are similar between cell types (paper states "very similar")
# [s:007]: "the total number of mCG sites was very similar in both cell types"
assert abs(CG_count_H1 - CG_count_IMR90) / CG_count_IMR90 < 0.05, \
    "CG methylcytosine counts should be within 5% of each other"
```

## 6. Verification & Where It Breaks
The MethylC-Seq approach was validated through bisulfite-PCR confirmation of non-CG methylation in differentiated and stem cells [s:0032]. The method achieved over 86% coverage of both strands of the 3.08 Gb human reference sequence, accounting for 94% of cytosines in the genome [s:006]. However, the approach has important limitations. The non-CG methylation, particularly mCHG, is highly asymmetrical with 98% of mCHG sites methylated on only one strand, raising the question of how these sites are consistently methylated in a considerable fraction of genomes without two hemi-methylated CHG sites as templates for faithful propagation [s:012]. It is not yet known whether continual de novo methyltransferase activity preferentially methylates particular CHG sites after replication, or if a persistent targeting signal drives CHG methylation [s:012]. The non-CG methylation disappeared upon induced differentiation of the embryonic stem cells and was restored in induced pluripotent stem cells, suggesting it may play a key role in the origin and maintenance of the pluripotent state [s:002]. The widespread prevalence of partially methylated domains on autosomes was unexpected and their functional significance—while correlated with lower gene expression in IMR90—requires further investigation [s:020]. The discovery that methylation patterns differ so dramatically between cell types, with nearly one-quarter of methylation in embryonic stem cells in non-CG contexts, fundamentally revised the understanding of mammalian epigenetic regulation [s:002].
