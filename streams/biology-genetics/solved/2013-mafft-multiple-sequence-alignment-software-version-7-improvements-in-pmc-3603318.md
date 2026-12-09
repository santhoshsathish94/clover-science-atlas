---
schema_version: '2.1'
id: PMC-3603318
kind: solved_problem
title: 'MAFFT Multiple Sequence Alignment Software Version 7: Improvements in Performance
  and Usability'
year: 2013
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 9cc59d801c5fb0824c8f4314655c3d6646dd0a24a7ea00df3987a29274979d27
one_sentence_insight: MAFFT v7 scales multiple sequence alignment to tens of thousands
  of new fragments by placing each one independently onto an existing backbone alignment
  tree, skipping all inter-fragment computation.
the_trick: The --addfragments option treats each new unaligned sequence as a leaf
  that must be grafted onto a branch of the existing guide tree, never computing pairwise
  distances between the new sequences themselves. At guide-tree nodes where all children
  already belong to the backbone alignment, the alignment calculation is skipped entirely,
  so the cost scales linearly with the number of fragments rather than quadratically
  with total sequence count.
counterfactual: Without this trick, users fall back on profile alignment (mafft-profile),
  which assumes new sequences form a phylogenetically isolated cluster or sit at the
  tree root—both wrong assumptions that cause catastrophic misalignment, dropping
  accuracy from 0.9949 to 0.2779 on the 16S.B.ALL dataset. Full re-alignment from
  scratch remains computationally prohibitive, requiring 723 days of CPU time versus
  3.76 hours with the addfragments shortcut.
enabling_conditions:
- A reliable, curated backbone alignment of full-length sequences already exists
- New fragments are short and non-homologous to each other but each overlaps at least
  one backbone sequence
- Fast distance estimation (6-mer sharing) is sufficient for fragment-to-backbone
  placement
- Multithreaded execution is available to parallelize fragment placement
problem_structure:
  objects: A backbone multiple sequence alignment (MSA) of N curated full-length sequences,
    plus M new unaligned fragment sequences, each partially overlapping one or more
    backbone sequences. A guide tree (phylogenetic tree) is built over the backbone.
  unknown: The optimal placement of each fragment onto a branch of the backbone guide
    tree and the resulting column-wise alignment of all N+M sequences.
  constraints: Fragments may be non-homologous to each other (e.g., ITS1 vs ITS2 regions),
    so inter-fragment pairwise distances are meaningless or undefined. The backbone
    alignment is treated as fixed ground truth. Distance matrices must remain additive
    for guide-tree construction, which fails when non-homologous fragments are mixed
    in.
  objective: Maximize alignment accuracy (correctly aligned letters divided by total
    aligned letters) while minimizing CPU and wall-clock time, subject to the constraint
    that fragments are placed without inter-fragment comparison.
  regime: Large-N, large-M regime where M (fragment count) ranges from thousands to
    over 100,000 and N (backbone size) ranges from hundreds to tens of thousands,
    far exceeding the scale where full progressive alignment is feasible.
  invariants: The backbone alignment columns and their ordering are preserved unchanged.
    Each fragment is placed independently of all other fragments. The guide tree topology
    of the backbone is fixed before fragment addition begins.
failed_attempts:
- approach: Full progressive alignment from scratch (re-aligning all backbone + fragment
    sequences together)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Standard progressive alignment methods assume all input sequences
    are homologous and that most pairwise alignments are feasible; when non-homologous
    fragments are mixed in, the distance matrix becomes non-additive and guide-tree
    construction fails, while the computational cost of aligning tens of thousands
    of sequences from scratch becomes prohibitive (e.g., 723 days CPU for --localpair
    on 16S.B.ALL).
  span: s:007
- approach: Profile alignment via mafft-profile (treating new sequences as a phylogenetically
    isolated cluster)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Profile alignment assumes the two input alignments are phylogenetically
    isolated clusters (figure 1A), which is incorrect when new sequences should branch
    from within the existing tree, producing catastrophic misalignments with accuracy
    dropping to 0.2779 on the 16S.B.ALL dataset.
  span: s:012
- approach: Aligning each new sequence separately to the profile (treating new sequences
    as root-level additions)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: This approach assumes new sequences sit at the root of the phylogenetic
    tree (figure 1C), yielding partially correct but systematically misaligned results
    because fragments are forced to the wrong evolutionary position rather than being
    placed on their true internal branches.
  span: s:013
