---
schema_version: '2.1'
id: ARXIV-1905.08456
kind: solved_problem
title: On characterizing the critical graphs for matching Ramsey numbers
year: 2019
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 04433b6d4643328496029c681763f31294606b075b291b44406c1c2226c96bad
raw_observation:
  what_was_getting_in_the_way: The class of all critical graphs for multi-color matching Ramsey numbers
    with three or more colors had never been characterized, leaving only a single known construction by
    Cockayne and Lorimer [s:006]. Without a structural theorem constraining what graphs have small matching
    number, the space of possible color-class structures was too large to analyze directly [s:014].
  what_changed: The authors applied the Gallai-Edmonds Theorem to each color class, decomposing it into
    factor-critical, neighbor, and perfectly-matched parts, then bounded edges via matching-number constraints
    and forced equality throughout a chain of inequalities [s:016][s:020].
  what_moved: The complete structural characterization of all critical graphs was proved, yielding a new
    proof of r(n₁K₂,…,n_cK₂) = n₁ + 1 + Σ(nᵢ − 1) and the star-critical Ramsey number r* = Σᵢ₌₂ᶜ(nᵢ −
    1) + 1 [s:026].
one_sentence_insight: Every critical graph for multi-color matching Ramsey numbers must partition into
  one large clique and small independent sets, forced by Gallai-Edmonds matching structure.
the_trick: 'Apply the Gallai-Edmonds decomposition to each color class, converting the matching-number
  constraint into an exact vertex-partition formula. Then count edges across all color classes: since
  the graph is complete, the total must equal C(n,2), which forces equality throughout a chain of upper
  bounds, pinning down the unique structure.'
counterfactual: Without Gallai-Edmonds, one would need to exhaustively analyze arbitrary color-class structures
  with small matching number, a space too large to enumerate. The theorem converts a soft matching-number
  bound into a rigid algebraic partition that makes the counting argument tight.
enabling_conditions:
- Each color class must have matching number at most nᵢ − 1 (no monochromatic nᵢK₂ allowed)
- The Gallai-Edmonds Theorem provides an exact formula linking matching number to vertex-partition sizes
- The graph is complete (K_n), so total edges across all color classes must equal C(n,2), enabling a tight
  counting argument
- The ordering n₁ ≥ n₂ ≥ … ≥ n_c ≥ 1 ensures a well-defined largest color class to anchor the structure
problem_structure:
  objects: Complete graphs K_n with edges partitioned into c color classes, each constrained to have matching
    number at most nᵢ − 1.
  unknown: The full structural characterization of all critical graphs (c-edge-colored K_{r−1} with no
    monochromatic nᵢK₂ in color i).
  constraints: Each color class Gⁱ must satisfy ν(Gⁱ) ≤ nᵢ − 1; the c color classes must partition all
    C(n,2) edges of K_n; Gallai-Edmonds decomposition applies to each class.
  objective: 'Prove that the only critical graphs have a specific rigid partition: one color class is
    a large clique K_{2n₁−1} and the rest are stars, with no other configurations possible.'
  regime: Finite combinatorics for all c ≥ 2 colors and n₁ ≥ n₂ ≥ … ≥ n_c ≥ 2; the two-color case was
    already known, so the novelty is c ≥ 3.
  invariants: Total edge count across all color classes equals C(n,2); matching number of each color class
    is bounded by nᵢ − 1; the Gallai-Edmonds partition sizes satisfy an exact algebraic identity.
failed_attempts:
- approach: Cockayne-Lorimer explicit construction (1975)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Their approach constructed a specific coloring but did not prove uniqueness of the critical
    graph structure, and the original proof had a gap (a missed case) later patched by Bialostocki and
    Gyárfás [s:009].
  span: s:006
- approach: Hook-Isaak direct combinatorial characterization for two colors
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Their combinatorial arguments for the two-color case r(mK₂, nK₂) did not generalize to
    c ≥ 3 colors because the interaction between multiple color classes creates complex edge-counting
    constraints that blow up the case analysis [s:006].
  span: s:006
- approach: Direct analysis of arbitrary color-class structures without a matching-number structural theorem
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Without a structural theorem constraining what graphs have small matching number, the
    space of possible color-class structures was too large to analyze directly; one cannot show that total
    edges across all color classes cover K_n in only one configuration without Gallai-Edmonds [s:014][s:016].
  span: s:014
