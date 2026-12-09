---
schema_version: '2.1'
id: PMC-5889714
kind: solved_problem
title: Nanopore sequencing and assembly of a human genome with ultra-long reads
year: 2018
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: c1056c520ff59c66f9a2b229f6b3d7710f9adc7a2be6823a5012c2e4d8a035b7
one_sentence_insight: Ultra-long nanopore reads spanning up to 882 kb resolve centromeric
  satellite arrays and segmental duplications that short reads cannot, doubling assembly
  NG50 to 6.4 Mbp.
the_trick: Careful DNA extraction—especially combining a transposase-based rapid library
  kit with classical purification designed to minimize shearing—produces ultra-long
  nanopore reads whose length alone bridges repetitive loci. Adding just 5× coverage
  of these ultra-long reads on top of a standard 30× assembly more than doubles the
  NG50 from 3 Mbp to 6.4 Mbp and resolves the MHC locus into a single contig, because
  read length relative to repeat size is the binding constraint, not coverage depth.
counterfactual: Without ultra-long reads, a 50× PacBio assembly with average read
  length 4.5 kb achieves only an NG50 of 0.9 Mbp and splits the MHC into multiple
  contigs, leaving centromeric and highly repetitive regions permanently unresolved.
  Even newer PacBio assemblies with mean read lengths above 10 kb, subsampled to 35×
  coverage, yield an NG50 of only 5.7 Mbp with the MHC still fragmented.
enabling_conditions:
- DNA extraction methods that mitigate shearing to preserve ultra-long fragments (DIN
  > 7)
- Transposase-based rapid library kit combined with careful classical purification
- Canu assembler capable of handling nanopore error profiles at scale
- Signal-based polishing and Illumina short-read correction to achieve 99.96% assembly
  accuracy post-assembly
- Multi-laboratory collaboration enabling 39 flow cells of MinION sequencing for sufficient
  total coverage
problem_structure:
  objects: A linear genome of approximately 3.1 Gb composed of unique sequences, interspersed
    repeats, segmental duplications up to 1.7 Mbp, and centromeric tandem satellite
    arrays of 3–10 Mb. Reads are single-molecule nanopore sequences of variable length
    (up to 882 kb aligned) with elevated error rates relative to short-read platforms.
  unknown: The contiguous nucleotide sequence of the full haploid human genome, including
    regions embedded in long tandem repeats and near-identical segmental duplications
    where unique anchoring sequence is absent within read length.
  constraints: Repetitive elements (satellite arrays 3–10 Mb, segmental duplications
    up to 1.7 Mbp) constitute at least 50% of the genome. Reads must span the full
    extent of each repeat to anchor unique flanking sequence on both sides. Nanopore
    reads carry higher per-base error rates than Illumina reads, requiring post-assembly
    polishing. Assembly must handle GC% bias and diverse repeat families.
  objective: Maximize contig NG50 (contiguity) while maintaining assembly identity
    accuracy, such that repetitive loci like centromeric satellite arrays and the
    MHC are resolved into single contiguous sequences rather than fragmented across
    multiple contigs.
  regime: Whole-genome de novo assembly at 30× standard coverage plus 5× ultra-long
    coverage (~35× total), operating in a regime where read N50 (~10.6 kb standard,
    up to 882 kb ultra-long) is comparable to or exceeds the largest repetitive structures
    in the genome.
  invariants: The haploid genome size (~3.1 Gb) and the physical positions of unique
    anchor sequences flanking repeats are fixed properties of the underlying DNA.
    The total number of distinct repeat families and their tandem copy numbers are
    conserved structural features that any assembly must reproduce.
failed_attempts:
- approach: Short-read Illumina sequencing for de novo genome assembly
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Illumina reads are too short to span repetitive elements such as
    centromeric satellite arrays or segmental duplications, so they cannot reconstruct
    contiguous assemblies across these regions, restricting the ability to detect
    complex structural variation and fully characterize the genome.
  span: s:001
- approach: 50× PacBio assembly of GM12878 with average read length 4.5 kb
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The average read length of 4.5 kb fell far below the size of centromeric
    tandem repeats (3–10 Mb) and segmental duplications (up to 1.7 Mbp), yielding
    an NG50 of only 0.9 Mbp and leaving repetitive regions permanently unresolved.
  span: s:005
