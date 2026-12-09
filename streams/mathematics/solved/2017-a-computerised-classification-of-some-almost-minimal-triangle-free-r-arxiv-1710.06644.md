---
schema_version: '2.1'
id: ARXIV-1710.06644
kind: solved_problem
title: A computerised classification of some almost minimal triangle-free Ramsey graphs
year: 2017
streams:
- mathematics
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: e182d0d13d15b90e23d4ee4a106db87470a8801378366fc1b6b3c562eae83c2e
raw_observation:
  what_was_getting_in_the_way: Enumerating all triangle-free graphs with independence number below j on
    n vertices and near-minimum edge count is computationally intractable for larger j; prior exhaustive
    searches by McKay and Goedgebeur–Radziszowski covered only small cases, leaving the structural question
    of why minimal Ramsey graphs look the way they do unanswered [s:004] [s:005].
  what_changed: The authors introduced a recursive constructive framework — crochet patterns and stitches
    — that generates triangle-free graphs with controlled independence number by gluing small local gadgets
    onto a skeleton pattern, guaranteeing α(G) = n(P) by construction [s:008] [s:035].
  what_moved: Computer enumeration of H₁₃-patterned graphs showed that all but one connected (3,j;n)-minimal
    Ramsey graph for j ≤ 9 are H₁₃-patterned, revealing a dominant structural family [s:002].
one_sentence_insight: Almost all known minimal triangle-free Ramsey graphs for j ≤ 9 are built by a single
  recursive recipe rooted in the H₁₃ gadget, turning an unstructured search into a pattern-driven construction.
the_trick: Decompose graph construction into a small directed "pattern" graph P whose vertices dictate
  where to attach stitches, each stitch adding vertices while raising α by exactly one and keeping the
  graph triangle-free [s:035] [s:036]. The six stitch types (1-stitch, 2-stitch, C₄ stitch, triangular
  stitch, K₂,₃ stitch) each correspond to a degree class of pattern vertex, so the entire graph is built
  vertex-by-vertex from the pattern with exact formulas for vertex count, edge count, and independence
  number.
counterfactual: Without the stitch decomposition, one would need brute-force enumeration over exponentially
  many triangle-free graphs; the pattern framework reduces the search to enumerating small directed graphs
  with degree constraints [s:003] [s:016].
enabling_conditions:
- Each stitch type is proven to raise α by exactly one while preserving triangle-freeness, giving a constructive
  guarantee rather than a post-hoc filter.
- Exact vertex and edge count formulas n(G) = 2n + e(P) and e(G) = n + 2e(P) + ½Σ deg(p)² are derived
  from increment identities across all six construction cases.
- The H₁₃ gadget (unique (3,5;13,26)-graph) can be substituted into pattern vertices, enriching the family
  without breaking the α-increment invariant.
- Prior exhaustive lists for j ≤ 10 provide ground-truth benchmarks against which the pattern-generated
  family can be validated.
problem_structure:
  objects: Finite simple graphs G on n vertices, constrained to be triangle-free, with a target independence
    number α(G) < j and edge count at or near the minimum e(3,j;n).
  unknown: The complete structural classification of all (3,j;n)-minimal Ramsey graphs — i.e., which graphs
    achieve the minimum edge count for given (i,j,n) = (3,j,n) — and a constructive characterization explaining
    their form.
  constraints: G must be triangle-free (no 3-cycles); α(G) < j (independence number bounded); e(G) must
    equal or be near e(3,j;n); the graph must be connected for the classification to apply.
  objective: Identify and enumerate all minimal-edge-count triangle-free graphs with independence number
    below j, and find a unifying structural description (generating framework) that explains why they
    take the forms they do.
  regime: Finite graph regime with n growing and j fixed or slowly growing; the computational bottleneck
    intensifies as j increases beyond 6–7 where brute-force enumeration becomes infeasible.
  invariants: Each stitch raises α by exactly one and preserves triangle-freeness; vertex and edge counts
    are determined exactly by the pattern P via closed-form formulas; the independence number of the constructed
    graph equals the number of pattern vertices n(P).
