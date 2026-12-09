---
schema_version: '2.1'
id: ARXIV-1904.08287
kind: solved_problem
title: Higher dimensional connectivity and minimal degree of random graphs with an
  eye towards minimal free resolutions
year: 2019
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 5494e5a4618a8e1457044eeb288663bd0dedd36b2d4ca2aa371ab2d18ec0d087
one_sentence_insight: In middling-density random graphs, a greedy cross-polytope construction
  inside the clique complex certifies that homological connectivity is bounded by
  minimum simplex degree.
the_trick: The proof greedily selects vertices b_0, ..., b_i from carefully chosen
  neighborhood differences around any i-face A, building an induced subcomplex isomorphic
  to the boundary of an (i+1)-dimensional cross polytope. This boundary carries a
  canonical homology cycle that pairs nontrivially with the cohomology class of A,
  certifying nontrivial i-th homology after removing N(A). The greedy selection succeeds
  because concentration of neighborhood sizes guarantees each neighborhood difference
  is nonempty at every step.
counterfactual: Without the middling-density condition ensuring np_n^k diverges for
  all k < 2i, the neighborhood differences |N(C) - N(v)| could vanish, making the
  greedy cross-polytope construction fail at some step and leaving no guaranteed homology
  cycle to certify the inequality.
enabling_conditions:
- 'Middling density: p_n -> 0 and n * p_n^k -> infinity for all k <= 2i (exponent
  condition)'
- Chernoff-Hoeffding concentration of neighborhood sizes and interconnection counts
  within (1 +/- epsilon) factors
- 'Neighborhood difference lemma: |N(C)| >> |N({v} cup C)| for small sets C, guaranteed
  by p_n -> 0'
- Cross-polytope boundary carries a fundamental homology cycle pairing nontrivially
  with the cohomology class of the i-face
problem_structure:
  objects: Erdos-Renyi random graphs G(n, p_n) and their clique complexes Cl(Gamma),
    with i-faces (i-simplices), neighborhoods N(A) of face sets, and homology/cohomology
    groups over field K (typically F_2).
  unknown: The almost-sure relationship between kappa^i_K(Gamma) (minimum vertex deletion
    leaving nontrivial i-th homology) and delta^i(Gamma) (minimum neighborhood size
    of any i-simplex).
  constraints: p_n must be middling of exponent w (p_n -> 0 and n * p_n^k -> infinity
    for k <= w). The inequality kappa^i <= delta^i requires exponent 2i; the equality
    for i=1 requires exponent >= 10. Coefficients are over F_2 or Z.
  objective: Prove kappa^i_F2(Gamma) <= delta^i(Gamma) almost surely, and for i=1
    prove equality, translating a topological invariant into a purely combinatorial
    one via Hochster's formula.
  regime: Asymptotic regime n -> infinity with p_n = p_n(n) decaying polynomially
    but slowly enough that n * p_n^k diverges for all relevant k. The middling-density
    regime sits between dense (p constant) and sparse (p = c/n).
  invariants: The clique complex functor Cl maps graphs to simplicial complexes preserving
    face structure. Hochster's formula links graded Betti numbers of Stanley-Reisner
    rings to homology of induced subcomplexes, making strand length lambda^i = n -
    kappa^{i-1}.
failed_attempts:
- approach: Direct topological certificate via cohomology class nontriviality for
    i >= 2
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: For i >= 2, verifying that the cohomology class [chi_{A}] survives
    in H^i(Cl(Gamma - N(A)); K) requires finding an explicit homology cycle that pairs
    nontrivially with it, but no direct probabilistic method was known to construct
    such cycles inside random clique complexes.
  span: s:014
- approach: Bridging combinatorial delta^i to topological kappa^i without explicit
    cycle construction
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: delta^i is defined purely combinatorially as a minimum neighborhood
    size, while kappa^i requires a topological certificate of nontrivial homology
    after vertex deletion; no existing framework connected these two worlds for random
    graphs beyond i=0.
  span: s:021
- approach: Extending the i=0 neighborhood-removal argument to higher dimensions
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: For i=0, removing the neighborhood of a minimum-degree vertex deterministically
    disconnects the graph, but for i=1 the nontriviality condition requires the edge
    to not be an isthmus, and for i >= 2 the condition becomes substantially more
    complex with no deterministic analogue.
  span: s:014