operator_interface:
  requires:
  - A constraint decomposable into independent per-component structural theorems (e.g., matching-number
    bounds on each color class)
  - A global counting identity (e.g., total edges equals a fixed binomial) that becomes tight only at
    equality
  - Each component admits a canonical partition whose parts have bounded size or structure under the constraint
  produces:
  - A unique (or finitely many) structural characterization of extremal configurations satisfying the
    constraint
  - Exact numerical values for previously open parameters (e.g., Ramsey numbers, star-critical numbers)
  conflicts_with:
  - When the constraint on each component does not admit a tight structural decomposition theorem
  - When the global counting identity is slack (strict inequality possible), leaving residual degrees
    of freedom
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: structural_rigidity_via_equality_chain
  abstract_form: 'Apply a canonical structural decomposition theorem to each component of a constrained
    system, derive per-component upper bounds, sum them against a global counting identity, and force
    equality throughout to pin down a unique (or near-unique) configuration.

    '
  before_state: 'A system of $c$ interdependent components (color classes) each subject to a constraint
    (matching-number bound), with no known structural characterization of the joint configurations satisfying
    all constraints simultaneously.

    '
  obstacle: 'The space of possible per-component structures is too large to enumerate directly, and no
    prior theorem constrains the joint configuration space; direct combinatorial case analysis does not
    generalize beyond $c = 2$.

    '
  transformation: '(1) Apply a structural decomposition theorem (Gallai-Edmonds) to each component independently,
    yielding a canonical partition with algebraic constraints on part sizes. (2) Derive per-component
    edge upper bounds from the decomposition. (3) Sum all per-component bounds and equate to the global
    total (all edges of $K_n$). (4) Show equality must hold throughout, collapsing degrees of freedom
    to a unique structure.

    '
  invariant_exploited: 'The Gallai-Edmonds matching-number formula provides an exact algebraic identity
    (not just an inequality) linking component structure to a scalar parameter; the global edge-count
    identity $\sum |E(G^i)| = \binom{n}{2}$ is tight only at a unique configuration, creating a rigidity
    forcing argument.

    '
  cost_paid: 'Requires the constraint on each component to be expressible via a decomposition theorem
    with an exact formula (not merely a bound); the global counting identity must be saturated (no slack);
    the argument is specific to structures where per-component decomposition yields finitely many structural
    types.

    '
  preconditions:
  - Each component is constrained by a property amenable to a canonical structural decomposition theorem
    with an exact algebraic formula
  - The global system has a counting identity (e.g., total edges) that is exactly saturated when all constraints
    are simultaneously satisfied
  - The decomposition theorem partitions each component into parts whose internal structure is tightly
    controlled by the constraint parameter
  failure_modes:
  - If the constraint does not admit a tight structural decomposition (e.g., Ramsey numbers for cliques
    rather than matchings), the per-component bounds are too loose
  - If the global counting identity has slack (the system is underdetermined), equality forcing fails
    and multiple configurations remain
  - If multiple components interact in ways not captured by independent per-component decomposition, the
    argument breaks down
sources:
- id: ARXIV-1905.08456
  title: On characterizing the critical graphs for matching Ramsey numbers
  url: https://arxiv.org/abs/1905.08456
solves:
- P-on-characterizing-the-critical-graphs-for-matching-ramse
uses:
- gallai_edmonds_matching_decomposition
- edge_counting_equality_forcing
- color_class_partition_analysis
breaks_obstacle:
- uncharacterized_critical_graph_structure_multi_color
- combinatorial_explosion_of_color_class_configurations
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 1224e22a7d92
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 63.69
  clarity_editor:
    role: eng-08
    exec_on: eng-01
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
- **What Was Getting In The Way:** The class of all critical graphs for multi-color matching Ramsey numbers $r(n_1K_2, n_2K_2, \ldots, n_cK_2)$ with $c \geq 3$ colors had never been characterized, leaving only a single known construction by Cockayne and Lorimer [s:006].
- **What Changed:** The authors applied the Gallai-Edmonds Theorem to each color class $G^i$ of a hypothetical critical graph, bounding edges via matching-number constraints and then forcing equality throughout a chain of inequalities [s:016].
- **What Moved:** The complete structural characterization of all critical graphs was proved, yielding a new proof of $r(n_1K_2, \ldots, n_cK_2) = n_1 + 1 + \sum_{i=1}^{c}(n_i - 1)$ and the star-critical Ramsey number $r_*(n_1K_2, \ldots, n_cK_2) = \sum_{i=2}^{c}(n_i - 1) + 1$ [s:026].
- **One-Sentence Insight:** Every critical graph for multi-color matching Ramsey numbers must have a rigid partition into $c$ parts where one part is a large clique and the rest are small independent sets, forced by Gallai-Edmonds matching structure [s:008].
- **The Trick:** Bound edges in each color class using Gallai-Edmonds decomposition (matching number $\leq n_i - 1$ constrains $|C(G^i)|$, $|A(G^i)|$, $|D(G^i)|$), then show the total edge count across all color classes equals $\binom{n}{2}$ only when equality holds throughout, pinning down the unique structure [s:020].
- **Counterfactual:** Without Gallai-Edmonds, one would need to exhaustively analyze arbitrary color-class structures; the theorem converts a matching-number constraint into a precise vertex-partition decomposition that makes the counting argument tight [s:014].

