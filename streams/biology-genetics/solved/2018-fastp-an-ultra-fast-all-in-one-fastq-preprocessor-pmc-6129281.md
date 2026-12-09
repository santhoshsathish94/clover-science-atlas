---
schema_version: '2.1'
id: PMC-6129281
kind: solved_problem
title: 'fastp: an ultra-fast all-in-one FASTQ preprocessor'
year: 2018
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 86690e38bdc1b74f83a54f77fe744cfbd494ae8dac7dbc305fb6484a7ff32fd0
one_sentence_insight: fastp collapses quality control, adapter trimming, filtering,
  base correction, UMI handling, and duplication evaluation into a single multi-threaded
  C++ pass, running 2–5× faster than any predecessor despite doing far more work.
the_trick: Instead of chaining separate tools that each re-read and re-parse the same
  FASTQ file, fastp packs reads into batches of N = 1000, assigns each batch to a
  thread with its own local context for statistics, and merges all contexts after
  processing — eliminating repeated I/O and enabling true parallelism. Adapter detection
  uses a tree-based k-mer seed extension for single-end data and overlap analysis
  for paired-end data, all within the same single pass.
counterfactual: Without single-pass integration, preprocessing large clinical datasets
  (e.g., 9316 M bases of paired-end ctDNA data) would require minutes of redundant
  disk reads per tool, compounding latency and making cloud-scale parallel pipelines
  impractical. Each additional tool in the chain multiplies I/O cost without adding
  parallelism.
enabling_conditions:
- Compiled C++ implementation with native multi-threading support
- Batch-based parallelism with per-thread local contexts merged post-processing
- Tree-based adapter detection requiring only k-mer seeds (k = 10) with frequency
  > 0.0001
- Overlap-based paired-end adapter detection that works even with single-base adapter
  tails
- Array-based (2²⁴) duplication lookup replacing hash tables for paired-end keys
problem_structure:
  objects: FASTQ read records (header, nucleotide sequence, quality scores) organized
    into batches of N = 1000, with paired-end reads sharing positional correspondence
    across two files.
  unknown: The set of adapter sequences to trim, per-read quality thresholds for filtering,
    base corrections in overlapping PE regions, duplication rates, and overrepresented
    sequences — all determined simultaneously from a single pass.
  constraints: Adapter sequences exist only in read tails; only one adapter type is
    assumed per dataset; dominant-child threshold for tree extension is > 90%; base
    correction requires quality imbalance (one > Q30, other < Q15) with total mismatch
    threshold T = 5; polyG trimming is chemistry-specific (two-color Illumina).
  objective: Minimize wall-clock preprocessing time while maximizing accuracy of quality
    profiling, adapter trimming, duplication estimation, and overrepresented sequence
    detection in a single integrated pass.
  regime: Large-scale clinical sequencing datasets (billions of bases, e.g., 9316
    M bases paired-end ctDNA) where I/O bandwidth and single-threaded interpretation
    overhead dominate runtime.
  invariants: Per-cycle quality profiles and base content statistics are additive
    across thread-local contexts; k-mer frequency distributions are sampling-invariant;
    duplication keys (first 12 bp of read1, first 32 bp of read2) are deterministic
    functions of read content.
failed_attempts:
- approach: Chained pipeline of FASTQC → Cutadapt → Trimmomatic (separate tools per
    operation)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Each tool independently re-read and re-parsed the same FASTQ file,
    making preprocessing slow and I/O inefficient; the redundant disk reads compounded
    latency linearly with the number of tools in the chain.
  span: s:006
- approach: AfterQC (Python-based all-in-one single-scan tool)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: AfterQC integrated all operations into one tool with a single scan,
    but because it was developed in Python it was relatively slow and overly time-consuming
    when processing large FASTQ files, unable to match compiled-language throughput.
  span: s:006
- approach: SOAPnuke (MapReduce on Hadoop for distributed preprocessing)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: SOAPnuke used MapReduce on Hadoop for parallelism but still could
    not match single-threaded C++ performance, indicating that distributed overhead
    exceeded the gains from parallelization for this workload.
  span: s:005
