---
schema_version: '2.1'
id: ARXIV-1906.09671
kind: solved_problem
title: Single-crossing Implementation
year: 2019
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: e0aabc0bed6b70052d3c2d1fc5e39994aa91e26f8c31d4e2550c5e642abcd9ee
one_sentence_insight: The multi-crossing graph of a fixed-order election encodes every obstacle to single-crossing
  and is realizable by a number of voters linear in the graph's size.
the_trick: Map each election to an undirected graph whose vertices are candidates and whose edges connect
  pairs that reverse their relative order at least twice across the voter list, then apply graph-theoretic
  machinery—permutation graphs, comparability graphs, tree decompositions—to characterize which graphs
  are implementable by few voters. This translation converts a fixed-order near-single-crossing question
  into a well-studied structural graph problem where powerful algorithmic tools already exist.
counterfactual: Without the multi-crossing graph encoding, detecting whether an election is nearly single-crossing
  with respect to a fixed voter order remains computationally hard, and no clean characterization of which
  structural obstacles are realizable by small electorates would exist.
enabling_conditions:
- Voter order is fixed by an externally observable parameter and cannot be rearranged
- Multi-crossing pairs (order flips at least twice) are the sole structural obstacle to single-crossing
- Graph-theoretic classes (permutation graphs, their intersections) are rich enough to capture 3-voter
  implementability
problem_structure:
  objects: Elections modeled as ordered profiles of strict preference rankings over a candidate set, with
    a fixed voter order imposed by an external parameter; undirected graphs whose vertices are candidates
    and edges are multi-crossing pairs.
  unknown: Which undirected graphs are n-implementable (realizable by an n-voter election), the minimum
    number of voters needed to realize a given graph, and polynomial-time algorithms for near-single-crossing
    detection under a fixed voter order.
  constraints: The voter order is externally fixed and cannot be permuted; only pairwise multi-crossing
    patterns (at least two sign changes in relative order) count as obstacles; the characterization must
    hold for all graphs on a given vertex set.
  objective: Characterize the family of n-implementable graphs, establish linear-voter upper bounds for
    arbitrary graphs, and identify complexity boundaries for near-single-crossing detection.
  regime: Finite combinatorial regime over arbitrary candidate and voter counts; structural graph theory
    applied to small fixed n (especially n = 3) with asymptotic linear bounds in graph size.
  invariants: The multi-crossing graph γ(E) is invariant to candidate relabeling; single-crossing corresponds
    exactly to an empty multi-crossing graph; permutation graphs are precisely the 3-implementable graphs
    realizable via a profile of the form (π₁, π₂, π₁).
failed_attempts:
- approach: Prior approaches that allowed reordering voters to achieve near-single-crossing without a
    fixed external parameter
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Previous work assumed no publicly observable parameter determined the voter ordering
    and considered reordering voters freely, which is a fundamentally different problem from the fixed-order
    setting; without a fixed voter order, the combinatorial structure of obstacles is opaque and no natural
    graph encoding of which candidate pairs are problematic exists.
  span: s:009
operator_interface:
  requires:
  - A fixed (non-reorderable) total order on the input sequence elements
  - A binary preference or ordering relation defined over pairs of items
  - The number of sequence positions (voters/observations) is known and fixed
  produces:
  - An undirected graph whose edges encode all pairwise structural violations of a monotonicity property
  - A realizability bound (minimum sequence length needed to produce a given violation graph)
  - A polynomial-time characterization of the violation graph class for small sequence lengths
  conflicts_with:
  - When the sequence order is freely reorderable, the fixed-order graph encoding loses its structural
    meaning
  - For sequence lengths >= 4, no clean graph-class characterization is known, so the operator's output
    graph cannot be checked for realizability in polynomial time
