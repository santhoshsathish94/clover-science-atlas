---
schema_version: '2.1'
id: ARXIV-1210.5826
kind: solved_problem
title: New Computational Upper Bounds for Ramsey Numbers R(3,k)
year: 2012
streams:
- mathematics
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: a4b519ebfdafc1ea2d9e3f62cc179d10d84016645b64ff3c748ec11b356f67ae
raw_observation:
  what_was_getting_in_the_way: For k ≥ 10 the number of candidate triangle-free graphs with independence
    number less than k explodes combinatorially, making exhaustive search infeasible with prior algorithms
    [s:011].
  what_changed: The authors implemented a "neighborhood gluing extension method" that recursively builds
    larger Ramsey graphs from smaller ones by adding vertices connected to independent sets, combined
    with degree sequence constraint solving [s:020].
  what_moved: 'Six new upper bounds on Ramsey numbers were proved: R(3,10) ≤ 42, R(3,11) ≤ 50, R(3,13)
    ≤ 68, R(3,14) ≤ 77, R(3,15) ≤ 87, and R(3,16) ≤ 98 [s:001].'
one_sentence_insight: By exhaustively computing minimum edge counts for triangle-free graphs without large
  independent sets, you can prove no such graph exists at critical sizes, forcing Ramsey numbers down.
the_trick: Precompute independence numbers of all induced subgraphs using a 2^n bitvector array, then
  recursively assign neighbors to independent sets with aggressive pruning when partial assignments cannot
  extend. Degree sequence constraint solving (combining vertex count, edge count, and deficiency bounds)
  proves lower bounds on minimum edge counts without full graph enumeration.
counterfactual: Without the extension algorithm's ability to prove non-existence of (3,10;42,189)-graphs,
  R(3,10) would remain bounded only by 43. The combinatorial explosion of candidate graphs would make
  all critical-size searches infeasible.
enabling_conditions:
- Bitvector array of size 2^n fits in memory for n up to 31, enabling fast independence number precomputation
- Degree sequence integer constraint systems allow proving lower bounds on e(3,k,n) without full enumeration
  for k ≥ 11
- Prior exact values of e(3,k,n) for k ≤ 9 serve as base cases for recursive extension
- Canonical labeling via nauty removes isomorphic duplicates, keeping the search space manageable
problem_structure:
  objects: Triangle-free graphs on n vertices, their independence numbers, degree sequences, and induced
    subgraphs. Ramsey colorings of complete graphs K_n as 2-colorings of edges.
  unknown: The minimum number of edges e(3,k,n) in a triangle-free graph on n vertices with independence
    number less than k, and whether e(3,k,n) = ∞ (no such graph exists) at critical n.
  constraints: 'Graphs must be triangle-free (no 3-clique). Independence number must be strictly less
    than k. Degree sequences must satisfy integer constraints: n = Σn_i, 2e = Σi·n_i, and deficiency bounds.
    Maximum degree Δ(G) ≤ k−1.'
  objective: Prove that e(3,k,n) = ∞ for specific critical (k,n) pairs, thereby establishing upper bounds
    R(3,k) ≤ n.
  regime: Finite combinatorial regime for k ≤ 16 and n near 13k/4, where exhaustive search is feasible
    but prior methods break down due to combinatorial explosion.
  invariants: Triangle-freeness is preserved under the neighborhood gluing extension. Independence numbers
    of all induced subgraphs are precomputed and invariant during recursion. Degree sequence constraints
    (vertex count, edge count, deficiency) are conserved across extensions.
failed_attempts:
- approach: Maximal triangle-free graph generation (enumerating all maximal triangle-free graphs)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Prior enumeration methods worked for k ≤ 8 but became infeasible for k ≥ 9 at the scales
    needed, as the number of maximal triangle-free graphs exploded beyond computational reach [s:017].
  span: s:017
- approach: McKay-Zhang reconstruction method (building larger graphs from smaller known graphs)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The reconstruction method failed at higher parameters; generating all (3,9;28,≤69)-graphs
    required processing 10,691,100 (3,8;23,≤52)-graphs as building blocks, making the approach computationally
    intractable [s:019].
  span: s:019
- approach: Brute-force exhaustive search over all candidate graphs
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The behavior of e(3,k,n) becomes hopelessly hard for n > 13k/4 − 1 because the combinatorial
    explosion of candidate graphs meant brute-force approaches could not handle the graph counts at critical
    sizes [s:011].
  span: s:011
