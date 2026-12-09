---
schema_version: '2.1'
id: PMC-5014473
kind: solved_problem
title: 'RDP4: Detection and analysis of recombination patterns in virus genomes'
year: 2015
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 0654a6563c1dc5b6d9ab826d4e412ef509203a5081f1dda5afbe8ac91ad93a9e
one_sentence_insight: RDP4 detects recombination events in virus genome alignments by exhaustively testing
  every three-sequence combination and iteratively disassembling detected recombinants until no signals
  remain.
the_trick: After detecting all recombination signals via exhaustive triple-sequence scanning, RDP4 disassembles
  identified recombinant sequences into their component parts and iteratively rescans the expanded dataset
  until no further signals remain. This allows fully exploratory characterisation of complex recombination
  patterns, including events between parental sequences that are themselves recombinant, without requiring
  any predefined non-recombinant reference sequences.
counterfactual: Without the iterative disassembly-and-rescan strategy, analyses of datasets containing
  numerous ancient or nested recombination events would under-count events by incorrectly attributing
  signals from multiple distinct recombination events to a single ancestral event.
enabling_conditions:
- Aligned nucleotide sequences available as input with no predefined reference requirement
- Suite of complementary heuristic methods (bootscan, maxchi, chimaera, 3seq, geneconv, lard, siscan,
  RDP) applied to every triple
- Computational feasibility for large datasets (up to 200 million nucleotides within 72 hours on standard
  hardware)
- Built-in cross-checking tools (phylogenetic tree comparisons, Shimodaira-Hasegawa tests, breakpoint
  plausibility matrices) for manual verification
problem_structure:
  objects: A set of aligned nucleotide sequences from a viral population, where each sequence may be a
    recombinant mosaic of segments derived from distinct parental lineages.
  unknown: The set of recombination events (breakpoint positions, recombinant identity, parental assignments)
    and the minimum number of distinct events needed to explain all observed phylogenetic incongruence.
  constraints: No predefined non-recombinant reference sequences are assumed; parental sequences may themselves
    be recombinants; ancient events may cause multiple sequences to share the same ancestral recombination
    signal, creating deep historical ambiguity.
  objective: Identify the minimum number of recombination events that accounts for all detected phylogenetic
    incongruence signals, and export cleaned non-recombinant fragments for downstream phylogenetic and
    selection analyses.
  regime: Finite-sample regime with moderate sequence counts (tens to hundreds) and long alignments (up
    to 200 million nucleotides); combinatorial load scales as C(n,3) per iteration, making exhaustive
    triple scanning feasible but iterative rescanning increasingly expensive.
  invariants: Each detected recombination event partitions a sequence into contiguous fragments with distinct
    phylogenetic affinities; the iterative process monotonically increases dataset size and converges
    when no further triple-sequence signals are detected.
failed_attempts:
- approach: Recombination detection tools requiring predefined sets of non-recombinant reference sequences
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These tools required researchers to already know which sequences were non-recombinant
    before they could detect recombination, creating a circular dependency that made them inapplicable
    when the goal was to identify recombinants in the first place.
  span: s:005
- approach: Single-pass recombination detection on datasets with numerous ancient or nested recombination
    events
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: When numerous ancient recombination events have occurred such that multiple sequences
    carry evidence of the same ancestral events, single-pass methods tend to under-count the number of
    distinct recombination events by incorrectly attributing signals from multiple different events to
    a single ancestral event.
  span: s:007
