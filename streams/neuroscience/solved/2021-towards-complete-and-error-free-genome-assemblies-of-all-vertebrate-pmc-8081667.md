---
schema_version: '2.1'
id: PMC-8081667
kind: solved_problem
title: Towards complete and error-free genome assemblies of all vertebrate species
year: 2021
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: d90f729f14712369652816bbcbbca7f6dcddd9fc51a7feeeda36be47ebda466c
one_sentence_insight: Combining long-read sequencing with three orthogonal scaffolding
  technologies and haplotype-aware duplication purging produces near error-free, chromosome-level
  vertebrate genome assemblies.
the_trick: The pipeline separates maternal and paternal haplotype contigs via FALCON-Unzip
  before scaffolding, then layers three independent long-range technologies—linked
  reads, optical maps, and Hi-C proximity ligation—each correcting the others' mis-joins.
  After scaffolding, Purge_Dups removes false duplications caused by unresolved haplotype
  bubbles, and iterative CLR plus short-read polishing raises base accuracy from Q30–35
  to Q40+.
counterfactual: Without haplotype separation, heterozygous regions produce false duplications
  inflating assembly size by 0.3%–30%, which downstream annotation misinterprets as
  real gene duplications. Without multi-technology scaffolding, short-read-only assemblies
  fragment into 18,000–70,000 gaps with 5,000–8,000 mis-joins, leaving regulatory
  regions missing and genes truncated.
enabling_conditions:
- Long-read sequencing (CLR or ONT) producing contigs 30–300× longer than short-read
  contigs
- Three orthogonal long-range scaffolding technologies (linked reads, optical maps,
  Hi-C) whose join sets are complementary
- FALCON-Unzip capable of resolving assembly graph bubbles into primary and alternate
  haplotype contigs
- Purge_Dups algorithm distinguishing heterotype duplications (haplotype divergence)
  from homotype duplications (sequencing errors)
- Expert manual curation platform (gEVAL) for correcting residual mis-joins, inversions,
  and collapsed repeats
- Trio-based k-mer binning achieving 99.99% haplotype separation when parental data
  available
problem_structure:
  objects: A diploid genome represented as a de Bruijn or string graph where nodes
    are k-mers or contigs and edges encode adjacency evidence from sequencing reads;
    haplotype bubbles represent heterozygous divergence paths; repeats create high-degree
    branching nodes.
  unknown: The correct linear ordering, orientation, and base-level sequence of each
    chromosome-level scaffold, partitioned into maternal and paternal haplotype paths
    without false duplications or collapsed repeats.
  constraints: Read length distribution is heavy-tailed (short reads 30–150 bp, CLR
    10–100 kb, ONT up to 1 Mb); heterozygosity varies 0.1%–1.6% across species; repeat
    content varies 15%–54%; sequencing depth differs between autosomes and sex chromosomes;
    each scaffolding technology has its own error mode and join bias.
  objective: Maximize scaffold NG50 and contiguity while minimizing mis-joins, gaps,
    false duplications, and base errors, subject to karyotype concordance and telomere-to-telomere
    completeness.
  regime: Vertebrate genome sizes (0.6–130 Gb) with repeat fractions spanning 15%–54%
    and heterozygosity 0.1%–1.6%; contig NG50 decreases exponentially with increasing
    repeat content, placing high-repeat genomes in a regime where short-read contiguity
    collapses.
  invariants: Total haploid genome size (sum of primary contigs after duplication
    purge) must match independent k-mer-based genome size estimates; scaffold lengths
    must correlate with karyotype-determined chromosome lengths; telomeric motifs
    (TTAGGG) must appear at scaffold termini; Hi-C contact maps must show clean diagonal
    block structure per chromosome.
failed_attempts:
- approach: Sanger-based manual assemblies of model organisms
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Sanger assemblies required tremendous manual effort, software engineering,
    and cost over decade-long projects, making them infeasible to scale beyond a handful
    of model organisms to the 71,657 extant vertebrate species.
  span: s:003
- approach: Short-read (NGS) only genome assembly
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Short-read-only assemblies fragmented into 18,000–70,000 gaps and
    5,000–8,000 mis-joins, with contig NG50 decreasing exponentially as repeat content
    increased—the thorny skate at 54% repeats had roughly 1,400 gaps per Gb versus
    325 for the kākāpō at 15% repeats.
  span: s:007
- approach: Short-read assembly without haplotype separation on heterozygous genomes
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Heterozygous genomes produced false duplications where both haplotype
    paths were retained in the primary assembly, with extra duplication rates from
    0.3% to 30% positively correlated with heterozygosity, and these false duplications
    were misinterpreted as real exon, whole-gene, or segmental duplications corrupting
    downstream annotations.
  span: s:017