operator_card:
  operator_class: change_of_representation
  abstract_form: 'Map a fixed-order sequential structure to an undirected graph whose edges encode all
    pairwise violations of a monotonicity property, then apply graph-theoretic realizability theory to
    characterize which violation patterns are achievable by short sequences.

    '
  before_state: 'A collection of total orderings over a fixed set of items, indexed by a known external
    parameter (a fixed sequence order that cannot be permuted), where pairwise consistency of orderings
    is desired but may be violated.

    '
  obstacle: 'The fixed external ordering prevents rearranging the sequence to eliminate structural violations,
    and without a graph encoding the combinatorial structure of which pairs are problematic remains opaque—making
    it impossible to apply existing graph-algorithm machinery to characterize or bound the violations.

    '
  transformation: 'Construct an undirected graph by placing one vertex per item and connecting two vertices
    with an edge if and only if their relative order reverses at least twice (a multi-crossing) across
    the fixed sequence; then characterize the resulting graph class via known graph families (e.g., permutation
    graphs, their intersections) to determine realizability bounds and algorithmic tractability.

    '
  invariant_exploited: 'The number of sign changes in a pairwise boolean sequence (how many times relative
    order flips) is a purely combinatorial invariant of the pair that depends only on the fixed sequence
    order, enabling a clean bijection between pairwise flip patterns and graph edges; additionally, the
    McGarvey-style linear-voter construction guarantees that any graph is realizable by a sequence whose
    length scales linearly with graph size.

    '
  cost_paid: 'The characterization is complete only for sequence length 3 (intersection of two permutation
    graphs); for length >= 4 the structural theory is open. The graph encoding captures only pairwise
    violations and does not quantify the minimum number of item deletions or swaps needed to restore monotonicity,
    which remains computationally hard in general.

    '
  preconditions:
  - The sequence order is fixed by an external parameter and cannot be rearranged
  - Preferences over item pairs are complete and transitive at each position
  - The number of sequence positions is small enough (or the graph class is tractable enough) for the
    realizability characterization to apply
  failure_modes:
  - For sequence lengths >= 4, no clean characterization of the realizable graph class is known, so the
    operator cannot certify realizability
  - The graph encoding captures only pairwise multi-crossing obstacles and misses higher-order structural
    constraints that may prevent realization even when the pairwise graph is realizable
  - If the external ordering is not truly fixed (i.e., items can be reordered), the graph encoding loses
    its interpretive power and the realizability bounds become meaningless
  dimension_preserving: false
  bijective: false
sources:
- id: ARXIV-1906.09671
  title: Single-crossing Implementation
  url: https://arxiv.org/abs/1906.09671
solves:
- P-single-crossing-implementation
uses:
- multi-crossing-pair-detection
- graph-realizability-construction
- permutation-graph-intersection-characterization
breaks_obstacle:
- fixed-order-structural-obstacles-to-monotone-pairwise-consistency
depends_on: []
combines_with:
- W2107396783
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 59.03
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The multi-crossing graph of an election—whose edges mark candidate pairs that reverse their relative order more than once across the voter list—encodes every obstacle to single-crossing, and this graph can be realized by an election with a number of voters bounded by a linear function of the graph's size [s:007][s:020].
- **The Trick:** Map each election to an undirected graph whose vertices are candidates and whose edges are multi-crossing pairs, then use graph-theoretic machinery—permutation graphs, comparability graphs, tree decompositions—to characterize which graphs are implementable by few voters [s:007][s:034].
- **Counterfactual:** Without this mapping, detecting whether an election is nearly single-crossing with respect to a fixed voter order remains computationally hard, and no clean characterization of which structural obstacles are realizable by small electorates would exist [s:008][s:009].

