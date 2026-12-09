---
schema_version: '2.1'
id: ARXIV-1101.6038
kind: solved_problem
title: A polynomial 3-colorability algorithm with automatic generation of NO 3-colorability (i.e. Co-NP)
  short proofs
year: 2011
streams:
- computer-science
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 2c46d653517b73524faaeadc506af36751c94e9cec9a1b8a98a8fa0cb0082de8
one_sentence_insight: A polynomial-time algorithm decides NO-3-colorability for planar graphs by growing
  forced subgraphs from triangles until a contradiction yields a short Co-NP proof.
the_trick: 'Start from any triangle in the planar graph, assign its three vertices to three independent
  sets, then iteratively apply two forcing rules: ρ₁ forces a third triangle vertex into a set when two
  of its siblings are already placed, and ρ₂ forces a remaining vertex into the unique available set or
  declares contradiction if it touches all three. This local propagation either completes a full coloring,
  finds a valid YES, or hits a vertex that cannot be placed—producing a short, depurated proof of impossibility.'
counterfactual: Without forced propagation, the algorithm would have no mechanism to derive contradictions
  from local structure, making it unable to generate short Co-NP certificates. Without proof depuration,
  the certificate would contain unnecessary intermediate statements, reducing clarity and increasing proof
  size beyond the linear bound.
enabling_conditions:
- The input graph is planar, connected, simple, and finite with no loops or parallel edges.
- Every triangle in the graph can serve as a seed for independent-set propagation via rules ρ₁ and ρ₂.
- The proof depuration step uses a hashtable to recursively recover only necessary vertices and their
  proof lines.
problem_structure:
  objects: Finite simple connected planar graphs G = (V, E), triangles T ⊆ V, and three independent sets
    A, B, C partitioning vertices into color classes.
  unknown: Whether a proper 3-coloring exists (partition of V into three independent sets), and if not,
    a short formal proof of impossibility.
  constraints: Adjacent vertices must never share an independent set; the graph is planar with no loops
    or parallel edges; each triangle forces three distinct initial assignments.
  objective: Decide 3-colorability in polynomial time, guaranteeing that every NO answer comes with a
    short verifiable Co-NP certificate.
  regime: Polynomial-time regime on planar graphs with O(n⁷) total complexity; proof size is linear in
    the number of forced vertices.
  invariants: Each independent set A, B, C remains internally non-adjacent throughout propagation; every
    proof line either inserts one vertex into a set or terminates with a contradiction.
failed_attempts:
- approach: General exact decision procedure for 3-colorability on arbitrary graphs
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: 3-colorability is NP-complete for general graphs, so no exact decision procedure can
    run in polynomial time unless major complexity assumptions collapse, making exhaustive or search-based
    methods intractable at scale.
  span: s:004
- approach: Standard NP-problem algorithms that do not produce human-readable negative certificates
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Common algorithms for NP problems do not automatically generate short human-readable
    negative certificates, leaving the complementary Co-NP problem without an observable proof artifact
    that can be independently verified.
  span: s:012
- approach: Attempting to find a complete 3-coloring as the primary computational goal
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Searching for a complete coloring across all vertices requires exponential effort in
    the worst case; the bottleneck shifts from finding a full coloring to forcing enough local contradictions
    to prove impossibility without completing the search.
  span: s:016
operator_interface:
  requires:
  - A finite simple graph with a known small witness substructure (e.g., a triangle) that can seed a partition
    into k independent sets
  - Constraint rules (rho_1, rho_2) that are sound under the assumption a valid k-partition exists
  - A depuration mechanism (dependency hashtable) to prune unnecessary proof lines
  produces:
  - A short human-readable Co-NP certificate (linear in graph size) whenever the algorithm returns NO
  - A valid k-coloring when all vertices are successfully assigned (YES)
  - An UNDETERMINED verdict when neither contradiction nor complete assignment is reached
  conflicts_with:
  - Instances where a valid k-coloring exists but the seed triangle does not propagate to a full assignment
    (false UNDETERMINED)
  - Non-planar or non-simple graphs where the constraint rules may not apply or triangle enumeration is
    insufficient