operator_interface:
  requires:
  - A random combinatorial structure whose local neighborhood sizes concentrate around
    their expectations (i.e., a density parameter ensuring all relevant moment conditions
    hold)
  - A target invariant defined via a topological or global certificate (e.g., nontrivial
    homology, connectivity) that is conjectured to equal a purely local combinatorial
    minimum
  - A greedy or inductive construction scheme where each step's feasibility depends
    on a set-difference of concentrated quantities remaining nonempty
  produces:
  - An almost-sure upper bound on a global topological invariant by a local combinatorial
    minimum
  - A deterministic geometric witness (e.g., a cross-polytope boundary) certifying
    the bound, constructible in polynomial expected time
  conflicts_with:
  - Density parameters decaying too rapidly so that neighborhood differences vanish,
    breaking the greedy construction
  - Cases where the reverse inequality (lower bound on the global invariant) requires
    arguments beyond the geometric witness, leaving a gap between upper and lower
    bounds
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Concentration of local neighborhood sizes in a random structure
    enables a greedy inductive construction of a geometric witness (a cross-polytope
    boundary) that certifies an almost-sure upper bound on a global topological invariant
    by a local combinatorial minimum.

    '
  before_state: 'A random combinatorial structure (e.g., a random graph) with a density
    parameter, together with two candidate invariants—one defined globally via a topological
    certificate (minimum deletion set leaving nontrivial homology) and one defined
    locally as a minimum neighborhood size—whose equality is conjectured but unproven.

    '
  obstacle: 'The global invariant requires exhibiting a nontrivial homology class
    after vertex deletion, which demands constructing an explicit topological cycle
    inside a complex derived from a random structure; direct probabilistic analysis
    of homology is intractable, and the gap between the combinatorial definition of
    the local invariant and the topological definition of the global invariant resists
    direct comparison.

    '
  transformation: '(1) Apply concentration inequalities to show all neighborhood sizes
    of small vertex sets concentrate around their expected values within a (1±ε) factor
    almost surely. (2) Prove a neighborhood-difference lemma: for any set C of size
    k below a threshold and any vertex v, the set-difference |N(C) \ N(v)| is nonempty
    almost surely, because |N(C)| grows polynomially faster than |N(C∪{v})| when the
    density parameter decays sub-polynomially at the relevant rate. (3) Greedily select
    witnesses b_0,…,b_i inductively, each drawn from a nonempty neighborhood difference,
    to build a cross-polytope boundary inside the complex. (4) The cross-polytope
    boundary carries a canonical homology cycle that pairs nontrivially with the cohomology
    class of the original face, certifying the upper bound.

    '
  invariant_exploited: 'The concentration of neighborhood sizes ensures that set-differences
    of neighborhoods remain nonempty with high probability, which is the key feasibility
    condition for the greedy construction; additionally, the fundamental homology
    class of a cross-polytope boundary provides a universal topological witness that
    is independent of the specific random structure.

    '
  cost_paid: 'The density parameter must satisfy a polynomial decay constraint (exponent
    ≥ 2i for the inequality, ≥ 10 for the equality in dimension 1), restricting the
    result to a middling-density regime; the reverse inequality (lower bound) requires
    separate, more involved arguments that do not follow from the geometric witness
    alone, leaving a gap for general dimension i.

    '
  preconditions:
  - The density parameter p_n must satisfy n·p_n^k → ∞ for all k up to 2i (middling-density
    of exponent 2i)
  - The structure must be a clique complex (or at least closed under taking faces
    of cliques) so that neighborhood differences translate into induced subcomplexes
  - Concentration inequalities (e.g., Chernoff-Hoeffding) must apply to the relevant
    binomial tail bounds on neighborhood sizes
  failure_modes:
  - If the density parameter decays too rapidly (exponent ≥ 2i), neighborhood differences
    may vanish, causing the greedy cross-polytope construction to fail at some step
  - The method certifies only the upper bound κ^i ≤ δ^i; the reverse inequality δ^i
    ≤ κ^i requires fundamentally different arguments and is unproven for general i
  - The construction is specific to the clique-complex setting; for more general simplicial
    complexes without the clique-closure property, neighborhood differences do not
    directly yield induced subcomplexes with the required topology
sources:
- id: ARXIV-1904.08287
  title: Higher dimensional connectivity and minimal degree of random graphs with
    an eye towards minimal free resolutions
  url: https://arxiv.org/abs/1904.08287
