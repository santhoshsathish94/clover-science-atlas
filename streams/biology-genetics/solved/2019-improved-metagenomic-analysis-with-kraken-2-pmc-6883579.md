---
schema_version: '2.1'
id: PMC-6883579
kind: solved_problem
title: Improved metagenomic analysis with Kraken 2
year: 2019
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: c4c956d9d9dd1d4308dc1765eef7e6677dc91d6522cc423416565fafe065251c
one_sentence_insight: Kraken 2 replaces a memory-heavy sorted k-mer list with a compact
  probabilistic hash table keyed by minimizers, cutting memory by roughly 85% and
  boosting speed fivefold.
the_trick: Store only distinct ℓ-mer minimizers (shorter substrings of each k-mer)
  instead of every full k-mer, then pack each minimizer's taxonomy ID into the least
  significant bits of a 32-bit cell and the remaining bits with a truncated hash code,
  using linear probing for lookup. This compact hash table uses one third the memory
  of a standard hash table, and the gap between k and ℓ controls how many entries
  are inserted, so a larger gap shrinks the table further.
counterfactual: Without minimizer subsampling and compact hashing, a 9.1 Gbp reference
  database would need 72.4 GB under Kraken 1's sorted-list index instead of 10.6 GB
  under Kraken 2's compact hash table, making large eukaryotic-inclusive databases
  impractical on commodity hardware.
enabling_conditions:
- A taxonomy tree whose LCA values fit in the least significant bits of a 32-bit cell,
  allowing taxonomy IDs and hash codes to share one word.
- The ability to subsample k-mers down to distinct ℓ-mer minimizers without unacceptable
  loss of classification sensitivity, governed by the gap k − ℓ and spaced-seed masking.
- A sliding-window minimum algorithm with a deque that finds minimizers in average
  O(1) amortized time per new minimizer.
- A load-factor target of 70% with pre-estimated distinct minimizer count so the hash
  table is allocated at the right size from the start.
problem_structure:
  objects: Genomic k-mers (fixed-length substrings of reference sequences), their
    derived ℓ-mer minimizers, a taxonomy tree of species and higher taxa, and sequencing
    reads to be classified.
  unknown: A mapping from each query read's k-mers (or minimizers) to a taxonomic
    label via lowest common ancestor, encoded compactly enough to fit in available
    RAM.
  constraints: Each 32-bit hash cell must simultaneously encode a taxonomy ID and
    a truncated hash code; the hash table must tolerate collisions via linear probing;
    the reference database can span 9+ Gbp of sequence; classification must run on
    commodity hardware without exceeding available memory.
  objective: Minimize memory footprint of the classification index while maintaining
    or improving classification speed and accuracy relative to Kraken 1.
  regime: Large-scale metagenomic reference databases (multi-Gbp) with millions of
    distinct k-mers, where memory scales linearly with the number of distinct minimizers
    stored.
  invariants: The LCA assigned to a minimizer is the lowest common ancestor of all
    taxonomic IDs whose genomes contain that minimizer; the taxonomy tree structure
    and LCA computation are unchanged from Kraken 1.
failed_attempts:
- approach: Kraken 1's sorted list of k-mer/LCA pairs indexed by minimizers with offset-based
    binary search
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Kraken 1 stored every full k-mer in a sorted list and used minimizers
    only to accelerate a limited-range binary search, so the full k-mer set had to
    be represented in a much larger structure; for a 9.1 Gbp reference database this
    consumed 72.4 GB of memory, easily exceeding 100 GB when large eukaryotic genomes
    were included.
  span: s:005
- approach: Reduced-sensitivity MiniKraken database or multiple subset indexes
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Users forced to work around Kraken 1's memory ceiling either sacrificed
    sensitivity by using a reduced MiniKraken database or sacrificed simplicity by
    building and managing many separate indexes over subsets of the reference sequences,
    both degrading the classification pipeline.
  span: s:002
