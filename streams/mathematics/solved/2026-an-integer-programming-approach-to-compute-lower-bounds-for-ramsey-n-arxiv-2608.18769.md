---
schema_version: '2.1'
id: ARXIV-2608.18769
kind: solved_problem
title: An Integer Programming Approach to Compute Lower Bounds for Ramsey Numbers Using Circulant Graphs
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 36619b7fb6e8fe6750ab4b699a5859c849fd05cf420399fac20b7fb422c64b58
raw_observation:
  what_was_getting_in_the_way: Proving a Ramsey lower bound $R(m,n) \geq t+1$ means exhibiting a 2-coloring
    of $K_t$ with no blue $K_m$ and no red $K_n$, but $K_t$ has $2^{\binom{t}{2}}$ distinct colorings,
    making exhaustive search infeasible even for moderate $t$ [s:018].
  what_changed: The authors restricted the search to circulant graphs, whose rotational symmetry lets
    the problem be reformulated in a "distance space" where binary variables grow linearly ($O(t)$) rather
    than quadratically ($O(t^2)$) in the graph order [s:002][s:009].
  what_moved: Best-known lower bounds for 25 values of $R(3,n)$ with $24 \leq n \leq 49$ (excluding $n=27$)
    were improved by up to 11 points, and eight new circulant Ramsey numbers were established [s:011].
one_sentence_insight: Exploiting circulant symmetry to project the coloring problem into a linear-size
  distance space, then strengthening with Turán-polytope inequalities and solving via branch-and-cut,
  turns an intractable quadratic-variable feasibility problem into a tractable one [s:009][s:010].
the_trick: Map each edge to its circulant distance, replacing $O(t^2)$ edge variables with $O(t)$ distance-list
  variables, then derive facet-defining Turán inequalities adapted to this projected space. A separation
  routine exploits the common-neighborhood structure of circulant graphs to find violated constraints
  efficiently, combining exact and heuristic maximum-clique algorithms within a branch-and-cut loop [s:009][s:010].
counterfactual: Without the circulant restriction, the formulation retains $O(t^2)$ binary variables and
  the full edge-space Turán constraints, making even moderate instances ($t \sim 100$) computationally
  out of reach for exact branch-and-cut [s:002][s:029].
enabling_conditions:
- Rotational symmetry of circulant graphs collapses edge variables into a linear-size distance-list representation
- The feasible region is contained in the product of two Turán polytopes, allowing import of all valid
  Turán inequalities
- A complete characterization of when Turán inequalities are facet-defining ($|S| \not\equiv 0 \pmod{m-1}$)
  enables systematic constraint selection
- Coefficient reduction and inclusion-wise minimal distance-set identification shrink the inequality family
  before solving
problem_structure:
  objects: Complete graphs $K_t$ with 2-edge-colorings restricted to circulant graphs, where each edge
    is assigned a circulant distance $\ell_t(i,j) = \min(|i-j|, t-|i-j|)$ and a color (blue or red).
  unknown: A distance-list partition $D_t^b \cup D_t^r = \mathcal{D}_t$ certifying no blue $K_m$ and no
    red $K_n$, thereby proving $R(m,n) \geq t+1$.
  constraints: The blue subgraph must have clique number $< m$ and the red subgraph must have clique number
    $< n$; circulant symmetry forces the coloring to be determined entirely by which distances are blue
    vs. red.
  objective: Maximize $t$ (the number of vertices) such that a valid circulant $(m,n)$-coloring exists,
    equivalently find the largest $t$ for which the integer program is feasible.
  regime: Finite combinatorial regime with $t$ in the tens to low hundreds; the number of distance variables
    is $\lfloor t/2 \rfloor$, keeping the IP tractable after symmetry reduction.
  invariants: The circulant distance function $\ell_t$ partitions all $\binom{t}{2}$ edges into $\lfloor
    t/2 \rfloor$ distance classes; clique-freeness is a property of which distance subsets can form cliques,
    invariant under rotation.
failed_attempts:
- approach: Brute-force enumeration of all $2^{\binom{t}{2}}$ 2-edge-colorings of $K_t$
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The search space of all 2-colorings of $K_t$ is $2^{\binom{t}{2}}$, which explodes combinatorially
    and is hopeless even for moderate $t$ [s:018].
  span: s:018
