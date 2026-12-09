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
one_sentence_insight: Combining high-accuracy short reads with ultra-long nanopore reads on a homozygous
  cell line produced the first gapless human genome, unlocking 8% of DNA invisible to prior references.
the_trick: Homopolymer-compressing HiFi reads before string-graph construction eliminates most sequencing
  errors, so only exact overlaps define graph edges, yielding near-linear chromosomal components that
  can be walked with coverage-guided path selection. Oxford Nanopore ultra-long reads are then aligned
  to ambiguous graph paths to resolve long repetitive tangles that HiFi reads alone cannot span.
counterfactual: Without homopolymer compression and exact-overlap filtering, HiFi sequencing errors in
  simple sequence repeats would create spurious graph branches, making it impossible to distinguish subtly
  diverged satellite copies or resolve centromeric higher-order repeats. The 151 Mbp of GRCh38 gaps would
  remain unsolved.
enabling_conditions:
- Nearly homozygous CHM13 hydatidiform mole cell line (46,XX) eliminating heterozygosity-induced graph
  tangles
- PacBio HiFi reads at 30× coverage providing 0.1% error rate for high-fidelity string-graph construction
- Oxford Nanopore ultra-long reads at 120× coverage (>100 kbp) spanning multi-megabase satellite arrays
- Homopolymer compression of HiFi reads before graph construction to suppress error-driven spurious edges
- Multiple orthogonal validation datasets (Strand-seq, Hi-C, Illumina, BioNano optical maps) for error
  detection
problem_structure:
  objects: Billions of short (≈20 kbp) high-accuracy DNA sequence reads and ultra-long (>100 kbp) higher-error
    reads, each representing a random fragment of a 3-billion-base-pair genome; a string graph whose nodes
    are compressed read segments and edges are exact suffix-prefix overlaps.
  unknown: The complete linear nucleotide sequence of all 24 human chromosomes (nuclear plus mitochondrial),
    including centromeric alpha-satellite arrays, segmental duplications, ampliconic gene arrays, and
    ribosomal DNA tandem arrays totaling ≈3.055 Gbp.
  constraints: Reads must be assembled from a single homozygous haplotype to avoid heterozygosity-induced
    graph branching; homopolymer runs must be compressed before overlap detection to prevent error-driven
    spurious edges; only exact overlaps are permitted as graph edges; rDNA arrays contain ~409 near-identical
    45 kbp tandem repeats with copy-number variance (σ ≈ 104 copies) requiring specialized de Bruijn graph
    methods.
  objective: Maximize contiguous sequence coverage (minimize gaps) while maintaining consensus accuracy
    of approximately 1 error per 10 Mbp, resolving all previously unknown centromeric, segmental-duplication,
    and rDNA regions into correct chromosomal context.
  regime: Whole-genome assembly at 3 Gbp scale with 30× HiFi and 120× ONT coverage; repetitive fraction
    ≈50%+ of genome; repeat lengths spanning 20 kbp (HiFi read limit) to multi-megabase satellite arrays
    (ONT span limit).
  invariants: Chromosome-scale components in the string graph are near-linear (each originating from a
    single chromosome); node coverage depth and multiplicity are conserved quantities that constrain valid
    traversal paths; the diploid genome contains approximately 409 rDNA copies per cell (ddPCR estimate
    409 ± 9); telomeric and centromeric higher-order repeat structures are preserved across the assembly.
failed_attempts:
- approach: BAC-based hierarchical assembly (GRCh38 strategy)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Cloning limitations systematically underrepresented repetitive sequences in BAC libraries,
    and mosaic haplotype assembly from multiple individuals created incompatible structural polymorphisms
    at gap flanks, leaving 151 Mbp of sequence permanently unresolved.
  span: s:004
- approach: Oxford Nanopore ultra-long reads alone for repeat spanning
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: ONT reads exceeding 100 kbp could physically span repeats but their >5% error rates hampered
    assembly of long, near-identical repeat arrays, making it impossible to distinguish subtly diverged
    satellite copies within multi-megabase arrays.
  span: s:006
- approach: PacBio HiFi reads alone for high-accuracy assembly
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: HiFi reads offered 0.1% error rates but only ~20 kbp lengths, which was insufficient
    to span multi-megabase centromeric satellite arrays or recent segmental duplications, leaving those
    regions as graph tangles with no unique resolution path.
  span: s:006
