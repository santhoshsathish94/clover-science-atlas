---
schema_version: '2.1'
id: PMC-7605509
kind: solved_problem
title: Graph-based genome alignment and genotyping with HISAT2 and HISAT-genotype
year: 2019
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 0da939d280fddc9d524d45dc511b6dbdf960ea2b4acb4824d1f84b99b7032727
one_sentence_insight: Embedding known genomic variants into a graph-based Burrows-Wheeler
  index lets HISAT2 align reads faster and more accurately than linear-reference aligners
  using only 6.2 GB of memory.
the_trick: Convert the genome-plus-variants graph into a prefix-sorted graph and build
  a Hierarchical Graph FM (HGFM) index composed of a global index plus thousands of
  small ~57 Kb local indexes that fit within CPU cache memory. This enables fast lookup
  via the LF mapping property, which implicitly reconstructs edge information without
  storing explicit edge lists, while repeat sequences are collapsed into single representatives
  to further reduce memory and alignment overhead.
counterfactual: Without the graph representation, reads containing known SNPs would
  incur edit-distance penalties during alignment against the linear reference, reducing
  sensitivity—especially in highly polymorphic regions like HLA genes where HISAT2
  maps up to twice as many reads as Bowtie2. Without the hierarchical cache-friendly
  index structure, the search would degrade to the speed of a monolithic global index,
  losing the performance advantage over graph-based tools like vg.
enabling_conditions:
- A comprehensive catalogue of known small genomic variants (SNPs, small indels) from
  databases like dbSNP and dbVar is available to embed into the graph.
- The Burrows-Wheeler Transform and LF mapping property can be extended to graph-structured
  data via prefix-sorted graph construction (Sirén et al. method).
- Local indexes of ~57 Kb fit within CPU cache, making the hierarchical lookup dramatically
  faster than a single global index.
- Identical repetitive sequences can be collapsed into single representatives without
  losing alignment correctness, reducing output file sizes by ~10×.
problem_structure:
  objects: A reference genome represented as a directed graph where nodes are bases
    and edges encode adjacency, augmented with alternative paths for known insertions,
    deletions, and SNPs. Sequencing reads are short strings (e.g., 100 bp) sampled
    from individual genomes.
  unknown: The optimal alignment (mapping) of each sequencing read to its most likely
    origin path through the genome graph, and optionally the genotype (allele pair)
    at polymorphic loci such as HLA genes.
  constraints: The index must fit within available RAM (target ~6 GB for the full
    human genome plus ~14.5 million variants). Search must run at tens of thousands
    of read-pairs per second. The graph must encode all known small variants without
    requiring dynamic programming for each mismatch.
  objective: Maximize alignment sensitivity (fraction of reads correctly mapped) while
    maintaining throughput (reads per second) and memory usage comparable to linear-reference
    aligners, and enable accurate HLA genotyping from whole-genome sequencing data.
  regime: 'Whole-genome sequencing scale: ~3 billion base pairs of reference genome,
    ~110 million known SNPs, tens of millions of reads per sample, on a single desktop
    machine with ~16 GB RAM.'
  invariants: The LF mapping is a valid permutation (each index used exactly once),
    preserving the Burrows-Wheeler invertibility property on the graph. The prefix-sorted
    graph ordering is deterministic and lexicographic, ensuring reproducible index
    construction and search.
failed_attempts:
- approach: Linear-reference aligners (BWA-mem, Bowtie2) using dynamic programming
    and seed chaining against a single reference genome
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These aligners rely on a single linear reference genome and must
    use time-consuming alignment algorithms to handle mismatches caused by sequence
    variation, making them unable to natively incorporate population-level variants
    into their search structure.
  span: s:024
- approach: Graph-based alternative vg using memory-demanding k-mer based indexes
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The vg tool's k-mer based graph index requires 29 GB of RAM—far more
    than what a conventional desktop provides—and processes only 1,012–1,346 read
    pairs per second, making it impractical for routine use.
  span: s:022
