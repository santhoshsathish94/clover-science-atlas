---
schema_version: '2.1'
id: ARXIV-2107.04460
kind: solved_problem
title: New bounds for Ramsey numbers $R(K_k-e,K_l-e)$
year: 2021
streams:
- mathematics
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: ac1f7ea8bedf9d9f1d1ea025e63f32792495ec07f860f4a1f34560eea38f9ab5
raw_observation:
  what_was_getting_in_the_way: Prior heuristic searches (simulated annealing, tabu search) found Ramsey
    graphs with no apparent structure, making them impossible to generalize to larger parameters, and
    the upper bound on R(J_5,J_6) stood at 38 with no path to tighten it without exhaustive computation
    [s:007][s:008].
  what_changed: The authors designed exhaustive backtracking algorithms that enumerate all circulant and
    block-circulant Ramsey graphs, exploiting the algebraic structure of circulant adjacency matrices
    (bitwise operations, canonical edge representatives, Lyndon-word rotation fixes) to prune the search
    space massively [s:022][s:028][s:032].
  what_moved: 'Two Ramsey numbers were pinned exactly: R(J_5,J_6)=37 (upper bound improved from 38 via
    a gluing + edge-counting argument, lower bound from block-circulant enumeration) and R(J_5,J_7)=65
    (lower bound improved from 40 via a strongly-regular graph VO_6^-(2), upper bound confirmed) [s:009][s:041].'
one_sentence_insight: Structured graph families (circulant, block-circulant) can be enumerated exhaustively
  via algebraic canonicalization, turning an intractable search into a finite computation that finds graphs
  heuristic methods missed.
the_trick: Impose a canonical ordering on block-circulant adjacency matrices using Lyndon words, diagonal
  sorting, and coprime multiplication, so that every isomorphism class is generated exactly once without
  post-hoc isomorphism testing. This reduces the combinatorially explosive search over all graphs on n
  vertices to a tractable enumeration over a highly structured family where each candidate is checked
  against forbidden subgraphs during backtracking, pruning entire branches before they are fully explored.
counterfactual: Without the gluing + deficiency argument, R(J_5,J_6) would have remained bounded in [31,38];
  without exhaustive block-circulant enumeration, the lower bound of 65 for R(J_5,J_7) would likely have
  stayed at 40.
enabling_conditions:
- Circulant and block-circulant adjacency matrices admit algebraic canonicalization (Lyndon words, coprime
  multiplication, diagonal sorting) that eliminates isomorphism duplicates by construction rather than
  by post-hoc testing.
- Goodman's monochromatic triangle count provides an integer-valued invariant that can be used as a divisibility
  obstruction to rule out entire degree-sequence classes without enumerating individual graphs.
- The gluing framework decomposes a Ramsey graph on n vertices into neighbourhood subgraphs on smaller
  vertex sets, reducing the enumeration problem to precomputed lists of smaller Ramsey graphs.
problem_structure:
  objects: Finite simple graphs on n vertices, specifically 2-edge-colourings of complete graphs K_n,
    and structured subfamilies (circulant graphs, block-circulant graphs, strongly-regular graphs) defined
    by algebraic symmetry of their adjacency matrices.
  unknown: Exact values of Ramsey numbers R(J_5,J_6) and R(J_5,J_7), i.e., the smallest n such that every
    2-colouring of K_n contains a blue J_5 or a red J_6 (resp. J_7).
  constraints: Every vertex neighbourhood in colour 1 must be a (J_4,J_6;n_1)-graph and in colour 2 a
    (J_5,J_5;n_2)-graph with n_1+n_2=n-1; Goodman's formula forces monochromatic triangle counts to be
    integers; circulant/block-circulant structure imposes rotational symmetry on adjacency matrices.
  objective: Pin exact Ramsey numbers by simultaneously establishing matching upper and lower bounds —
    a construction proving a lower bound and a proof eliminating all larger graphs for the upper bound.
  regime: Small finite graph regime (n ≤ 65 vertices) where exhaustive enumeration is feasible within
    structured families but intractable over all graphs; the problem lives at the boundary where heuristic
    search fails and full enumeration is only possible with algebraic pruning.
  invariants: Goodman's monochromatic triangle count (integer-valued function of degree sequences); deficiency
    sum over all vertices (must be non-negative); number of edges in each colour-class neighbourhood (determined
    by vertex degree in each colour).
failed_attempts:
- approach: Heuristic search via simulated annealing and tabu search
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Heuristic searches found Ramsey graphs with no apparent algebraic structure, making them
    impossible to generalize or systematically extend to larger parameters, and they could not improve
    lower bounds for R(H_1,H_2) on 64 or fewer vertices using circulant graphs alone [s:007][s:025].
  span: s:007
