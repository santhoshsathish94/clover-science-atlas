---
schema_version: '2.1'
id: PMC-4662922
kind: solved_problem
title: Identification and characterization of essential genes in the human genome
year: 2015
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 3088ef11684b930dae0f6bfe59f08e1029627e322425bac2c220a37419798fe8
raw_observation:
  what_was_getting_in_the_way: Human cells are diploid, so knocking out one copy of a gene often leaves
    the other copy fully functional, masking essentiality — unlike haploid yeast or bacteria where a single
    knockout reveals the phenotype immediately [s:003][s:008].
  what_changed: The authors built a genome-wide CRISPR/Cas9 sgRNA library optimized for high cleavage
    activity and ran it in the near-haploid KBM7 cell line, achieving biallelic inactivation at high frequency
    despite the diploid-like complexity of the genome [s:004][s:008].
  what_moved: They identified 1,878 essential genes out of 18,166 targeted (~10% of genes in the dataset),
    validated by an orthogonal gene-trap screen (r=0.68 correlation) and yeast homolog comparisons (p<10⁻⁴)
    [s:006][s:007][s:009].
one_sentence_insight: CRISPR/Cas9 pooled loss-of-function screening in near-haploid human cells can systematically
  identify the full set of cell-essential genes, revealing that ~18% have no previously assigned molecular
  function [s:002][s:012].
the_trick: Use a near-haploid karyotype (KBM7) so that a single Cas9 cut at a locus is sufficient to produce
  a functional null, bypassing the diploid masking problem entirely. Then cross-validate with a retroviral
  gene-trap negative-selection screen that operates on a completely different mutagenesis principle —
  random insertion rather than targeted cleavage — so agreement between the two methods (r=0.68) confirms
  the calls are real and not artifacts of either platform [s:004][s:005][s:008].
counterfactual: Without the near-haploid system, biallelic inactivation would be too rare to detect essentiality
  by pooled screening, and the gene-trap method alone could only cover haploid chromosomes, missing diploid
  chromosome 8 entirely [s:008].
enabling_conditions:
- Near-haploid KBM7 cell line providing a single functional allele per gene so that one Cas9 cut yields
  a null phenotype
- Genome-wide sgRNA lentiviral library optimized for high cleavage activity covering 18,166 genes with
  ~10 constructs per gene
- Orthogonal retroviral gene-trap negative-selection screen operating on a different mutagenesis principle
  for independent cross-validation
- Proliferation-based selection with deep sequencing of sgRNA abundances over time to quantify per-gene
  depletion
problem_structure:
  objects: A genome-wide pooled library of ~18,166 genes, each tagged by ~10 sgRNA barcodes; a near-haploid
    human cell population carrying one copy of each barcoded sgRNA; per-gene log2 fold-change measurements
    of sgRNA abundance across a proliferation time course.
  unknown: The binary classification of each targeted gene as essential or non-essential for cell survival,
    and the full set of cell-type-specific essential genes across multiple human cell lines.
  constraints: Diploidy in standard human cells masks single-allele knockouts; pooled screening requires
    each cell to carry exactly one sgRNA per gene; gene-trap insertions are orientation-dependent and
    limited to haploid chromosomes; high-copy genomic regions can produce cytotoxicity artifacts unrelated
    to target gene function.
  objective: Maximize sensitivity and specificity of essential-gene detection by computing per-gene average
    log2 fold-change (CRISPR score) across all sgRNAs, applying a threshold, and cross-validating with
    an orthogonal mutagenesis screen and yeast homolog essentiality benchmarks.
  regime: Genome-wide pooled loss-of-function screening in cultured human cell lines; near-haploid regime
    where single-cut events produce functional nulls; proliferation-based selection over multiple population
    doublings with deep sequencing readout.
  invariants: Essential genes are expected to show consistent depletion across all sgRNAs targeting them
    and across replicates (r=0.90); genes with paralogs are less likely to be essential due to functional
    redundancy; essential genes show higher evolutionary conservation, broader species retention, and
    fewer inactivating polymorphisms in human populations.
failed_attempts:
- approach: RNAi-based pooled loss-of-function screening in human cells
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: RNAi screens showed significantly weaker correlations with yeast gene essentiality data
    than CRISPR and gene-trap methods (both p<10⁻⁴ by permutation test), and performed similarly to a
    naïve proxy of gene expression levels, which carried no mechanistic information about essentiality
    [s:009].
  span: s:009
- approach: Unoptimized sgRNA libraries for CRISPR/Cas9 genome-wide screening
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Older unoptimized sgRNA libraries gave worse results than the optimized library used
    in this work, indicating that insufficient cleavage activity per guide reduced the power to detect
    essential-gene depletion in a pooled screen [s:009].
  span: s:009