operator_interface:
  requires:
  - A finite ground set with a hereditary forbidden-substructure property (if a sub-configuration is forbidden,
    every super-configuration is also forbidden)
  - A known exact solution at a smaller parameter scale to serve as the base case for recursive extension
  - A precomputable invariant (e.g., independence number of all induced sub-configurations) representable
    within available memory
  - A degree-sequence or counting constraint system that can be solved independently of full enumeration
    for higher parameters
  produces:
  - Exact minimum edge counts e(k, n) for all n up to a critical threshold, proving non-existence of forbidden-free
    configurations at that threshold
  - Tightened upper bounds on extremal quantities by demonstrating that no valid configuration exists
    at a specific size
  - A recursive extension tree whose root-to-leaf paths enumerate all minimal counterexamples up to isomorphism
  conflicts_with:
  - When the precomputed invariant table (2^n bitvector array) exceeds available memory, the method cannot
    proceed beyond that scale
  - When the number of base-case configurations to extend from exceeds feasible enumeration, the recursive
    extension itself becomes the bottleneck
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: recursive_extension_with_degree_sequence_pruning
  abstract_form: 'Recursively construct larger forbidden-free configurations from smaller verified ones
    by adding elements connected only to valid independent subsets, while pruning branches via precomputed
    sub-configuration invariants and integer degree-sequence constraint solving to prove non-existence
    at critical parameter sizes.

    '
  before_state: 'A finite combinatorial search space where the number of candidate configurations (triangle-free
    graphs with bounded independence number) grows combinatorially with the parameter, making exhaustive
    enumeration infeasible beyond small scales.

    '
  obstacle: 'The search space for valid configurations at critical parameter sizes explodes combinatorially—brute-force
    enumeration of all candidates is computationally infeasible, and prior reconstruction methods cannot
    scale to the sizes where bounds would improve.

    '
  transformation: '(1) Precompute independence numbers of all induced sub-configurations via a 2^n bitvector
    array. (2) Recursively extend each known valid configuration at scale m to all valid configurations
    at scale n by adding a new element whose neighbors are assigned to independent sets in ascending order,
    with dynamic pruning when partial assignments cannot extend. (3) Complement with integer degree-sequence
    constraint solving (sum constraints + deficiency bounds) to prove lower bounds on edge counts without
    full enumeration at higher parameters.

    '
  invariant_exploited: 'Hereditary property of the forbidden substructure: any super-configuration of
    a forbidden configuration is itself forbidden, so extending only via independent-set connections guarantees
    validity. Additionally, degree-sequence arithmetic constraints (vertex count, edge count, deficiency
    parity) provide necessary conditions that can be solved as integer programs independent of graph enumeration.

    '
  cost_paid: 'Exponential memory for the 2^n bitvector precomputation table (feasible only up to n ≈ 31);
    exponential time in the recursive extension tree whose branching factor equals the number of valid
    independent-set assignments; full enumeration still required at base-case scales, with the method
    only pushing the feasible frontier by one or two parameter levels at a time.

    '
  preconditions:
  - The forbidden substructure property is hereditary (closed under super-configuration)
  - Exact solutions at a smaller parameter scale are already known and enumerable
  - The precomputed invariant table fits within available memory (n ≤ ~31 for bitvector approach)
  - Degree-sequence or counting constraints can be formulated as solvable integer systems
  failure_modes:
  - When the parameter n exceeds the memory limit for the precomputation table, the method cannot proceed
  - When the number of base-case configurations to extend from is itself too large, the recursive extension
    becomes infeasible (the bottleneck merely shifts)
  - For parameters where degree-sequence analysis alone is insufficient (no contradiction found), full
    enumeration remains necessary and may still be infeasible
  - The method proves non-existence at specific sizes but cannot establish tight lower bounds without
    also constructing a valid configuration at size minus one
sources:
- id: ARXIV-1210.5826
  title: New Computational Upper Bounds for Ramsey Numbers R(3,k)
  url: https://arxiv.org/abs/1210.5826