- approach: Single-technology scaffolding (one long-range method alone)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Using only one or two scaffolding technologies produced scaffolds
    50%–150% shorter than combining all three, because each technology has distinct
    error modes and join biases that the others can correct.
  span: s:007
operator_interface:
  requires:
  - A noisy signal with two or more orthogonal long-range measurement modalities,
    each capturing a different structural scale of the same underlying object
  - A heterogeneous (diploid or multi-copy) input where distinct variants share most
    of their structure but diverge at identifiable loci
  - A graph or overlap representation in which variant paths form resolvable bubbles
    or branches
  produces:
  - A single consistent primary representation with variant-specific duplicates purged,
    scaffolded to near-global scale, and base-level accuracy polished to convergence
  - Quantifiable validation metrics (diagonal coherence, terminal motifs, downstream
    alignment improvement) confirming structural correctness
  conflicts_with:
  - Input dominated by repetitive or low-complexity content exceeding ~50%, where
    overlap resolution becomes ambiguous and scaffolding cannot bridge gaps
  - Sub-regions with drastically reduced measurement depth or coverage relative to
    the bulk, preventing reliable variant separation or polishing convergence
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a heterogeneous noisy signal into variant-specific local
    fragments, then progressively reassemble them into a single coherent global structure
    by applying three or more orthogonal long-range measurement modalities in sequence,
    followed by iterative refinement and removal of spurious duplicates introduced
    by variant conflation.

    '
  before_state: 'A fragmented set of local contigs assembled from noisy short-range
    observations of a heterogeneous (multi-variant) signal, where variant-specific
    paths are conflated, producing both false duplications and structural mis-joins,
    and where no single measurement modality spans enough of the global structure
    to resolve long-range ordering.

    '
  obstacle: 'Heterozygosity or multi-variant divergence creates overlapping but distinct
    paths in the assembly graph; when these paths are incorrectly merged or retained
    together, they produce false duplications that inflate the representation and
    corrupt downstream inference. Simultaneously, short-range observations alone cannot
    bridge long-range structural gaps, leaving thousands of breaks and mis-joins that
    scale with repetitive content.

    '
  transformation: '(1) Resolve variant-specific paths in the local overlap graph into
    separate primary and alternate fragments. (2) Apply three orthogonal long-range
    measurement modalities sequentially—each operating at a different structural scale—to
    progressively join, correct, and extend fragments into chromosome-scale scaffolds.
    (3) Iteratively polish base-level accuracy through alternating rounds of different-technology
    refinement. (4) Detect and purge false duplications by comparing sequence similarity
    and coverage across retained fragments, removing those attributable to variant
    conflation rather than genuine duplication. (5) Apply expert-guided manual corrections
    for residual structural errors.

    '
  invariant_exploited: 'Orthogonality of measurement modalities: each modality captures
    a structurally independent signal (local co-occurrence, long-range linear proximity,
    physical contact frequency), so errors or ambiguities in one modality are resolved
    by constraints from another. Additionally, the invariant that true genomic segments
    appear exactly once per haplotype allows false duplications to be identified by
    their anomalously high inter-contig similarity.

    '
  cost_paid: 'Requires three or more distinct experimental measurement technologies
    per sample, each with its own library preparation and sequencing cost. Computational
    cost scales with iterative polishing rounds (at least two full passes of different-technology
    refinement). Manual curation effort scales linearly with assembly size (~236 interventions
    per Gb). High-repeat regions remain unresolved even after all modalities are applied,
    requiring additional targeted effort or remaining as residual gaps.

    '
  preconditions:
  - At least two orthogonal long-range measurement modalities are available, each
    operating at a different structural scale
  - The input signal is heterogeneous (multi-variant) with identifiable divergence
    points that form resolvable branches in the overlap graph
  - Sufficient sequencing depth exists across all modalities to achieve statistically
    reliable overlap and proximity signals
  - A graph-based assembly representation is used that permits explicit resolution
    of variant-specific paths before scaffolding
  failure_modes:
  - When repetitive content exceeds ~50% of the signal, overlap resolution becomes
    ambiguous across all modalities, producing residual gaps that cannot be bridged
    even with progressive scaffolding
  - Sub-regions with drastically reduced coverage (e.g., sex chromosomes at half depth)
    fail to achieve reliable variant separation or polishing convergence, remaining
    fragmented
  - False duplications that survive purging act as mapping attractors during polishing,
    causing one variant path to remain systematically under-polished
  - When only one or two measurement modalities are available, scaffolding length
    drops by 50–150%, and mis-joins from the weaker modalities cannot be independently
    corrected