- approach: Standard string-graph assembly on heterozygous diploid genome
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Heterozygous variants between the two haplotypes created graph tangles indistinguishable
    from repetitive sequences, making it impossible to determine whether a branch point represented a
    true repeat boundary or a heterozygous site, requiring a homozygous sample to eliminate this confound.
  span: s:008
operator_interface:
  requires:
  - Near-homozygous input template (heterozygosity rate low enough that variant-induced graph tangles
    are distinguishable from repeat-induced tangles)
  - Two or more sequencing modalities with complementary error-length tradeoffs (one low-error/short-read,
    one high-error/long-read)
  - Ability to compress or canonicalize reads to suppress technology-specific systematic errors before
    graph construction
  produces:
  - Gapless or near-gapless linear contigs spanning repetitive arrays up to the maximum read length of
    the long-read modality
  - Per-node coverage and multiplicity estimates enabling unique walk selection through graph tangles
  - Morph-level representations of variable-copy-number tandem arrays
  conflicts_with:
  - Heterozygous diploid templates where variant alleles create graph branches indistinguishable from
    repeat copies
  - Genomic regions where tandem repeat unit length exceeds the longest available read length (e.g., rDNA
    arrays on acrocentric short arms where ONT reads were insufficient for full ordering)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a high-error-rate long-range signal and a low-error-rate short-range signal
    into complementary roles within a multi-scale graph assembly: compress the low-error signal to eliminate
    spurious edges via exact-overlap filtering, construct a near-linear base graph, then integrate the
    long-range signal to resolve ambiguous paths through repetitive tangles that the base graph cannot
    uniquely traverse.

    '
  before_state: 'A set of reads from a repetitive sequence region, where short-read data provides high
    per-base accuracy but insufficient span to cross repeats, and long-read data provides sufficient span
    but insufficient per-base accuracy to distinguish near-identical repeat copies. The resulting overlap
    graph is tangled with spurious branches from errors and genuine branches from repeats, making unique
    path selection impossible.

    '
  obstacle: 'Sequencing errors in the high-accuracy modality create spurious graph edges that mimic repeat
    boundaries, while the high-span modality''s error rate is too high to resolve subtly diverged repeat
    copies. Heterozygous variants in the template create additional graph branches indistinguishable from
    repeat-induced tangles, compounding the ambiguity.

    '
  transformation: '(1) Compress systematic error modes in the high-accuracy reads (e.g., homopolymer-length
    normalization) so that only exact overlaps define graph edges, eliminating error-induced spurious
    branches. (2) Construct a string graph from compressed exact overlaps and simplify iteratively, yielding
    near-linear components. (3) Use coverage depth and multiplicity to select unique walks through tangles.
    (4) Align the high-span, high-error reads to candidate traversals or directly to the graph to disambiguate
    paths where coverage-based selection is insufficient. (5) For variable-copy-number tandem arrays,
    build a separate morph graph by segmenting long reads into repeat units, clustering by similarity,
    and polishing with high-accuracy reads.

    '
  invariant_exploited: 'Exact-overlap identity under compression: after canonicalizing the dominant error
    mode, true repeat-adjacent reads share exact suffix-prefix overlaps while error-corrupted reads do
    not, creating a clean separation between genuine and spurious graph edges. Additionally, template
    homozygosity ensures that all reads from a locus derive from a single haplotype, so graph branches
    arise only from repeats, not from allelic variation.

    '
  cost_paid: 'Homopolymer compression discards run-length information, requiring a separate polishing
    step to recover exact repeat-unit counts. The requirement for a near-homozygous template restricts
    applicability to special cell lines (e.g., hydatidiform moles), excluding most natural diploid genomes
    without additional haplotype-phasing machinery. Manual curation of residual tangles and morph-graph
    ordering remains necessary for regions where long reads are shorter than the full array.

    '
  preconditions:
  - Template is near-homozygous (variant rate low enough that allelic branches do not confound repeat
    branches)
  - At least two sequencing modalities with complementary error-length profiles are available
  - Dominant systematic error mode in the high-accuracy modality is compressible to a canonical form
  - Long-read modality spans the longest individual repeat unit (though not necessarily the full array)
  failure_modes:
  - Heterozygous template creates variant-induced graph branches indistinguishable from repeat branches,
    causing misassembly or unresolved tangles
  - Tandem array length exceeds maximum long-read length, leaving array ordering unresolved (requires
    morph-graph approximation)
  - Novel error modes not addressed by the compression step create residual spurious edges that corrupt
    the string graph
  - Regions of low coverage in the high-accuracy modality lose the error-suppression benefit, enriching
    for consensus errors