- approach: HISAT (predecessor of HISAT2) using a linear Burrows-Wheeler index
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: HISAT used a linear index and could not natively incorporate population-level
    variants into its search structure, limiting its ability to improve alignment
    accuracy in polymorphic regions.
  span: s:006
operator_interface:
  requires:
  - A reference sequence representable as a directed graph with alternative paths
    for known variants
  - A catalogue of known small variants (SNPs, small indels) to embed as graph branches
  - Sufficient memory to hold a global index plus thousands of cache-sized local sub-indexes
  produces:
  - A compressed searchable index supporting fast read alignment with built-in variant
    tolerance
  - Alignment sensitivity exceeding linear-reference aligners on polymorphic regions
    at comparable memory footprint
  - Per-locus genotype calls from aligned reads via k-mer assembly graph decomposition
  conflicts_with:
  - Structural variants (long insertions, inversions, large deletions) not representable
    as small graph branches
  - Regions requiring read lengths shorter than the local sub-index window for complete
    haplotype resolution
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A global search structure augmented with known alternative paths
    is decomposed into a hierarchy of cache-sized local sub-indexes, each independently
    searchable, while identical repetitive substructures are collapsed into a single
    representative to reduce search space.

    '
  before_state: 'A large structured search space containing a reference sequence plus
    a catalogue of known small variations, where direct linear search against the
    reference incurs false penalties for legitimate variations, and graph-based alternatives
    require memory far exceeding available resources.

    '
  obstacle: 'The search space is too large and too variant-rich for a single flat
    index to handle efficiently: a linear index cannot represent known alternatives
    (causing false mismatches), while a full graph index exceeds available memory
    by an order of magnitude.

    '
  transformation: '(1) Embed known variations as alternative paths in a graph over
    the reference. (2) Convert the graph into a lexicographically prefix-sorted table
    via a Last-First mapping that implicitly encodes adjacency without explicit edge
    storage. (3) Partition the sorted table into thousands of small blocks (~57 Kb)
    that each fit within CPU cache, forming a hierarchical index with a global layer
    and local layers. (4) Collapse identical repetitive substructures into a single
    representative, reducing the effective search space.

    '
  invariant_exploited: 'The Last-First (LF) mapping property: the i-th occurrence
    of a label in the last column of a prefix-sorted table corresponds to the i-th
    occurrence of that label in the first column, enabling implicit reconstruction
    of graph adjacency from a flat sorted table without storing explicit edges.

    '
  cost_paid: 'Index construction time proportional to the total number of variant
    paths; memory overhead of storing thousands of local sub-indexes plus a global
    index (6.2 GB for the full human genome with ~14.5 million variants); inability
    to represent structural variants beyond small indels and SNPs.

    '
  preconditions:
  - A reference sequence that can be extended into a graph with alternative paths
    for known small variants
  - A known catalogue of small variants (SNPs, short indels) to embed as graph branches
  - Read lengths compatible with the local sub-index window size for complete local
    alignment
  failure_modes:
  - Structural variants (long insertions, inversions, large deletions) cannot be embedded
    as graph branches and are missed
  - Highly fragmented haplotype assemblies in extremely polymorphic regions when read
    length is insufficient to span the full variant-dense locus
  - Regions with excessive variant density may produce graph structures too complex
    for the fixed-size local sub-index window to capture efficiently
sources:
- id: PMC-7605509
  title: Graph-based genome alignment and genotyping with HISAT2 and HISAT-genotype
  url: https://doi.org/10.1038/s41587-019-0201-4
solves:
- P-graph-based-genome-alignment-and-genotyping-with-hisat2-
uses:
- burrows-wheeler-transform
- last-first-mapping
- hierarchical-cache-local-indexing
- repetitive-sequence-projection
breaks_obstacle:
- variant-blind-linear-reference-alignment
- graph-index-memory-explosion
depends_on:
- id: PMC-2719288
  span: s:051
- id: ARXIV-1011.0765
  span: s:051