- approach: Retroviral gene-trap mutagenesis alone as a genome-wide essentiality screen
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The gene-trap method is limited to haploid chromosomes and failed to detect any essential
    genes on diploid chromosome 8, meaning it could not provide a complete genome-wide picture of essentiality
    [s:008].
  span: s:008
operator_interface:
  requires:
  - A target system whose functional units can be individually perturbed by a multiplexed library of molecular
    guides
  - A host context with reduced allelic redundancy (near-haploid or otherwise) so that single-hit perturbations
    produce null phenotypes
  - A proliferation or survival readout that couples perturbation identity to population-level abundance
    tracking
  produces:
  - A ranked genome-wide essentiality score per gene, validated by orthogonal mutagenesis and cross-species
    conservation benchmarks
  - A partition of genes into universally essential vs. context-dependent essentiality across multiple
    cellular contexts
  conflicts_with:
  - Systems where essentiality is non-cell-autonomous (paracrine or tissue-level) and invisible to cell-intrinsic
    pooled screens
  - Genomic regions with high-copy tandem amplifications where nuclease-induced cytotoxicity creates false-positive
    essentiality calls
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Deploy a genome-wide multiplexed perturbation library in a reduced-ploidy host so that
    single-hit events produce complete functional nulls, then track population-level abundance shifts
    to identify which units are indispensable for survival.

    '
  before_state: 'A diploid genome in which each gene has two functional copies; knocking out one copy
    leaves the other sufficient, so loss-of-function phenotypes are masked and essentiality is invisible
    to pooled screening.

    '
  obstacle: 'Allelic redundancy in diploid systems prevents single-perturbation events from producing
    null phenotypes, making it impossible to detect gene indispensability through pooled loss-of-function
    screens.

    '
  transformation: '(1) Construct a genome-wide library of molecular guides targeting every gene; (2) deliver
    the library into a near-haploid host where a single cut yields a functional null; (3) propagate cells
    under selection and track guide abundance over time; (4) compute per-gene average log-fold-change
    in guide abundance as the essentiality score; (5) cross-validate with an orthogonal mutagenesis method
    operating on a different molecular principle.

    '
  invariant_exploited: 'In a near-haploid genome, a single nuclease cut at a gene locus produces a complete
    loss-of-function allele with no backup copy, so the survival/death phenotype is a direct, unmasked
    readout of gene indispensability — the haploid state collapses the biallelic redundancy problem to
    a monogenic one.

    '
  cost_paid: 'Requires a rare near-haploid cell line (limiting biological generality); library coverage
    of ~10 guides per gene approaches but does not fully saturate; high-copy genomic regions generate
    false-positive cytotoxicity artifacts; results reflect cancer-cell-line essentiality which may not
    generalize to primary tissues or whole organisms.

    '
  preconditions:
  - Host genome must have reduced allelic redundancy (near-haploid or hemizygous) so single-cut events
    yield nulls
  - Each gene must be targetable by multiple independent molecular guides with sufficient cleavage efficiency
  - A proliferation or survival readout must exist that couples guide identity to population abundance
  - An orthogonal mutagenesis or conservation-based validation method must be available for cross-checking
  failure_modes:
  - Non-cell-autonomous essential genes (paracrine signaling, tissue-level function) are invisible to
    cell-intrinsic pooled screens
  - High-copy tandem amplification regions produce nuclease-induced cytotoxicity unrelated to target gene
    function, yielding false positives
  - Genes with active paralogs are buffered and escape detection even in haploid contexts
  - Essentiality calls in cultured cancer lines may not transfer to primary tissue or organismal contexts
sources:
- id: PMC-4662922
  title: Identification and characterization of essential genes in the human genome
  url: https://doi.org/10.1126/science.aac7041