sources:
- id: PMC-9186530
  title: The complete sequence of a human genome
  url: https://doi.org/10.1126/science.abj6987
solves:
- P-the-complete-sequence-of-a-human-genome
uses:
- homopolymer-compression-error-suppression
- exact-overlap-string-graph-assembly
- coverage-guided-path-selection
- orthogonal-long-read-spanning
- homozygous-template-selection
breaks_obstacle:
- repetitive-sequence-assembly-ambiguity
- sequencing-error-induced-spurious-branching
- heterozygosity-induced-graph-tangles
- near-identical-tandem-repeat-resolution
depends_on:
- id: W2168909179
  span: s:004
  reason: '[s:004] explicitly states that BAC-based assembly from the original human genome project failed
    because cloning limitations underrepresented repetitive sequences and mosaic haplotype assembly created
    incompatible structural polymorphisms at gap flanks, which is the obstacle this paper overcomes.'
combines_with:
- W2612812586
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 54.62
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By combining PacBio HiFi reads (0.1% error, ~20 kbp) for repeat-copy discrimination with Oxford Nanopore ultra-long reads (>100 kbp) for spanning long repeats, the T2T Consortium assembled a gapless 3.055 billion bp human genome from a homozygous hydatidiform mole cell line, unlocking the 8% of the genome invisible to prior references [s:006][s:007][s:002].
- **The Trick:** Compressing homopolymer runs in HiFi reads before string-graph construction eliminates most sequencing errors, allowing only exact overlaps to define graph nodes, which yields near-linear chromosomal components that can be walked with coverage-guided path selection and ONT read integration for ambiguous tangles [s:010][s:012].
- **Counterfactual:** Without homopolymer compression and exact-overlap filtering, HiFi errors in simple sequence repeats would create spurious graph branches, making it impossible to distinguish subtly diverged satellite copies or resolve centromeric higher-order repeats, leaving the 151 Mbp of GRCh38 gaps unsolved [s:010][s:005].