- approach: Natural edge-space integer programming formulation with one binary variable per edge
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Even when restricting to structured colorings, the natural edge-space formulation uses
    $\binom{t}{2}$ binary variables, making the integer program quadratic in $t$ and intractable for exact
    solvers at $t$ in the hundreds [s:029].
  span: s:029
- approach: Large-scale ILPs by McKay and Radziszowski (1994) targeting upper bounds for specific Ramsey
    numbers
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior optimization work focused on upper bounds for specific Ramsey numbers like $R(4,5)$
    and $R(5,5)$ and did not systematically combine symmetry reduction, polyhedral strengthening, and
    branch-and-cut for circulant Ramsey lower bounds at scale [s:007].
  span: s:007
- approach: Flag-algebra SDP methods by Lidický and Pfender (2021)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Flag-algebra SDP methods targeted upper bounds rather than lower bounds, leaving the
    constructive certificate problem for lower bounds unaddressed [s:007].
  span: s:007
- approach: Google DeepMind's AlphaEvolve heuristic search
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: AlphaEvolve matched many known lower bounds but improved only nine Ramsey numbers, illustrating
    the computational difficulty of the search space without structural exploitation [s:008].
  span: s:008
operator_interface:
  requires:
  - A discrete search space admitting a non-trivial automorphism group whose orbits collapse the variable
    count from O(n²) to O(n)
  - A feasibility predicate (e.g., forbidden-substructure absence) expressible as constraints on orbit
    representatives
  - A polyhedral or algebraic family of valid inequalities importable from a relaxed or super-set formulation
  produces:
  - A compact integer program with O(n) binary variables whose feasible solutions certify the original
    problem at the restricted symmetry level
  - A verifiable explicit certificate (orbit-level assignment) checkable by an independent exact solver
  conflicts_with:
  - Problems where the optimal solution provably lacks the assumed symmetry (restriction yields no improvement)
  - Problems where the orbit-collapse does not reduce variable count (e.g., trivial automorphism group)
  - Settings requiring upper bounds rather than lower-bound certificates (symmetry restriction only prunes,
    never certifies impossibility)
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'Exploit a large automorphism group of the search space to project a quadratic-variable
    feasibility problem onto a linear-size orbit-representative space, then apply group-compatible polyhedral
    strengthening and branch-and-cut to solve the reduced program exactly.

    '
  before_state: 'A discrete feasibility problem over an exponentially large search space (2^(O(n²)) configurations)
    with no exploitable structure, where each configuration must be checked against a forbidden-substructure
    predicate.

    '
  obstacle: 'The search space grows as 2^(O(n²)) in the problem size, making exhaustive or even heuristic
    search intractable; even a naive integer-programming formulation retains O(n²) binary variables, one
    per pair, which is too large for exact branch-and-cut at practical scales.

    '
  transformation: '(1) Restrict the search to configurations invariant under a specified automorphism
    group (e.g., cyclic rotation), collapsing O(n²) pair-variables into O(n) orbit-representative variables.
    (2) Import valid inequalities from a relaxed or super-set polytope (e.g., Turán polytope constraints)
    into the reduced space. (3) Characterize which imported inequalities are facet-defining in the reduced
    space via a closed-form algebraic condition. (4) Apply coefficient reduction and minimal-support identification
    to shrink the inequality family. (5) Solve the strengthened integer program via branch-and-cut with
    a separation routine that exploits the group structure of the reduced problem.

    '
  invariant_exploited: 'The cyclic (or more general) automorphism group of the underlying structure partitions
    the O(n²) decision variables into O(n) orbits; any solution invariant under this group is fully determined
    by its orbit-level assignment, so the group action annihilates all degrees of freedom orthogonal to
    the orbit representatives without loss within the restricted class.

    '
  cost_paid: 'The restriction to symmetric configurations means the method can only produce lower-bound
    certificates within the symmetric subclass; it cannot certify upper bounds or discover asymmetric
    optima. The separation problem for the strengthened formulation remains NP-hard (reduces to maximum-clique
    on the structured graph class). For large problem sizes the orbit-space is still large enough that
    branch-and-cut may not close within practical time.

    '
  preconditions:
  - The search space admits a non-trivial automorphism group whose orbits reduce the variable count by
    at least a constant factor.
  - The forbidden-substructure predicate is expressible as constraints on orbit representatives (i.e.,
    clique-freeness in the orbit graph).
  - A family of valid inequalities from a known polytope (e.g., Turán polytope) can be imported and characterized
    for facet-defining status in the reduced space.
  failure_modes:
  - If the optimal solution to the original problem is provably asymmetric, the symmetry restriction yields
    no improvement over trivial bounds.
  - If the automorphism group is trivial or too small, the orbit collapse is negligible and the variable
    count remains O(n²).
  - For problem instances where the orbit-space is still combinatorially large (e.g., diagonal parameters),
    the branch-and-cut may fail to terminate within practical time.
  - The method cannot produce upper bounds; it certifies only that a symmetric solution exists, never
    that no solution (symmetric or not) exists at a smaller size.
