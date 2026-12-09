---
schema_version: '2.1'
id: PMC-9438950
kind: solved_problem
title: 'Gfastats: conversion, evaluation and manipulation of genome sequences using assembly graphs'
year: 2022
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 103dea6c95ee2345582d6436f2d0cb46e133bb78c3d99348f1f8be77240cdf8f
raw_observation:
  what_was_getting_in_the_way: Genome assemblies were stored in flat FASTA files that carried no information
    about how contigs relate to each other — overlaps, gaps, and graph topology were lost, making it impossible
    to compute graph-aware metrics or manipulate sequences while preserving structural context [s:005]
    [s:007].
  what_changed: The authors built gfastats to internally represent any input (FASTA, FASTQ, GFA) in a
    unified GFA2-like graph format, where segments are nodes and gaps are edges, enabling simultaneous
    sequence manipulation and metric computation on a single data structure [s:007] [s:008].
  what_moved: Gfastats computes all summary statistics for assemblies up to 4 Gbp in less than a minute
    in O(N) time on a 2.8 GHz Quad-Core Intel Core i7, tested across 370 VGP genome assemblies, with minimal
    overhead for manipulation [s:012].
one_sentence_insight: Storing assemblies as bidirected graphs internally — regardless of input format
  — unlocks seamless conversion, graph-aware metrics, and programmatic sequence editing in one tool.
the_trick: Represent contigs as graph segments and gaps as edges, then use canonical graph traversal (e.g.,
  Depth First Search) with a sequential instruction language (SAK) to manipulate sequences without losing
  structural information [s:009] [s:011]. By converting every input format into a single internal GFA2-like
  representation, all downstream operations — metrics, conversion, editing — operate on one consistent
  data structure rather than requiring lossy round-trips between incompatible formats.
counterfactual: Without the internal GFA representation, users would need separate tools for format conversion,
  metric computation, and sequence editing, with no guarantee of consistency between steps [s:013]. Each
  conversion step would be lossy, discarding graph topology that is essential for accurate assembly metrics
  and curation.
enabling_conditions:
- GFA2 specification exists as a well-defined graph format for genome assemblies with segments, edges,
  and paths
- Bidirected graph data structure with adjacency lists can represent both forward and reverse-complement
  contig orientations
- C++ object-oriented implementation allows contigs, edges, gaps, and paths to be modeled as classes with
  BED-coordinate features
- O(N) linear-time graph traversal algorithms (DFS) scale to assemblies up to 4 Gbp within practical wall-clock
  time
problem_structure:
  objects: Genome assemblies represented as bidirected graphs where segments (contigs) are nodes, gaps
    are edges, and scaffolds are paths through the graph; inputs in FASTA, FASTQ, or GFA formats.
  unknown: A unified representation and operation set that simultaneously supports format conversion,
    comprehensive summary-statistic computation, and programmatic sequence manipulation while preserving
    full graph topology.
  constraints: Input formats (FASTA, FASTQ, GFA) must all be ingested without loss of structural information;
    output must be convertible back to any supported format; sequence manipulation must preserve length-conservation
    identities along graph paths; the tool must handle assemblies up to 4 Gbp.
  objective: Compute the most complete set of assembly summary statistics (scaffold/contig/gap sizes,
    AGP files, BED coordinates, per-contig metrics) in O(N) time while enabling lossless format conversion
    and graph-aware sequence editing in a single pipeline.
  regime: Vertebrate genome assemblies up to 4 Gbp with thousands of contigs; tested on 370 VGP assemblies
    on commodity hardware (2.8 GHz Quad-Core Intel Core i7).
  invariants: Total scaffold length equals the sum of all segment lengths plus all gap edge lengths along
    any path; splitting or joining operations must conserve total length (sub-scaffold lengths plus removed/added
    gaps must equal the original); graph topology (adjacency, orientation) is preserved through all operations.
failed_attempts:
- approach: Flat FASTA/FASTQ storage as the sole assembly representation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: FASTA and FASTQ formats, while ubiquitous, are fundamentally flat — they store sequences
    as independent records with no edges, no gap representations, and no way to express how contigs relate
    in an assembly graph, making graph-aware metrics and topology-preserving manipulation impossible [s:005].
  span: s:005