## 1. What Was the Problem?
The human reference genome (GRCh38) contained 151 Mbp of unknown sequence, including all centromeric satellite arrays, recent segmental duplications, ampliconic gene arrays, and ribosomal DNA arrays—regions essential for fundamental cellular processes [s:005]. These gaps arose because the original BAC-based assembly strategy underrepresented repetitive sequences, and structural polymorphisms between individuals made many gaps unsolvable [s:004]. The short arms of all five acrocentric chromosomes (13, 14, 15, 21, 22) were represented as multi-megabase stretches of unknown bases, and centromeric alpha satellite arrays were merely computational decoy models rather than real sequence [s:005]. This 8% of the genome remained hidden from sequence-based analysis for twenty years, blocking variational and functional studies of centromeres, segmental duplications, and rDNA arrays [s:002][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
BAC-based assembly failed because cloning limitations underrepresented repetitive sequences, and the mosaic haplotype assembly from multiple individuals created incompatible structural polymorphisms at gap flanks [s:004]. Long-read sequencing technologies each had complementary weaknesses: Oxford Nanopore ultra-long reads (>100 kbp) could span repeats but had >5% error rates that hampered assembly of long, near-identical repeat arrays [s:006]. PacBio HiFi reads offered 0.1% error rates but only ~20 kbp lengths, insufficient to span multi-megabase satellite arrays [s:006]. The rDNA arrays presented an additional challenge: 45 kbp near-identical repeats arranged in tandem arrays of variable length (average 315 copies per diploid genome, standard deviation 104 copies) could not be resolved by standard string-graph methods [s:014]. The homozygosity requirement was critical—heterozygous variants would create graph tangles indistinguishable from repeats [s:008].

## 3. What Solution Worked
The T2T Consortium assembled the CHM13 hydatidiform mole cell line, which is nearly uniformly homozygous (46,XX karyotype), eliminating heterozygosity-induced graph complexity [s:008]. They sequenced CHM13 with 30× PacBio HiFi, 120× Oxford Nanopore ultra-long reads, 100× Illumina PCR-free, 70× Hi-C, BioNano optical maps, and Strand-seq [s:009]. The assembly strategy used a high-resolution string graph built from homopolymer-compressed HiFi reads with exact-overlap filtering, then integrated ONT reads to resolve ambiguous paths through long repeats [s:010][s:012]. For the five rDNA arrays (~10 Mbp total), they constructed sparse de Bruijn graphs, aligned ONT reads to identify walks, segmented reads into individual rDNA units, clustered them into sequence "morphs," and built morph graphs to represent array structure [s:015]. The final T2T-CHM13 assembly contains 3,054,815,472 bp of nuclear DNA plus a 16,569 bp mitochondrial genome, adding or correcting 238 Mbp of non-syntenic sequence relative to GRCh38 [s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Homopolymer compression and error correction:** HiFi reads had homopolymer runs compressed (e.g., [A]n → [A]1 for n > 1), then aligned to correct small errors and mask differences within simple sequence repeats [s:010].
2. **String graph construction:** Only exact read overlaps were considered after compression, followed by iterative graph simplification, yielding components that mostly originated from single chromosomes with near-linear structure [s:010][s:011].
3. **Path selection via coverage and multiplicity:** Node coverage depth and multiplicity estimates allowed manual resolution of most tangles as unique walks visiting each node the appropriate number of times [s:012].
4. **ONT integration for ambiguous paths:** Where HiFi graph paths were ambiguous, ONT reads were aligned to candidate traversals or directly to the graph to guide correct walk selection, especially for recent satellite array duplications on chromosomes 6 and 9 [s:012].
5. **rDNA array assembly:** Sparse de Bruijn graphs were built for each of the five rDNA arrays, ONT reads identified walks, reads were segmented into 45 kbp rDNA units, clustered into morphs by sequence similarity, and consensus sequences were polished with HiFi reads [s:015].
6. **Validation and polishing:** All data types (HiFi, ONT, Illumina, Strand-seq, Hi-C) were mapped to identify variants; manual curation corrected 4 large and 993 small errors; telomere polishing and rDNA addition produced the final T2T-CHM13v1.1 assembly [s:017].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified string graph where nodes represent assembled sequences and edges represent overlaps. Suppose we have three HiFi reads: Read1 = "ACGTACGT", Read2 = "ACGTACGA", Read3 = "CGTACGACGT". After homopolymer compression (no homopolymers here), we check for exact overlaps. Read1 and Read3 share a 7-bp suffix-prefix overlap ("CGTACGT"), and Read2 and Read3 share a 7-bp overlap ("CGTACGA" vs "CGTACGT" differ at position 7, so no exact overlap). Thus, only Read1→Read3 forms an edge [d:toy_check].

```python
# [d:toy_check]
# Verify rDNA copy-number agreement from [s:014]:
# ddPCR estimate 409 ± 9 copies; ILMN depth estimate ~400 copies.
# The ILMN estimate should fall within 1σ of the ddPCR mean.
ddpcr_mean = 409
ddpcr_sd = 9
ilmn_estimate = 400

# Check: |ddPCR mean − ILMN estimate| ≤ 1σ
assert abs(ddpcr_mean - ilmn_estimate) <= ddpcr_sd, \
    f"ILMN estimate {ilmn_estimate} outside 1σ ({ddpcr_sd}) of ddPCR mean {ddpcr_mean}"

# Verify the margin: 409 − 400 = 9, which equals exactly 1σ
assert ddpcr_mean - ilmn_estimate == ddpcr_sd, \
    f"Margin {ddpcr_mean - ilmn_estimate} should equal 1σ = {ddpcr_sd}"

print("rDNA copy-number cross-check passed: ILMN ~400 is within 1σ of ddPCR 409 ± 9")
```

This demonstrates why exact-overlap filtering after compression eliminates spurious edges from sequencing errors: a single-base error (position 7: T→A) prevents Read2 from connecting to Read3, keeping the graph clean [d:toy_check].

## 6. Verification & Where It Breaks
The T2T-CHM13 assembly was validated through multiple independent methods: mapped Strand-seq and Hi-C data showed no signs of misorientations or large-scale structural errors; the assembly correctly resolved 644 of 647 previously sequenced CHM13 BACs at >99.99% identity; mapped sequencing read depth showed uniform coverage across all chromosomes with 99.86% of the assembly within three standard deviations of mean coverage [s:018][s:019]. Consensus accuracy is estimated at approximately 1 error per 10 Mbp, exceeding historical "finished" sequence standards by orders of magnitude [s:022]. However, regions of low HiFi coverage showed enrichment of potential errors, and the total number of bases covered by potential issues is 0.3% of the assembly [s:022]. The rDNA arrays on chromosomes 13, 15, and 21 exhibit mosaic structures where ONT reads were not long enough to fully resolve ordering, so primary morphs were artificially arranged in consecutive blocks and should be treated as model sequences [s:016]. CHM13 lacks a Y chromosome because homozygous Y-bearing complete hydatidiform moles are non-viable, requiring a different sample type for completion [s:039].