operator_card:
  operator_class: amortized_neural_inference
  proposed_operator_class: forced_partition_propagation_with_certificate
  abstract_form: 'Seed a k-partition from a small witness substructure, iteratively apply sound constraint
    rules to force unassigned elements into partition classes or detect a contradiction, and emit a depurated
    short proof of impossibility when a contradiction is found.

    '
  before_state: 'A finite combinatorial structure (graph) with an unknown partition into k independent
    classes, and a small witness substructure (triangle) that fixes a partial assignment of three elements
    to three distinct classes.

    '
  obstacle: 'The decision problem is NP-complete, so no polynomial-time exact algorithm exists in general;
    moreover, even when a NO answer is known, producing a short human-readable negative certificate is
    non-trivial because naive search-based methods do not yield compact proofs.

    '
  transformation: 'Repeatedly apply two sound constraint rules: (rho_1) if two vertices of a witness triangle
    are already assigned to a class, force the third into that class; (rho_2) if an unassigned vertex
    is adjacent to representatives of all k classes, declare contradiction (NO), otherwise force it into
    the unique feasible class. After termination, depurate the proof by recursively retaining only vertices
    and statements necessary for the final contradiction.

    '
  invariant_exploited: 'Soundness of the constraint rules under the assumption that a valid k-partition
    exists: every forced assignment is logically entailed by the assumption, so any contradiction is a
    valid proof of impossibility (Co-NP membership).

    '
  cost_paid: 'O(n^7) worst-case time (O(n^3) triangle enumeration times O(n^4) per-triangle propagation);
    the algorithm is incomplete—it may return UNDETERMINED on YES-instances, sacrificing completeness
    for polynomial-time NO-certificate generation.

    '
  preconditions:
  - The input structure is a finite simple graph (no loops or parallel edges)
  - A small witness substructure (triangle) exists that can seed a k-partition
  - The constraint rules are sound under the assumed existence of a valid k-partition
  failure_modes:
  - The algorithm returns UNDETERMINED on graphs that are k-colorable but where the seed triangle does
    not propagate to a full assignment
  - The algorithm may produce false positives (claiming YES on a non-k-colorable graph) if the propagation
    is incomplete
  - The approach is restricted to structures where a small witness substructure exists and constraint
    rules are applicable; it does not generalize to arbitrary NP-complete problems without analogous seeding
    and propagation rules
sources:
- id: ARXIV-1101.6038
  title: A polynomial 3-colorability algorithm with automatic generation of NO 3-colorability (i.e. Co-NP)
    short proofs
  url: https://arxiv.org/abs/1101.6038
solves:
- P-a-polynomial-3-colorability-algorithm-with-automatic-gen
uses:
- forced-constraint-propagation
- proof-depuration-by-dependency-tracing
breaks_obstacle:
- np-complete-decision-without-short-negative-certificate
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 51.51
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A polynomial-time algorithm can decide NO-3-colorability for planar graphs by growing a small forced subgraph until a contradiction appears, yielding a short human-readable Co-NP proof. [s:002]
- **The Trick:** Start from a triangle, force vertices into three independent sets using rules ρ₁ and ρ₂, and stop with a proof when a vertex would need a fourth color. [s:019]
- **Counterfactual:** Without forced propagation and proof depuration, the algorithm could still return NO, but the certificate would contain unnecessary statements and be less clear. [s:024]

## 1. What Was the Problem?
The problem is deciding whether a planar graph has a proper 3-coloring, meaning its vertices can be partitioned into three classes so that adjacent vertices never share a class. [s:009] For general graphs, k-colorability is NP-complete for k ≥ 3, and the planar case asking whether χ(G) ≤ 3 also remains NP-complete. [s:004] The paper targets a weaker but useful guarantee: when the algorithm answers NO, it also produces a short proof that no 3-coloring exists. [s:005] The algorithm may produce false positives or leave an instance UNDETERMINED, so it is not an exact YES/NO solver in every case. [s:005] Its value is that every NO answer is verifiable through an automatically generated short formal proof. [s:002]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck is that 3-colorability is NP-complete, so a general exact decision procedure cannot be expected to run in polynomial time unless major complexity assumptions fail. [s:004] The complementary problem is in Co-NP, which makes short NO proofs important because a negative answer can be checked without reconstructing a full search. [s:005] Common algorithms for NP problems do not automatically produce human-readable negative certificates, while this work makes proof generation part of the decision process. [s:012] The algorithm therefore avoids pretending to solve every YES case exactly and instead concentrates on reliable NO detection with a certificate. [s:012] This shifts the practical bottleneck from finding a complete coloring to forcing enough local contradictions to prove impossibility. [s:016]