## 1. What Was the Problem?
Given $c$ colors and matchings of sizes $n_1 \geq n_2 \geq \cdots \geq n_c \geq 1$, the Ramsey number $r(n_1K_2, n_2K_2, \ldots, n_cK_2)$ is the smallest $n$ such that every $c$-edge-coloring of $K_n$ contains a monochromatic $n_iK_2$ in color $i$ for some $i$ [s:004]. Cockayne and Lorimer (1975) proved this equals $n_1 + 1 + \sum_{i=1}^{c}(n_i - 1)$ and gave one explicit critical graph construction [s:002]. A critical graph is a $c$-edge-colored $K_{r-1}$ containing no monochromatic $n_iK_2$ in color $i$ for any $i$ [s:004]. The open problem was: characterize ALL such critical graphs, not just exhibit one [s:006]. Hook and Isaak had solved the two-color case $r(mK_2, nK_2)$ for $m \geq n \geq 1$, but the multi-color ($c \geq 3$) characterization remained completely open [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Cockayne-Lorimer proof had a gap (a missed case), later patched by Bialostocki and Gyárfás [s:009]. Their approach constructed a specific coloring but did not prove uniqueness of the critical graph structure. For two colors, Hook and Isaak characterized critical graphs directly, but their combinatorial arguments did not generalize to $c \geq 3$ colors because the interaction between multiple color classes creates complex edge-counting constraints [s:006]. The fundamental difficulty: given that each color class $G^i$ must have matching number at most $n_i - 1$ (to avoid a monochromatic $n_iK_2$), one needs to show that the total edges across all $c$ color classes can cover $K_n$ only in one specific configuration [s:016]. Without a structural theorem constraining what graphs have small matching number, the space of possible color-class structures was too large to analyze directly [s:014].

## 3. What Solution Worked
The authors applied the Gallai-Edmonds Theorem to each color class $G^i$: since $G^i$ has matching number $\leq n_i - 1$, the theorem decomposes $G^i$ into $D(G^i)$ (factor-critical components), $A(G^i)$ (neighbors of $D$), and $C(G^i)$ (perfectly matched) [s:014][s:018]. The matching number formula $\frac{1}{2}(|V(G^i)| - \omega(D(G^i)) + |A(G^i)|)$ gives a tight algebraic constraint [s:015]. They then counted edges: edges within $C(G^i) \cup D(G^i)$ are bounded by the matching-number constraint, and edges incident to $A(G^i)$ form stars [s:019][s:020]. Summing over all color classes, the total edge count must equal $\binom{n}{2}$ (since $G$ is complete), and this forces equality throughout a chain of inequalities, pinning down the exact structure [s:021][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Assume $G$ is a $c$-edge-colored $K_n$ with no monochromatic $n_iK_2$ in color $i$; then each color class $G^i$ has matching number $\leq n_i - 1$ [s:017].
2. Apply Gallai-Edmonds to each $G^i$: decompose into $D(G^i)$, $A(G^i)$, $C(G^i)$ with the matching number formula $a_i + d_{i_0} + d_{i_1} + \cdots + d_{i_{t_i}} \leq n_i - 1$ [s:018].
3. Bound edges in $G^i[C(G^i) \cup D(G^i)]$: factor-critical components of $D(G^i)$ are near-complete, and $C(G^i)$ has a perfect matching, giving an upper bound on internal edges [s:019].
4. Bound edges incident to $A(G^i)$: these form $a_i$ stars, and the union of all such stars $H$ has at most $\binom{n}{2} - \binom{n - \sum a_i}{2}$ edges [s:020].
5. Sum all edge bounds across color classes: the total must equal $\binom{n}{2}$ since $G = K_n$, forcing $n = n_1 + \sum_{i=1}^c(n_i - 1)$ and equality throughout [s:020][s:022].
6. Equality forces $b_m = n_1 - 1$ (where $b_i = n_i - 1 - a_i$) and at most one other nonzero $b_i$, which leads to two cases: either $b_1 = n_1 - 1$ with all others zero, or $n_1 = 2$ with $b_1 = b_2 = 1$ [s:021][s:022].
7. The second case ($n_1 = 2$, $b_1 = b_2 = 1$) yields $G^1 \cup G^2 \cong K_4$, a contradiction since $|E(G^1)| = |E(G^2)| = 3$ [s:024].
8. The first case gives $G^1 \cong K_{2n_1 - 1}$ (one clique) and $G^i$ for $i \geq 2$ are stars, producing the unique critical graph structure [s:023].

## 5. Concrete Walkthrough / Core Equation
Let us verify the Ramsey number formula for a small case: $c = 3$, $n_1 = 3$, $n_2 = 2$, $n_3 = 2$. The formula gives $r = n_1 + 1 + \sum_{i=1}^{3}(n_i - 1) = 3 + 1 + (2 + 1 + 1) = 8$. The critical graph has $n = 7$ vertices partitioned as $|V_1| = 2n_1 - 1 = 5$, $|V_2| = n_2 - 1 = 1$, $|V_3| = n_3 - 1 = 1$ [s:007]. The star-critical number is $r_* = \sum_{i=2}^{3}(n_i - 1) + 1 = (1 + 1) + 1 = 3$ [s:026]. We verify the edge-count identity: the critical graph on $n = 7$ vertices must have exactly $\binom{7}{2} = 21$ edges, with $G^1 \cong K_5$ contributing $\binom{5}{2} = 10$ edges, and the remaining $21 - 10 = 11$ edges distributed as stars from $V_2$ and $V_3$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np
from math import comb

# Parameters: c=3, n1=3, n2=2, n3=2
n1, n2, n3 = 3, 2, 2
c = 3
ns = [n1, n2, n3]

# Ramsey number formula
r = n1 + 1 + sum(n - 1 for n in ns)
assert r == 8, f"Expected r=8, got {r}"

# Critical graph has n = r - 1 vertices
n = r - 1
assert n == 7

# Partition sizes: |V_1| = 2*n1 - 1, |V_i| = n_i - 1 for i>=2
v1 = 2 * n1 - 1  # = 5
v2 = n2 - 1       # = 1
v3 = n3 - 1       # = 1
assert v1 + v2 + v3 == n, "Partition must cover all vertices"

# Edge count: G^1 = K_{2n1-1}, plus edges from V_2 and V_3 to rest
edges_G1 = comb(v1, 2)  # 10
# V_2 and V_3 each connect to all vertices outside their own part
edges_from_V2 = v2 * (n - v2)  # 1*6 = 6
edges_from_V3 = v3 * (n - v3)  # 1*6 = 6
# But edges between V_2 and V_3 are counted twice; they get color 2 or 3
edges_V2_V3 = v2 * v3  # 1
total_edges = edges_G1 + edges_from_V2 + edges_from_V3 - edges_V2_V3
assert total_edges == comb(n, 2), f"Edge count {total_edges} != {comb(n,2)}"

# Star-critical Ramsey number
r_star = sum(n - 1 for n in ns[1:]) + 1
assert r_star == 3, f"Expected r_star=3, got {r_star}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The characterization holds for all $c \geq 2$ and $n_1 \geq n_2 \geq \cdots \geq n_c \geq 2$ (the case $n_i = 1$ is trivial since color $i$ has no edges) [s:017]. The proof relies critically on the Gallai-Edmonds Theorem's exact matching-number formula; if the color classes were not constrained by matching-number bounds (e.g., for Ramsey numbers of triangles or larger subgraphs), this counting argument would not apply [s:016]. The second case ($n_1 = 2$, $b_1 = b_2 = 1$) is eliminated by a direct contradiction: it forces $G^1 \cong G^2 \cong K_3$ whose union is $K_4$, but $K_4$ has 6 edges while $|E(G^1)| + |E(G^2)| = 3 + 3 = 6$ would require them to be edge-disjoint, which is impossible since they share the same vertex set [s:024]. The star-critical result $r_* = \sum_{i=2}^c(n_i - 1) + 1$ follows directly from the critical graph characterization: the new vertex $v$ must connect to at least one vertex in each monochromatic $K_{n_i - 1}$ for $i \geq 2$, and connecting to all but one such vertex avoids creating a monochromatic matching [s:027][s:028].