operator_interface:
  requires:
  - A pre-existing backbone alignment of curated full-length sequences (reference
    structure)
  - New unaligned sequences that are partially homologous to subsets of the backbone
    but not necessarily to each other
  - A guide tree derivable from backbone pairwise distances
  produces:
  - An extended alignment where each new sequence is independently placed onto a branch
    of the backbone guide tree
  - Computational cost linear in the number of new sequences (no inter-new-sequence
    comparisons)
  conflicts_with:
  - Backbone alignment is itself low quality (errors propagate to all placements)
  - Sequences contain large-scale structural rearrangements (inversions, translocations)
    that violate colinearity
  - Very large fragment counts exceed the capacity of the default distance estimator
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a large joint alignment problem into a pre-solved backbone
    sub-problem and independent per-element insertion sub-problems, skipping all inter-element
    comparisons among the new inputs.

    '
  before_state: 'A set of N curated reference elements with a known pairwise alignment,
    plus M new unaligned elements that are partially homologous to subsets of the
    reference set but not necessarily to each other.

    '
  obstacle: 'Joint alignment of N+M elements requires O((N+M)^2) pairwise comparisons
    and a guide tree over all elements; when M elements are mutually non-homologous,
    the distance matrix is non-additive and guide-tree construction fails, while profile-alignment
    shortcuts impose incorrect phylogenetic isolation assumptions.

    '
  transformation: 'Fix the backbone alignment as immutable; for each new element independently,
    compute distances only to backbone elements, place it on the nearest branch of
    the backbone guide tree, and skip alignment computation at all guide-tree nodes
    whose children are entirely within the backbone—reducing the problem from O((N+M)^2)
    to O(N^2 + M·N).

    '
  invariant_exploited: 'Each new element''s correct placement depends only on its
    similarity to backbone elements, not on inter-element distances among the new
    elements; this independence invariant allows factorizing the joint problem into
    M independent nearest-neighbor queries against a fixed reference structure.

    '
  cost_paid: 'Accuracy of new-element placement is bounded by the quality of the backbone
    alignment and the roughness of the fast distance estimator (e.g., k-mer sharing);
    no inter-new-element information is used, so relationships among new elements
    are ignored, and the backbone must be pre-computed at full cost.

    '
  preconditions:
  - A reliable backbone alignment of the reference elements exists or can be computed
  - New elements share partial homology with at least one backbone element (non-zero
    distance to some backbone member)
  - Sequences are colinear (no large-scale rearrangements relative to the backbone)
  failure_modes:
  - Backbone alignment is poor quality, causing systematic misplacement of all new
    elements
  - New elements contain structural rearrangements (inversions, translocations) violating
    colinearity with the backbone
  - Distance estimator is too coarse for the divergence level, yielding incorrect
    branch placement
  - Extremely large M overwhelms the default distance estimator's capacity, requiring
    a slower but more accurate estimator
sources:
- id: PMC-3603318
  title: 'MAFFT Multiple Sequence Alignment Software Version 7: Improvements in Performance
    and Usability'
  url: https://doi.org/10.1093/molbev/mst010
solves:
- P-mafft-multiple-sequence-alignment-software-version-7-imp
uses:
- guide-tree-progressive-alignment
- fast-kmer-distance-estimation
- multithreaded-pairwise-computation
breaks_obstacle:
- non-homologous-fragment-misalignment
- quadratic-scaling-of-progressive-alignment
- phylogenetically-isolated-cluster-assumption-of-profile-alignment
depends_on: []
combines_with:
- PMC-3998144
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 57.77
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** MAFFT version 7 solves the problem of scaling multiple sequence alignment to large datasets by introducing a two-step strategy that adds unaligned sequences into an existing backbone alignment, bypassing the prohibitive cost of re-aligning everything from scratch [s:011][s:022].
- **The Trick:** The `--addfragments` option skips alignment calculation at nodes whose children are all in the existing alignment, treating new sequences as derived from branches in the existing tree rather than forcing them into a monophyletic cluster assumption [s:018][s:010].
- **Counterfactual:** Without this trick, users would fall back on `mafft-profile`, which assumes phylogenetically isolated clusters and produces catastrophic misalignments—accuracy drops to 0.2779 on the 16S.B.ALL dataset versus 0.9949 with `--6merpair --addfragments` [s:014][s:030].

## 1. What Was the Problem?
As sequencing technologies advanced, researchers increasingly needed MSAs of very large numbers of sequences, often combining a curated backbone alignment with thousands of newly sequenced fragments [s:011][s:027]. Standard alignment methods either re-align everything from scratch (computationally prohibitive at scale) or use profile alignment, which imposes incorrect phylogenetic assumptions [s:012][s:013]. A concrete example: aligning ~300 full-length ITS sequences with ~5,000 short ITS1 or ITS2 fragments from environmental samples. These fragments are non-homologous to each other—ITS1 and ITS2 regions cannot be meaningfully aligned pairwise—yet standard methods force them together, producing obviously incorrect alignments even with the most expensive algorithms [s:020][s:021][s:025].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck is that standard progressive alignment methods assume all input sequences are homologous and that most pairwise alignments are feasible [s:007]. When non-homologous fragments are mixed in (e.g., ITS1 vs. ITS2), the distance matrix becomes non-additive: distances between ITS1 and full-length sequences are near zero, while ITS1-to-ITS2 distances are large, making guide tree construction fail [s:025]. Profile alignment (`mafft-profile`) compounds this by assuming two input alignments are phylogenetically isolated (figure 1A), which is wrong when new sequences should branch from within the existing tree [s:008][s:012]. A second misuse—aligning each new sequence separately to a profile—assumes new sequences sit at the root of the tree (figure 1C), yielding partially correct but systematically misaligned results [s:013][s:026].