- approach: Existing GFA libraries (gfatools) for graph-based assembly handling
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing libraries like gfatools could read GFA but did not provide full interoperability
    with FASTA or direct sequence manipulation capabilities, leaving a gap between graph-aware storage
    and practical editing workflows [s:013].
  span: s:013
- approach: Assembly summary statistics tools (QUAST, SeqKit) without unified graph representation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: QUAST and SeqKit existed but provided an incomplete set of reference metrics compared
    to gfastats, and neither offered a unified pipeline that could ingest any format, internally represent
    it as a graph, compute comprehensive metrics, and allow programmatic sequence editing without lossy
    conversions [s:007] [s:010] [s:011].
  span: s:010
operator_interface:
  requires:
  - Input records that can be parsed into segments (nodes) and gaps (edges) forming a well-formed graph
  - Segment and edge lengths must be well-defined (finite, non-negative) for metric computation
  produces:
  - A unified internal graph representation preserving topological relationships lost in flat formats
  - O(N) assembly summary statistics (scaffold/contig/gap sizes, AGP, BED coordinates)
  - Lossless format conversion between any supported input/output format
  - Graph-aware sequence manipulation instructions (join, split, reverse-complement) with length-conservation
    guarantee
  conflicts_with:
  - Malformed or non-well-formed graph input that cannot be parsed into valid segments and edges
  - Assemblies exceeding tested scale (~4 Gbp) where O(N) pipeline performance is unverified
  - Manipulations requiring instructions beyond the basic SAK instruction set (join, split, reverse-complement)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: GFA2-like bidirected graph internal representation unifying FASTA, FASTQ, and
    GFA inputs into a single graph-native data structure
  abstract_form: 'Map heterogeneous flat record formats into a single unified graph-based intermediate
    representation where entities become nodes, inter-entity gaps become edges, and all downstream operations
    (metric computation, format conversion, sequence manipulation) are expressed as graph traversals on
    that shared structure.

    '
  before_state: 'A collection of sequence records stored in flat, format-specific containers (e.g., FASTA,
    FASTQ) that carry no information about how records relate to each other — no edges, no gap representations,
    no topological adjacency — making graph-aware queries and cross-format operations impossible without
    lossy external conversion.

    '
  obstacle: 'The dominant storage format is flat and record-isolated: it structurally cannot express inter-record
    relationships (overlaps, gaps, orientation), so any tool needing graph-aware metrics or structure-preserving
    edits must first reconstruct topology externally, with no guarantee of consistency across separate
    conversion, metric, and editing steps.

    '
  transformation: 'Parse every input format into a canonical internal graph where segments are nodes and
    gaps are bidirected edges; then express all operations — format conversion, summary-statistic computation,
    and sequential manipulation instructions (join, split, reverse-complement) — as single-pass graph
    traversals (e.g., DFS) on this shared representation, eliminating lossy inter-tool hand-offs.

    '
  invariant_exploited: 'Length conservation along graph paths: the total length of a scaffold equals the
    sum of all segment lengths plus all gap-edge lengths along the path, and any valid manipulation (split,
    join) preserves this additive identity, ensuring that graph-level edits remain consistent with sequence-level
    content.

    '
  cost_paid: 'O(N) single-pass time proportional to total assembly size; requires well-formed input parseable
    into valid graph segments and edges; manipulation instruction set is limited to basic operations (join,
    split, reverse-complement) — more complex edits require extending the instruction language.

    '
  preconditions:
  - Input records must be parseable into well-defined segments (nodes) and gaps (edges) forming a valid
    graph
  - Segment and edge lengths must be finite and non-negative for metric computation to be meaningful
  failure_modes:
  - Malformed or non-well-formed graph input that cannot be parsed into valid segments and edges
  - Assemblies far exceeding the tested ~4 Gbp scale where O(N) performance is unverified
  - Manipulation requests requiring instructions beyond the basic SAK set (join, split, reverse-complement)
sources:
- id: PMC-9438950
  title: 'Gfastats: conversion, evaluation and manipulation of genome sequences using assembly graphs'
  url: https://doi.org/10.1093/bioinformatics/btac460
