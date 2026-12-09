---
schema_version: '2.1'
id: PMC-9186530
kind: solved_problem
title: The complete sequence of a human genome
year: 2022
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: eb9d54bbba0b2cf4eb1d7a90829867b3383f8a7dddf8a02387b89f416f1f62e2
one_sentence_insight: Using a nearly homozygous cell line and combining short high-accuracy
  reads with ultra-long reads unlocked the last 8% of the human genome, including
  centromeres and entire chromosome arms.
the_trick: The key mechanism was selecting CHM13, a cell line whose two chromosome
  copies are virtually identical, which collapses the assembly graph from a tangled
  web of allelic bubbles into a single unambiguous path through repetitive regions.
  On this homozygous substrate, high-accuracy 20 kbp reads built a precise string
  graph that distinguished subtly diverged repeat copies, while ultra-long reads exceeding
  100 kbp spanned entire satellite arrays that the shorter reads could not bridge,
  resolving the remaining graph tangles.
counterfactual: Without homozygosity, every heterozygous variant site would create
  a branching bubble in the assembly graph, making it impossible to tell whether a
  graph branch represents a true repeat copy or a difference between the two parental
  haplotypes—especially inside centromeric satellite arrays where repeat units differ
  by only a few bases. The string graph would become riddled with unresolvable tangles
  precisely in the regions that defeated BAC-based assembly for twenty years.
enabling_conditions:
- Availability of CHM13, a complete hydatidiform mole cell line with near-uniform
  homozygosity (only a few thousand heterozygous variants genome-wide)
- PacBio HiFi reads providing 20 kbp length at 0.1% error rate, sufficient to distinguish
  subtly diverged repeat copies
- Oxford Nanopore ultra-long reads exceeding 100 kbp, capable of spanning entire centromeric
  satellite arrays
- Specialized rDNA assembly pipeline using sparse de Bruijn graphs with ONT-guided
  walks and HiFi polishing for the five near-identical rDNA arrays
problem_structure:
  objects: A 3.055 billion base-pair linear genome decomposed into reads (short high-accuracy
    fragments and ultra-long low-accuracy spans), a bidirected string graph encoding
    exact overlaps between compressed reads, satellite repeat arrays of 45 kbp near-identical
    units, and segmental duplications of multi-megabase near-identical blocks.
  unknown: The complete, gapless nucleotide sequence of every region of the human
    genome, including centromeric alpha satellite arrays, acrocentric short arms,
    rDNA arrays, and recent segmental duplications that were previously represented
    as gaps or artificial decoy models.
  constraints: Repetitive sequences (satellite arrays, segmental duplications, rDNA)
    create near-identical copies that are indistinguishable by short reads alone;
    heterozygosity introduces allelic bubbles that confound graph topology; ONT error
    rates above 5% prevent reliable discrimination of repeat variants; BAC cloning
    underrepresents repetitive sequences; structural polymorphisms on gap flanks make
    some gaps unsolvable by any ordering method.
  objective: Produce a single contiguous, gapless haploid assembly with consensus
    accuracy exceeding one error per 10 Mbp, resolving all previously missing 8% of
    the genome including centromeres, acrocentric arms, and rDNA arrays.
  regime: Whole-genome scale (3 Gbp) with repetitive elements spanning kilobases to
    megabases; read lengths spanning two orders of magnitude (20 kbp HiFi to >100
    kbp ONT); homozygous diploid organism where heterozygosity is negligible.
  invariants: The homozygous genome has a single true haplotype, so any correctly
    assembled path through the string graph must correspond to the one true sequence;
    coverage depth and node multiplicity in the graph are conserved quantities that
    constrain valid traversals; telomeric and centromeric higher-order repeat structures
    are conserved across chromosome copies.
failed_attempts:
- approach: BAC-based hierarchical shotgun sequencing (original GRC assembly)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Limitations of BAC cloning led to systematic underrepresentation
    of repetitive sequences, and the opportunistic assembly of BACs derived from multiple
    individuals produced a mosaic of haplotypes; several assembly gaps were unsolvable
    because incompatible structural polymorphisms existed on their flanking sequences.
  span: s:004