operator_interface:
  requires:
  - A reference set of symbolic sequences admitting a taxonomic or hierarchical label
    structure (tree/DAG)
  - A fixed-width key representation (k-mers or equivalent fixed-length substrings)
    extractable from each sequence
  - A canonical ordering or hashing scheme on keys to enable deduplication
  produces:
  - A compact hash table mapping subsampled key representatives to lowest-common-ancestor
    labels at ~1/3 the memory of a standard hash table
  - O(1) average-time lookup per query key via linear probing on a 32-bit cell
  - A load-factor-controlled table sized to a pre-estimated distinct-key count
  conflicts_with:
  - Query keys that systematically collide under the compact hash code (false-positive
    LCA assignment)
  - Reference sets where distinct taxa share near-identical keys (species-level misclassification)
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'Replace an exhaustive enumeration of all keys in a reference set
    with a sparse subsample of canonical key representatives (minimizers), then project
    each representative into a fixed-width compact hash cell that co-locates a truncated
    hash fingerprint and a payload label, enabling direct O(1) lookup via linear probing
    at a fraction of the memory cost.

    '
  before_state: 'A reference set of symbolic sequences from which every key (or every
    key''s derived representative) is exhaustively enumerated and stored in a sorted
    or full hash structure, yielding a data structure whose memory scales linearly
    with the total number of keys across all sequences.

    '
  obstacle: 'The full key set is too large to fit in available memory: the number
    of distinct keys grows with the total reference size, and the per-key storage
    overhead (sorted lists, offset indices, full-width hash entries) multiplies this,
    making the index infeasible for large reference sets.

    '
  transformation: '(1) Subsample: from each k-mer, extract only its lexicographically
    smallest ℓ-mer (minimizer), reducing the number of stored keys by a factor controlled
    by (k − ℓ). (2) Deduplicate: store only distinct minimizers, updating each entry''s
    payload to the LCA of all taxa that produce it. (3) Compact-hash: pack each minimizer
    into a 32-bit cell where the least-significant bits hold the payload (label ID)
    and the most-significant bits hold a truncated hash fingerprint, then resolve
    collisions by linear probing in a table sized to D/α cells (α = target load factor).

    '
  invariant_exploited: 'The minimizer of a k-mer is a deterministic function of the
    k-mer''s content under a canonical ordering, so any query k-mer''s minimizer is
    guaranteed to match the stored minimizer of any reference k-mer it overlaps—meaning
    subsampling to minimizers preserves the classification signal while discarding
    redundant keys.

    '
  cost_paid: '(1) False-positive rate from compact hash collisions: distinct keys
    sharing the same truncated fingerprint can be confused, degrading precision. (2)
    Reduced sensitivity: the effective matching window shrinks from k to ℓ − s (with
    spaced seeds), so divergent sequences may be missed. (3) Approximate sizing: the
    distinct-key count is estimated from a sample, so the load factor may deviate
    from the target if the estimate is poor.

    '
  preconditions:
  - Keys must be extractable as fixed-length substrings from the reference sequences
    (enabling minimizer computation via a sliding-window algorithm).
  - A canonical ordering on keys must exist so that the minimizer is well-defined
    and reproducible between index-build and query phases.
  - The payload (label) must fit in the least-significant bits of the fixed-width
    cell, bounding the maximum number of distinct labels.
  - The distinct-key count must be estimable from a small sample to size the hash
    table at the desired load factor.
  failure_modes:
  - When distinct keys collide under the truncated hash fingerprint and linear probing
    encounters the collision before an empty cell, a false-positive label is returned
    (probabilistic, increasing with load factor).
  - When reference sequences from different taxa share high key identity (e.g., closely
    related species), the LCA collapses to a high-level ancestor, preventing species-level
    discrimination.
  - When the distinct-key estimate is far from the true count, the load factor deviates
    from target, causing either excessive memory use or excessive collision rates.
sources:
- id: PMC-6883579
  title: Improved metagenomic analysis with Kraken 2
  url: https://doi.org/10.1186/s13059-019-1891-0
solves:
- P-improved-metagenomic-analysis-with-kraken-2
uses:
- minimizer-subsampled-compact-hash-indexing
breaks_obstacle:
- memory-bloat-from-full-key-enumeration
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d3d988e205f1
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 58.18
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Kraken 2 replaces Kraken 1’s memory-heavy sorted list of k-mer/LCA pairs with a compact probabilistic hash table keyed by minimizers, cutting memory by about 85% while increasing speed fivefold [s:001][s:005].
- **The Trick:** Store only distinct ℓ-mer minimizers, compact their hash codes into 32-bit cells, and use linear probing so taxonomy IDs occupy the least significant bits while truncated key-hash bits occupy the remaining bits [s:018][s:019].
- **Counterfactual:** Without minimizer subsampling and compact hashing, a 9.1 Gbp reference database would need 72.4 GB under Kraken 1’s index instead of 10.6 GB under Kraken 2’s index [s:005].