- approach: Gluing method requiring complete enumeration of smaller Ramsey graphs
  operator_class: prior_exhaustive
  failure_class: combinatorial_blowup
  why_it_failed: The gluing approach for R(J_5,J_6) needed complete lists of (J_5,J_5;n)-graphs for n=19,20,21,
    but these sets had not been fully computed, and exhaustive enumeration without algebraic structure
    to prune is combinatorially explosive [s:013][s:015].
  span: s:013
- approach: Circulant graph enumeration alone
  operator_class: prior_structural
  failure_class: expressiveness_bottleneck
  why_it_failed: Circulant graphs alone were too restrictive — no lower bounds for R(H_1,H_2) with H_i
    in {K_n, J_n, C_n, W_n, K_{n,m}} on 64 or fewer vertices could be improved using circulant graphs,
    requiring the broader block-circulant family [s:025].
  span: s:025
operator_interface:
  requires:
  - A search space admitting a non-trivial algebraic symmetry group (e.g., cyclic rotation, coprime multiplication)
    that partitions isomorphism classes into manageable orbits
  - A counting or integrality invariant computable from local structural parameters (degree sequences,
    edge counts) that can yield a global contradiction
  produces:
  - A complete enumeration of all isomorphism classes within the structured family, with each class represented
    exactly once
  - A proven upper or lower bound on a combinatorial extremal parameter, either by exhaustive search within
    the family or by arithmetic impossibility
  conflicts_with:
  - When the extremal object lies outside the chosen algebraic family (e.g., non-circulant structure required),
    exhaustive enumeration within the family is insufficient
  - When the search space is too large even after canonical pruning (e.g., too many blocks or vertices),
    the enumeration becomes computationally infeasible
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: algebraic_canonicalization_for_exhaustive_enumeration
  abstract_form: 'Impose a canonical ordering on structured combinatorial objects via algebraic symmetry
    (rotation, coprime scaling, block sorting) so that exhaustive enumeration visits each isomorphism
    class exactly once, converting an intractable unstructured search into a finite computation; complement
    with an arithmetic-integrality contradiction to prove impossibility of certain parameter values.

    '
  before_state: 'A combinatorial search space of candidate objects (e.g., graphs on n vertices) with no
    exploitable structure, where heuristic methods find ad-hoc solutions that cannot be generalized, and
    exhaustive search is combinatorially explosive.

    '
  obstacle: 'The search space is too large for brute-force enumeration, and heuristic searches (simulated
    annealing, tabu search) produce unstructured solutions with no algebraic pattern to extend to larger
    parameters; alternatively, a hypothetical extremal object may exist at a given parameter but be ruled
    out only by a global counting argument invisible to local search.

    '
  transformation: '(1) Restrict the search to a family closed under a non-trivial algebraic symmetry group
    (e.g., circulant/block-circulant graphs under cyclic rotation and coprime multiplication). (2) Define
    a canonical representative for each isomorphism class using Lyndon-word rotation fixes, sorted diagonal
    blocks, and coprime-multiplication equivalence, so that backtracking enumeration generates each class
    exactly once without post-hoc isomorphism testing. (3) Separately, for upper-bound proofs, apply a
    local-to-global counting argument (e.g., degree-constrained edge counts forcing a monochromatic-triangle
    count that is non-integral) to derive a contradiction ruling out a candidate parameter.

    '
  invariant_exploited: 'The algebraic symmetry group of the structured family partitions the full search
    space into orbits of manageable size; within each orbit, a canonical form (Lyndon words, sorted blocks,
    coprime equivalence) selects a unique representative, eliminating redundant isomorphism testing. For
    the upper-bound argument, the integrality of global counts (e.g., number of monochromatic triangles)
    is the invariant: a locally forced configuration that violates integrality is globally impossible.

    '
  cost_paid: 'The enumeration is exhaustive only within the chosen algebraic family; if the extremal object
    lies outside that family, the method misses it. The canonical-ordering machinery (Lyndon words, coprime
    multiplication, block sorting) adds implementation complexity. The arithmetic-integrality argument
    requires complete enumeration of smaller sub-objects (e.g., all (J_4,J_6;n)-graphs) to verify the
    deficiency bound, which is itself computationally expensive for larger parameters.

    '
  preconditions:
  - The search space admits a non-trivial algebraic symmetry group that partitions isomorphism classes
    into finite, enumerable orbits
  - A canonical representative can be computed in polynomial time per orbit (e.g., via Lyndon-word rotation
    or coprime-multiplication equivalence)
  - For the upper-bound argument, a local-to-global counting invariant exists that is computable from
    degree sequences and yields an integrality or parity contradiction
  failure_modes:
  - The extremal object lies outside the chosen algebraic family (e.g., strongly-regular but non-circulant),
    so exhaustive enumeration within the family is insufficient
  - The number of orbits or the orbit size grows too rapidly for exhaustive backtracking even after canonical
    pruning
  - The arithmetic-integrality argument requires complete lists of smaller sub-objects that have not been
    fully enumerated, leaving a gap in the upper-bound proof
  - The canonical ordering is not efficiently computable for the given symmetry group, negating the pruning
    benefit