solves:
- P-new-computational-upper-bounds-for-ramsey-numbers-r-3-k
uses:
- algebraic-canonicalization-for-exhaustive-enumeration
breaks_obstacle:
- combinatorial-explosion-in-exhaustive-enumeration
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c531b49b8661
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 58.23
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** For $k \geq 10$, the number of candidate triangle-free graphs with independence number less than $k$ explodes combinatorially, making exhaustive search infeasible with prior algorithms [s:011].
- **What Changed:** The authors implemented a "neighborhood gluing extension method" that recursively builds larger Ramsey graphs from smaller ones by adding vertices connected to independent sets, combined with degree sequence constraint solving [s:020].
- **What Moved:** Six new upper bounds on Ramsey numbers: $R(3,10)\leq 42$, $R(3,11)\leq 50$, $R(3,13)\leq 68$, $R(3,14)\leq 77$, $R(3,15)\leq 87$, and $R(3,16)\leq 98$ [s:001].
- **One-Sentence Insight:** By exhaustively computing minimum edge counts $e(3,k,n)$ for triangle-free graphs without large independent sets, you can prove no such graph exists at critical sizes, forcing Ramsey numbers down [s:013].
- **The Trick:** Precompute independence numbers of all induced subgraphs using bitvector operations, then recursively assign neighbors to independent sets with aggressive pruning when partial assignments cannot extend [s:027].
- **Counterfactual:** Without the extension algorithm's ability to prove non-existence of $(3,10;42,189)$-graphs, $R(3,10)$ would remain bounded only by 43 [s:042].