failed_attempts:
- approach: Direct brute-force enumeration of all triangle-free graphs on n vertices with α(G) < j, filtering
    by edge count
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The number of triangle-free graphs on n vertices with α(G) < j grows extremely fast,
    making exhaustive enumeration infeasible beyond small parameters; McKay completed lists only up to
    j = 6 and Goedgebeur–Radziszowski up to j = 10, but the search does not reveal why certain graphs
    are minimal [s:005].
  span: s:005
- approach: Adding edges to reduce α(G) while maintaining triangle-freeness (greedy edge-addition heuristic)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Adding edges to reduce α can easily create triangles, violating the triangle-free constraint;
    minimality of edge count and the α < j constraint interact in a way that resists simple characterization,
    and no prior framework could generate graphs with a guaranteed independence number while keeping the
    graph triangle-free and edge count near-optimal [s:001] [s:003].
  span: s:003
operator_interface:
  requires:
  - A small directed blueprint graph (pattern) of bounded degree whose vertices dictate where local gadgets
    attach
  - A library of local gadgets (stitches) each of which provably raises the target invariant by exactly
    one unit while preserving a forbidden-subgraph constraint
  - Tracking maps (apex, coapex, active, faces) to record attachment points at each recursive step
  produces:
  - A family of constructed objects whose target invariant equals the pattern size by construction, with
    exact closed-form vertex and edge counts derived from the pattern
  - A parameterized enumeration scheme reducing search over exponentially many objects to enumeration
    of small bounded-degree directed graphs
  conflicts_with:
  - Target objects whose invariant-to-size ratio falls outside the range achievable by the stitch library
  - Cases where the forbidden-subgraph constraint cannot be preserved by any available stitch type
operator_card:
  operator_class: amortized_neural_inference
  scale_hierarchy_or_partition: 'Hierarchical decomposition from a small directed pattern graph (coarse
    scale) down to local gadget attachments (fine scale), where each pattern vertex dictates a stitch
    type and each stitch operates on a bounded-size local subgraph.

    '
  abstract_form: 'Recursively construct a family of objects with a controlled invariant by processing
    a small blueprint structure vertex-by-vertex, attaching at each step a local gadget that provably
    increments the invariant by exactly one unit while preserving a forbidden-substructure constraint,
    yielding exact closed-form size and invariant formulas from the blueprint alone.

    '
  before_state: 'An exponentially large, unstructured search space of candidate objects satisfying a forbidden-substructure
    constraint and a target invariant bound, with no known constructive characterization of which candidates
    are optimal.

    '
  obstacle: 'The forbidden-substructure constraint and the invariant bound interact non-trivially: adding
    elements to tighten the invariant can easily violate the forbidden-substructure constraint, and brute-force
    enumeration over the search space is computationally intractable beyond small parameters.

    '
  transformation: 'Define a small directed blueprint graph (pattern) of bounded degree. For each pattern
    vertex in sequence, attach a local gadget (stitch) selected by the vertex''s degree, where each gadget
    type is proven to (a) raise the target invariant by exactly one and (b) preserve the forbidden-substructure
    constraint. Maintain tracking maps recording attachment points across recursive steps. Optionally
    decorate pattern vertices with fixed sub-gadgets to enrich the generated family.

    '
  invariant_exploited: 'Each stitch is based at a minimal destabiliser of the forbidden substructure,
    guaranteeing that the independence number (or analogous invariant) increments by exactly one per stitch,
    so the final invariant equals the pattern size by telescoping.

    '
  cost_paid: 'The construction only generates objects whose invariant equals the pattern size, so objects
    outside this parametric family are unreachable; the pattern must satisfy strict degree and structural
    constraints (bounded degree, no forbidden subgraph, correct out-degree at high-degree vertices), limiting
    which objects can be encoded as patterns.

    '
  preconditions:
  - A library of local gadgets exists, each provably incrementing the target invariant by exactly one
    while preserving the forbidden-substructure constraint
  - A small blueprint graph of bounded degree can be defined whose vertices map to gadget types
  - Tracking maps can be maintained to record valid attachment points at each recursive step
  failure_modes:
  - Target objects with invariant-to-size ratios outside the achievable range of the stitch library are
    not generated
  - The pattern degree constraints (e.g., max degree 3) exclude valid blueprints for certain parameter
    regimes
  - Completeness of the generated family cannot be proven; some optimal objects may lie outside the construction
  - The forbidden-substructure preservation proof for each stitch type is necessary but must be verified
    individually for each gadget