- approach: General high-level language tools (Python/Java) with limited multi-threading
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Most existing tools were built in high-level languages like Python
    and Java with limited multi-threading support, making them inherently slow on
    large datasets regardless of algorithmic sophistication.
  span: s:001
operator_interface:
  requires:
  - Input records must be sequentially streamable in fixed-size batches (batch size
    N configurable)
  - Each record must carry a per-element quality or confidence score enabling threshold-based
    decisions
  - For paired-element mode, elements must be index-aligned so that overlap regions
    can be identified
  - For tree-based extension, a dominant-child frequency threshold (e.g., >90%) must
    be specified a priori
  produces:
  - A single-pass cleaned output stream with quality profiles, adapter-trimmed reads,
    filtered reads, and duplication estimates all computed in one traversal
  - Per-cycle quality and base-content statistics merged from all thread-local contexts
    into a global summary
  - Paired-element duplication estimates using composite keys rather than per-element
    keys, reducing overestimation
  conflicts_with:
  - When multiple distinct adapter sequences coexist in the same dataset, the single-adapter
    tree assumption fails
  - When adapter sequences appear internally (not only at read tails), tail-only trimming
    logic misidentifies or misses them
  - When element quality scores are absent or uniformly high, the imbalanced-quality
    correction rule (one >Q_high, one <Q_low) never triggers, disabling base correction
  - When library depth is so extreme that the direct-address array (size 2^k) saturates,
    duplication counts become unreliable
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Multiple independent filtering, correction, and profiling operations
    on a sequential data stream are collapsed into a single-pass operator that partitions
    the stream into batches, assigns each batch to an isolated local context, executes
    all operations within that context, and merges contexts after processing — eliminating
    repeated I/O and enabling embarrassingly parallel execution.

    '
  before_state: 'A sequential data stream requiring M distinct operations (quality
    profiling, adapter removal, filtering, correction, duplication estimation), where
    each operation is implemented as a separate tool that independently reads, parses,
    and writes the entire stream, and where each tool runs in a high-level language
    with limited parallelism.

    '
  obstacle: 'The architectural bottleneck of repeated full-stream I/O across M chained
    tools, compounded by single-threaded or limited-thread execution in high-level
    languages, makes total preprocessing time scale as O(M × |stream|) in both I/O
    and wall-clock time, rendering large-scale or cloud-parallel pipelines impractical.

    '
  transformation: '(1) Partition the input stream into fixed-size batches of N elements.
    (2) Assign each batch to one thread with a thread-local context that accumulates
    all per-element statistics and intermediate results. (3) Within each context,
    execute all M operations sequentially on the batch without re-reading the stream.
    (4) After all batches are processed, merge all thread-local contexts into a single
    global context via associative aggregation (summing counts, combining profiles).
    (5) For paired-element data, use composite keys (prefix of element-1 + prefix
    of element-2) in a direct-address array of size 2^k for duplication estimation,
    replacing hash-table-based per-element counting.

    '
  invariant_exploited: 'Associativity and commutativity of the per-element statistics
    aggregation: each thread''s local context computes partial sums/counts that can
    be merged in any order, enabling embarrassingly parallel decomposition without
    synchronization during the main pass. Additionally, the assumption that adapter
    sequences occupy only terminal positions of reads allows a tree-based extension
    algorithm with a dominant-child frequency threshold to identify adapters without
    exhaustive sequence matching.

    '
  cost_paid: '(1) Memory cost of maintaining per-thread contexts (quality profiles,
    base counts, k-mer tables, adapter trees) for all active threads simultaneously.
    (2) A fixed direct-address array of size 2^k (e.g., 2^24 entries) for duplication
    estimation, which may saturate for extremely deep libraries. (3) The tree-based
    adapter detection assumes a single adapter type and tail-only placement, sacrificing
    generality for speed. (4) The dominant-child threshold (e.g., 90%) is a heuristic
    cutoff that may reject valid adapters with heterogeneous tails or accept spurious
    ones in low-complexity regions.

    '
  preconditions:
  - Input stream must be sequentially readable and partitionable into fixed-size batches
    without random access
  - All M operations must be composable within a single per-element processing function
    (no operation requires global pre-scan of the full stream before per-element decisions)
  - For paired-element correction, overlapping regions between paired elements must
    be identifiable from element lengths and quality scores
  - For direct-address duplication estimation, composite keys must be derivable from
    a bounded-length prefix of each element pair
  failure_modes:
  - If multiple distinct adapter sequences coexist, the single-tree extension produces
    incorrect or incomplete adapter models
  - If adapter sequences appear internally within reads (not at tails), tail-only
    trimming logic fails to detect or remove them
  - If the direct-address array size 2^k is too small relative to library complexity,
    hash collisions cause duplication overestimation
  - If the dominant-child threshold is set too high, genuine adapters with noisy or
    variable tails are rejected; if too low, spurious k-mer seeds are extended into
    false adapters
  - If quality scores are uniformly high or absent, the imbalanced-quality correction
    rule never fires, silently disabling base correction without warning