## 1. What Was the Problem?
Ramsey number $R(k,l)$ is the smallest $n$ such that any 2-coloring of $K_n$ edges contains a monochromatic $K_k$ in the first color or $K_l$ in the second [s:004]. Equivalently, $R(3,k)$ is the smallest $n$ where every graph on $n$ vertices either contains a triangle or has independence number at least $k$ [s:004]. The problem reduces to finding $e(3,k,n)$, the minimum edges in a triangle-free graph on $n$ vertices with independence number less than $k$ [s:006]. If $e(3,k,n) = \infty$ (no such graph exists), then $R(3,k) \leq n$ [s:013]. Kim proved in 1995 that $R(3,k) \sim \frac{k^2}{\log k}$ asymptotically, but exact values remained unknown for $k \geq 10$ [s:008]. The authors computed exact values of $e(3,k,n)$ for $k \leq 9$ and established new lower bounds for $10 \leq k \leq 15$, yielding six improved upper bounds on $R(3,k)$ [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The behavior of $e(3,k,n)$ is clear for $n \leq 13k/4 - 1$ but becomes "hopelessly hard" for larger $n$ [s:011]. Prior enumeration methods like generating maximal triangle-free graphs worked for $k \leq 8$ but became infeasible for $k \geq 9$ at the scales needed [s:017]. The McKay-Zhang reconstruction method also failed at higher parameters; for example, generating all $(3,9;28,\leq 69)$-graphs required processing 10,691,100 $(3,8;23,\leq 52)$-graphs as building blocks [s:019]. The combinatorial explosion meant that brute-force approaches could not handle the graph counts at the critical sizes where Ramsey bounds would improve [s:011]. Lesser's 2001 bounds were better for $k \geq 11$ and $n$ slightly exceeding $13k/4-1$, but the authors obtained significantly better bounds for larger $n$ [s:012].

## 3. What Solution Worked
The authors developed a neighborhood gluing extension algorithm that takes a $(3,k;m)$-graph $H$ as input and produces all $(3,k+1;n,e)$-graphs $G$ where some vertex $v$ in $G$ has $G_v \cong H$ [s:020]. The algorithm adds a vertex $v$ with neighbors $u_1, \ldots, u_d$ connected to independent sets of $G'$ in all possible ways, ensuring no triangles form [s:024]. Key optimizations include: precomputing independence numbers of all induced subgraphs using a $2^n$ bitvector array, dynamically updating forbidden vertices when degrees reach $k$, assigning neighbors to independent sets in ascending order to prune early, and bounding recursion when partial assignments cannot lead to valid outputs [s:027]. For degree sequence analysis, they solved integer constraint systems combining $n = \sum n_i$, $2e = \sum i \cdot n_i$, and deficiency bounds to prove lower bounds on $e(3,k,n)$ without full enumeration [s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Establish base cases:** Compute exact values of $e(3,k,n)$ for all $n$ with $k \leq 9$ and for $n \leq 33$ for $k=10$ using the extension algorithm [s:002].
2. **Prove uniqueness for $R(3,9)$:** Show that the known critical graph for $R(3,9)$ on 35 vertices is unique up to isomorphism by extending all $(3,8;26,76)$-graphs [s:041].
3. **Reduce $R(3,10)$ to regularity:** Prove that $R(3,10) = 43$ if and only if $e(3,10,42) = 189$, which requires every critical graph to be 9-regular [s:042].
4. **Disprove regular graph existence:** Use computations to show no 9-regular $(3,10;42,189)$-graph exists, forcing $R(3,10) \leq 42$ [s:002].
5. **Degree sequence analysis for $k \geq 11$:** Solve integer constraints using exact values of $e(3,9,n)$ and $e(3,10,n)$ to establish lower bounds on $e(3,k,n)$ for $k \geq 11$ without full graph enumeration [s:038].
6. **Apply pruning during extension:** When assigning neighbors to independent sets, check if $V(G') \setminus (S_1 \cup \cdots \cup S_i)$ induces an independent set of order $k+1-i$, which would create a forbidden independent set of order $k+1$ [s:026].
7. **Update degrees dynamically:** When vertex $w$ reaches degree $k$, mark it as forbidden and remove all independent sets containing $w$ from the eligible list [s:029].
8. **Order assignments ascending:** Assign neighbors to independent sets in ascending order of set size to eliminate many candidate sets early in the recursion [s:030].

## 5. Concrete Walkthrough / Core Equation
Consider computing $e(3,9,35)$. Any $(3,9;35)$-graph $G$ has maximum degree $\Delta(G) \leq 8$, so $e(G) \leq 140$ [s:040]. Since $R(3,8) = 28$, all vertices have degree 7 or 8 [s:040]. Let $n_7$ and $n_8$ be the counts of degree-7 and degree-8 vertices, with $n_7 + n_8 = 35$ [s:040]. The deficiency constraint gives $n_7 = 2s$ where $s \geq 0$ [s:040]. Solving the degree sequence constraints yields five solutions for $0 \leq s \leq 4$, showing $e(3,9,35) \geq 136$ [s:040]. If $n_7 > 0$, consider the subgraph $H$ induced by the $n_7$ degree-7 vertices [s:040]. Since $H$ is triangle-free on $2s$ vertices, its minimum degree $\delta(H) \leq s$ [s:040]. Pick a degree-7 vertex $v$ connected to at most $s$ other degree-7 vertices [s:040]. The sum of neighbor degrees $Z_G(v) \geq 7s + 8(7-s) = 56 - s$ [s:040]. This forces $e(G_v) \leq (140-s) - (56-s) = 84$ [s:040]. But $G_v$ is a $(3,8;27)$-graph, and $e(3,8,27) = 85$, creating a contradiction [s:040]. Therefore $n_7 = 0$, all vertices have degree 8, and $e(3,9,35) = 140$ [s:040].

```python
# [d:toy_check]
import numpy as np

# Verify degree sum constraint for (3,9;35) graphs
# All vertices have degree 7 or 8, n_7 + n_8 = 35
# Deficiency constraint: n_7 = 2s for s >= 0

# Test s = 0: all degree 8
n_7, n_8 = 0, 35
degree_sum = 7 * n_7 + 8 * n_8
edge_count = degree_sum // 2
assert degree_sum == 280, f"Degree sum should be 280, got {degree_sum}"
assert edge_count == 140, f"Edge count should be 140, got {edge_count}"

# Test s = 1: n_7 = 2, n_8 = 33
n_7, n_8 = 2, 33
degree_sum = 7 * n_7 + 8 * n_8
edge_count = degree_sum // 2
assert degree_sum == 278, f"Degree sum should be 278, got {degree_sum}"
assert edge_count == 139, f"Edge count should be 139, got {edge_count}"

# Verify contradiction: if n_7 > 0, then e(G_v) <= 84 but e(3,8,27) = 85
# For s = 1, Z_G(v) >= 56 - s = 55, so e(G_v) <= 139 - 55 = 84
s = 1
Z_lower_bound = 56 - s
e_Gv_upper = 139 - Z_lower_bound
assert e_Gv_upper == 84, f"e(G_v) upper bound should be 84, got {e_Gv_upper}"
assert e_Gv_upper < 85, "Contradiction: e(G_v) < e(3,8,27) = 85"
```

## 6. Verification & Where It Breaks
The authors verified correctness by cross-checking results from multiple algorithms: the maximal triangle-free graph generation method, the McKay-Zhang reconstruction method, and the neighborhood gluing extension method all agreed in cases where more than one was applicable [s:017]. They canonically labeled output graphs with nauty and removed isomorphic copies [s:033]. The independence number precomputation using Algorithm 1 was the most efficient approach they investigated, with the $2^n$ bitvector array fitting into memory up to $n = 31$ [s:027]. The method breaks down for larger $n$ where the bitvector array exceeds memory capacity [s:027]. For $k \geq 11$, the authors did not perform full enumeration but relied only on degree sequence analysis and results for $k \leq 10$ [s:038]. The approach could potentially yield more upper bounds for $17 \leq k \leq 21$, but the authors did not perform these computations [s:009]. The critical bottleneck remains the exponential growth in the number of candidate graphs as parameters increase, limiting the method to specific parameter ranges where exhaustive search is still feasible [s:011].