## 1. What Was the Problem?
Assigning taxonomic labels to sequencing reads is a core step in metagenomic genomics pipelines, and Kraken addressed it by associating short genomic substrings, or k-mers, with lowest common ancestor taxa [s:002]. The bottleneck was not whether Kraken could classify reads, but how much memory its full k-mer database consumed during classification [s:001]. The paper states that Kraken’s memory requirements can easily exceed 100 GB, especially when the reference data includes large eukaryotic genomes [s:002]. That forced users either to use a reduced-sensitivity MiniKraken database or to build and use many indexes over subsets of the reference sequences [s:002]. Kraken 2 therefore targeted the same classification task while reducing memory use, increasing speed, adding spaced seed searching, and adding a translated search mode for matching in amino acid space [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Kraken 1’s real bottleneck was its data structure, not its conceptual taxonomic assignment method [s:005]. Kraken 1 used a sorted list of k-mer/LCA pairs indexed by minimizers, so the full k-mer set had to be represented in a much larger structure [s:005]. During classification, Kraken 1 compared k-mers against the reference set, while Kraken 2 compares minimizers, which are shorter ℓ-mers with ℓ ≤ k [s:005][s:025]. Kraken 1 also used the minimizer to accelerate a search for the k-mer through an offset index and limited-range binary search, while Kraken 2 uses the minimizer’s compact hash code as a direct search query in its compact hash table [s:003]. The practical consequence was that Kraken 1’s index for a 9.1 Gbp reference database used 72.4 GB of memory for classification, while Kraken 2’s index for the same reference used 10.6 GB [s:005].

## 3. What Solution Worked
Kraken 2 worked by replacing Kraken 1’s sorted k-mer list with a compact hash table that maps minimizers to LCAs [s:005]. The compact hash table uses one third of the memory of a standard hash table, at the cost of some specificity and accuracy [s:005]. Each hash cell is 32 bits, with taxonomy IDs stored in the least significant bits and the most significant bits of a compact hash code stored in the remaining bits [s:018]. Kraken 2 also stores only distinct minimizers from the reference sequence library, whereas Kraken 1 stored all k-mers [s:005]. The paper reports that a Kraken 2 database is about 85% smaller than a Kraken 1 database over the same references [s:005]. Kraken 2 additionally provides hash-based subsampling, spaced seed searching, translated search, block- and batch-based parsing, and automated masking of low-complexity reference sequences [s:006][s:007][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Kraken 2 builds an internal taxonomy by finding a minimal set of nodes, assigning sequential internal IDs by breadth-first search from the root, and using those IDs to make LCA computation easier and smaller [s:022][s:023].
2. For each reference genome, Kraken 2 scans genomic substrings and inserts only distinct minimizers into the CHT, updating a repeated minimizer’s value to the LCA of the current taxonomic ID and the stored taxonomic ID [s:042].
3. The ℓ bp minimizer of a k-mer is the lexicographically smallest canonical ℓ-mer found within the k-mer, and increasing the difference between k and ℓ reduces the number of substrings inserted into the CHT [s:025].
4. A sliding window minimum algorithm with a deque finds minimizers in average O(1) time per new minimizer, compared with Θ(k) time in Kraken 1’s older approach [s:026][s:027].
5. XOR shuffling permutes ℓ-mer ordering before minimizer selection, helping avoid bias toward low-complexity ℓ-mers [s:028].
6. Spaced seed masking masks s positions in the minimizer, so Kraken 2’s sensitivity is largely governed by ℓ − s rather than by k alone [s:029][s:031].
7. During lookup, Kraken 2 computes h(K), starts at position h(K) mod |T|, and linearly scans for a matching compact hash code [s:018].
8. The default database build estimates distinct minimizers with a small sampled set, then allocates D/0.7 hash table cells so the CHT has a load factor of 70% [s:040][s:041].

## 5. Concrete Walkthrough / Core Equation
A tiny toy check uses the paper’s memory formula for a CHT: if D distinct minimizers are present, Kraken 2 allocates D/0.7 cells, each cell is 32 bits, and the total memory is 32D/0.7 bits or 4D/0.7 bytes [s:041]. The toy uses D = 1000 only as a fixed arithmetic example, not as an empirical benchmark from the paper [d:toy_check]. The asserted identity checks that the bit formula and byte formula agree after converting 32 bits to 4 bytes [d:toy_check]. This mirrors the paper’s stated relationship between distinct minimizer count, load factor, cell size, and total CHT memory [s:041].

```python
# [d:toy_check]
import numpy as np

# Fixed toy values (not empirical benchmarks from the paper)
D = np.int64(1000)
load_factor = np.float64(0.7)
bits_per_cell = np.int64(32)

# Paper formula [s:041]: total memory = 32*D/0.7 bits = 4*D/0.7 bytes
cells = D / load_factor
total_bits = cells * bits_per_cell
total_bytes = total_bits / np.int64(8)

# Verify the two equivalent forms stated in [s:041] agree
assert np.isclose(total_bytes, 4.0 * D / load_factor), "bit-to-byte conversion mismatch"

# Verify cells = D / 0.7
assert np.isclose(cells, D / 0.7), "cell count mismatch"

# Verify total_bits = 32 * cells
assert np.isclose(total_bits, 32.0 * cells), "total bits mismatch"

# Verify the concrete numeric value: 4 * 1000 / 0.7 ≈ 5714.2857...
assert np.isclose(total_bytes, 4000.0 / 0.7), "concrete byte value mismatch"
```

## 6. Verification & Where It Breaks
Kraken 2 was evaluated on simulated Illumina 100 × 100 nt paired-end reads, with 1 million reads from each of 50 selected genomes for a total of 50 million reads, or 25 million fragments [s:009]. The strain-exclusion design mimics real-world reads from strains genetically distinct from database strains and adds simulated sequencing errors to avoid overly optimistic performance estimates [s:010]. Kraken 2 classified paired-end data at over 93 million reads per minute while using 16 threads, a speed over 5 times faster than Kraken 1, the next-fastest classifier [s:013]. Its memory requirement is also 15% of Kraken 1’s, and Kraken 2X is over 3 times faster and uses 47% less memory than Kaiju [s:013]. It breaks down probabilistically when distinct keys share compact hash codes and linear probing encounters a matching stored code before an empty cell, causing false positives or confused LCA values [s:019]. Species-level classification can also fail when genomes from different species or genera share high genomic identity, as noted for the Shigella, Bacillus, and Pseudomonas genera [s:012].