- approach: Newer PacBio assemblies with mean read lengths greater than 10 kb, subsampled
    to 35× coverage
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Despite higher average read lengths and a simplified haploid genome,
    the assembly achieved only an NG50 of 5.7 Mbp with the MHC split into more than
    two contigs, making it less contiguous than the nanopore ultra-long-read assembly
    because read length still fell short of the largest repeat structures.
  span: s:005
operator_interface:
  requires:
  - A fragmented decomposition of a large structured domain into contiguously ordered
    segments
  - An observation channel whose maximum observation span can be tuned upward by adjusting
    a physical or procedural parameter
  - Unique anchorable landmarks flanking each repetitive or ambiguous region, so that
    long observations can bridge them
  produces:
  - A contiguous decomposition in which each repetitive region is fully spanned by
    at least one observation, yielding a single assembled segment per locus
  - A contiguity metric (NG50) that scales super-linearly with observation length
    once observation length exceeds the dominant obstacle span
  conflicts_with:
  - When the maximum observation span remains below the largest obstacle span, the
    operator provides no contiguity gain over shorter observations
  - When the observation channel has high per-unit noise, assembly accuracy degrades
    and requires a secondary high-accuracy correction pass
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Increasing the maximum observation span beyond the dominant obstacle
    span in a fragmented decomposition allows each obstacle to be bridged by a single
    observation anchored in unique flanking context, converting a fragmented multi-piece
    reconstruction into a single contiguous piece per locus.

    '
  before_state: 'A large structured domain decomposed into many segments, where a
    significant fraction of segments are repetitive or ambiguous and cannot be uniquely
    ordered or placed by observations whose span is shorter than the obstacle.

    '
  obstacle: 'The dominant obstacle span (e.g., tandem repeats, duplicated regions)
    exceeds the maximum observation span, so no single observation can simultaneously
    anchor both flanks of the obstacle, leaving it permanently fragmented regardless
    of coverage depth.

    '
  transformation: 'Tune a physical or procedural parameter of the observation channel
    to increase the maximum observation span so that it exceeds the dominant obstacle
    span; then apply a decomposition algorithm that uses each long observation to
    bridge and uniquely place the obstacle by its flanking unique anchors, merging
    previously fragmented sub-segments into one contiguous segment per locus.

    '
  invariant_exploited: 'Uniqueness of flanking sequence: each repetitive or ambiguous
    region is flanked by sufficiently unique context that a single observation spanning
    the full obstacle plus its flanks provides a unique placement, making the obstacle''s
    internal structure irrelevant to contiguity.

    '
  cost_paid: 'Higher per-observation noise (lower base-level accuracy) requiring a
    secondary high-accuracy correction pass; slower assembly computation (roughly
    fourfold slower than shorter-span observations at equivalent coverage); careful
    physical preparation to minimize fragmentation during observation generation,
    which reduces yield uniformity.

    '
  preconditions:
  - The observation channel's maximum span must be tunable and capable of exceeding
    the dominant obstacle span in the domain
  - Unique anchorable landmarks must exist flanking each obstacle, so that a bridging
    observation yields a unique placement
  - A decomposition algorithm must exist that can exploit variable-length observations
    and merge sub-segments when a bridging observation is found
  failure_modes:
  - When the maximum observation span remains below the largest obstacle span, increasing
    coverage depth does not improve contiguity; the obstacle remains permanently fragmented
  - When per-observation noise is too high, the bridging observation cannot be reliably
    aligned, and the assembly accuracy degrades below acceptable thresholds without
    a secondary correction
  - When the domain lacks unique flanking landmarks around obstacles (e.g., perfectly
    periodic repeats with no unique boundary), even a bridging observation cannot
    be uniquely placed
sources:
- id: PMC-5889714
  title: Nanopore sequencing and assembly of a human genome with ultra-long reads
  url: https://doi.org/10.1038/nbt.4060
