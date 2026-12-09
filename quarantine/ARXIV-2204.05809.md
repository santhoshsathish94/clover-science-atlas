---
schema_version: '2.1'
id: ARXIV-2204.05809
kind: solved_problem
title: 1-Extendability of independent sets
year: 2022
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 65699c3977f68e339b80c0ee650f77a2eaa85744c305e423af90319d6bbde8cb
one_sentence_insight: Deciding whether every vertex of a graph belongs to some maximum independent set
  is provably harder than finding a single maximum independent set, even on restricted graph families.
the_trick: 'A neighborhood-complement lemma reduces the global question "does vertex v appear in some
  MIS?" to a local subproblem: check whether the induced subgraph G[V \ N(v)] still contains an independent
  set of size α(G). This turns one hard optimization into n independent MIS queries on smaller graphs,
  enabling Turing reductions that inherit all known polynomial-time and FPT results from MIS on hereditary
  graph classes.'
counterfactual: Without the neighborhood-complement lemma, verifying 1-extendability would require enumerating
  all maximum independent sets directly—an exponential blow-up with no structural handle—and the tight
  ETH lower bound of 2^{o(n)} would lack a matching algorithmic framework.
enabling_conditions:
- Neighborhood-complement lemma providing exact lossless reduction from vertex-membership to induced-subgraph
  MIS
- Hereditary graph class structure allowing inheritance of poly-time MIS algorithms
- Linear reduction from 3-SAT via gadget construction G^+_r for ETH lower bound
- Reduction from k-Multicolored Independent Set for complexity gap proof
problem_structure:
  objects: Finite undirected graphs G = (V, E), their maximum independent sets (MIS), and induced subgraphs
    G[V \ N(v)] obtained by removing a vertex and its neighbors.
  unknown: Whether every vertex v ∈ V belongs to at least one MIS of G, i.e., whether G is 1-extendable
    (also called a B-graph).
  constraints: The graph may belong to restricted classes (planar, subcubic, unit disk, bipartite, chordal,
    claw-free, P6-free). The decision must hold for all vertices simultaneously, creating a global coverage
    requirement over n local subproblems.
  objective: Determine the exact computational complexity (NP-hardness, ETH lower bound, parameterized
    hardness) of 1-extendability recognition, and characterize the complexity gap between 1-extendability
    and MIS.
  regime: General finite graphs with n vertices; restricted subclasses include planar subcubic graphs,
    unit disk graphs, bipartite graphs, and hereditary classes where MIS is polynomial-time solvable.
  invariants: The independence number α(G) is invariant across the reduction; the neighborhood-complement
    lemma preserves α exactly, ensuring the Turing reduction is lossless.
failed_attempts:
- approach: Direct enumeration of all maximum independent sets to check vertex coverage
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Enumerating all MISs requires exponential time with no structural handle, making it impossible
    to verify the global coverage condition that every vertex appears in some MIS.
  span: s:038
- approach: Applying polynomial-time MIS algorithms directly to decide 1-extendability
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A polynomial-time MIS algorithm on a hereditary class does not automatically yield a
    polynomial-time 1-extendability algorithm, because the latter requires solving MIS on n different
    induced subgraphs G[V \ N(v)], and the two problems can diverge sharply in complexity.
  span: s:030
- approach: Exploiting bipartite perfect matching structure for general graphs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Dean and Zito showed bipartite 1-extendable graphs can be recognized in polynomial time
    via perfect matchings, but no general algorithmic framework existed for arbitrary graph classes.
  span: s:005