sources:
- id: PMC-6129281
  title: 'fastp: an ultra-fast all-in-one FASTQ preprocessor'
  url: https://doi.org/10.1093/bioinformatics/bty560
solves:
- P-fastp-an-ultra-fast-all-in-one-fastq-preprocessor
uses:
- batched-thread-local-context-merge
- tree-based-sequence-extension-with-dominant-child-threshold
- direct-address-array-duplication-lookup
breaks_obstacle:
- repeated-io-across-chained-tool-pipeline
- high-level-language-single-thread-throughput-ceiling
- per-read-duplication-overestimation-in-high-depth-data
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-18
    box: BoxE
    port: '19018'
    tok_s: 63.33
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** fastp collapses quality control, adapter trimming, quality filtering, per-read quality pruning, UMI preprocessing, and duplication evaluation into a single C++ multi-threaded pass over FASTQ data, running 2–5 times faster than any individual predecessor tool despite performing far more operations [s:002][s:007].
- **The Trick:** Instead of chaining separate tools (FASTQC → Cutadapt → Trimmomatic) that each re-read and re-parse the same FASTQ file, fastp packs reads into batches of N = 1000, assigns each pack to a thread with its own local context for statistics, and merges all contexts after processing — eliminating repeated I/O and enabling true parallelism [s:001][s:009].
- **Counterfactual:** Without single-pass integration, preprocessing large clinical datasets (e.g., 9316 M bases of paired-end ctDNA data) would require minutes of redundant disk reads per tool, compounding latency and making cloud-scale parallel pipelines impractical [s:001][s:042].

## 1. What Was the Problem?