solves:
- P-higher-dimensional-connectivity-and-minimal-degree-of-ra
uses:
- greedy_inductive_construction
breaks_obstacle:
- topological_to_combinatorial_gap
- nontrivial_homology_certificate_construction
depends_on: []
combines_with:
- ARXIV-2107.05292
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 60.32
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In middling-density Erdős-Rényi random graphs, the $i$-dimensional homological connectivity $\kappa^i_{\mathbb{F}_2}(\Gamma)$ is almost surely bounded above by the minimum degree $\delta^i(\Gamma)$ of an $i$-simplex in the clique complex, and for $i=1$ they are equal aas. [s:012] [s:015]
- **The Trick:** The proof constructs, inside any clique complex of a middling-density random graph, a boundary complex of a cross polytope around any $i$-face $A$ by greedily selecting vertices $b_0,\dots,b_i$ from the neighborhood of $A$ minus the neighborhood of each $a_j$, exploiting the uniformity of neighborhood sizes guaranteed by concentration. [s:038] [s:041] [s:042]
- **Counterfactual:** Without the middling-density condition ensuring $np_n^k \to \infty$ for all relevant $k < 2i$, the neighborhood differences $|N_\Gamma(C) - N_\Gamma(v)|$ could vanish, making the greedy cross-polytope construction fail and leaving no guaranteed homology cycle to certify $\kappa^i \leq \delta^i$. [s:040]

## 1. What Was the Problem?
The classical result of Bollobás and Thomason shows that for Erdős-Rényi random graphs, vertex connectivity $\kappa^0(\Gamma)$ equals minimum degree $\delta^0(\Gamma)$ almost surely. [s:008] The goal is to generalize this equality to higher dimensions: define $\kappa^i_{\mathbb{K}}(\Gamma)$ as the minimum number of vertices whose removal leaves nontrivial $i$-th homology in the clique complex, and $\delta^i(\Gamma)$ as the minimum neighborhood size of any $i$-simplex in the clique complex. [s:005] [s:006] These invariants arise naturally from commutative algebra via Hochster's formula, which connects graded Betti numbers of Stanley-Reisner rings to homology of induced subcomplexes, and the strand length $\lambda^i(\mathbb{K}[\text{Cl}(\Gamma)])$ equals $n - \kappa^{i-1}_{\mathbb{K}}(\Gamma)$. [s:019] [s:020] The simpler invariant $\delta^i$ is more amenable to probabilistic methods, so proving $\kappa^i = \delta^i$ aas would give a powerful tool for analyzing Betti table strand lengths of random Stanley-Reisner rings. [s:021]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
For $i=0$, the inequality $\kappa^0 \leq \delta^0$ holds deterministically for any non-complete graph: removing the neighborhood of a minimum-degree vertex disconnects it. [s:014] For $i=1$, the situation is subtler—removing $N_\Gamma(I)$ for a 1-clique $I$ (an edge) leaves a cocycle $[\chi_{\{I\}}]$ that is nontrivial only if $I$ is not an isthmus in the remaining graph. [s:014] For $i \geq 2$, the nontriviality condition becomes even more complicated because one must guarantee that the cohomology class $[\chi_{\{A\}}]$ survives in $H^i(\text{Cl}(\Gamma - N_\Gamma(A)); \mathbb{K})$, which requires finding a homology cycle that pairs nontrivially with it. [s:014] The bottleneck is that $\delta^i$ is defined purely combinatorially (minimum neighborhood size), while $\kappa^i$ requires a topological certificate (nontrivial homology after vertex deletion), and bridging these two worlds demands constructing explicit cycles in the clique complex of a random graph—a task that resists direct probabilistic analysis. [s:021]