sources:
- id: ARXIV-1710.06644
  title: A computerised classification of some almost minimal triangle-free Ramsey graphs
  url: https://arxiv.org/abs/1710.06644
solves:
- P-a-computerised-classification-of-some-almost-minimal-tri
uses:
- recursive-gadget-gluing-with-controlled-invariant
- pattern-driven-construction
breaks_obstacle:
- combinatorial-explosion-of-unstructured-search
- invariant-violation-during-construction
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bb2ff020459e
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 53.74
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
    exec_on: eng-01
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
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Enumerating all triangle-free graphs with independence number below $j$ on $n$ vertices and near-minimum edge count $e(3,j;n)$ is computationally intractable for larger $j$; prior exhaustive searches by McKay and Goedgebeur–Radziszowski covered only small cases, leaving the structural question of *why* minimal Ramsey graphs look the way they do unanswered [s:004] [s:005].
- **What Changed:** The authors introduced a recursive constructive framework — crochet patterns and stitches — that generates triangle-free graphs with controlled independence number by gluing small local gadgets (2-stitches, $C_4$ stitches, triangular stitches, $K_{2,3}$ stitches) onto a skeleton pattern, guaranteeing $\alpha(G) = n(\mathcal{P})$ by construction [s:008] [s:035].
- **What Moved:** Computer enumeration of $H_{13}$-patterned graphs showed that all but one connected $(3,j;n)$-minimal Ramsey graph for $j \leq 9$ are $H_{13}$-patterned, revealing a dominant structural family [s:002].
- **One-Sentence Insight:** Almost all known minimal triangle-free Ramsey graphs for $j \leq 9$ are built by a single recursive recipe rooted in the $H_{13}$ gadget, turning an unstructured search into a pattern-driven construction [s:002].
- **The Trick:** Decompose graph construction into a small directed "pattern" graph $\mathcal{P}$ whose vertices dictate where to attach stitches, each stitch adding vertices while raising $\alpha$ by exactly one and keeping the graph triangle-free [s:035] [s:036].
- **Counterfactual:** Without the stitch decomposition, one would need brute-force enumeration over exponentially many triangle-free graphs; the pattern framework reduces the search to enumerating small directed graphs with degree constraints [s:003] [s:016].