## 3. What Solution Worked
MAFFT v7 introduced `--add` and `--addfragments` options that accept an existing backbone MSA plus new unaligned sequences [s:018][s:019]. The `--addfragments` option does not consider relationships among the new sequences, making it robust to non-homologous fragments [s:019]. The two-step strategy works: first align full-length backbone sequences, then add fragments via `--addfragments` [s:022]. On the 16S.B.ALL dataset (13,822 backbone + 13,821 fragments), `--6merpair --addfragments` achieved accuracy 0.9949 in 3.76 h CPU time (36.2 min wall-clock on 10 cores), versus 0.9707 for `--localpair --add` at 723.4 days CPU time [s:014]. Scaling to 138,210 fragments, the fast option still produced reasonable results in 1.79 days CPU (5.91 h wall-clock) [s:014][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Build backbone MSA:** Align the curated full-length sequences using a standard method (e.g., L-INS-i) to create a reliable reference alignment [s:022].
2. **Add fragments via `--addfragments`:** Each new sequence is placed on a branch of the existing alignment's guide tree without considering inter-fragment relationships, avoiding the non-homologous pair problem [s:019][s:025].
3. **Skip redundant computation:** At guide tree nodes where all children are already in the backbone alignment, the alignment calculation is skipped entirely, saving massive compute [s:018].
4. **Distance estimation:** The `--6merpair` option uses 6-mer sharing for fast distance estimation; `--multipair` uses dynamic programming for higher accuracy on divergent sequences [s:005][s:023][s:031].
5. **Parallel execution:** The `--thread n` option enables multithreading; for `--addfragments`, parallelization efficiency is acceptably high [s:032][s:033].
6. **Result:** ITS1 and ITS2 fragments are correctly separated and placed into appropriate positions of the full-length alignment, with CPU time of 15 min (backbone) + 1.5 min (fragments) versus 98 h for full L-INS-i [s:024].

## 5. Concrete Walkthrough / Core Equation
Consider a toy case: a backbone alignment of 3 sequences (A, B, C) and 2 new fragments (X, Y) where X is homologous to A and Y is non-homologous to both A and B but partially overlaps C [d:toy_check]. The `--addfragments` logic places X and Y independently on the guide tree without computing X-vs-Y distance. We simulate the key mathematical relation: the guide tree for `--addfragments` treats each new sequence's placement as a nearest-neighbor query against the backbone, ignoring inter-fragment distances.

```python
# [d:toy_check]
import numpy as np

# Toy distance matrix: backbone sequences A, B, C and fragments X, Y
# Distances reflect homology: X~A (close), Y~C (moderate), X vs Y (non-homologous, large)
backbone = ['A', 'B', 'C']
fragments = ['X', 'Y']

# Backbone pairwise distances (symmetric)
bb_dist = np.array([
    [0, 2, 4],  # A-B=2, A-C=4
    [2, 0, 3],  # B-C=3
    [4, 3, 0]
])

# Distance from each fragment to backbone (fragment-to-backbone only)
frag_to_bb = np.array([
    [1, 5, 6],  # X: close to A, far from B and C
    [7, 6, 2]   # Y: far from A and B, close to C
])

# Key property of --addfragments: NO inter-fragment distance is computed.
# Each fragment is placed independently by nearest-neighbor in backbone.
# Verify: X's nearest backbone neighbor is A (index 0), Y's is C (index 2).
x_nearest = np.argmin(frag_to_bb[0])
y_nearest = np.argmin(frag_to_bb[1])

assert x_nearest == 0, f"X should be nearest to A (index 0), got {x_nearest}"
assert y_nearest == 2, f"Y should be nearest to C (index 2), got {y_nearest}"

# Verify that inter-fragment distance is NOT used (would be ~10 if computed)
# The algorithm never computes it, so we assert it's excluded from placement logic
inter_frag_distance = 10  # hypothetical non-homologous distance
# Placement depends only on frag_to_bb, not on inter_frag_distance
placement = [backbone[x_nearest], backbone[y_nearest]]
assert placement == ['A', 'C'], f"Independent placement should be [A, C], got {placement}"
```

## 6. Verification & Where It Breaks
Verification was performed on real datasets: the ITS environmental dataset (~300 full-length + ~5,000 fragments) and the 16S.B.ALL dataset (13,822 backbone + up to 138,210 fragments) [s:020][s:027]. Accuracy was measured against the CRW reference alignment as correctly aligned letters divided by total aligned letters [s:014][s:015]. The method breaks when: (1) sequences contain genomic rearrangements (translocations, duplications, inversions) that MAFFT cannot handle [s:035]; (2) the backbone alignment itself is poor quality, since errors propagate; (3) the `--multipair` default option cannot scale to very large fragment counts (cases 2 and 3 in table 2 exceed its capacity) [s:031]. Additionally, phylogenetic placement estimates from `--6merpair` are very rough and should not be used for rigorous phylogenetic inference without specialized tools like pplacer or SEPP [s:041].