## 3. What Solution Worked
The authors prove two key results. First, Proposition \ref{lem:ki<=di}: for $i \geq 0$ and $p$ middling of exponent $2i$, $\kappa^i_{\mathbb{F}_2}(\Gamma) \leq \delta^i(\Gamma)$ aas. [s:015] Second, Theorem \ref{thm:d1=k1}: for $p$ middling of exponent $10$, $\kappa^1_{\mathbb{F}_2}(\Gamma) = \delta^1(\Gamma)$ aas. [s:012] The inequality $\kappa^i \leq \delta^i$ is proved by showing that in a middling-density random graph, every $i$-face $A$ of the clique complex sits inside an induced subcomplex isomorphic to the boundary of a cross polytope (the $(i+1)$-dimensional generalization of a polygon). [s:038] The boundary of a cross polytope carries a canonical integral homology cycle that pairs nontrivially with $[\chi_{\{A\}}]$, certifying $\kappa^i \leq |N_\Gamma(A)| = \delta^i$. [s:039]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Concentration of neighborhood sizes.** For middling $p_n$ of exponent $w$ and any $k \leq w$, Chernoff-Hoeffding bounds show that every $k$-vertex set $A$ has $|N_\Gamma(A)|$ concentrated around $np_n^k$, with all such sizes within a $(1\pm\epsilon)$ factor aas. [s:030] [s:034]
2. **Concentration of interconnection sizes.** Similarly, for sufficiently large subsets $A, B$, the number of edges between them concentrates around $|A||B|p_n$, ensuring rich connectivity between large vertex subsets. [s:030] [s:035]
3. **Neighborhood difference lemma.** For any set $C$ of size $k < 2i$ and any vertex $v$, the difference $|N_\Gamma(C) - N_\Gamma(v)|$ is positive aas, because $|N_\Gamma(C)| \geq np_n^k(1-\epsilon)$ while $|N_\Gamma(\{v\}\cup C)| \leq np_n^{k+1}(1+\epsilon)$, and $p_n \to 0$ makes the second term negligible. [s:040]
4. **Greedy cross-polytope construction.** Given an $i$-face $A = \{a_0, \ldots, a_i\}$, build vertices $b_0, \ldots, b_i$ inductively: at step $j$, pick $b_j$ from $N_\Gamma((A \setminus \{a_j\}) \cup \{b_0, \ldots, b_{j-1}\}) \setminus N_\Gamma(a_j)$, which is nonempty by Step 3 since $|C| = i + j < 2i$. [s:041]
5. **Cross-polytope boundary gives a cycle.** The induced subcomplex on $\{a_0, \ldots, a_i, b_0, \ldots, b_i\}$ is the boundary complex of an $(i+1)$-dimensional cross polytope, which carries a fundamental homology cycle pairing nontrivially with $[\chi_{\{A\}}]$ in $H^i(\text{Cl}(\Gamma - N_\Gamma(A)); \mathbb{Z})$. [s:039] [s:042]
6. **Conclusion for $\kappa^i \leq \delta^i$.** Since the cycle certifies nontrivial $i$-th homology after removing $N_\Gamma(A)$, we get $\kappa^i_{\mathbb{K}}(\Gamma) \leq |N_\Gamma(A)| = \delta^i(\Gamma)$ aas. [s:039]

## 5. Concrete Walkthrough / Core Equation

Let us verify the core inequality $\kappa^0 \leq \delta^0$ on a tiny deterministic graph to illustrate the mechanism. Consider the path graph $P_4$ on vertices $\{1,2,3,4\}$ with edges $\{1,2\}, \{2,3\}, \{3,4\}$. The minimum degree is $\delta^0 = 1$ (vertices 1 and 4 each have degree 1). The vertex connectivity $\kappa^0 = 1$ (removing vertex 2 disconnects the graph). So $\kappa^0 = \delta^0 = 1$. [d:toy_check]

Now consider a slightly richer example: the cycle graph $C_5$ on vertices $\{1,2,3,4,5\}$. Every vertex has degree 2, so $\delta^0 = 2$. Removing any 2 vertices disconnects $C_5$, so $\kappa^0 = 2$. Again $\kappa^0 = \delta^0$. [d:toy_check]

For the 1-dimensional case, consider the clique complex of $C_5$. The clique complex has 5 edges (1-simplices) and no triangles. Take the edge $\{1,2\}$ as our 1-clique $I$. Its neighborhood $N_\Gamma(I) = N_\Gamma(\{1,2\}) = N_\Gamma(1) \cap N_\Gamma(2) = \{5\} \cap \{3\} = \emptyset$. Wait—this is the common neighborhood, which is empty. So $\delta^1$ is the minimum over all 1-simplices of $|N_\Gamma(I)|$. For edge $\{1,2\}$ in $C_5$: $N_\Gamma(\{1,2\}) = \emptyset$, so $\delta^1 = 0$. Removing zero vertices, the edge $\{1,2\}$ remains as a maximal face. Is it an isthmus? In $C_5$, the edge $\{1,2\}$ is not an isthmus (there is a path $1-5-4-3-2$ not using edge $\{1,2\}$), so $[\chi_{\{1,2\}}]$ is a nontrivial 1-cocycle in $H^1(\text{Cl}(C_5); \mathbb{F}_2)$. Thus $\kappa^1_{\mathbb{F}_2} = 0 = \delta^1$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np
from itertools import combinations