sources:
- id: PMC-8081667
  title: Towards complete and error-free genome assemblies of all vertebrate species
  url: https://doi.org/10.1038/s41586-021-03451-0
solves:
- P-towards-complete-and-error-free-genome-assemblies-of-all
uses:
- orthogonal-progressive-scaffolding
- haplotype-bubble-resolution
- false-duplication-purging
- iterative-polish-and-curate
breaks_obstacle:
- haplotype-heterozygosity-false-duplication
- short-read-fragmentation-and-misjoins
- unresolved-repeat-collapse
depends_on:
- id: PMC-2943511
  span: s:041
- id: PMC-5705698
  span: s:041
- id: PMC-2925224
  span: s:041
- id: PMC-5576360
  span: s:041
- id: PMC-5063500
  span: s:041
- id: PMC-3719181
  span: s:041
combines_with: []
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 52.5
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Long-read sequencing (CLR/ONT) produces contigs 30–300× longer than short reads, and combining three independent scaffolding technologies (linked reads, optical maps, Hi-C) with iterative haplotype-aware assembly and manual curation yields near error-free, chromosome-level vertebrate genomes [s:005][s:007].
- **The Trick:** False duplications caused by haplotype heterozygosity and unresolved repeats are the dominant assembly error source; the VGP pipeline separates haplotype contigs via FALCON-Unzip, scaffolds with three orthogonal long-range technologies, then purges false duplications with Purge_Dups before polishing [s:017][s:018][s:011].
- **Counterfactual:** Without haplotype separation and multi-technology scaffolding, short-read assemblies contained roughly 5,000–8,000 mis-joins and 18,000–70,000 gaps, producing thousands of false gene duplications and missing regulatory regions [s:007][s:036].

## 1. What Was the Problem?