operator_interface:
  requires:
  - A finite discrete structure with a well-defined notion of neighborhood and independent set (or matching)
    of maximum size
  - A decision problem decomposable into per-element local subproblems via a complement or restriction
    operation
  - Access to an oracle or algorithm for the base optimization problem on induced substructures
  produces:
  - A Turing reduction from a global coverage/extendability decision problem to n instances of the base
    optimization problem on smaller substructures
  - A tight ETH lower bound (2^{o(n)}) for the coverage problem when the base problem is ETH-hard
  - A complexity separation proving the coverage property does not simplify the base optimization problem
  conflicts_with:
  - When the base optimization problem is already NP-hard on the same graph class, the reduction yields
    n NP-hard subproblems with no polynomial-time gain
  - When the neighborhood-complement subgraph is not in the same hereditary class as the original graph,
    inherited polynomial-time results do not transfer
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A global coverage property (every element appears in some optimal solution) is reduced
    to n local subproblems by restricting the structure to the complement of each element''s neighborhood,
    turning a single optimization into a family of smaller optimizations on induced substructures.

    '
  before_state: 'A finite combinatorial structure with a global optimization objective and a coverage
    requirement that every element must appear in at least one optimal solution.

    '
  obstacle: 'The global coverage condition requires verifying membership across all optimal solutions
    simultaneously, which naively demands exponential enumeration of all optimal solutions with no structural
    handle for decomposition.

    '
  transformation: 'For each element v, remove v and all its neighbors from the structure, then solve the
    base optimization problem on the remaining induced substructure; v satisfies the coverage condition
    if and only if the induced substructure admits an optimal solution of the same size as the global
    optimum.

    '
  invariant_exploited: 'The neighborhood-complement identity: an element belongs to an independent set
    of size k if and only if the subgraph excluding its closed neighborhood contains an independent set
    of size k, which is an exact lossless equivalence with no approximation gap.

    '
  cost_paid: 'n separate invocations of the base optimization problem on induced subgraphs (each potentially
    smaller but still hard), yielding a Turing reduction rather than a many-one reduction; the ETH lower
    bound of 2^{o(n)} is paid as a tight unconditional barrier.

    '
  preconditions:
  - The structure supports a well-defined neighborhood operator and induced subgraph restriction
  - The base optimization problem (e.g., maximum independent set) is well-defined on all induced substructures
  - The coverage threshold equals the global optimum size (not a smaller target)
  failure_modes:
  - If the base problem is NP-hard on the induced subgraph class, the reduction does not yield a polynomial-time
    algorithm for the coverage problem
  - The converse direction (poly-time coverage implies poly-time base optimization on a hereditary class)
    may fail, leaving a complexity gap
  - On geometric or restricted graph classes where induced subgraphs leave the class, inherited algorithmic
    results do not transfer
sources:
- id: ARXIV-2204.05809
  title: 1-Extendability of independent sets
  url: https://arxiv.org/abs/2204.05809
solves:
- P-1-extendability-of-independent-sets
uses:
- neighborhood-complement-subproblem-reduction
- linear-reduction-hardness-amplification
breaks_obstacle:
- global-coverage-verification-without-enumeration
- complexity-gap-between-optimization-and-coverage
depends_on: []
combines_with:
- ARXIV-2503.17387
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 57.62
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
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Deciding whether every vertex of a graph belongs to a maximum independent set (1-extendability) is a problem that sits tantalizingly close to Maximum Independent Set yet is provably harder in a complexity sense, with NP-hardness persisting even on 1-extendable graph families [s:003][s:019].
- **The Trick:** A neighborhood-complement lemma reduces checking whether a vertex lies in an independent set of size $k$ to finding an independent set of size $k$ in the graph $G[V \setminus N(v)]$, turning a global coverage question into $n$ local subproblems [s:030].
- **Counterfactual:** Without this lemma, one would need to enumerate all MISs directly—an exponential blow-up with no structural handle—and the tight ETH lower bound of $2^{o(n)}$ would have no matching algorithmic framework [s:038].