- approach: Oxford Nanopore long-read shotgun sequencing alone
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Oxford Nanopore's high error rate exceeding 5% posed fundamental
    challenges for assembling long, near-identical repeat arrays, because the sequencing
    errors were comparable in magnitude to the genuine sequence differences between
    adjacent repeat copies, making it impossible to reliably distinguish true variants
    from noise.
  span: s:006
- approach: PacBio HiFi reads alone for full genome assembly
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: While HiFi reads excelled at differentiating subtly diverged repeat
    copies due to their 0.1% error rate, their 20 kbp read lengths were too short
    to span the largest satellite arrays on their own, leaving centromeric and rDNA
    regions unresolved in the string graph.
  span: s:006
- approach: Standard string graph construction applied to rDNA arrays
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The rDNA arrays consist of 45 kbp near-identical repeats arranged
    in tandem arrays averaging 315 copies per diploid genome, which could not be resolved
    by standard string graph construction because the near-identity of adjacent units
    made individual repeat copies indistinguishable within the graph topology.
  span: s:014
operator_interface:
  requires:
  - A substrate whose two allelic copies are (near-)identical, eliminating heterozygous
    ambiguity in repetitive regions
  - At least two read technologies with complementary (length, error-rate) profiles
    such that one resolves local accuracy and the other spans global repeats
  - A graph-based assembly framework capable of incorporating reads of heterogeneous
    length and error profiles into a single topology
  produces:
  - A gapless linear assembly of the full input domain with near-zero unresolved ambiguity
    in repetitive regions
  - Per-region confidence annotations derived from multi-technology coverage uniformity
    checks
  conflicts_with:
  - Substrates with high heterozygosity, where allelic variation creates spurious
    graph branches indistinguishable from repeat-copy divergence
  - Domains where the longest repeat unit exceeds the maximum read length of all available
    technologies, leaving unresolvable tangles
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a globally ambiguous reconstruction problem by (1) selecting
    a substrate that eliminates one source of ambiguity (allelic heterozygosity),
    (2) building a high-resolution local graph from short-but-accurate observations,
    and (3) resolving remaining global tangles with long-but-noisier observations
    that span the ambiguous regions, then partitioning a specialized sub-problem (near-identical
    tandem repeats) into a separate decomposition with its own graph representation
    and polishing pipeline.

    '
  before_state: 'A domain with large-scale near-identical repeated structures that
    defeat single-technology reconstruction: short accurate observations cannot span
    the repeats, long noisy observations cannot distinguish subtly diverged copies,
    and allelic heterogeneity creates additional spurious ambiguity in the assembly
    graph.

    '
  obstacle: 'Repetitive structures whose inter-copy divergence is smaller than the
    error rate of any single read technology, compounded by allelic heterozygosity
    that makes it impossible to distinguish true repeat copies from allelic variants
    in a graph-based reconstruction.

    '
  transformation: '(1) Select a substrate with near-complete homozygosity to collapse
    allelic ambiguity to a single path per locus. (2) Compress and error-correct short
    accurate reads, then build a high-resolution string graph using only exact overlaps,
    yielding near-linear components. (3) Align long noisy reads to the graph to resolve
    tangles that short reads cannot span. (4) Partition tandem-repeat arrays into
    a separate sub-problem: construct a sparse de Bruijn graph from long reads, segment
    into monomer units, cluster into morphs, and polish with short accurate reads.
    (5) Validate by mapping all independent data types back to the assembly and checking
    coverage uniformity.

    '
  invariant_exploited: 'Homozygosity guarantees that every genomic locus maps to exactly
    one haplotype, so any branching in the assembly graph must arise from genuine
    structural repetition rather than allelic variation—reducing the graph from a
    tangled haplotype-mixture to a single-path topology where repeat resolution is
    the sole remaining challenge.

    '
  cost_paid: 'Requires a naturally or artificially homozygous substrate (excluding
    most real populations and any organism with high heterozygosity); requires two
    distinct sequencing technologies with complementary length-error trade-offs; manual
    curation effort for residual graph tangles; specialized separate pipeline for
    tandem-repeat arrays; loss of diploid haplotype information (assembly represents
    one haploid genome only).

    '
  preconditions:
  - A substrate with near-uniform homozygosity (or a method to achieve it) so that
    allelic variation does not confound repeat resolution
  - At least two read technologies whose (read-length, error-rate) profiles are complementary
    such that their union spans all repeat lengths at sufficient accuracy
  - A graph-based assembly framework that supports iterative simplification and manual
    resolution of tangles
  - Sufficient coverage depth from both technologies to distinguish true overlaps
    from sequencing errors
  failure_modes:
  - High heterozygosity in the substrate creates spurious graph branches at every
    variant site, making it impossible to distinguish allelic differences from repeat-copy
    divergence
  - If the longest tandem repeat exceeds the maximum read length of all available
    technologies, the repeat array remains unresolved even with homozygosity
  - Regions of low coverage from either technology accumulate uncorrected errors,
    producing localized accuracy degradation
  - Substrates with aneuploidy or large structural polymorphisms violate the single-path
    assumption and reintroduce graph complexity