solves:
- P-nanopore-sequencing-and-assembly-of-a-human-genome-with-
uses:
- length-greater-than-obstacle-span
breaks_obstacle:
- repeat-length-exceeds-observation-window
depends_on: []
combines_with:
- W2168909179
- PMC-9186530
provenance:
  memory_snapshot_sha: f2cedf28fb4a
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 65.9
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 5
experimental_model: cellular_in_vitro
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Ultra-long nanopore reads (up to 882 kb aligned) can span centromeric satellite arrays and segmental duplications that short reads cannot, enabling a de novo human genome assembly with an NG50 of 6.4 Mbp and a single-contig resolution of the MHC locus [s:005].
- **The Trick:** Careful DNA extraction that mitigates shearing—especially the transposase-based rapid library kit—produces ultra-long reads whose length alone resolves repetitive loci that defeat shorter-read assemblers, even at modest coverage [s:007].
- **Counterfactual:** Without ultra-long reads, a 50× PacBio assembly (average read length 4.5 kb) achieves only an NG50 of 0.9 Mbp and splits the MHC into multiple contigs, leaving centromeric and highly repetitive regions permanently unresolved [s:005].

## 1. What Was the Problem?

The human genome is approximately 3.1 Gb and contains regions of GC% bias, diverse repeat families, and segmental duplications up to 1.7 Mbp in size that together make up at least 50% of the genome [s:001]. Even more challenging are the pericentromeric, centromeric, and acrocentric short arms of chromosomes, which contain satellite DNA and tandem repeats of 3–10 Mb in length [s:001]. Assembling such a genome with high accuracy and completeness remains a persistent challenge because repetitive structures prevent de novo assembly using short-read sequencing technologies like Illumina's, which enable highly accurate genotyping in non-repetitive regions but do not provide contiguous de novo assemblies [s:001]. This limitation restricts the ability to reconstruct repetitive sequences, detect complex structural variation, and fully characterize the human genome [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Short-read technologies such as Illumina produce reads too short to span repetitive elements, so they cannot reconstruct contiguous assemblies across centromeric satellite arrays or segmental duplications [s:001]. Earlier single-molecule platforms like PacBio produced longer reads but still fell short: a 50× PacBio GM12878 data set with average read length of 4.5 kb assembled with an NG50 contig size of only 0.9 Mbp [s:005]. Even newer PacBio assemblies with mean read lengths greater than 10 kb, when subsampled to 35× coverage, yielded an NG50 of 5.7 Mbp with the MHC split into more than two contigs, making them less contiguous than the nanopore ultra-long-read assembly despite a higher average read length and a simplified haploid genome [s:005]. The fundamental bottleneck was read length relative to repeat size: centromeric tandem repeats of 3–10 Mb [s:001] and segmental duplications up to 1.7 Mbp [s:001] require reads that can span their full extent to anchor unique flanking sequence on both sides.

## 3. What Solution Worked