solves:
- P-gfastats-conversion-evaluation-and-manipulation-of-genom
uses:
- graph-native-unified-assembly-representation
breaks_obstacle:
- flat-sequence-format-structural-blindness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dd482d073dd0
  domain_engineer:
    role: eng-13
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 71.25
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
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Genome assemblies were stored in flat FASTA files that carried no information about how contigs relate to each other — overlaps, gaps, and graph topology were lost, making it impossible to compute graph-aware metrics or manipulate sequences while preserving structural context [s:005] [s:007].
- **What Changed:** The authors built gfastats to internally represent *any* input (FASTA, FASTQ, GFA) in a unified GFA2-like graph format, where segments are nodes and gaps are edges, enabling simultaneous sequence manipulation and metric computation on a single data structure [s:007] [s:008].
- **What Moved:** Gfastats computes all summary statistics for assemblies up to 4 Gbp in less than a minute in O(N) time on a 2.8 GHz Quad-Core Intel Core i7, tested across 370 VGP genome assemblies, with minimal overhead for manipulation [s:012].
- **One-Sentence Insight:** Storing assemblies as bidirected graphs internally — regardless of input format — unlocks seamless conversion, graph-aware metrics, and programmatic sequence editing in one tool [s:007] [s:011].
- **The Trick:** Represent contigs as graph segments and gaps as edges, then use canonical graph traversal (e.g., Depth First Search) with a sequential instruction language (SAK) to manipulate sequences without losing structural information [s:009] [s:011].
- **Counterfactual:** Without the internal GFA representation, users would need separate tools for format conversion, metric computation, and sequence editing, with no guarantee of consistency between steps [s:013].

## 1. What Was the Problem?