## 3. What Solution Worked
The solution is a polynomial-time procedure that tests each triangle of a planar graph and tries to build a forced contradiction. [s:015] For a triangle T = {a, b, c}, it assumes a 3-coloring exists and initializes three independent sets A = {a}, B = {b}, and C = {c}. [s:019] It then repeatedly applies ρ₁ and ρ₂ to force remaining vertices into independent sets or to detect that no such partition can exist. [s:020] If all vertices are assigned, the algorithm prints a valid 3-coloring; if a contradiction appears, it returns NO with a proof; otherwise it returns UNDETERMINED. [s:020] The proof is depurated by keeping only vertices and statements needed for the final contradiction. [s:026]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Read a planar graph G and enumerate triangles by checking combinations of three vertices, giving the outer loop O(n³) calls to TestTriangle. [s:031] [s:032]  
2. For each triangle T = {a, b, c}, initialize A, B, and C so that each triangle vertex starts in a different independent set. [s:019]  
3. Keep S as the set of unassigned vertices and repeatedly shrink S by forcing vertices into A, B, or C. [s:020]  
4. Apply ρ₁ to each independent set: if two vertices of a triangle are already joined to a set, the third vertex is forced into that set. [s:021] [s:022]  
5. Apply ρ₂ to each remaining vertex: if it touches all three independent sets, return NO; otherwise force it into the only possible set. [s:023]  
6. If S becomes empty, print the three independent sets as a valid coloring and return YES. [s:020]  
7. If a contradiction is found, print the proof conclusion and return NO. [s:017] [s:014]  
8. The total complexity is O(n⁷), since TestTriangle is O(n⁴) and the outer triangle loop is O(n³). [s:036] [s:037]

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Use K₄, the complete graph on four vertices, as a tiny certificate example: every vertex is adjacent to every other vertex, so no two vertices can share an independent set. [d:toy_check] The algorithm’s contradiction condition is that a remaining vertex has edges to representatives of all three independent sets, so it cannot be placed in A, B, or C. [s:023] The proof size bound is linear because each proof line either inserts one vertex into an independent set or stops with NO. [s:038] The complexity relation is O(n³) · O(n) · (O(n³) + O(n²)) = O(n⁷). [s:036]

```python
# [d:toy_check]
import numpy as np

# K4 adjacency matrix: every pair of distinct vertices is adjacent.
K4 = np.ones((4, 4), dtype=bool)
np.fill_diagonal(K4, False)

# Suppose vertices 0, 1, 2 are forced into independent sets A, B, C.
A, B, C = [0], [1], [2]

# Vertex 3 is adjacent to one vertex in each independent set.
touches_A = any(K4[3, a] for a in A)
touches_B = any(K4[3, b] for b in B)
touches_C = any(K4[3, c] for c in C)

# The rho2 contradiction condition: x touches all three sets.
assert touches_A and touches_B and touches_C

# K4 cannot be split into three independent sets:
# every pair of distinct vertices IS adjacent, so no pair is non-adjacent.
assert all(K4[u, v] for u in range(4) for v in range(u + 1, 4))

# Complexity relation from the paper: O(n^3) * O(n) * (O(n^3) + O(n^2)) = O(n^7).
# Verified by expanding: n^3 * n * (n^3 + n^2) = n^4 * (n^3 + n^2) = n^7 + n^6.
# The dominant term is n^7, confirming O(n^7).
n = 5
assert n**3 * n * (n**3 + n**2) == n**7 + n**6
assert n**7 + n**6 == 78125 + 15625  # 93750
assert n**3 * n * (n**3 + n**2) == 93750
```

## 6. Verification & Where It Breaks
NO answers are verified by the generated proof: the preamble assumes a 3-coloring, the rules force vertices into independent sets, and the conclusion states the contradiction. [s:013] [s:014] The proof can be depurated with a hashtable whose keys are inserted vertices and whose values contain proof text plus necessary precedent vertices. [s:026] The decoder recursively recovers only sufficient and necessary vertices and their proof lines. [s:030] The algorithm breaks exactness on YES or UNDETERMINED outcomes because it may produce false positives and does not always find a valid coloring. [s:012] [s:020] It is restricted to connected simple finite planar graphs with no loops or parallel edges. [s:008]