## 1. What Was the Problem?
The problem is **1-Extendability**: given a graph $G$, decide whether every vertex belongs to at least one maximum independent set (MIS) of $G$ [s:026]. This concept, originally called B-graphs, was introduced by Berge in 1970 and has since been studied mostly for structural properties [s:005]. The motivation is concrete: in CSMA/CA wireless networks, the conflict graph models which nodes can transmit simultaneously, and a vertex not belonging to any MIS suffers starvation—its throughput drops to near zero when the transmission-to-listen ratio $\theta$ is large [s:008][s:016][s:017]. Ensuring 1-extendability of the conflict graph is therefore essential for fairness in Wi-Fi network design [s:018]. The computational complexity of recognizing 1-extendable graphs was an open question [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work established that 1-extendability is closely related to Maximum Independent Set but the relationship was not fully characterized algorithmically [s:019]. Dean and Zito showed that bipartite 1-extendable graphs can be recognized in polynomial time via perfect matchings, but no general algorithmic framework existed [s:005]. The bottleneck is that 1-extendability requires checking a **global** coverage condition—every single vertex must appear in some MIS—while MIS itself is a **single optimization** problem. A polynomial-time MIS algorithm on a hereditary class does not automatically yield a polynomial-time 1-extendability algorithm, because the latter requires solving MIS on $n$ different induced subgraphs $G[V \setminus N(v)]$ [s:030][s:031]. Moreover, the two problems can diverge sharply: there exist 1-extendable graphs where MIS remains NP-hard, meaning the structural property of being 1-extendable does not simplify the MIS problem itself [s:003][s:019].

## 3. What Solution Worked
The authors developed three key results [s:024]:

1. **Neighborhood-complement reduction (Lemma):** A vertex $v$ belongs to an independent set of size $k$ in $G$ if and only if $G[V \setminus N(v)]$ contains an independent set of size $k$ [s:030]. This gives a Turing reduction from 1-extendability to MIS on induced subgraphs, inheriting all polynomial-time and FPT results from MIS on hereditary classes [s:031].

2. **ETH lower bound:** A linear reduction from 3-SAT via a graph construction $G^+_r$ proves that 1-extendability cannot be solved in $2^{o(n)}$ time unless ETH is false [s:037][s:020].

3. **Complexity gap:** MIS remains NP-hard even restricted to 1-extendable graphs, shown by reduction from $k$-Multicolored Independent Set [s:041][s:042].

Additionally, NP-hardness was established for planar subcubic graphs and unit disk graphs [s:021], and the parameterized version is W[1]-hard but admits a polynomial kernel on planar or $K_r$-free graphs [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **State the decision problem:** Given graph $G$, does every vertex belong to some MIS? [s:026]
2. **Apply the neighborhood-complement lemma:** For each vertex $v$, check whether $G[V \setminus N(v)]$ has an independent set of size $\alpha(G)$—if yes for all $v$, then $G$ is 1-extendable [s:030].
3. **Inherit positive results:** On hereditary classes where MIS is poly-time (perfect graphs, chordal graphs, claw-free graphs, $P_6$-free graphs), 1-extendability is also poly-time [s:031].
4. **Construct the ETH-hardness reduction:** Build $G^+_r$ by adding an independent set $S$ of size $|V|-r$, pendant vertices $\pi_v$ for each $v \in V$, and all edges between $S$ and $T = \{\pi_v\}$ [s:033]. Then $G^+_r$ is 1-extendable iff $\alpha(G) = r$ [s:034], giving a linear reduction from MIS (ETH-hard) to 1-extendability [s:037].
5. **Prove the complexity gap:** Reduce from $k$-Multicolored Independent Set to MIS restricted to 1-extendable graphs, showing the two problems are not equivalent in complexity [s:041][s:042].
6. **Establish NP-hardness on restricted classes:** Prove NP-hardness on planar subcubic graphs and unit disk graphs [s:021].

## 5. Concrete Walkthrough / Core Equation
Consider the 5-vertex path $P_5$: vertices $\{1,2,3,4,5\}$ with edges $\{12, 23, 34, 45\}$ [s:017]. The MIS is $\{1,3,5\}$ of size 3. Vertex 2 does **not** belong to any MIS (removing its neighbors 1 and 3 leaves $\{4,5\}$, whose MIS has size 1 < 3), so $P_5$ is **not** 1-extendable [s:017]. In contrast, the 4-vertex path $P_4$ has MIS $\{1,4\}$ of size 2, and every vertex belongs to some MIS of size 2, so $P_4$ **is** 1-extendable [s:017].

```python
# [d:toy_check]
import numpy as np
from itertools import combinations

def max_independent_set(adj, n):
    best = []
    for size in range(n, 0, -1):
        for S in combinations(range(n), size):
            if all(not adj[i][j] for i, j in combinations(S, 2)):
                best = list(S)
                break
        if best:
            break
    return best

def is_one_extendable(adj, n):
    alpha = len(max_independent_set(adj, n))
    for v in range(n):
        # Check if v belongs to some MIS of size alpha
        # Equivalent: G[V \ N(v)] has independent set of size alpha
        non_nbrs = [u for u in range(n) if u != v and not adj[v][u]]
        sub_adj = [[adj[i][j] for j in non_nbrs] for i in non_nbrs]
        sub_alpha = len(max_independent_set(sub_adj, len(non_nbrs)))
        if sub_alpha < alpha:
            return False
    return True

# P4: path on 4 vertices (0-1-2-3)
# MIS = {0,3} of size 2
# Vertex 1: non-neighbors = {3}, sub_alpha = 1 < 2 -> NOT 1-extendable
# Vertex 2: non-neighbors = {0}, sub_alpha = 1 < 2 -> NOT 1-extendable
# So P4 is NOT 1-extendable (vertices 1 and 2 are not in any MIS)
adj4 = np.array([[0,1,0,0],[1,0,1,0],[0,1,0,1],[0,0,1,0]])
assert is_one_extendable(adj4, 4) == False, "P4 is NOT 1-extendable"

# P5: path on 5 vertices (0-1-2-3-4)
# MIS = {0,2,4} of size 3
# Vertex 1: non-neighbors = {3,4}, sub_alpha = 1 < 3 -> NOT 1-extendable
# So P5 is NOT 1-extendable
adj5 = np.array([[0,1,0,0,0],[1,0,1,0,0],[0,1,0,1,0],[0,0,1,0,1],[0,0,0,1,0]])
assert is_one_extendable(adj5, 5) == False, "P5 is NOT 1-extendable"

# Triangle K3: MIS = {any single vertex} of size 1
# Every vertex belongs to some MIS of size 1 -> 1-extendable
adj3 = np.array([[0,1,1],[1,0,1],[1,1,0]])
assert is_one_extendable(adj3, 3) == True, "K3 is 1-extendable"

# Empty graph on 3 vertices: MIS = {0,1,2} of size 3
# Every vertex belongs to the unique MIS -> 1-extendable
adj_empty = np.array([[0,0,0],[0,0,0],[0,0,0]])
assert is_one_extendable(adj_empty, 3) == True, "Empty graph is 1-extendable"
```

## 6. Verification & Where It Breaks
The ETH lower bound ($2^{o(n)}$) is tight—matched by a brute-force algorithm enumerating all subsets [s:038]. The neighborhood-complement lemma is exact and lossless, so the Turing reduction to MIS is correct on all graph classes [s:030]. However, the converse direction—whether poly-time 1-extendability implies poly-time MIS on a hereditary class—remains **open** [s:032]. The complexity gap result (Theorem showing MIS is NP-hard on 1-extendable graphs) means that knowing a graph is 1-extendable does **not** help solve MIS efficiently [s:041]. On the parameterized side, the problem is W[1]-hard parameterized by $k$ (asking whether every vertex belongs to an independent set of size $\geq k$), ruling out FPT algorithms in general, though polynomial kernels exist for planar and $K_r$-free graphs [s:022]. The unit disk graph hardness result is particularly significant for wireless network applications, as it shows that even the natural geometric model for CSMA/CA networks does not admit efficient recognition [s:021][s:009].