The explosion of publicly available genome assemblies — driven by advances in sequencing and assembly algorithms — created a tooling gap [s:004]. Reference genomes are deposited in archives like GenBank, ENA, DDBJ, and CNGB, but the dominant storage format, FASTA (dating to 1985), carries no structural information about how contigs connect [s:005]. Graph-based representations (GFA) that capture assembly topology as nodes and edges became popular, but existing GFA libraries (e.g., gfatools) did not make FASTA and GFA fully interoperable or allow seamless manipulation of sequences within a graph framework [s:013]. The Vertebrate Genomes Project (VGP), aiming to produce high-quality reference genomes at scale, needed a single fast tool that could compute assembly summary statistics from multiple formats, convert between them, and allow both automated and manual curation of sequences — all while preserving graph structure [s:002] [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

FASTA and FASTQ formats, while ubiquitous, are fundamentally flat — they store sequences as independent records with no edges, no gap representations, and no way to express how contigs relate in an assembly graph [s:005]. GFA formats (GFA1, GFA2) do capture graph topology, including segments, edges, and gaps, but tools for working with GFA were limited: existing libraries like gfatools could read GFA but did not provide full interoperability with FASTA or direct sequence manipulation capabilities [s:013]. Assembly summary statistics tools like QUAST and SeqKit existed, but gfastats was found to provide the most complete set of reference metrics compared to these alternatives [s:010]. The real bottleneck was the lack of a unified tool that could ingest any format, internally represent it as a graph, compute comprehensive metrics, and allow programmatic sequence editing — all in a single pipeline without lossy conversions between incompatible representations [s:007] [s:011].

## 3. What Solution Worked

Gfastats solves this by internally converting all inputs — FASTA, FASTQ, or GFA (including gzipped) — into a GFA2-like format where contigs are segments (nodes) and gaps are edges in a bidirected graph [s:007] [s:008]. This internal representation enables three capabilities in one tool: (1) seamless format conversion between FASTA, FASTQ, and GFA; (2) computation of a comprehensive suite of assembly summary statistics, available also as a MultiQC module; and (3) sequence manipulation via an internal "Swiss Army Knife" (SAK) that evaluates sequential instructions (join, split, reverse complement, etc.) on the graph [s:008] [s:010] [s:011]. The tool is implemented in C++ with object-oriented design, where contigs, edges, gaps, and paths are represented as classes, and features use BED coordinates [s:008]. It runs in O(N) time, computing all statistics for assemblies up to 4 Gbp in under a minute on a 2.8 GHz Quad-Core Intel Core i7, tested on 370 VGP genome assemblies [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Input ingestion:** Gfastats accepts FASTA, FASTQ, or GFA [.gz] files, along with optional BED-coordinate include/exclude lists for filtering sequences or portions of them [s:008] [s:010].
2. **Internal graph construction:** Every input is parsed and stored internally in a GFA2-like format, where segments represent contigs and edges represent gaps (forward or backward), forming a bidirected graph with adjacency lists [s:008] [s:009].
3. **Graph traversal:** Canonical algorithms like Depth First Search walk the graph to identify paths (scaffolds), where each path is a sequence of segments connected by gap edges (e.g., A → c → B → e → C) [s:009] [s:011].
4. **Sequence manipulation via SAK:** The internal Swiss Army Knife evaluates a set of basic sequential instructions — actions like joining or splitting contigs, reverse complementing sequences — applied one-by-one to the graph, enabling both automated and manual curation [s:011].
5. **Metric computation:** Summary statistics are generated on the fly during processing, including scaffold/contig/gap sizes, AGP files, BED coordinates, and per-contig metrics; gfastats was found to provide the most complete set of reference metrics compared to QUAST and SeqKit [s:010].
6. **Output generation:** Results include converted sequences in any supported format, summary statistics (also as MultiQC module), sorted and filtered outputs, and homopolymer compression/decompression for long-read data [s:010] [s:003].
7. **Performance:** On a 2.8 GHz Quad-Core Intel Core i7, all summary statistics for assemblies up to 4 Gbp are computed in less than a minute in O(N) time, with minimal overhead for manipulation [s:012].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny assembly scaffold represented as a path through a bidirected graph: three segments (A, B, C) connected by two gap edges (c, e), forming the path A → c → B → e → C [s:009]. Each segment has a fixed length, and each gap edge has a fixed length. The total scaffold length equals the sum of all segment lengths plus all gap edge lengths along the path. If we split the scaffold by removing gap edge c, we get two sub-scaffolds: A and B → e → C. The sum of sub-scaffold lengths must equal the original scaffold length — this is the conservation identity that SAK manipulation must preserve. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Bidirected graph path: A -> c -> B -> e -> C  [s:009]
# Segment lengths (nodes) and gap-edge lengths (edges)
seg_A, seg_B, seg_C = 100, 200, 150
gap_c, gap_e = 10, 20

# Original scaffold length = sum of all segments + all gap edges along path
original_length = seg_A + gap_c + seg_B + gap_e + seg_C

# Split at gap edge c: remove gap_c from the path
# Sub-scaffold 1 = just segment A
# Sub-scaffold 2 = B -> e -> C
sub1_length = seg_A
sub2_length = seg_B + gap_e + seg_C

# Conservation identity: total length is preserved after split
# (the removed gap_c is the only element not in either sub-scaffold)
assert sub1_length + sub2_length + gap_c == original_length, \
    "Length not conserved: sub1 + sub2 + removed_gap must equal original"

# Verify concrete values
assert original_length == 480   # 100 + 10 + 200 + 20 + 150
assert sub1_length == 100       # just A
assert sub2_length == 370       # 200 + 20 + 150
assert gap_c == 10              # the removed edge
```

## 6. Verification & Where It Breaks

Gfastats was validated on 370 genome assemblies (both primary and alternate) from the Vertebrate Genomes Project, all publicly available through GenomeArk, demonstrating O(N) scaling for assemblies up to 4 Gbp on a 2.8 GHz Quad-Core Intel Core i7 [s:012] [s:014]. Its summary statistics were compared against QUAST and SeqKit, and gfastats was found to provide the most complete set of reference metrics (Supplementary Table S1) [s:010]. The tool is distributed under MIT license with precompiled releases for Linux, MacOS, and Windows, and is available through Bioconda, Galaxy, and as a MultiQC module, with an automated test workflow ensuring consistency of software updates [s:003]. Where it could break: the internal GFA2-like representation assumes well-formed input; malformed GFA or extremely large assemblies beyond the tested 4 Gbp range could stress the O(N) pipeline. The SAK instruction set is currently basic (join, split, reverse complement), and more complex manipulations would require extending the instruction language — a direction the authors explicitly identify as future work alongside file indexing, pattern search, and sequence masking [s:013].