solves:
- P-identification-and-characterization-of-essential-genes-i
uses:
- targeted-multiplexed-perturbation-pooled-screening
- orthogonal-mutagenesis-cross-validation
breaks_obstacle:
- diploid-redundancy-masking-of-essentiality
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2d973c21311b
  domain_engineer:
    role: eng-13
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 66.46
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Human cells are diploid, so knocking out one copy of a gene often leaves the other copy fully functional, masking essentiality — unlike haploid yeast or bacteria where a single knockout reveals the phenotype immediately [s:003][s:008].
- **What Changed:** The authors built a genome-wide CRISPR/Cas9 sgRNA library optimized for high cleavage activity and ran it in the near-haploid KBM7 cell line, achieving biallelic inactivation at high frequency despite the diploid-like complexity of the genome [s:004][s:008].
- **What Moved:** They identified 1,878 essential genes out of 18,166 targeted (~10% of genes in the dataset), validated by an orthogonal gene-trap screen (r=0.68 correlation) and yeast homolog comparisons (p<10⁻⁴) [s:006][s:007][s:009].
- **One-Sentence Insight:** CRISPR/Cas9 pooled loss-of-function screening in near-haploid human cells can systematically identify the full set of cell-essential genes, revealing that ~18% of them have no previously assigned molecular function and are heavily enriched in RNA processing [s:002][s:012].
- **The Trick:** Use a near-haploid karyotype (KBM7) so that single-cut events produce functional nulls, then cross-validate with a retroviral gene-trap negative-selection screen that operates on a completely different mutagenesis principle [s:004][s:005][s:008].
- **Counterfactual:** Without the near-haploid system, biallelic inactivation would be too rare to detect essentiality by pooled screening, and the gene-trap method alone could only cover haploid chromosomes, missing diploid chromosome 8 entirely [s:008].

## 1. What Was the Problem?

Systematic identification of essential genes in microorganisms had long provided critical insights into molecular biology, but equivalent studies in human cells were blocked by the lack of suitable tools for genome-wide loss-of-function screening [s:003]. Prior to this work, little was known about how the set of cell-essential genes differs across cell types and genotypes, which matters because differentially essential genes likely encode tissue-specific modulators of key cellular processes and represent important targets for cancer therapies [s:003]. The challenge was twofold: first, build a method powerful enough to inactivate genes at the DNA level across the entire human genome in a pooled fashion; second, apply it across multiple cell lines to distinguish universally essential genes from those whose essentiality depends on cellular context, oncogenic drivers, or paralog expression patterns [s:002][s:021].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was diploidy. In diploid human cells, knocking out a single allele of an essential gene often leaves the second allele fully functional, so the cell survives and the gene's essentiality is invisible in a pooled screen [s:008]. RNAi-based approaches had been tried but performed poorly — when benchmarked against yeast gene essentiality data, RNAi screens showed significantly weaker correlations than the CRISPR and gene-trap methods (both p<10⁻⁴ by permutation test), and performed similarly to a naïve proxy of gene expression levels, which carried no mechanistic information about essentiality [s:009]. Additionally, older unoptimized sgRNA libraries gave worse results than the optimized library used here, and the gene-trap method alone was limited to haploid chromosomes — it failed to detect any essential genes on diploid chromosome 8, meaning it could not provide a complete genome-wide picture [s:008][s:009].

## 3. What Solution Worked