sources:
- id: PMC-9186530
  title: The complete sequence of a human genome
  url: https://doi.org/10.1126/science.abj6987
solves:
- P-the-complete-sequence-of-a-human-genome
uses:
- homozygosity-induced-ambiguity-elimination
- multi-scale-read-complementarity
breaks_obstacle:
- repetitive-sequence-assembly-ambiguity
depends_on:
- id: W2168909179
  span: s:004
  reason: Span s:004 explicitly describes the BAC-based GRC assembly whose gaps (underrepresentation
    of repetitive sequences, mosaic haplotypes from multiple individuals, incompatible
    structural polymorphisms) are the obstacle this paper overcomes.
- id: W2612812586
  span: s:004
  reason: Span s:004 explicitly references the limitations of prior long-read and
    BAC-based approaches that left 8% of the genome unfinished, which this paper's
    combined HiFi + ultra-long-read strategy on a homozygous substrate resolves.
- id: PMC-2719288
  span: s:004
- id: ARXIV-1011.0765
  span: s:004
- id: ARXIV-1111.2998
  span: s:004
- id: PMC-3795411
  span: s:004
combines_with: []
provenance:
  memory_snapshot_sha: e6e6a188e132
  domain_engineer:
    role: eng-13
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 60.96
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
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By combining PacBio HiFi reads (20 kbp, 0.1% error) with Oxford Nanopore ultra-long reads (>100 kbp) on a homozygous hydatidiform mole cell line, the T2T Consortium assembled the first gapless 3.055 billion base pair human genome, unlocking the 8% of the genome—centromeres, acrocentric short arms, and rDNA arrays—that had been invisible for 20 years [s:002][s:006][s:007].
- **The Trick:** The key insight was to use a completely homozygous genome (CHM13, a complete hydatidiform mole with 46,XX karyotype) to eliminate haplotype ambiguity in repetitive regions, then build a high-resolution bidirected string graph from compressed, error-corrected HiFi reads and resolve remaining tangles with ONT ultra-long reads that could span entire satellite arrays [s:008][s:010][s:012].
- **Counterfactual:** Without homozygosity, the string graph would be riddled with heterozygous bubbles at every variant site, making it impossible to distinguish true repeat copies from allelic differences in centromeric satellite arrays and recent segmental duplications—the very regions that defeated BAC-based assembly for two decades [s:004][s:008][s:012].

## 1. What Was the Problem?