sources:
- id: ARXIV-2608.18769
  title: An Integer Programming Approach to Compute Lower Bounds for Ramsey Numbers Using Circulant Graphs
  url: https://arxiv.org/abs/2608.18769
solves:
- P-an-integer-programming-approach-to-compute-lower-bounds-
uses:
- combinatorial-explosion-of-unstructured-search
breaks_obstacle:
- combinatorial-explosion-of-unstructured-search
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c531b49b8661
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 60.09
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Certifying a Ramsey lower bound $R(m,n) \geq t+1$ requires exhibiting an explicit 2-coloring of $K_t$ with no blue $K_m$ and no red $K_n$, but $K_t$ has $2^{\binom{t}{2}}$ distinct 2-edge-colorings, making exhaustive search infeasible even for moderate $t$ [s:018].
- **What Changed:** The authors restricted the search to circulant graphs—whose rotational symmetry lets the problem be reformulated in a "distance space" where binary variables grow linearly ($O(t)$) rather than quadratically ($O(t^2)$) in the graph order [s:002][s:009].
- **What Moved:** Best-known lower bounds for 25 values of $R(3,n)$ with $24 \leq n \leq 49$ (excluding $n=27$) were improved by up to 11 points, and eight new circulant Ramsey numbers were established [s:011].
- **One-Sentence Insight:** Exploiting circulant symmetry to project the coloring problem into a linear-size distance space, then strengthening with Turán-polytope inequalities and solving via branch-and-cut, turns an intractable quadratic-variable feasibility problem into a tractable one [s:009][s:010].
- **The Trick:** Map each edge to its circulant distance, replace $O(t^2)$ edge variables with $O(t)$ distance-list variables, derive facet-defining Turán inequalities adapted to this projected space, and use a separation routine that exploits the common-neighborhood structure of circulant graphs [s:009][s:010].
- **Counterfactual:** Without the circulant restriction, the formulation retains $O(t^2)$ binary variables and the full edge-space Turán constraints, making even moderate instances (say $t \sim 100$) computationally out of reach for exact branch-and-cut [s:002][s:029].

## 1. What Was the Problem?