## 1. What Was the Problem?
Single-crossing elections—where every pair of candidates changes relative order at most once as we sweep through the voter list—have many attractive properties: their majority relation is transitive and they admit efficient algorithms for problems that are NP-hard in general [s:002][s:014]. Real-world elections are expected to be "essentially single-crossing" when voters are ordered along a publicly observable parameter, such as political spectrum or income level [s:004]. However, the single-crossing property is very fragile: even a small number of "deviant" voters can destroy it entirely [s:005]. The key challenge is therefore to determine whether a given election is *close* to single-crossing—i.e., can be made single-crossing by deleting a few voters or candidates, or swapping a few pairs—because this tells us whether the observable parameter used to order voters is genuinely relevant for understanding preferences [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous work on identifying nearly single-crossing elections assumed that there was no publicly observable parameter determining the voter ordering; those approaches considered reordering voters so the resulting election could be made single-crossing by applying a small number of modifications [s:009]. This is a fundamentally different problem from the one addressed here, where the voter order is fixed by an external parameter and cannot be rearranged [s:015]. Without a fixed voter order, the combinatorial structure of obstacles is opaque: there is no natural graph encoding of which candidate pairs are problematic. The bottleneck was the absence of a clean encoding that translates the fixed-order near-single-crossing question into a well-studied graph-theoretic problem where powerful algorithmic and structural tools already exist [s:007].

## 3. What Solution Worked
The authors introduce a mapping from elections to undirected graphs: given an election $E = (C, V)$, build a graph $\gamma(E)$ whose vertices are the candidates and whose edges connect pairs $\{a, b\}$ that form a multi-crossing pair—meaning $a \succ_i b$, $b \succ_j a$, and $a \succ_k b$ for some $i < j < k$ [s:019][s:020]. An election $E$ *implements* a graph $G$ if $\gamma(E) = G$, and $G$ is *$n$-implementable* if some $n$-voter election realizes it [s:020]. The main results are: (1) every undirected graph is implementable by an election with a number of voters linear in the graph size (an analogue of the McGarvey theorem) [s:007][s:010]; (2) for any constant $n$, some graphs are not $n$-implementable [s:007]; and (3) for $n = 3$, 3-implementable graphs are exactly those that can be expressed as the intersection of two permutation graphs [s:040]. This characterization yields polynomial-time algorithms for several graph families and establishes complexity boundaries for near-single-crossing detection [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define multi-crossing pairs.** A pair $\{a, b\}$ is multi-crossing in election $E = (C, V)$ if there exist voters $i < j < k$ with $a \succ_i b$, $b \succ_j a$, and $a \succ_k b$—the relative order of $a$ and $b$ flips at least twice [s:019].
2. **Build the multi-crossing graph.** Construct $\gamma(E)$ with vertex set $C$ and an edge $\{a,b\}$ whenever $\{a,b\}$ is a multi-crossing pair; this graph encodes all obstacles to single-crossing [s:020].
3. **Establish the linear-voter bound.** Show that any undirected graph on $|C|$ vertices can be implemented by an election with $O(|C|)$ voters, analogous to the McGarvey theorem for majority graphs [s:007][s:010].
4. **Characterize 3-implementable graphs via permutation graphs.** A graph is a permutation graph if there exist two permutations $\pi_1, \pi_2$ such that $\{a,b\}$ is an edge iff $a$ precedes $b$ in exactly one of the two permutations [s:035]. Every permutation graph is 3-implementable via the profile $(\pi_1, \pi_2, \pi_1)$ [s:037].
5. **Prove the intersection characterization.** A graph $G$ is 3-implementable if and only if $G = G_1 \cap G_2$ for two permutation graphs $G_1, G_2$ on the same vertex set [s:040]. The forward direction constructs a 3-voter profile $(v_1, v_2, v_4)$ from the witnessing permutations; the reverse extracts two permutation graphs from any 3-voter profile via $(v_1, v_2, v_1)$ and $(v_2, v_3, v_2)$ [s:041][s:042].
6. **Apply to algorithmic consequences.** The mapping enables polynomial-time algorithms for 3-voter elections and establishes hardness results for general elections, clarifying the complexity landscape of near-single-crossing detection [s:008].

## 5. Concrete Walkthrough / Core Equation
Consider a 3-voter election over candidates $\{a, b, c, d\}$ with the following rankings [d:toy_check]:

- Voter 1: $a \succ b \succ c \succ d$
- Voter 2: $b \succ a \succ d \succ c$
- Voter 3: $a \succ b \succ c \succ d$

Pair $\{a, b\}$: Voter 1 ranks $a \succ b$, Voter 2 ranks $b \succ a$, Voter 3 ranks $a \succ b$. The order flips once (between voters 1 and 2) then flips back (between voters 2 and 3), so $\{a, b\}$ is a multi-crossing pair. Pair $\{c, d\}$: Voter 1 ranks $c \succ d$, Voter 2 ranks $d \succ c$, Voter 3 ranks $c \succ d$—also multi-crossing. Pair $\{a, c\}$: Voter 1 ranks $a \succ c$, Voter 2 ranks $a \succ c$, Voter 3 ranks $a \succ c$—never flips, so not multi-crossing. Similarly $\{a, d\}$, $\{b, c\}$, $\{b, d\}$ never flip. The multi-crossing graph has edges $\{a,b\}$ and $\{c,d\}$—a path of length 2 (two disjoint edges), which is a permutation graph and hence 3-implementable [s:037][s:040].

```python
# [d:toy_check]
import numpy as np

# 3-voter election over candidates {a, b, c, d} indexed 0,1,2,3
# Voter 1: a > b > c > d
# Voter 2: b > a > d > c
# Voter 3: a > b > c > d
profile = [
    [0, 1, 2, 3],  # voter 1
    [1, 0, 3, 2],  # voter 2
    [0, 1, 2, 3],  # voter 3
]

n_cands = 4
# Build multi-crossing graph
multi_crossing = set()
for a in range(n_cands):
    for b in range(a + 1, n_cands):
        # Get relative order of a vs b for each voter
        # rank[voter][cand] = position of cand in voter's ranking
        ranks = []
        for v in profile:
            pos_a = v.index(a)
            pos_b = v.index(b)
            ranks.append(pos_a < pos_b)  # True if a preferred over b

        # Check for multi-crossing: a>b, b>a, a>b pattern (or reverse)
        # i.e., the boolean sequence has at least 2 sign changes
        changes = sum(1 for i in range(len(ranks) - 1) if ranks[i] != ranks[i + 1])
        if changes >= 2:
            multi_crossing.add((a, b))

# Expected multi-crossing pairs: (0,1) = {a,b} and (2,3) = {c,d}
assert multi_crossing == {(0, 1), (2, 3)}, f"Got {multi_crossing}"

# Verify this is a permutation graph: edge iff a,b cross in exactly one of pi1,pi2
# pi1 = voter1 ranking, pi2 = voter2 ranking
# Edge (0,1): 0 before 1 in pi1, 1 before 0 in pi2 -> crosses in exactly one -> edge
# Edge (2,3): 2 before 3 in pi1, 3 before 2 in pi2 -> crosses in exactly one -> edge
# Edge (0,2): 0 before 2 in both -> no cross -> no edge
perm_graph_edges = set()
for a in range(n_cands):
    for b in range(a + 1, n_cands):
        in_pi1 = profile[0].index(a) < profile[0].index(b)
        in_pi2 = profile[1].index(a) < profile[1].index(b)
        if in_pi1 != in_pi2:
            perm_graph_edges.add((a, b))

assert perm_graph_edges == multi_crossing, "Not a permutation graph!"
print("All checks passed: multi-crossing graph is a permutation graph.")
```

## 6. Verification & Where It Breaks
The characterization is tight for $n = 3$: a graph is 3-implementable if and only if it is the intersection of two permutation graphs [s:040]. This immediately implies that odd-length cycles of length $\geq 5$ are *not* 3-implementable, because such cycles are not permutation graphs [s:028][s:038]. The construction for paths and even-length cycles uses a specific swap-based profile that can be computed in polynomial time [s:026], and the tree construction is recursive, building from leaves to root [s:030][s:033]. However, the approach breaks down in two key ways. First, for $n \geq 4$ voters, no clean characterization analogous to the permutation-graph intersection is known—the structural theory becomes substantially harder [s:007]. Second, the mapping only captures *pairwise* multi-crossing obstacles; it does not directly quantify how many candidate deletions or swaps are needed to make an election single-crossing, which remains computationally hard in general [s:008]. The framework also assumes the voter order is fixed by an external parameter and cannot be rearranged, which is the right model for many applications but differs from prior work that allowed reordering [s:009][s:015].