sources:
- id: ARXIV-2107.04460
  title: New bounds for Ramsey numbers $R(K_k-e,K_l-e)$
  url: https://arxiv.org/abs/2107.04460
solves:
- P-new-bounds-for-ramsey-numbers-r-k-k-e-k-l-e
uses:
- algebraic-canonicalization-for-exhaustive-enumeration
- arithmetic-integrality-contradiction
breaks_obstacle:
- unstructured-heuristic-search-no-generalization
- combinatorial-explosion-in-exhaustive-enumeration
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 55943dac58ba
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 60.51
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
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
- **What Was Getting In The Way:** Prior lower-bound searches used heuristic methods such as simulated annealing or tabu search, which can find unstructured Ramsey graphs but often fail to generalize to larger cases [s:007].
- **What Changed:** The authors replaced unstructured search with exhaustive algorithms for circulant and block-circulant Ramsey graphs, using backtracking and structural pruning to enumerate candidates systematically [s:022][s:028].
- **What Moved:** The paper proves $R(J_5,J_6)=37$ and $R(J_5,J_7)=65$, and also reports new lower bounds such as $49\leqslant R(K_{3},J_{12})$ and $52\leqslant R(K_{4},J_{8})$ [s:002].
- **One-Sentence Insight:** Exhaustive enumeration inside structured graph families can produce exact Ramsey bounds where heuristic searches leave gaps [s:007][s:027].
- **The Trick:** The upper bound uses gluing plus a monochromatic-triangle count, while the lower bounds use circulant and block-circulant graphs with canonical restrictions that avoid repeated isomorphic copies [s:016][s:019][s:035].
- **Counterfactual:** Without the gluing argument, the upper bound on $R(J_5,J_6)$ would not drop from 38 to 37; without exhaustive block-circulant search, the new lower-bound constructions would not be found systematically [s:008][s:009][s:027].