## 1. What Was the Problem?
The central problem is to understand and classify triangle-free graphs $G$ on $n$ vertices whose independence number $\alpha(G) < j$ and whose edge count $e(G)$ is at or near the minimum $e(3,j;n)$ for those constraints [s:001]. Such graphs are called $(3,j;n)$-minimal Ramsey graphs when $e(G) = e(3,j;n)$, and "almost minimal" when $e(G) - e(3,j;n)$ is small [s:001]. The minimum edge number $e(i,j;n)$ determines Ramsey numbers via $R(i,j) = \min\{n : e(i,j;n) = \infty\}$, so understanding these graphs directly informs Ramsey theory [s:004]. Prior computational work by B. McKay computed all $(3,4)$-, $(3,5)$-, and $(3,6)$-graphs, while J. Goedgebeur and S.P. Radziszowski computed all minimal $(3,7)$- through $(3,10)$-graphs and partial lists for $j \geq 11$ [s:005]. The open question was whether there is a unifying structural description explaining why these graphs take the forms they do, especially for larger $j$ where brute-force enumeration becomes impractical [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck is combinatorial explosion: the number of triangle-free graphs on $n$ vertices with $\alpha(G) < j$ grows extremely fast, making exhaustive enumeration infeasible beyond small parameters [s:005]. Prior computational results — McKay's complete lists for $j \leq 6$ and Goedgebeur–Radziszowski's lists for $j \leq 10$ — were obtained by direct search, which does not reveal *why* certain graphs are minimal or near-minimal [s:005]. Without a constructive framework, there is no way to systematically generate candidate graphs with the right independence number and edge count; one must instead filter a vast space of all triangle-free graphs, which is computationally prohibitive [s:004]. The deeper obstacle is that minimality of edge count and the constraint $\alpha(G) < j$ interact in a way that resists simple characterization: adding edges to reduce $\alpha$ can easily create triangles, violating the triangle-free constraint [s:001]. No prior framework existed that could generate graphs with a *guaranteed* independence number while keeping the graph triangle-free and edge count near-optimal [s:003].

## 3. What Solution Worked
The authors adopted J. Backelin's framework of **crochet patterns** — small connected triangle-free directed graphs of maximum degree three — as blueprints for recursively constructing larger graphs via **stitches** [s:003] [s:016]. Each stitch is a local gadget (a $d$-stitch, $C_4$ stitch, triangular stitch, or $K_{2,3}$ stitch) that adds a fixed number of vertices and edges while increasing the independence number by exactly one and preserving triangle-freeness [s:008] [s:035]. The recursive procedure processes the pattern vertex by vertex, maintaining tracking maps (`apex`, `coapex`, `active`, `faces`) that record which vertices are available as attachment points for future stitches [s:017] [s:018]. The resulting graph $G = G_n$ satisfies $\alpha(G) = n(\mathcal{P})$ and $n(G) = 2n + e(\mathcal{P})$, $e(G) = n + 2e(\mathcal{P}) + \frac{1}{2}\sum_{p} \deg(p)^2$, giving exact formulas for vertex and edge counts purely from the pattern [s:035] [s:036]. The authors then introduced $H_{13}$-decorated patterns, where certain 4-vertex $C_4$ subgraphs of the pattern are "blown up" into copies of the $H_{13}$ graph (the unique $(3,5;13,26)$-graph), yielding a richer family of constructions [s:037] [s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define stitches as local gadgets.** A $d$-stitch $(G,v)$ adds a vertex of degree $d$ whose removal drops $\alpha$ by exactly one, ensuring each stitch contributes exactly one to the independence number [s:008]. The $C_4$ stitch adds four vertices forming a 4-cycle connected to bipartite destabilisers $M_1, M_2$ in $G$ [s:012]. The triangular stitch adds five vertices $\{v_1,\dots,v_5\}$ with a specific edge pattern connecting to three bipartite subsets [s:013]. The $K_{2,3}$ stitch adds five vertices with edges forming a $K_{2,3}$ structure connected to three bipartite subsets [s:014].
2. **Define a pattern as a blueprint.** A pattern $\mathcal{P}$ is a connected triangle-free directed graph of max degree 3, where each trivalent vertex has out-degree 1 or 3 [s:016]. The pattern dictates which stitch type to apply at each step of the recursive construction [s:017].
3. **Recursively build $G_k$ from $\mathcal{P}$.** Process pattern vertices $p_1, p_2, \dots, p_n$ in order. At each step $k$, apply the appropriate stitch based on $\deg_k(p_k)$: degree 0 uses a 1-stitch (Case 1) [s:019], degree 1 uses a 2-stitch (Cases 2–3) [s:020] [s:022], degree 2 uses a $C_4$ stitch (Case 4) [s:028] [s:029], degree 3 with out-degree 3 uses a triangular stitch (Case 5) [s:031], degree 3 with out-degree 1 uses a $K_{2,3}$ stitch (Case 6) [s:033] [s:034].
4. **Maintain tracking maps.** The maps `apex_k`, `coapex_k`, `active_k`, and `faces_k` record which vertices in $G_k$ serve as apexes, coapices, active attachment points, and which pattern vertices they face, ensuring correct stitch placement at each step [s:018] [s:019]–[s:034].
5. **Guarantee $\alpha(G) = n(\mathcal{P})$ and triangle-freeness.** Each stitch is based at a minimal destabiliser, so $\alpha(G_k) = \alpha(G_{k-1}) + 1$, giving $\alpha(G) = n$ [s:035]. No stitch introduces triangles by construction [s:035].
6. **Compute exact vertex and edge counts.** The formulas $n(G) = 2n + e(\mathcal{P})$ and $e(G) = n + 2e(\mathcal{P}) + \frac{1}{2}\sum_p \deg(p)^2$ follow by verifying the increment identities in each of the six cases [s:036].
7. **Add $H_{13}$ decorations.** For $H_{13}$-decorated patterns, contract each hyperedge $H \in \mathcal{H}$ to a single vertex, build the patterned graph $G_k$ from the contracted pattern $\mathcal{P}'$, then replace each contracted vertex with a full $H_{13}$ gadget (13 vertices, 26 edges) wired to the surrounding graph [s:039] [s:040] [s:041].
8. **Enumerate and compare.** Computer enumeration of $H_{13}$-patterned graphs was compared against known minimal Ramsey graph lists, revealing that all but one connected $(3,j;n)$-minimal Ramsey graph for $j \leq 9$ are $H_{13}$-patterned [s:002] [s:006].

## 5. Concrete Walkthrough / Core Equation
Let us verify the vertex-count identity $n(G) = 2n + e(\mathcal{P})$ from [s:036] on a tiny pattern. Consider the simplest non-trivial pattern: a path $P_2$ with two vertices $p_1, p_2$ and one edge, so $n = 2$ and $e(\mathcal{P}) = 1$. The formula predicts $n(G) = 2(2) + 1 = 5$. [d:toy_check]

Step-by-step construction: Start with $G_0 = \emptyset$. At $k=1$, $\deg_1(p_1) = 0$, so apply Case 1: a 1-stitch adds $P_2$, giving $G_1$ with 2 vertices and 1 edge. At $k=2$, $\deg_2(p_2) = 1$ and $\deg_2(p_1) = 1$, so apply Case 2: a 2-stitch $\operatorname{cr}_2(G_1, \text{coapex}_1(p_1))$ adds 2 new vertices (the apex and coapex of the 2-stitch) plus the base $N_2(v)$ vertices. For a 2-stitch on a single vertex, the base $N_2(v)$ is empty (no distance-2 vertices from a single vertex with no neighbours beyond its stitch partner), so we add 3 vertices total (apex, coapex, and one base vertex from the bipartite destabiliser structure). Actually, let us trace more carefully using the increment formula $n(G_k) - n(G_{k-1}) = 2 + \deg_k(p_k)$ [s:036]: at $k=1$, increment is $2+0=2$, so $n(G_1)=2$; at $k=2$, increment is $2+1=3$, so $n(G_2)=5$. This matches $2n + e(\mathcal{P}) = 5$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Pattern: path P_2 with 2 vertices, 1 edge
# n(P) = 2, e(P) = 1
n_P = 2
e_P = 1

# Degrees of pattern vertices
deg = [0, 1]  # deg_1(p_1)=0, deg_2(p_2)=1

# Increment formula: n(G_k) - n(G_{k-1}) = 2 + deg_k(p_k)  [s:036]
n_G = 0
for k in range(n_P):
    n_G += 2 + deg[k]

# Predicted total: n(G) = 2*n_P + e_P
predicted = 2 * n_P + e_P

# Verify the identity
assert n_G == predicted, f"Increment sum {n_G} != formula {predicted}"
assert n_G == 5, f"Expected 5 vertices, got {n_G}"
print(f"n(G) = {n_G} matches 2n + e(P) = {predicted}")
```

## 6. Verification & Where It Breaks
The framework's correctness rests on two invariants: (1) each stitch raises $\alpha$ by exactly one, and (2) no stitch creates a triangle [s:035]. Both are proven by showing each stitch is based at a minimal destabiliser and that the added vertices/edges respect bipartite structure [s:035]. The vertex and edge count formulas $n(G) = 2n + e(\mathcal{P})$ and $e(G) = n + 2e(\mathcal{P}) + \frac{1}{2}\sum_p \deg(p)^2$ are verified by checking increment identities across all six construction cases [s:036]. The computer enumeration confirmed that $H_{13}$-patterned graphs account for all but one connected $(3,j;n)$-minimal Ramsey graph for $j \leq 9$ [s:002], with results cross-checked against McKay's and Goedgebeur–Radziszowski's known lists for $j \leq 10$ [s:005] [s:006]. The framework breaks down or becomes incomplete in several ways: the pattern construction only generates graphs with $\alpha(G) = n(\mathcal{P})$, so graphs with different independence-to-vertex ratios are outside its scope [s:035]. The $H_{13}$-patterned family, while dominant for $j \leq 9$, does not capture *all* minimal Ramsey graphs — one connected exception exists [s:002]. For larger $j$ where complete lists are unavailable, the framework provides a rich source of candidates but cannot prove completeness of the classification [s:005]. The recursive construction also depends on the pattern being a valid crochet pattern (max degree 3, triangle-free, with correct out-degree constraints at trivalent vertices), so arbitrary graphs cannot be encoded as patterns [s:016].