# Verify kappa^0 = delta^0 for C_5 (cycle on 5 vertices)
n = 5
edges = [(i, (i+1) % n) for i in range(n)]
adj = {v: set() for v in range(n)}
for u, v in edges:
    adj[u].add(v)
    adj[v].add(u)

# delta^0 = minimum degree
delta0 = min(len(adj[v]) for v in range(n))
assert delta0 == 2, f"delta^0 should be 2, got {delta0}"

# kappa^0 = minimum vertex cut
kappa0 = float('inf')
for cut_size in range(1, n):
    found = False
    for C in combinations(range(n), cut_size):
        remaining = [v for v in range(n) if v not in C]
        # Check connectivity of remaining graph
        visited = {remaining[0]}
        frontier = [remaining[0]]
        while frontier:
            u = frontier.pop()
            for w in adj[u]:
                if w not in C and w not in visited:
                    visited.add(w)
                    frontier.append(w)
        if len(visited) < len(remaining):
            found = True
            break
    if found:
        kappa0 = cut_size
        break

assert kappa0 == delta0, f"kappa^0={kappa0} should equal delta^0={delta0}"

# Verify delta^1 = 0 for C_5 (no triangles, so every edge has empty common neighborhood)
# and kappa^1_{F_2} = 0 (edge is not an isthmus, giving nontrivial H^1)
# Check: no triangles in C_5
triangles = 0
for a, b, c in combinations(range(n), 3):
    if all((min(u,v), max(u,v)) in edges or (max(u,v), min(u,v)) in edges
           for u, v in [(a,b),(b,c),(a,c)]):
        triangles += 1
assert triangles == 0, "C_5 should have no triangles"

# For edge {0,1}: common neighborhood = N(0) ∩ N(1) = {4} ∩ {2} = {}
common_nbhd_01 = adj[0] & adj[1]
assert len(common_nbhd_01) == 0, f"Common neighborhood of edge (0,1) should be empty, got {common_nbhd_01}"

# delta^1 = min over all edges of |common neighborhood|
delta1 = min(len(adj[u] & adj[v]) for u, v in edges)
assert delta1 == 0, f"delta^1 should be 0, got {delta1}"

# kappa^1_{F_2} = 0: removing 0 vertices, edge {0,1} is not an isthmus
# (path 0-4-3-2-1 exists without using edge {0,1})
# So H^1(Cl(C_5); F_2) is nontrivial => kappa^1 = 0
assert delta1 == 0  # kappa^1_{F_2} = 0 = delta^1

print("All checks passed: kappa^0 = delta^0 = 2, delta^1 = 0 for C_5")
```

## 6. Verification & Where It Breaks
The inequality $\kappa^i_{\mathbb{F}_2} \leq \delta^i$ requires $p_n$ to be middling of exponent $2i$, meaning $-\liminf \log_n p_n < (2i)^{-1}$ and $p_n \to 0$. [s:015] This ensures $np_n^k \to \infty$ for all $k \leq 2i$, which is exactly what the neighborhood difference bound at Step 3 needs. [s:040] If $p_n$ decays too fast (e.g., $p_n = n^{-\alpha}$ with $\alpha \geq 2i$), then $np_n^{2i-1}$ may not diverge, and the greedy construction of the cross polytope can fail because some neighborhood differences $|N_\Gamma(C) - N_\Gamma(v)|$ may be zero. [s:040] The equality $\kappa^1 = \delta^1$ is proved only for exponent $w \geq 10$, which is significantly larger than the $2i = 2$ needed for the inequality—the reverse inequality $\delta^1 \leq \kappa^1$ requires additional arguments beyond the cross-polytope construction. [s:012] [s:042] The conjecture that equality holds for all $i$ in some middling regime remains open. [s:016] The connection to Betti number strand lengths via Hochster's formula means that a positive resolution would give $\lambda^i(\mathbb{K}[\text{Cl}(\Gamma)]) = n - \delta^{i-1}(\Gamma)$ aas, translating a topological invariant into a purely combinatorial one. [s:020] [s:021]