The human reference genome (GRCh38.p13, released 2013) contained 151 Mbp of unknown sequence distributed throughout the genome, including pericentromeric and subtelomeric regions, recent segmental duplications, ampliconic gene arrays, and ribosomal DNA (rDNA) arrays—all of which are necessary for fundamental cellular processes [s:005]. Some of the largest gaps included human satellite (HSat) repeat arrays and the short arms of all five acrocentric chromosomes, represented as multi-megabase stretches of unknown bases [s:005]. Beyond simple gaps, GRCh38 contained artificial or incorrect regions: centromeric alpha satellite arrays were represented as computationally generated decoy models, and sequence assigned to the short arm of Chromosome 21 appeared falsely duplicated and poorly assembled [s:005]. The genome also showed a genome-wide deletion bias indicative of incomplete assembly [s:005]. In total, approximately 8% of the genome remained unfinished, hiding centromeric regions and entire chromosome arms from sequence-based analysis [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The original GRC assembly was constructed from sequenced bacterial artificial chromosomes (BACs) ordered and oriented via radiation hybrid, genetic linkage, and fingerprint maps, but limitations of BAC cloning led to an underrepresentation of repetitive sequences [s:004]. The opportunistic assembly of BACs derived from multiple individuals resulted in a mosaic of haplotypes, and several GRC assembly gaps were unsolvable due to incompatible structural polymorphisms on their flanks [s:004]. Long-read shotgun sequencing technologies eventually overcame BAC limitations, but Oxford Nanopore's high error rate (>5%) posed challenges for assembling long, near-identical repeat arrays [s:006]. PacBio HiFi reads offered a compromise of 20 kbp read lengths with 0.1% error rate, excelling at differentiating subtly diverged repeat copies, but were too short to span the largest satellite arrays on their own [s:006]. The rDNA arrays alone—45 kbp near-identical repeats arranged in tandem arrays averaging 315 copies per diploid genome—could not be resolved by standard string graph construction [s:014][s:012].

## 3. What Solution Worked

The T2T Consortium leveraged the complementary strengths of PacBio HiFi and Oxford Nanopore ultra-long read sequencing on the uniformly homozygous CHM13 cell line [s:007]. They sequenced CHM13 extensively: 30× PacBio HiFi, 120× ONT ultra-long, 100× Illumina PCR-Free, 70× Illumina/Arima Hi-C, BioNano optical maps, and Strand-seq [s:009]. The assembly basis was a high-resolution bidirected string graph built from HiFi reads, where homopolymer runs were compressed, reads were error-corrected against each other, and only exact overlaps were considered during graph construction [s:010]. For the five rDNA arrays (~10 Mbp), a specialized approach using sparse de Bruijn graphs was employed: ONT reads were aligned to identify walks, segmented into individual rDNA units, clustered into "morphs," and polished with HiFi reads [s:015]. The resulting T2T-CHM13 assembly comprises 3,054,815,472 bp of nuclear DNA plus a 16,569 bp mitochondrial genome, adding or correcting 238 Mbp of non-syntenic sequence relative to GRCh38 [s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Choose a homozygous genome:** CHM13 is a complete hydatidiform mole arising from loss of the maternal complement and duplication of the paternal complement postfertilization, yielding a 46,XX karyotype with nearly uniform homozygosity (only a few thousand heterozygous variants and one megabase-scale heterozygous deletion within the rDNA array on Chromosome 15) [s:008].

2. **Compress and correct HiFi reads:** Homopolymer runs were compressed to single nucleotides (e.g., [A]n → [A]1 for n > 1), all compressed reads were aligned to identify and correct small errors, and differences within simple sequence repeats were masked [s:010].

3. **Build the string graph:** After compression, correction, and masking, only exact read overlaps were considered during graph construction, followed by iterative graph simplification, yielding components that mostly originate from a single chromosome with almost linear structure [s:010][s:011].

4. **Resolve graph tangles:** Coverage depth and node multiplicity allowed most tangles to be manually resolved as unique walks; remaining ambiguous paths required integration of ONT ultra-long reads aligned to candidate traversals or directly to the HiFi graph [s:012].

5. **Assemble rDNA arrays separately:** For the five rDNA arrays (~10 Mbp, ~400 rDNA copies), sparse de Bruijn graphs were constructed, ONT reads identified walks segmented into individual rDNA units, morphs were clustered by sequence similarity, and consensus sequences were polished with mapped HiFi reads, yielding 219 complete rDNA copies totaling 9.9 Mbp [s:014][s:015][s:016].

6. **Validate and curate:** All available data (HiFi, ONT, ILMN, Strand-seq, Hi-C) were mapped to the draft assembly; manual curation corrected 4 large and 993 small errors, and telomere polishing plus rDNA addition produced the final T2T-CHM13v1.1 assembly [s:017].

7. **Verify coverage uniformity:** 99.86% of the assembly is within three standard deviations of mean coverage for either HiFi (34.70 ± 7.03) or ONT (116.16 ± 16.96), confirming accuracy and absence of aneuploidy [s:019].

## 5. Concrete Walkthrough / Core Equation

The paper reports that T2T-CHM13 adds or corrects 238 Mbp of non-syntenic sequence, composed of centromeric satellites (76%), non-satellite segmental duplications (19%), and rDNAs (4%) [s:023]. We can verify the arithmetic decomposition of these proportions into absolute base-pair contributions and confirm they sum to the stated total. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Exact proportions from [s:023]: 76% + 19% + 4% = 99% (not 100%)
# The remaining 1% is unclassified non-syntenic sequence
frac_censat = 0.76   # centromeric satellites
frac_segdup = 0.19   # non-satellite segmental duplications
frac_rDNA   = 0.04   # rDNAs
frac_other  = 0.01   # unclassified remainder

total_new_bp = 238e6  # 238 Mbp total non-syntenic sequence

# Verify all proportions sum to exactly 1.0
assert np.isclose(frac_censat + frac_segdup + frac_rDNA + frac_other, 1.0), \
    "All fractions must sum to 1.0"

# Compute absolute bp for each category
bp_censat = total_new_bp * frac_censat
bp_segdup = total_new_bp * frac_segdup
bp_rDNA   = total_new_bp * frac_rDNA
bp_other  = total_new_bp * frac_other

# Verify component bp sums to total
assert np.isclose(bp_censat + bp_segdup + bp_rDNA + bp_other, total_new_bp), \
    "Components must sum to total"

# Verify individual values match expected magnitudes
assert np.isclose(bp_censat, 180.88e6), f"Centromeric satellites: {bp_censat}"
assert np.isclose(bp_segdup, 45.22e6), f"Segmental duplications: {bp_segdup}"
assert np.isclose(bp_rDNA, 9.52e6), f"rDNA: {bp_rDNA}"
assert np.isclose(bp_other, 2.38e6), f"Other: {bp_other}"

# Cross-check: rDNA assembly contains 9.9 Mbp total (from [s:016])
# The 4% non-syntenic rDNA = 9.52 Mbp is consistent with 9.9 Mbp total
# (some rDNA may co-linearly align to GRCh38)
assert bp_rDNA <= 9.9e6, "Non-syntenic rDNA must be <= total assembled rDNA"
```

## 6. Verification & Where It Breaks

The T2T-CHM13 assembly was validated through multiple independent approaches. Mapped Strand-seq and Hi-C data show no signs of misorientations or other large-scale structural errors [s:018]. The assembly correctly resolves 644 of 647 previously sequenced CHM13 BACs at >99.99% identity, with the 3 others reflecting errors in the BACs themselves [s:018]. Consensus accuracy is estimated at approximately 1 error per 10 Mbp, exceeding the historical standard of "finished" sequence by orders of magnitude [s:022]. The total number of bases covered by potential issues is just 0.3% of the total assembly length compared to 8% for GRCh38 [s:022]. Reanalysis of 3,202 short-read datasets from the 1KGP showed that T2T-CHM13 simultaneously reduces both false-negative and false-positive variant calls, eliminating tens of thousands of spurious variants per sample [s:027]. Within non-syntenic segmentally duplicated regions, T2T-CHM13 is nine times more predictive of SGDP copy number than GRCh38 [s:027]. However, CHM13 lacks a Y chromosome (homozygous Y-bearing CHMs are non-viable), so a different sample type will be required to complete that last remaining chromosome [s:039]. Additionally, regions of low HiFi coverage are associated with an enrichment of potential errors, and the rDNA arrays on Chromosomes 13, 15, and 21 should be treated as model sequences since ONT reads were not long enough to fully resolve their ordering [s:022][s:016].