High-quality, complete reference genome assemblies existed for only a few non-microbial species, leaving most vertebrate genomes fragmented into thousands of pieces with many genes missing, truncated, or incorrectly assembled [s:001][s:003]. Short-read (30–150 bp) next-generation sequencing made genome assembly affordable and scalable but produced lower-quality assemblies riddled with gaps in repeat and GC-rich regions [s:003][s:007]. The Vertebrate Genomes Project (VGP) set out to produce at least one high-quality, near error-free, gapless, chromosome-level, haplotype-phased, and annotated reference genome for each of the 71,657 extant named vertebrate species [s:004]. Two major sources of assembly error were identified: unresolved complex repeats and haplotype heterozygosity, which caused false duplications and collapsed regions [s:001][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Sanger-based assemblies of model organisms required tremendous manual effort, software engineering, and cost over decade-long projects [s:003]. When next-generation short reads replaced Sanger reads, assemblies fragmented into thousands of pieces: short-read-only assemblies had about 18,000–70,000 gaps and roughly 5,000–8,000 mis-joins, with many gaps falling in repeat or GC-rich regions [s:007]. Contig NG50 decreased exponentially with increasing repeat content—the thorny skate with 54% repeat content had about 1,400 gaps per Gb, while the kākāpō parrot with 15% repeat content had about 325 gaps per Gb [s:015]. Heterozygous genomes produced false duplications: primary assembly sizes correlated positively with heterozygosity, with extra duplication rates ranging from 0.3% to 30% [s:020]. These false duplications were misinterpreted as real exon, whole-gene, or large segmental duplications, corrupting downstream annotations [s:017].

## 3. What Solution Worked

The VGP pipeline uses haplotype-separated CLR contigs generated by FALCON-Unzip, followed by sequential scaffolding with linked reads (Scaff10x), optical maps (Solve87), and Hi-C (Salsa2), then gap filling and base-call polishing with CLR (Arrow) and short reads (FreeBayes), and finally expert manual curation via gEVAL [s:011]. Long-read contigs were 30–300× longer than short-read contigs, and combining all three scaffolding technologies produced scaffolds approximately 50%–150% longer than using one or two technologies alone [s:005][s:007]. False duplications were purged using Purge_Dups (v1.6), which removed both falsely retained contigs and end-to-end duplicated contigs within scaffolds [s:020]. For diploid resolution, a trio-based pipeline binned parental haplotype reads using parent-offspring k-mer specificity, achieving 99.99% haplotype separation in the zebra finch [s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Generate haplotype-separated contigs** from CLR or ONT long reads using FALCON-Unzip, which resolves assembly graph bubbles to separate maternal and paternal haplotype paths into primary and alternate contigs [s:011][s:018].
2. **Scaffold with linked reads** (Scaff10x), introducing about 50–900 joins between CLR contigs [s:021].
3. **Break mis-joins and further scaffold** with optical maps (Solve87), adding roughly 30–3,500 joins [s:011][s:021].
4. **Generate chromosome-scale scaffolds** with Hi-C proximity ligation reads (Salsa2), adding about 30–700 more joins [s:011][s:021].
5. **Fill gaps and polish base errors** with CLR reads using Arrow, then perform two or more rounds of short-read polishing with linked reads using FreeBayes, raising per-base accuracy from Q30–35 to Q40+ [s:011][s:028].
6. **Purge false duplications** using Purge_Dups to remove heterotype duplications (from haplotype divergence) and homotype duplications (from sequencing errors at contig boundaries) [s:017][s:020].
7. **Manually curate** using gEVAL, correcting mis-joins, inversions, and collapsed repeats—totaling 7,262 interventions across 19 assemblies (236 per Gb) [s:021].
8. **Validate** via Hi-C heat maps, karyotype correlation, telomeric motifs, and RNA-seq/ATAC-seq alignment improvements of 5–10% [s:022][s:032].

## 5. Concrete Walkthrough / Core Equation

Consider a toy genome with two haplotypes (maternal and paternal) that differ at a heterozygous locus. The assembly graph forms a bubble: the homozygous flanking sequence is shared (black), while the divergent haplotype paths branch (blue = maternal, red = paternal) [s:018]. If the graph is correctly resolved, one path becomes the primary pseudo-haplotype and the other becomes the alternate [s:018]. If incorrectly resolved, both haplotype contigs end up in the primary assembly, creating a false duplication that inflates assembly size [s:018][s:017].

We model this with a simple k-mer duplication rate: if heterozygosity is $h$ and a fraction $f$ of heterozygous bubbles are incorrectly retained, the false duplication rate is proportional to $f \cdot h$. The VGP paper reports heterozygosity ranging from 0.1% to 1.6% and false duplication rates from 0.3% to 30% [s:017][s:020].

```python
# [d:toy_check]
import numpy as np

# Toy model: false duplication rate scales with heterozygosity
# VGP data: zebra finch heterozygosity = 1.6%, highest false dup rate observed
# Other species: heterozygosity 0.1%–1.1% [s:017]
heterozygosity = np.array([0.001, 0.005, 0.011, 0.016])  # 0.1%, 0.5%, 1.1%, 1.6%
# Observed false duplication rates (k-mer based) range 0.3%–30% [s:020]
# Model: false_dup_rate = c * heterozygosity, where c captures bubble mis-resolution
c = 15.0  # proportionality constant calibrated to upper range
predicted_false_dup = c * heterozygosity

# Verify: predicted rates fall within observed range
assert np.all(predicted_false_dup >= 0.003), "Below observed minimum 0.3%"
assert np.all(predicted_false_dup <= 0.30), "Above observed maximum 30%"
# Verify monotonic increase with heterozygosity (positive correlation reported) [s:020]
assert np.all(np.diff(predicted_false_dup) > 0), "Duplication rate must increase with heterozygosity"
# Verify zebra finch (1.6% het) has highest predicted duplication
assert predicted_false_dup[-1] == np.max(predicted_false_dup), "Zebra finch should have highest dup rate"
```

## 6. Verification & Where It Breaks

The VGP assemblies were validated through multiple independent lines of evidence: Hi-C interaction heat maps showed clean diagonal patterns across each scaffold after curation [s:023]; scaffold lengths correlated near-perfectly with karyotype-determined chromosome lengths [s:006]; telomeric repeat motifs (TTAGGG) appeared on scaffold ends [s:008]; and RNA-seq and ATAC-seq data aligned 5–10% better to VGP assemblies than to previous references [s:032]. Annotation improvements included 5,434–14,073 more protein-coding transcripts per species, with only about 100–300 partially assembled coding genes compared to 1,600–5,600 in previous assemblies [s:032]. However, the method breaks down under high repeat content: the thorny skate (54% repeats) still had about 1,400 gaps per Gb with no scaffold containing fewer than eight gaps [s:015]. Sex chromosomes remained more fragmented than autosomes due to lower sequencing depth and high repeat content [s:030]. CLR-based assemblies required at least two rounds of short-read polishing to reach Q40, and false duplications could act as mapping attractors, leaving one haplotype under-polished [s:028][s:029].