operator_interface:
  requires:
  - A set of aligned sequences (or comparable linear objects) with no predefined non-recombinant reference
    subset
  - Sufficient sequence length and divergence to yield detectable signal in at least some triples
  produces:
  - A minimal set of recombination (or mosaic-structure) events decomposing each input into non-recombinant
    fragments
  - Cleaned sub-alignments exportable for downstream phylogenetic or selection analysis
  conflicts_with:
  - Datasets where the fraction of recombinant sequences is so high that parental sequences cannot be
    reliably distinguished from recombinants
  - Scenarios where numerous ancient events share the same signal, causing systematic under-counting of
    distinct events
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'The input set of n sequences is exhaustively partitioned into all C(n,3)
    triples; each triple is independently scanned for mosaic structure. After detection, each flagged
    sequence is split into fragments, growing the set and triggering a new round of C(n'',3) scans at
    a finer granularity until a fixed point (no further signals) is reached.

    '
  abstract_form: 'Exhaustively scan all size-3 subsets of an input set for evidence that one element is
    a composite of the other two; iteratively decompose flagged composites into fragments and rescan the
    enlarged set until no further composite signals remain, yielding a minimal decomposition.

    '
  before_state: 'A set of n aligned objects with unknown mosaic or composite structure; no subset is known
    a priori to be non-composite.

    '
  obstacle: 'Detecting composite structure requires knowing which elements are non-composite (a circular
    dependency), and when many ancient composite events share signals, naive single-pass methods under-count
    distinct events.

    '
  transformation: '(1) Enumerate all C(n,3) triples and apply multiple complementary heuristic detectors
    to each triple to flag composite elements and their component sources. (2) Split each flagged composite
    into its constituent fragments, expanding the set from n to n+k. (3) Rescan all C(n+k,3) triples on
    the expanded set. (4) Repeat until no new composite signals are detected, then report the minimal
    number of events.

    '
  invariant_exploited: 'Any composite (mosaic) object must share detectable similarity with at least two
    distinct non-composite sources in some local region; therefore a triple containing one composite and
    its two sources will always exhibit a detectable signal, making exhaustive triple scanning a complete
    search over all possible composite-source configurations.

    '
  cost_paid: 'Combinatorial cost of C(n,3) = O(n^3) per scan round, compounded by iterative rescanning
    as the set grows; for large n this dominates runtime (e.g., 100 sequences → 161,700 triples per round).
    Multiple heuristic detectors multiply the per-triple cost.

    '
  preconditions:
  - Input objects must be alignable (or otherwise pairwise comparable) so that local similarity can be
    assessed within each triple
  - Composite structure must manifest as detectable local similarity shifts (i.e., the signal-to-noise
    ratio in each triple must exceed the heuristic detection threshold)
  - The number of sequences n must be tractable for O(n^3) enumeration (practically up to a few hundred
    sequences per round)
  failure_modes:
  - When the majority of sequences are composites, parental sequences become indistinguishable from other
    composites, breaking the triple-detection assumption
  - When numerous ancient events produce overlapping signals across many sequences, the iterative method
    converges to an under-counted minimal decomposition that conflates distinct historical events
  - Deeply nested or multi-parent mosaic structures may require manual cross-checking and correction beyond
    the automated iterative loop
sources:
- id: PMC-5014473
  title: 'RDP4: Detection and analysis of recombination patterns in virus genomes'
  url: https://doi.org/10.1093/ve/vev003
solves:
- P-rdp4-detection-and-analysis-of-recombination-patterns-in
uses:
- combinatorial-exhaustive-triple-scanning
- iterative-disassembly-and-rescan
breaks_obstacle:
- combinatorial-explosion-of-short-patterns-under-low-threshold
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d1694e09dd81
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 71.12
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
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
    exec_on: eng-17
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** RDP4 detects and characterises individual recombination events in virus genome alignments without requiring any predefined non-recombinant reference sequences, using a suite of heuristic methods that exhaustively test every three-sequence combination for evidence of recombination [s:005].
- **The Trick:** After detecting all recombination signals, RDP4 disassembles identified recombinant sequences into their component parts and iteratively rescans the expanded dataset until no further signals remain, enabling fully exploratory characterisation of complex recombination patterns including events between parental sequences that are themselves recombinant [s:006].
- **Counterfactual:** Without this iterative disassembly-and-rescan strategy, analyses of datasets containing numerous ancient or nested recombination events would under-count events by incorrectly attributing signals from multiple distinct recombination events to a single ancestral event [s:007].