The Ramsey number $R(m,n)$ is the smallest integer $t$ such that every red-blue edge-coloring of $K_t$ contains a blue clique of size $m$ or a red clique of size $n$ [s:002][s:016]. Only 9 pairs $(m,n)$ with $m,n \geq 3$ have their exact Ramsey numbers known [s:006]. Erdős famously quipped that computing $R(5,5)$ would be feasible for humanity, but $R(6,6)$ would warrant a preemptive strike against aliens [s:006]. The core computational challenge is constructing explicit $(m,n)$-colorings—2-colorings of $K_t$ with no blue $K_m$ and no red $K_n$—which serve as certificates proving $R(m,n) \geq t+1$ [s:017]. Since $K_t$ has $2^{\binom{t}{2}}$ possible 2-edge-colorings, brute-force enumeration is hopeless even for moderate $t$ [s:018]. Prior work used probabilistic methods, constructive techniques, and some optimization, but systematic integer-programming approaches restricted to structured graph families had not been fully developed [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck is twofold. First, the search space of all 2-colorings of $K_t$ is $2^{\binom{t}{2}}$, which explodes combinatorially [s:018]. Second, even when restricting to structured colorings (e.g., circulant), the natural edge-space formulation uses one binary variable per edge—$\binom{t}{2}$ variables total—making the integer program quadratic in $t$ [s:029]. For $t$ in the hundreds, this becomes intractable for exact solvers. Prior optimization work by McKay and Radziszowski (1994) used large-scale ILPs but focused on upper bounds for specific Ramsey numbers like $R(4,5)$ and $R(5,5)$ [s:007]. Flag-algebra SDP methods by Lidický and Pfender (2021) targeted upper bounds [s:007]. More recently, Google DeepMind's AlphaEvolve matched many known lower bounds but improved only nine Ramsey numbers, illustrating the computational difficulty [s:008]. No prior framework systematically combined symmetry reduction, polyhedral strengthening, and branch-and-cut specifically for circulant Ramsey lower bounds at scale.

## 3. What Solution Worked

The authors developed a systematic integer programming framework with three key ingredients [s:009][s:010]. **(1) Distance-space formulation:** By restricting to circulant graphs, the coloring is determined by a distance list $D_t \subseteq \mathcal{D}_t$, reducing binary variables from $O(t^2)$ to $O(t)$ [s:009][s:020]. **(2) Turán-polytope strengthening:** The feasible region $\mathcal{R}_{m,n}(t)$ is contained in the product of two Turán polytopes $\mathcal{T}_m(t) \times \mathcal{T}_n(t)$ intersected with $b + r = \mathbf{1}$, so every valid inequality for the Turán polytope can be imported [s:032][s:033]. The authors proved a complete characterization of when Turán inequalities are facet-defining: the inequality on vertex set $S$ is facet-defining if and only if $|S| \not\equiv 0 \pmod{m-1}$ [s:038][s:039]. **(3) Branch-and-cut with circulant-aware separation:** The separation routine exploits the common-neighborhood structure of circulant graphs, combining exact and heuristic maximum-clique algorithms [s:010]. Coefficient reduction and identification of inclusion-wise minimal distance sets further shrink the inequality family [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define circulant $(m,n)$-colorings.** Place $t$ vertices on a circle; each edge gets a circulant distance $\ell_t(i,j) = \min(|i-j|, t - |i-j|)$. A circulant graph is determined by its distance list $D_t$, and a circulant 2-coloring partitions $\mathcal{D}_t$ into blue distances $D_t^b$ and red distances $D_t^r$ [s:019][s:020][s:023].
2. **Formulate as a feasibility problem in distance space.** Instead of $\binom{t}{2}$ edge variables, use $|\mathcal{D}_t| = \lfloor t/2 \rfloor$ binary variables indicating which distances are blue. The clique-free constraints become conditions on which distance subsets can form cliques [s:009][s:028].
3. **Import Turán inequalities.** Since $\mathcal{R}_{m,n}(t) \subseteq (\mathcal{T}_m(t) \times \mathcal{T}_n(t)) \cap \{b + r = \mathbf{1}\}$, every valid inequality for $\mathcal{T}_m(t)$ (e.g., clique inequalities bounding edges within any vertex subset $S$) is valid for the projected problem [s:032][s:036][s:037].
4. **Characterize facet-defining Turán inequalities.** The inequality on $S$ is facet-defining for $\mathcal{T}_m(t)$ iff $|S| \not\equiv 0 \pmod{m-1}$; when $|S| \equiv 0 \pmod{m-1}$, it is implied by the $|S|$ subset constraints of size $|S|-1$ [s:038][s:039][s:040].
5. **Apply coefficient reduction and minimal-distance-set identification.** Redundant inequalities whose support is dominated by smaller sets are removed, shrinking the constraint family [s:009].
6. **Run branch-and-cut with circulant separation.** The separation routine finds violated Turán inequalities by computing maximum cliques in the common-neighborhood structure of circulant graphs, using both exact and heuristic clique solvers [s:010].
7. **Verify certificates.** Every lower bound is accompanied by an explicit graph certificate verifiable by an exact clique solver; exact circulant Ramsey numbers are established by proving infeasibility at all larger relevant orders [s:011].

## 5. Concrete Walkthrough / Core Equation

Let us verify the circulant distance function and the complementary-distance-list property on a small example. [d:toy_check]

For $t = 17$ vertices, the circulant distance between vertices $i$ and $j$ is $\ell_{17}(i,j) = \min(|i-j|, 17 - |i-j|)$, taking values in $\{1, 2, \ldots, 8\}$. A circulant 2-coloring partitions $\mathcal{D}_{17} = \{1,\ldots,8\}$ into blue distances $D^b$ and red distances $D^r$ with $D^b \cup D^r = \mathcal{D}_{17}$ and $D^b \cap D^r = \emptyset$. The paper's Figure 2 uses $D^b_{17} = \{3,5,6,7\}$ and $D^r_{17} = \{1,2,4,8\}$, certifying $R(4,4) \geq 18$ [s:025][s:026]. We verify the complementarity and the distance function below.

```python
# [d:toy_check]
import numpy as np

t = 17
# Compute all circulant distances
distances = set()
for i in range(t):
    for j in range(i+1, t):
        d = min(abs(i - j), t - abs(i - j))
        distances.add(d)
assert distances == set(range(1, t // 2 + 1)), "Distance set mismatch"

# Verify complementary distance lists from the paper
D_b = {3, 5, 6, 7}
D_r = {1, 2, 4, 8}
D_full = set(range(1, t // 2 + 1))
assert D_b | D_r == D_full, "Union must cover all distances"
assert D_b & D_r == set(), "Blue and red must be disjoint"

# Verify clique number of blue graph is 3 (no K4 in blue)
# Build blue adjacency: edge (i,j) is blue iff dist(i,j) in D_b
def circ_dist(i, j, t):
    return min(abs(i - j), t - abs(i - j))

def has_clique(adj, k):
    n = len(adj)
    from itertools import combinations
    for S in combinations(range(n), k):
        if all(adj[a][b] for a, b in combinations(S, 2)):
            return True
    return False

adj_blue = np.zeros((t, t), dtype=bool)
for i in range(t):
    for j in range(i+1, t):
        if circ_dist(i, j, t) in D_b:
            adj_blue[i][j] = adj_blue[j][i] = True

assert not has_clique(adj_blue, 4), "Blue graph should have clique number 3"
assert has_clique(adj_blue, 3), "Blue graph should have a K3"

# Same check for red
adj_red = np.zeros((t, t), dtype=bool)
for i in range(t):
    for j in range(i+1, t):
        if circ_dist(i, j, t) in D_r:
            adj_red[i][j] = adj_red[j][i] = True

assert not has_clique(adj_red, 4), "Red graph should have clique number 3"
assert has_clique(adj_red, 3), "Red graph should have a K3"
```

This confirms that $D^b_{17} = \{3,5,6,7\}$ and $D^r_{17} = \{1,2,4,8\}$ form a valid $(4,4)$-coloring of $K_{17}$, certifying $R(4,4) \geq 18$ [s:025][s:026].

## 6. Verification & Where It Breaks

**Verification.** Every lower bound produced by the framework is accompanied by an explicit circulant graph certificate (a distance list) that can be independently verified with an exact clique solver [s:011]. For exact circulant Ramsey numbers, the authors prove infeasibility of the integer program at all larger relevant orders, establishing tightness within the circulant class [s:011]. The facet-defining characterization of Turán inequalities (condition $|S| \not\equiv 0 \pmod{m-1}$) is proved with a closed-form dual solution, giving a rigorous polyhedral foundation [s:038][s:039][s:041][s:042].

**Where it breaks.** The circulant restriction means $R_C(m,n) \leq R(m,n)$, so the method can only produce lower bounds, never upper bounds [s:027]. The separation problem for the strengthened formulation remains NP-hard, as it reduces to maximum-clique on circulant graphs [s:010]. The approach also cannot capture non-circulant colorings, which may achieve better lower bounds for some parameters. For diagonal Ramsey numbers like $R(5,5)$ or $R(6,6)$, the search space of circulant distance lists remains enormous, and the branch-and-cut may not close the gap within practical time [s:006][s:008].