- id: ARXIV-1111.2998
  span: s:051
- id: PMC-3322381
  span: s:051
- id: PMC-3795411
  span: s:051
- id: PMC-4481139
  span: s:051
combines_with:
- PMC-2723002
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 53.47
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By embedding known genomic variants directly into a graph-based Burrows-Wheeler Transform index, HISAT2 achieves faster and more accurate read alignment than linear-reference aligners while using only 6.2 GB of memory for the entire human genome plus ~14.5 million common small variants [s:011].
- **The Trick:** Convert the genome graph into a prefix-sorted graph using a Graph FM (GFM) index with a Hierarchical Graph FM (HGFM) scheme of thousands of small ~57 Kb local indexes that fit within CPU cache memory, enabling fast lookup and sensitive alignment [s:010][s:042].
- **Counterfactual:** Without the graph representation, reads containing known SNPs would incur edit-distance penalties during alignment, reducing sensitivity—especially in highly polymorphic regions like HLA genes where HISAT2 maps up to twice as many reads as Bowtie2 [s:027][s:025].

## 1. What Was the Problem?
The human reference genome (GRCh38) was assembled from data representing only a few individuals, with over 70% of its sequence coming from one person, and by design does not include genomic variants from the broader human population [s:007]. Over 110 million SNPs and >10 million structural variants are catalogued in databases like dbSNP and dbVar, but current computational tools do not adequately incorporate them [s:004]. When sequencing reads from individuals whose genomes are relatively distant from the reference are aligned against it, alignment accuracy suffers—especially in highly polymorphic regions such as the HLA-A gene, which has over 3,000 identified alleles [s:005][s:007]. This limitation constrains genotyping applications critical for organ transplantation compatibility and forensic DNA fingerprinting [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Linear-reference aligners like BWA-mem and Bowtie2 rely on a single reference genome and must use time-consuming alignment algorithms (e.g., dynamic programming and seed chaining) to handle mismatches due to sequence variation [s:024]. Graph-based alternatives like vg use memory-demanding k-mer based indexes, requiring 29 GB of RAM—far more than what a conventional desktop provides [s:004][s:022]. HISAT2's predecessor, HISAT, used a linear index and could not natively incorporate population-level variants into its search structure [s:006]. The fundamental bottleneck was the absence of a data structure that could represent a large catalogue of known genomic variants and haplotypes while maintaining fast search speed and low memory usage comparable to linear aligners [s:004][s:005].

## 3. What Solution Worked
HISAT2 introduces a Graph FM (GFM) index that represents the human genome as a graph with insertions, deletions, and mutations as alternative paths, then converts this graph into a prefix-sorted graph for efficient search [s:007][s:008]. The Hierarchical Graph FM (HGFM) index combines a global index with thousands of small local indexes (~57 Kb each) that fit within CPU cache memory, providing faster lookup and enabling RNA-seq reads spanning multiple exons to be aligned locally [s:010]. For repetitive sequences, HISAT2 combines identical sequences into one representative "repeat sequence," reducing alignment file sizes from 29.5 GB to 3 GB in one test case [s:012][s:013]. Building on this, HISAT-genotype uses the graph alignment engine with k-mer assembly graphs and read-pair information to perform HLA typing and DNA fingerprinting from whole-genome sequencing data [s:014][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Build the genome graph:** Create a linear graph of the reference genome, then add insertions, deletions, and mutations as alternative paths through the graph, where bases are nodes and relationships are edges [s:007].
2. **Convert to prefix-sorted graph:** Sort nodes lexicographically so that any strings from a higher-ranked node appear before strings from lower-ranked nodes, using a method developed by Sirén et al. for efficient search and storage [s:008].
3. **Construct the GFM index via LF mapping:** Use the Last-First mapping property to implicitly reconstruct edge information from the table representation, partitioning the table into small blocks of a few hundred rows with precomputed base-occurrence counts to accelerate the process [s:009][s:042].
4. **Build the HGFM hierarchy:** Construct a global index plus thousands of ~57 Kb local indexes that collectively cover the reference genome and its variants; local indexes fit within CPU cache for significantly faster lookup than the global index alone [s:010].
5. **Handle repeats via projection:** Combine identical sequences from the reference genome into one representative repeat sequence and align reads to that single location, dramatically decreasing the number of alignments reported [s:012][s:013].
6. **Perform genotyping via HISAT-genotype:** Extract reads belonging to a target gene using the Genotype genome, split aligned reads into k-mers to form an assembly graph, remove noise k-mers by read-support counts, and resolve allele ambiguity using read-pair information [s:016][s:017][s:018].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny genome graph built from the reference sequence GAGCTG with three variants: a SNP where T replaces A, a deletion of T, and an insertion of A [s:007]. In the prefix-sorted graph, strings are ordered lexicographically with a special symbol Z marking the end of the graph [s:008]. The LF mapping property states that the *i*-th occurrence of a label in the last column corresponds to the *i*-th occurrence of that label in the first column, enabling implicit edge reconstruction without storing explicit edge lists [s:009]. Below is a Python verification of the LF mapping identity on a small example:

```python
# [d:toy_check]
import numpy as np

# Toy prefix-sorted graph table for a small genome graph
# Columns: first column (sorted labels), last column (original order labels)
# Based on the LF mapping property described in [s:009]
first_col = ['A', 'G', 'G', 'T', 'Z']
last_col  = ['G', 'T', 'Z', 'A', 'G']

# LF mapping: for each row, find the position in first_col
# corresponding to the i-th occurrence of last_col[row]
def lf_mapping(first_col, last_col):
    lf = []
    for i, label in enumerate(last_col):
        # Count occurrences of label in last_col up to and including i
        count = sum(1 for j in range(i + 1) if last_col[j] == label)
        # Find the count-th occurrence of label in first_col
        occurrences = 0
        for j, fl in enumerate(first_col):
            if fl == label:
                occurrences += 1
                if occurrences == count:
                    lf.append(j)
                    break
    return lf

lf = lf_mapping(first_col, last_col)

# Verify: LF mapping is a valid permutation (each index used exactly once)
assert sorted(lf) == list(range(len(first_col))), "LF mapping must be a permutation"

# Verify specific mapping: row 0 last_col='G', 1st occurrence of G in last_col
# -> 1st occurrence of G in first_col is index 1
assert lf[0] == 1, f"Expected lf[0]=1, got {lf[0]}"

# Verify: row 3 last_col='A', 1st occurrence of A in last_col
# -> 1st occurrence of A in first_col is index 0
assert lf[3] == 0, f"Expected lf[3]=0, got {lf[3]}"

print("LF mapping verified:", lf)
```

## 6. Verification & Where It Breaks
HISAT2 was evaluated on four sets of 20 million simulated 100-bp paired-end reads and one set of 20 million real 101-bp paired reads from NA12878 [s:020]. On simulated reads including SNPs and sequencing errors, HISAT2.Graph achieved 99.08–99.19% alignment sensitivity, compared to 97.68% for Bowtie2.sensitive and BWA-mem.sensitive [s:022]. HISAT2 processed 28,729 pairs per second in graph mode, while vg processed only 1,012–1,346 pairs per second [s:022]. For HLA typing, HISAT-genotype reported four-field resolution correctly 97.42% of the time across 1,151 allele pairs [s:032]. For DNA fingerprinting, HISAT-genotype matched wet-lab results for all 13 loci on all 17 Platinum Genomes after incorporating missing alleles from the NIST database, with 8 remaining disagreements where HISAT-genotype was actually correct [s:034][s:035]. The method's current limitation is that it handles only small variants; structural variants such as long insertions and inversions are not yet incorporated, and the authors plan to expand support [s:037]. Additionally, HLA-DRB1 assemblies were accurate but somewhat fragmented, requiring longer read lengths for complete sequences [s:029].