## 1. What Was the Problem?
Genetic recombination is an important evolutionary process in many groups of viruses that generates much of the genetic diversity upon which natural selection acts [s:002]. Recombination patterns within virus genomes reveal information about population subdivisions, host-range barriers, and cross-species sequence exchange [s:002]. Critically, unaccounted-for recombination events within a set of sequences can seriously undermine the accuracy of phylogenetic trees constructed from those sequences [s:003]. This means that downstream analyses—selection tests, molecular clock estimates, phylogeographic inferences—can all be misled by incorrectly inferred phylogenetic trees [s:003]. Researchers needed a tool that could identify recombination breakpoints and either exclude recombinant sequences or split them into non-recombinant fragments before performing any other molecular evolution analysis [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Many available recombination analysis tools required predefined sets of non-recombinant reference sequences to function, which limited their general applicability [s:005]. This prerequisite meant that researchers had to already know which sequences were non-recombinant before they could detect recombination—a circular problem when the goal is to identify recombinants in the first place [s:005]. Additionally, when analysing datasets with large numbers of recombinant sequences, it becomes very difficult for any method to accurately identify which sequences are recombinant versus parental [s:007]. When numerous ancient recombination events have occurred such that multiple sequences carry evidence of the same ancestral events, methods tend to under-count the number of distinct recombination events evident within a dataset [s:007]. These bottlenecks made comprehensive recombination analysis of complex viral datasets practically intractable with earlier tools.

## 3. What Solution Worked
RDP4 implements a range of fast and powerful heuristic recombination detection methods—bootscan, maxchi, chimaera, 3seq, geneconv, lard, siscan, and the original RDP method—that sequentially test every combination of three sequences in an input alignment for evidence that one is a recombinant and the other two are its parents [s:005]. Crucially, this operates without any need for predefined non-recombinant reference sequences [s:005]. After detection, RDP4 infers the minimum number of recombination events by iteratively disassembling recombinant sequences into component parts and rescanning until no further signals are evident [s:006]. The program also includes cross-checking tools—phylogenetic tree comparisons, Shimodaira–Hasegawa tests, breakpoint plausibility matrices—that allow manual verification and correction of inference errors [s:008][s:009]. RDP4 can analyse datasets containing up to 200 million nucleotides within 72 hours on a standard 2 GHz processor with 2 GB of RAM [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Input alignment received:** RDP4 takes a set of aligned nucleotide sequences as input with no requirement for predefined reference or non-recombinant sequences [s:005].
2. **Exhaustive triple-sequence scanning:** Every combination of three sequences is tested using multiple heuristic methods (bootscan, maxchi, chimaera, 3seq, geneconv, lard, siscan, RDP) for evidence that one sequence is a recombinant of the other two [s:005].
3. **Breakpoint inference:** Following detection of a recombination signal, RDP4 determines approximate breakpoint positions and identifies the sequences most closely related to the inferred parental sequences [s:005].
4. **Iterative disassembly:** Identified recombinant sequences are split into their component parts, and the expanded dataset is rescanned until no further recombination signals are evident [s:006].
5. **Minimum-event inference:** The iterative process yields the minimum number of recombination events needed to account for all detected signals, handling complex nested recombination patterns [s:006].
6. **Cross-checking and correction:** Users can manually verify breakpoint locations, parental assignments, and shared-event groupings using phylogenetic tree comparisons, Shimodaira–Hasegawa tests, and statistical plausibility matrices [s:008][s:009].
7. **Downstream export:** Cleaned alignments with recombinant fragments removed or split are exported for use with BEAST, HYPHY, RAxML8, or MrBayes3.2 for accurate phylogenetic and selection analyses [s:010][s:011].

## 5. Concrete Walkthrough / Core Equation
Consider a toy dataset of 4 sequences where we test every triple for recombination evidence. The core combinatorial operation is: for *n* sequences, test all C(*n*,3) triples. RDP4's iterative disassembly means that after splitting a recombinant into 2 fragments, the dataset grows from *n* to *n*+1 sequences, requiring rescanning of all C(*n*+1,3) triples [d:toy_check].

```python
# [d:toy_check]
import numpy as np
from itertools import combinations

# Toy dataset: 4 sequences, test all triples for recombination
n = 4
seq_ids = [0, 1, 2, 3]
triples = list(combinations(seq_ids, 3))
assert len(triples) == 4, f"Expected C(4,3)=4 triples, got {len(triples)}"

# Simulate detection: triple (0,1,2) flags seq 2 as recombinant of 0 and 1
detected_recombinants = [(2, 0, 1)]  # (recombinant, parent1, parent2)

# After disassembly: seq 2 splits into 2 fragments -> dataset grows to 5
n_after_split = n + 1
triples_after = list(combinations(range(n_after_split), 3))
assert len(triples_after) == 10, f"Expected C(5,3)=10 triples after split, got {len(triples_after)}"

# Verify: iterative rescanning increases combinatorial load
# C(n,3) = n*(n-1)*(n-2)/6
def comb_n3(n):
    return n * (n - 1) * (n - 2) // 6

assert comb_n3(4) == 4
assert comb_n3(5) == 10
assert comb_n3(100) == 161700  # 100 sequences -> 161700 triples to scan
```
[d:toy_check]

## 6. Verification & Where It Breaks
RDP4's performance was verified on datasets up to 200 million nucleotides, completing within 72 hours on a standard 2 GHz processor with 2 GB of RAM, and analysing 100 10-kb-long sequences in 10 minutes on a standard desktop computer [s:015]. The program includes built-in cross-checking tools—multiple phylogenetic tree construction methods, Shimodaira–Hasegawa and approximately unbiased tree comparison tests, and breakpoint plausibility matrices—that allow users to manually verify and correct inference errors [s:008][s:009]. However, the method has known limitations: when analysing datasets with large numbers of recombinant sequences, accurate identification becomes very difficult [s:007]. When numerous ancient recombination events have occurred such that multiple sequences share evidence of the same ancestral events, RDP4 will often incorrectly attribute signals from multiple different recombination events to a single ancestral event, thereby under-counting the total number of events [s:007]. The iterative disassembly approach, while powerful for complex patterns, cannot fully resolve these deep historical ambiguities without manual intervention [s:007][s:008].