Quality control and preprocessing of FASTQ files are essential for obtaining high-quality, high-confidence variants in downstream analysis [s:004]. Sequencing data suffer from adapter contamination, base content biases, overrepresented sequences, and library-preparation errors that cause inaccurate representations of original nucleic acid sequences [s:004]. In clinical applications such as noninvasive prenatal testing and ctDNA sequencing for liquid biopsy, the data are usually highly noisy and detected mutations often exhibit ultra-low frequencies, making preprocessing quality critical [s:004]. Traditionally, a different tool was used for each operation — quality control, adapter trimming, quality filtering — and these tools were often insufficiently fast because most were developed in high-level languages like Python and Java with limited multi-threading support [s:001]. Reading and loading data multiple times across separate tools also rendered preprocessing slow and I/O inefficient [s:001]. No single tool existed that could effectively address all these problems in one pass [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The real bottleneck was not algorithmic but architectural: every existing tool was built in a high-level language (Python or Java) with limited multi-threading, making them inherently slow on large datasets [s:001]. A typical pipeline chained FASTQC for quality control, Cutadapt for adapter trimming, and Trimmomatic for read pruning and filtering — requiring the same FASTQ file to be read and loaded multiple times, which made preprocessing slow and I/O inefficient [s:006]. AfterQC integrated all operations into one tool with a single scan, but because it was developed in Python, it was relatively slow and overly time-consuming when processing large FASTQ files [s:006]. SOAPnuke used MapReduce on Hadoop but still could not match single-threaded C++ performance [s:005]. The fundamental issue was that no tool combined comprehensive functionality (QC, adapter trimming, filtering, base correction, UMI handling) with compiled-language speed and multi-threading in a single pass [s:007].

## 3. What Solution Worked

fastp solves the problem by implementing all major FASTQ preprocessing operations — quality profiling, adapter trimming, quality filtering, per-read quality pruning, base correction, UMI preprocessing, polyG tail trimming, output splitting, and duplication evaluation — in a single C++ program with solid multi-threading support [s:002][s:007]. Reads are packed into batches of N = 1000, each consumed by one thread with an individual context storing per-cycle quality profiles, base contents, adapter trimming results, and k-mer counts; these contexts are merged after all reads are processed [s:009]. Adapter detection uses a tree-based algorithm for single-end data (extending high-frequency k-mer seeds forward and backward) and overlap analysis for paired-end data [s:013][s:014]. Base correction exploits imbalanced quality scores in overlapping paired-end regions, correcting only when one base exceeds Q30 and the other falls below Q15, with a total mismatch threshold T = 5 [s:020]. Duplication evaluation uses a 2²⁴-sized array-based lookup with paired-end keys (first 12 bp of read1, first 32 bp of read2) instead of FASTQC's hash table, enabling accurate paired-end duplication estimation [s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Single-pass architecture:** Reads are loaded from FASTQ files and packed into batches of N = 1000; each batch is assigned to one thread in the pool, and each thread maintains its own context for per-cycle quality profiles, base contents, adapter trimming results, and k-mer counts, which are merged after processing [s:009].
2. **Automatic adapter detection (SE):** The first N = 1 M reads are scanned for k-mers (k = 10) with occurrence frequency > 0.0001; low-complexity sequences are removed; seeds are sorted by frequency and extended forward/backward using a nucleotide tree where a dominant child requires > 90 % majority [s:014][s:015].
3. **Automatic adapter detection (PE):** For paired-end data, fastp seeks the overlap of each read pair and considers bases falling outside the overlapped region as adapter content — this overlap-based method can trim adapters with even only one base in the tail, unlike sequence-matching tools requiring at least three bases [s:017].
4. **Base correction:** Mismatches in overlapping PE regions are corrected only when quality scores are imbalanced (one > Q30, the other < Q15) and total mismatches are below threshold T = 5, reducing false corrections [s:020].
5. **PolyG tail trimming:** fastp checks the flow cell identifier to determine whether data originate from Illumina NextSeq or NovaSeq (two-color chemistry), and if so, automatically enables polyG tail trimming to fix the G/C base content separation problem [s:022][s:023].
6. **Duplication evaluation:** A duplication array D and counting array C of size 2²⁴ store paired-end keys (first 12 bp of read1 as key1 for offset, first 32 bp of read2 as key2 for 64-bit comparison), enabling accurate paired-end duplication estimation that avoids FASTQC's overestimation [s:031].
7. **Overrepresented sequence analysis:** fastp samples all reads evenly (not just the first 1 M as FASTQC does) using a two-step method — first analyzing 1.5 M base pairs for high-frequency sequences, then sampling the entire file — eliminating partial distribution bias from flowcell edge artifacts [s:035][s:036].

## 5. Concrete Walkthrough / Core Equation

Consider the adapter seed extension algorithm (Algorithm 1) on a toy example [d:toy_check]. Suppose we have a sorted adapter seed `"ATCG"` (the central k-mer) and the following sequences observed after the seed in read tails: `"ATCGGCA"`, `"ATCGGCA"`, `"ATCGGCA"`, `"ATCGTTA"`. The forward extension builds a nucleotide tree from these suffixes. At the first position after the seed, three out of four sequences have `'G'` (75 %), which is below the 90 % dominant-child threshold, so forward extension stops immediately — the seed `"ATCG"` is rejected as a valid adapter seed because it cannot be extended [d:toy_check]. Now suppose instead the suffixes are `"ATCGGCA"`, `"ATCGGCA"`, `"ATCGGCA"`, `"ATCGGCT"` — here `'G'` appears in 4/4 = 100 % > 90 %, so the tree extends to `'G'`; then `'C'` appears in 4/4 = 100 %, extending to `"GC"`; then `'A'` in 3/4 = 75 % < 90 %, stopping forward extension at `"GC"`. The full adapter would include the seed plus the forward extension `"GC"` [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def has_dominant_child(children, threshold=0.90):
    """Check if any child nucleotide exceeds the dominant percentage threshold."""
    total = sum(children.values())
    if total == 0:
        return None, 0.0
    dominant_base = max(children, key=children.get)
    dominant_pct = children[dominant_base] / total
    if dominant_pct > threshold:
        return dominant_base, dominant_pct
    return None, dominant_pct

# Toy suffix counts after seed "ATCG" — case 1: fails extension
suffixes_case1 = ["GCA", "GCA", "GCA", "TTA"]
first_bases_case1 = {}
for s in suffixes_case1:
    first_bases_case1[s[0]] = first_bases_case1.get(s[0], 0) + 1

base1, pct1 = has_dominant_child(first_bases_case1)
assert base1 is None, f"Expected no dominant child but got {base1} at {pct1:.2%}"

# Toy suffix counts after seed "ATCG" — case 2: extends forward
suffixes_case2 = ["GCA", "GCA", "GCA", "GCT"]
first_bases_case2 = {}
for s in suffixes_case2:
    first_bases_case2[s[0]] = first_bases_case2.get(s[0], 0) + 1

base1, pct1 = has_dominant_child(first_bases_case2)
assert base1 == "G" and pct1 == 1.0, f"Expected G at 100%, got {base1} at {pct1:.2%}"

# Extend to second position (only sequences with 'G' at pos 0)
second_bases_case2 = {}
for s in suffixes_case2:
    if s[0] == "G":
        second_bases_case2[s[1]] = second_bases_case2.get(s[1], 0) + 1

base2, pct2 = has_dominant_child(second_bases_case2)
assert base2 == "C" and pct2 == 1.0, f"Expected C at 100%, got {base2} at {pct2:.2%}"

# Third position
third_bases_case2 = {}
for s in suffixes_case2:
    if s[0] == "G" and s[1] == "C":
        third_bases_case2[s[2]] = third_bases_case2.get(s[2], 0) + 1

base3, pct3 = has_dominant_child(third_bases_case2)
assert base3 is None, f"Expected no dominant child at pos 3 but got {base3} at {pct3:.2%}"

# Forward extension yields "GC" — adapter seed "ATCG" + "GC" = "ATCGGC"
forward_extension = "GC"
full_adapter_candidate = "ATCG" + forward_extension
assert full_adapter_candidate == "ATCGGC"
```

## 6. Verification & Where It Breaks

Performance was verified on the B17NCB1 dataset (9316 M bases, paired-end) from the National Center for Clinical Laboratories in China, with all tools run in single-thread mode for fair comparison [s:042]. fastp completed PE preprocessing in 13.3 minutes (116,750 reads/s) versus Trimmomatic at 60.9 minutes (25,497 reads/s) and AfterQC at 57.2 minutes (27,146 reads/s) — confirming the 2–5× speedup claim [s:042]. Duplication evaluation was validated on ~10,000× paired-end cell-free DNA data: FASTQC reported 79.99 % and 77.75 % duplication for read1 and read2 individually, while fastp's paired-end mode reported only 16.22 %, demonstrating that FASTQC's per-read approach overestimates duplication for high-depth sequencing where different DNA fragments share starting sequences but have different lengths [s:032]. The adapter detection algorithm assumes only one adapter exists in the data and that adapter sequences exist only in read tails — assumptions valid for Illumina HiSeq, NextSeq, and NovaSeq series but potentially violated by other platforms or library preparation methods [s:014]. The polyG tail trimming feature depends on flow cell identifier detection and is specific to Illumina NextSeq and NovaSeq two-color chemistry systems [s:022][s:023]. The duplication array size of 2²⁴ may saturate for extremely deep libraries, and the overrepresented sequence analysis samples all reads evenly but still relies on a two-step heuristic that first analyzes only 1.5 M base pairs [s:031][s:036].