## 1. What Was the Problem?
The problem is to determine exact two-colour Ramsey numbers for graphs of the form $J_k=K_k-e$, where $J_k$ is a complete graph with one edge removed [s:003][s:004]. A Ramsey number $R(H_1,H_2)$ is the smallest integer such that every two-colouring of the edges of a complete graph contains $H_1$ in one colour or $H_2$ in the other [s:004]. Exact Ramsey values are hard to obtain because a lower bound needs an explicit Ramsey graph, while an upper bound needs a proof that no larger graph can avoid the forbidden monochromatic subgraphs [s:004][s:005]. The paper focuses on several values involving $J_k$, including $R(J_5,J_6)$ and $R(J_5,J_7)$, where previous bounds were not tight [s:009]. It also reports exact values and lower bounds involving wheel graphs and complete bipartite graphs, including $R(W_7,W_4)=21$, $R(W_7,W_7)=19$, $R(K_{3,4},K_{3,4})=25$, and $R(K_{3,5},K_{3,5})=33$ [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was not lack of interest in Ramsey numbers; it was the mismatch between constructive lower bounds and exhaustive upper-bound proofs [s:005][s:007]. Heuristic searches can find graphs with no apparent structure, but the paper states that such methods often fail to generalize to larger cases [s:007]. Circulant graphs are highly structured, but the authors found that none of the listed lower bounds for Ramsey numbers of the form $R(H_1,H_2)$ with $H_i\in\{K_n,J_n,C_n,W_n,K_{n,m}\}$ could be improved using circulant Ramsey graphs on 64 or fewer vertices [s:025]. For upper bounds, gluing requires considering neighbourhood Ramsey graphs and showing that the remaining edges between neighbourhoods cannot be coloured without creating a forbidden copy [s:012][s:015]. The real obstruction was therefore search structure: unstructured searches missed useful graphs, while unrestricted exhaustive search was too large without algebraic pruning [s:027][s:028].

## 3. What Solution Worked
The solution combined two methods. For upper bounds, the authors used a gluing strategy: in a hypothetical $(J_5,J_6;37)$-graph, each vertex splits into a colour-1 neighbourhood and a colour-2 neighbourhood, and the edges between those neighbourhoods must be coloured without creating a forbidden copy [s:012][s:015]. They then used monochromatic-triangle counting and a deficiency function to rule out all possible degree patterns except the one leading to a non-integer triangle count [s:016][s:017][s:018][s:019]. For lower bounds, the authors designed exhaustive algorithms for circulant and block-circulant Ramsey graphs, where the adjacency matrix has rotational structure that can be exploited during search [s:021][s:022][s:026]. The block-circulant algorithm prunes partial graphs when a forbidden subgraph appears and uses canonical ordering rules to avoid generating many isomorphic copies [s:028][s:030][s:032][s:034]. This produced new Ramsey graphs, including a strongly-regular graph $VO_6^{-}(2)$ that improved the lower bound for $R(J_5,J_7)$ [s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The authors define $J_k=K_k-e$ and study two-coloured complete graphs that contain no blue copy of $H_1$ and no red copy of $H_2$ [s:003][s:004].
2. For the upper bound on $R(J_5,J_6)$, they consider a hypothetical $(J_5,J_6;37)$-graph and split each vertex into $N_G^1(v)$ and $N_G^2(v)$ [s:011][s:012].
3. The neighbourhoods must be Ramsey graphs of smaller parameters, so $N_G^1(v)$ is a $(J_4,J_6;n_1)$-graph and $N_G^2(v)$ is a $(J_5,J_5;n_2)$-graph [s:012][s:015].
4. The authors use Goodman-style monochromatic-triangle counting: each colour-$i$ edge in a vertex neighbourhood extends to a monochromatic triangle with that vertex, and summing over vertices counts each triangle three times [s:016][s:017].
5. The deficiency function measures how far a vertex neighbourhood is from the extremal edge count, and the sum of all vertex deficiencies must be nonnegative for a valid Ramsey graph [s:017].
6. The authors show that the only possible degree pattern for a $(J_5,J_6;37)$-graph forces every vertex to have 16 neighbours in colour 1 and every colour-1 neighbourhood to contain exactly 50 colour-1 edges [s:018][s:019].
7. That forced pattern gives a monochromatic-triangle count of $\frac{37\cdot 50}{3}$, which is not an integer, so the hypothetical graph cannot exist [s:019].
8. The classical inequality then gives $R(J_5,J_7)\leqslant R(J_4,J_7)+R(J_5,J_6)\leqslant 28+37=65$ [s:019].
9. For lower bounds, the authors enumerate circulant graphs by exploiting the fact that each row of the adjacency matrix is a rotation of the previous row [s:021][s:022].
10. They extend the search to block-circulant graphs, whose adjacency matrices are composed of equally sized circulant matrices [s:025][s:026].
11. The block-circulant search uses backtracking over generating sets and prunes whenever a forbidden subgraph appears [s:028].
12. Canonical rules using diagonal ordering, Lyndon words, and coprime multiplication reduce repeated isomorphic graphs during generation [s:030][s:032][s:034][s:035].
13. The combined upper-bound and lower-bound arguments prove $R(J_5,J_6)=37$ and $R(J_5,J_7)=65$ [s:009][s:041].

## 5. Concrete Walkthrough / Core Equation
The toy check below uses the exact arithmetic contradiction from the upper-bound proof, not a new Ramsey construction [d:toy_check]. The paper’s argument says that if a $(J_5,J_6;37)$-graph existed under the forced degree pattern, each vertex would have 16 neighbours in colour 1, and each colour-1 neighbourhood would contain exactly 50 colour-1 edges [s:018][s:019]. Since each such edge creates a monochromatic triangle with the vertex, summing over all vertices counts each triangle three times [s:017]. The paper then states that the graph would have exactly $\frac{37\cdot 50}{3}$ monochromatic triangles of colour 1, which is not an integer [s:019]. The Python block verifies only that exact divisibility obstruction [d:toy_check].
```python
# [d:toy_check]
n = 37
edges_in_forced_colour_1_neighbourhood = 50

# The paper's forced triangle count is (37 * 50) / 3.
numerator = n * edges_in_forced_colour_1_neighbourhood

# The numerator is the quantity that must be divisible by 3.
assert numerator == 1850
assert numerator % 3 == 2
assert numerator % 3 != 0
```
This is the same non-integer obstruction stated in the proof: the forced count cannot be an integer, so the hypothetical graph cannot exist [s:019][d:toy_check].

## 6. Verification & Where It Breaks
The authors computationally verified the Ramsey graphs establishing the new lower bounds using two independent programs, and they also made the Ramsey graphs and source code available through their GitHub repository and the House of Graphs [s:042]. The upper-bound proof depends on the neighbourhood Ramsey-graph lists and the gluing analysis for $(J_4,J_6;n_1)$ and $(J_5,J_5;n_2)$ graphs [s:013][s:015]. The authors independently verified the $(J_4,J_6)$ graph set with a plugin for `geng`, and they generated the relevant $(J_5,J_5;n)$ graphs for orders 19 through 21 [s:014]. The lower-bound method is exhaustive only inside the searched structured families, especially circulant and block-circulant graphs, so it cannot prove a global Ramsey lower bound outside those families [s:025][s:028]. The paper also notes that circulant graphs alone were too restrictive to improve the challenging small Ramsey-number bounds, which is why block-circulant graphs were needed [s:025].