The authors deployed two independent, complementary approaches. The first was a CRISPR/Cas9-based genome-wide sgRNA library optimized for high cleavage activity, screened in the near-haploid KBM7 chronic myelogenous leukemia cell line [s:004]. The second was a retroviral gene-trap mutagenesis strategy extended to negative selection: KBM7 cells were transduced with a gene-trap retrovirus, and genes with fewer inactivating-orientation insertions in the surviving population were identified as essential [s:005][s:023]. The CRISPR score (CS) was computed as the average log2 fold-change in sgRNA abundance per gene, with replicate reproducibility of r=0.90 [s:006]. The gene-trap score (GTS) was the fraction of insertions in the inactivating orientation, requiring at least 65 anti-sense inserts per gene for reliable inclusion [s:007]. The two methods correlated well (r=0.68 for overlapping genes), providing mutual validation [s:007]. The CRISPR approach was then extended to three additional cell lines — K562, Raji, and Jiyoye — to map cell-type-specific essentiality [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Library construction and transduction:** A genome-wide sgRNA lentiviral library targeting 18,166 genes was constructed and optimized for high cleavage activity, then used to transduce near-haploid KBM7 cells [s:004][s:006].
2. **Proliferation-based selection:** Cells were grown and sgRNA abundances were tracked over time; cells bearing sgRNAs targeting essential genes were depleted from the population because Cas9-mediated genomic cleavage at those loci was lethal [s:006][s:023].
3. **Scoring:** The CRISPR score (CS) for each gene was the average log2 fold-change across all its sgRNAs, with high replicate reproducibility (r=0.90), yielding 1,878 essential genes (~10% of targeted genes) [s:006].
4. **Orthogonal validation via gene-trap:** A retroviral gene-trap negative-selection screen independently identified essential genes on haploid chromosomes; the GTS correlated with CS at r=0.68, confirming CRISPR accuracy [s:007].
5. **Diploid chromosome 8 as a natural control:** The gene-trap screen found no essential genes on diploid chromosome 8, while CRISPR did — proving that biallelic inactivation occurs at high frequency in the CRISPR screen and that most essential genes are haplosufficient [s:008].
6. **Benchmarking against yeast:** CRISPR and gene-trap scores correlated significantly better with yeast homolog essentiality than RNAi or expression-based proxies (p<10⁻⁴, permutation test) [s:009].
7. **Evolutionary constraint validation:** Essential genes showed broader species retention, higher sequence conservation, fewer inactivating polymorphisms in humans, higher expression levels, and more protein-protein interactions [s:010].
8. **Paralog buffering confirmed:** Genes with paralogs were less likely to be essential, consistent with functional redundancy at the cellular level [s:011].
9. **Functional enrichment and novel gene discovery:** GSEA revealed strong enrichment for DNA replication, RNA transcription, and mRNA translation; ~330 essential genes (18%) had no known function, with substantial enrichment in nucleolar proteins and RNA-processing domains [s:012].
10. **Cross-cell-line comparison:** Screening K562, Raji, and Jiyoye revealed high overall overlap but also cell-line-specific essential genes reflecting developmental origin, oncogenic drivers, and paralog expression — for example, DDX3Y essential only in Raji due to hemizygous splice-site mutations in its paralog DDX3X [s:014][s:015].

## 5. Concrete Walkthrough / Core Equation

The CRISPR score (CS) is defined as the average log2 fold-change in sgRNA abundance for all guides targeting a given gene [s:006]. Here is a deterministic toy check verifying that averaging log2 fold-changes across multiple sgRNAs for a gene produces the expected CS, and that a threshold on CS correctly classifies essential vs. non-essential genes:

```python
# [d:toy_check]
import numpy as np

# Toy: 3 genes, each with 3 sgRNAs. Log2 fold-changes (negative = depleted).
# Gene A: essential (all guides strongly depleted)
# Gene B: non-essential (guides roughly neutral)
# Gene C: borderline
gene_a_log2fc = np.array([-3.0, -2.5, -2.8])
gene_b_log2fc = np.array([0.1, -0.2, 0.05])
gene_c_log2fc = np.array([-1.5, -1.2, -1.8])

# CS = average log2 fold-change per gene (as defined in [s:006])
cs_a = np.mean(gene_a_log2fc)
cs_b = np.mean(gene_b_log2fc)
cs_c = np.mean(gene_c_log2fc)

# Verify averaging identity
assert np.isclose(cs_a, np.mean([-3.0, -2.5, -2.8])), "Gene A CS mismatch"
assert np.isclose(cs_b, np.mean([0.1, -0.2, 0.05])), "Gene B CS mismatch"
assert np.isclose(cs_c, np.mean([-1.5, -1.2, -1.8])), "Gene C CS mismatch"

# Apply a cutoff (e.g., CS < -2.0 => essential)
cutoff = -2.0
essential = {g: (cs < cutoff) for g, cs in [("A", cs_a), ("B", cs_b), ("C", cs_c)]}
assert essential["A"] == True, "Gene A should be essential"
assert essential["B"] == False, "Gene B should not be essential"
assert essential["C"] == False, "Gene C below cutoff"
```

This mirrors the paper's procedure: compute per-gene average log2 fold-change across all sgRNAs, then apply a threshold to call essentiality [s:006][d:toy_check].

## 6. Verification & Where It Breaks

**Verification layers:** The CRISPR essentiality calls were validated by (1) an orthogonal gene-trap screen showing r=0.68 correlation on overlapping genes [s:007], (2) benchmarking against yeast homolog essentiality with p<10⁻⁴ significance [s:009], (3) evolutionary constraint metrics — essential genes showed broader species retention, higher conservation, and fewer inactivating polymorphisms [s:010], and (4) replicate reproducibility of r=0.90 [s:006].

**Where it breaks:** The gene-trap method is limited to haploid chromosomes and cannot assess diploid regions like chromosome 8 [s:008]. Genes acting in a non-cell-autonomous manner are not expected to score as essential in a pooled screen [s:006]. The K562 cell line produced 63 cell-line-specific "essential" genes, but 39 of those resided in a high-copy tandem amplification near 9q34 and 22q11, where sgRNA-mediated cleavage induced cytotoxicity unrelated to the target gene function — a false-positive artifact of genomic architecture, not true essentiality [s:017]. The library covered ~10 constructs per gene, which approaches but does not fully saturate coverage [s:009]. Finally, the method identifies cell-essential genes in cultured cancer lines, which may not fully represent essentiality in primary tissues or whole organisms [s:021].