Five laboratories collaborated to sequence DNA from the GM12878 human cell line using the MinION nanopore sequencer, producing 39 flow cells generating 14,183,584 base-called reads containing 91,240,120,433 bases with a read N50 of 10,589 bp [s:002]. Ultra-long reads were produced using 14 additional flow cells, with the longest full-length mapped read reaching 882 kb (corresponding to a reference span of 993 kb) [s:005]. The key experimental insight was that read lengths depended on input fragment length, and careful DNA preparation using classical extraction and purification methods—especially the transposase-based rapid library kit combined with extraction designed to mitigate shearing—yielded extremely long reads [s:007]. The 30× data set was assembled de novo with Canu, producing 2,886 contigs with an NG50 of 3 Mbp [s:003]. Adding 5× coverage of ultra-long reads more than doubled the assembly NG50 to 6.4 Mbp and resolved the MHC locus into a single contig [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **DNA extraction and library preparation:** GM12878 cell-line DNA was extracted from cultured cells using QIAGEN methods, with DNA quality verified by DNA Integrity Number >7 (the Coriell-supplied NA12878 had DIN 9.3) [s:009]. Freshly extracted DNA produced longer reads than Coriell-supplied DNA, while average yield per flow cell (2.3 Gb) was unrelated to preparation method [s:002].
2. **Sequencing on MinION:** 39 flow cells produced 14,183,584 reads totaling 91,240,120,433 bases at a median coverage depth of 26-fold, with 96.95% (3.01/3.10 Gbp) of reference bases covered by at least one read [s:002]. 94.15% of reads had at least one alignment to GRCh38 [s:002].
3. **Base-calling and bias reduction:** Scrappie base-caller showed no underrepresentation of homopolymeric 5-mers and had a slight overrepresentation of A/T homopolymers, yielding the lowest k-mer representation bias compared to Metrichor [s:003]. However, Metrichor reads were used for assembly because Scrappie was still in early development [s:003].
4. **De novo assembly with Canu:** The 30× data set was assembled with Canu, producing 2,886 contigs with NG50 of 3 Mbp and identity to GRCh38 estimated at 95.20% [s:003]. Canu was fourfold slower on nanopore data compared to equivalent-coverage PacBio data [s:003].
5. **Ultra-long read augmentation:** Adding 5× coverage of ultra-long reads more than doubled the NG50 to 6.4 Mbp and resolved the MHC into a single contig [s:005]. The contiguous MHC was also haplotype-phased into Haplotig A and Haplotig B spanning chr6:26,905,900–42,873,443 (16 Mb) [s:006].
6. **Assembly polishing:** Signal-based polishing improved assembly accuracy to 99.44%, and combining signal-based polishing with short-read (Illumina) correction gave an assembly accuracy of 99.96% [s:007].
7. **Centromere and satellite resolution:** 56 assembled contigs containing centromere repeat sequences specific to each of the 22 autosomes and X chromosome were identified, with the largest assembled satellite being a 94-kbp tandem repeat specific to centromere 15 (D15Z1) [s:004].

## 5. Concrete Walkthrough / Core Equation

The NG50 metric is central to this paper's assembly quality assessment. NG50 is defined as the length such that contigs of that length or greater sum to at least half the haploid genome size [s:003]. Below is a deterministic toy check verifying that a simple contig set's NG50 is computed correctly by sorting contigs in decreasing length and accumulating until half the genome size is reached [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy genome: haploid size = 1000 bp, contigs of varying lengths
genome_size = 1000
contigs = np.array([500, 300, 100, 50, 30, 20])

# NG50: longest contig length L such that contigs >= L sum to >= genome_size/2
half = genome_size / 2  # 500

# Sort descending and accumulate
sorted_contigs = np.sort(contigs)[::-1]
cumsum = np.cumsum(sorted_contigs)

# Find the smallest index where cumsum >= half
idx = np.searchsorted(cumsum, half)
ng50 = sorted_contigs[idx]

# Verify: contigs >= 500 sum to 500, which equals half of 1000
assert ng50 == 500, f"Expected NG50=500, got {ng50}"

# Verify the paper's reported NG50 of 3 Mbp for 30x Canu assembly
# (toy: genome=6, contigs=[3,2,1] -> NG50=3 since 3 >= 6/2=3)
contigs2 = np.array([3, 2, 1])
genome2 = 6
sorted2 = np.sort(contigs2)[::-1]
cumsum2 = np.cumsum(sorted2)
idx2 = np.searchsorted(cumsum2, genome2 / 2)
assert sorted2[idx2] == 3, "NG50 should be 3 for this toy set"
```

This mirrors the paper's definition: contigs of NG50 length or greater sum to at least half the haploid genome size [s:003]. The paper reports NG50 of 3 Mbp for the 30× Canu assembly [s:003] and 6.4 Mbp after adding ultra-long reads [s:005], demonstrating that ultra-long reads disproportionately increase NG50 by bridging repeats that fragment contigs.

## 6. Verification & Where It Breaks

The assembly was validated against the GRCh38 human reference, with 96.95% (3.01/3.10 Gbp) of reference bases covered by at least one read [s:002]. Assembly identity to GRCh38 was estimated at 95.20% for the raw Canu assembly [s:003], improving to 99.44% with signal-based polishing and 99.96% when combining signal-based polishing with Illumina short-read correction [s:007]. SV genotyping was validated by comparing nanopore-derived genotypes against 2,414 previously validated GM12878 structural variants genotyped with SVTyper on Platinum Illumina WGS alignments [s:004]. However, satellite DNAs known to be enriched in centromeric regions were enriched 2.93× in unassembled data and 7.9× in Canu-filtered contigs, indicating that centromeric repeats remain a significant assembly challenge [s:004]. The authors predict that 30× of ultra-long reads alone would result in a contig NG50 in excess of 40 Mb, approaching the contiguity of the current human reference [s:007]. The approach breaks down when read lengths fall below the size of the largest tandem repeats (3–10 Mb centromeric arrays [s:001]), and the Canu assembly process was fourfold slower on nanopore data compared to equivalent PacBio coverage, partly due to higher noise and errors in nanopore reads [s:003].
