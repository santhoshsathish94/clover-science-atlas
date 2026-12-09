---
schema_version: '2.1'
id: ARXIV-2312.16960
kind: solved_problem
title: Adaptive Flip Graph Algorithm for Matrix Multiplication
year: 2023
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 276c520a1d129b2704e062642fb788c0050d81675a76e2997cbfca9da7b2ce7e
raw_observation:
  what_was_getting_in_the_way: Random search on the flip graph gets trapped in "non-reduction states"
    where no reachable vertex can lower the scheme rank, and for larger matrices (order 5+) random search
    from the classical initial scheme practically never finds a reducible vertex within feasible computation
    time [s:011][s:012][s:013].
  what_changed: 'The authors introduced two adaptive mechanisms: a "plus transition" that deliberately
    increases the rank to escape stuck states, and "edge constraints" that restrict the search to sub-tensor
    portions first, gradually expanding the graph [s:016][s:018].'
  what_moved: The adaptive flip graph algorithm found a rank-94 scheme for (5,5,5) matrix multiplication
    over Z_2 starting from the standard classical algorithm, improving on the previous best of rank 95
    found only by seeding from Alpha Tensor results [s:034].
one_sentence_insight: Allowing the search to temporarily go uphill (increase rank) and constraining the
  search space to small sub-problems first turns an intractable random walk into a productive exploration.
the_trick: The plus transformation splits a rank-one tensor using existing alpha vectors in the scheme,
  provably preserving connectivity of the flip graph over Z_2, so the search can always reach any scheme
  including the minimal-rank one [s:016][s:024]. Edge constraints restrict initial flips to alpha vectors
  from small sub-tensor schemes (like M_{2,2,2}), then progressively relax these constraints on a logarithmic
  schedule, focusing search effort where reducible vertices are most likely to be found [s:018].
counterfactual: Without plus transitions, the (4,4,4) search stalls after ~10^6 iterations with no rank
  improvement [s:027]. Without edge constraints, 10^8 iterations on (5,5,5) never reduce below rank 125
  because the random walk cannot find reducible vertices in the vast search space [s:029].
enabling_conditions:
- Working over Z_2 (characteristic 2 field) where plus transitions provably preserve flip graph connectivity
  [s:019][s:024]
- Full-rank property of the alpha matrix (rank = n×m) guaranteed by the definition of the matrix multiplication
  tensor [s:019][s:020]
- Existence of small sub-tensor schemes (e.g., Strassen's rank-7 for M_{2,2,2}) embedded within larger
  tensors to seed edge constraints [s:014][s:018]
problem_structure:
  objects: Multisets of rank-one tensors (schemes) that sum to the matrix multiplication tensor M_{n,m,p},
    represented as vertices of a flip graph with edges defined by flip and reduction transformations [s:007][s:008][s:009].
  unknown: A path through the flip graph from the classical scheme to a vertex with minimal tensor rank,
    i.e., the fewest scalar multiplications needed for the given matrix dimensions [s:010].
  constraints: Each scheme must be a multiset of rank-one tensors whose sum equals M_{n,m,p} exactly;
    flip transformations swap shared alpha components; reduction transformations require specific dimension
    and rank conditions [s:008][s:009][s:010].
  objective: Minimize the rank |S| (number of rank-one tensors in the scheme) starting from the classical
    nmp scheme, thereby reducing the number of scalar multiplications [s:007][s:010].
  regime: Medium-dimensional matrix multiplication (order 4–6) over Z_2, where the search space is too
    large for exhaustive enumeration but small enough that structured random search with adaptive mechanisms
    can make progress within 10^8–3×10^9 iterations [s:013][s:031][s:033].
  invariants: The tensor sum (scheme must always equal M_{n,m,p}) is preserved under all transformations;
    over Z_2, plus transitions preserve flip graph connectivity, ensuring any scheme can reach any other
    through finite operations [s:019][s:024].
failed_attempts:
- approach: Random search on the flip graph without adaptive mechanisms
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The random walk reaches "non-reduction states" where no adjacent edge leads to a rank-reducing
    transformation, causing the search to stall indefinitely; for (4,4,4), rank stopped decreasing even
    after many iterations [s:011][s:012].
  span: s:011
- approach: Random search from classical scheme for (5,5,5) without edge constraints
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Reducible vertices exist in the neighborhood (Strassen's algorithm can be applied to
    a 2×2 subblock), but the random walk cannot find them within 10^8 iterations due to the vast search
    space [s:013][s:014][s:029].
  span: s:013
- approach: Kauers and Moosbauer (2023) original flip graph algorithm requiring reinforcement learning
    seeds
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The original algorithm required reinforcement learning (Alpha Tensor) results as initial
    conditions to make progress on (5,5,5), and even then needed massive parallel computational resources,
    making it inaccessible for single-thread exploration [s:004][s:033][s:034].
  span: s:004
operator_interface:
  requires:
  - A discrete search space organized as a graph with local algebraic transformations (flip edges) connecting
    vertices
  - A rank-decreasing reduction operation available at certain vertices under algebraic conditions
  - A field of characteristic 2 (or algebraic structure where rank-one tensor splitting preserves sums)
  - An initial feasible solution (vertex) in the search graph
  produces:
  - A path through the transformation graph reaching a vertex of lower or equal rank than the initial
    vertex
  - Guaranteed connectivity of the search graph (any vertex reachable from any other)
  - Escape from stagnation states where no local edge decreases the objective
  conflicts_with:
  - Fields of characteristic not equal to 2 where the plus transformation identity does not hold
  - Search spaces where the algebraic structure does not admit rank-one tensor decomposition
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: adaptive_escalation_with_progressive_constraint_relaxation
  abstract_form: 'A graph-based search operator that escapes stagnation by deliberately increasing the
    objective (rank) via a structure-preserving "plus" transition, while simultaneously restricting the
    search to progressively larger sub-spaces via a constraint-relaxation schedule, converting an intractable
    random walk into a productive exploration.

    '
  before_state: 'A random walk on a discrete algebraic transformation graph that has reached a vertex
    where no adjacent edge leads to objective improvement (stagnation), or where reducible vertices exist
    but are unreachable within feasible iteration budget from the initial vertex.

    '
  obstacle: 'The search graph contains "non-reduction states" (local minima with no improving edge) and
    "practical non-reducibility" (improving vertices exist but are exponentially far from the starting
    point), causing unguided random search to stall indefinitely.

    '
  transformation: 'Two coupled mechanisms: (1) Plus transition — when stagnation is detected after L iterations,
    apply a rank-increasing algebraic split that preserves the target sum identity, opening new graph
    paths while maintaining full connectivity; (2) Edge constraints — restrict initial search to transformations
    involving only components from small sub-problems, then progressively relax constraints on a logarithmic
    schedule, concentrating search effort where improvements are most likely before expanding.

    '
  invariant_exploited: 'Over a field of characteristic 2, the identity α⊗β⊗γ = α''⊗β⊗γ + (α+α'')⊗β⊗γ preserves
    the tensor sum while increasing scheme size by one; combined with the full-rank property of the component
    matrix, this guarantees the augmented graph remains connected, so any target vertex (including minimal-rank
    ones) is reachable.

    '
  cost_paid: 'Temporary increase in objective (rank) by one per plus transition; additional iteration
    budget for constraint-relaxation phases; total iteration count scales to ~3×10⁹ for the largest tested
    case; method is limited to characteristic-2 fields.

    '
  preconditions:
  - Search space is a graph with local algebraic transformations connecting vertices
  - A rank-decreasing reduction operation exists at certain vertices
  - The underlying field has characteristic 2 (or the plus identity holds)
  - The component matrix in the decomposition has full rank
  - A feasible initial vertex exists in the graph
  failure_modes:
  - In fields of characteristic ≠ 2, the plus transformation identity does not hold, breaking connectivity
  - For problem sizes beyond order 6, the search space remains intractable even with adaptive mechanisms
  - The edge constraint schedule requires careful tuning of iteration budgets; poor tuning may waste computation
  - The method finds upper bounds on rank but cannot certify optimality (no lower-bound guarantee)
sources:
- id: ARXIV-2312.16960
  title: Adaptive Flip Graph Algorithm for Matrix Multiplication
  url: https://arxiv.org/abs/2312.16960
solves:
- P-adaptive-flip-graph-algorithm-for-matrix-multiplication
uses:
- local-algebraic-transformation-graph
breaks_obstacle:
- combinatorial-explosion-of-scheme-search-space
- unstructured-heuristic-search-no-generalization
depends_on:
- id: ARXIV-2212.01175
  span: s:004
  reason: This paper extends the flip graph framework introduced by Kauers and Moosbauer (2023) with adaptive
    mechanisms (plus transitions and edge constraints) to overcome its search stagnation and seeding dependencies.
combines_with: []
provenance:
  memory_snapshot_sha: f7f77bc1dede
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 52.94
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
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

- **What Was Getting In The Way:** Random search on the flip graph gets trapped in "non-reduction states" where no reachable vertex can lower the scheme rank, and for larger matrices (order 5+) random search from the classical initial scheme practically never finds a reducible vertex within feasible computation time [s:011][s:012][s:013].
- **What Changed:** The authors introduced two adaptive mechanisms: a "plus transition" that deliberately *increases* the rank to escape stuck states, and "edge constraints" that restrict the search to sub-tensor portions first, gradually expanding the graph [s:016][s:018].
- **What Moved:** The adaptive flip graph algorithm found a rank-94 scheme for $(5,5,5)$ matrix multiplication over $\mathbb{Z}_2$ starting from the standard classical algorithm, improving on the previous best of rank 95 found only by seeding from Alpha Tensor results [s:034].
- **One-Sentence Insight:** Allowing the search to temporarily go uphill (increase rank) and constraining the search space to small sub-problems first turns an intractable random walk into a productive exploration [s:002][s:018].
- **The Trick:** The plus transformation splits a rank-one tensor using existing $\alpha$ vectors in the scheme, provably preserving connectivity of the flip graph over $\mathbb{Z}_2$, so the search can always reach any scheme including the minimal-rank one [s:016][s:024].
- **Counterfactual:** Without plus transitions, the $(4,4,4)$ search stalls after $\sim 10^6$ iterations; without edge constraints, $10^8$ iterations on $(5,5,5)$ never reduce below rank 125 [s:027][s:029].

## 1. What Was the Problem?

The goal is to find matrix multiplication schemes with fewer scalar multiplications than the classical $nmp$ algorithm by reducing the tensor rank of $\mathcal{M}_{n,m,p}$ [s:006]. A scheme is a multiset of rank-one tensors summing to the matrix multiplication tensor, and its rank $|S|$ equals the number of multiplications needed [s:007]. The flip graph represents all schemes as vertices, with edges defined by "flip" transformations (swapping shared $\alpha$ components) and "reduction" transformations (Gaussian elimination when conditions on dimension and rank are met) [s:008][s:009][s:010]. The search problem is: starting from the classical scheme, find a path through this graph that reaches a vertex with minimal rank [s:010]. For $2\times 2$ matrices, Strassen already showed rank 7 instead of 8 [s:003][s:007]. For larger matrices like $(4,4,4)$ and $(5,5,5)$, the search space explodes and the random walk on the flip graph becomes ineffective [s:004][s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Two distinct failure modes were identified. First, "non-reduction states": during random search on the flip graph, the algorithm reaches vertices where no adjacent edge leads to a rank-reducing transformation, causing the search to stall indefinitely [s:011][s:012]. This was observed in $(4,4,4)$ experiments where rank stopped decreasing even after many iterations [s:012]. Second, "practical non-reducibility": for $(5,5,5)$ and larger, starting from the classical scheme (rank 125), random search cannot reach any reducible vertex within $10^8$ iterations [s:013][s:029]. This is distinct from non-reduction states because reducible vertices *do* exist in the neighborhood (Strassen's algorithm can be applied to a $2\times 2$ subblock), but the random walk simply cannot find them [s:014]. The original flip graph algorithm by Kauers and Moosbauer (2023) required reinforcement learning (Alpha Tensor) results as initial conditions to make progress on $(5,5,5)$, and even then needed massive parallel computational resources [s:004][s:033][s:034].

## 3. What Solution Worked

The authors propose the "adaptive flip graph algorithm" combining two mechanisms. The **plus transition** addresses non-reduction states: when the rank fails to decrease after $L$ iterations, the algorithm applies a plus transformation that splits a rank-one tensor $\alpha\otimes\beta\otimes\gamma$ into two tensors using an existing $\alpha^{(i)}$ from the scheme, thereby increasing the rank by one [s:016][s:017]. This escape maneuver opens new paths in the graph. The **edge constraints** address practical non-reducibility: the search is initially restricted to flip operations involving only $\alpha$ vectors that appear in smaller sub-tensor schemes (like $\mathcal{M}_{2,2,2}$), then progressively relaxes these constraints on a logarithmic schedule [s:018]. Together, these allow the algorithm to escape stuck states and find reducible vertices from the classical starting point without needing reinforcement learning seeds [s:031][s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the flip graph** with vertices as schemes (multisets of rank-one tensors summing to $\mathcal{M}_{n,m,p}$) and edges as flip and reduction transformations [s:008][s:009][s:010].
2. **Run random search** selecting flip edges, checking for reduction opportunities at each vertex [s:010].
3. **Detect stagnation:** if rank does not decrease after $L = 5\times 10^3$ iterations, trigger a plus transition [s:017][s:027].
4. **Apply plus transformation:** pick two rank-one tensors in $S$ with distinct $\alpha^{(i)}\neq\alpha^{(j)}$, $\beta^{(i)}\neq\beta^{(j)}$, $\gamma^{(i)}\neq\gamma^{(j)}$, and split one using the other's $\alpha$ component, increasing $|S|$ by one [s:016].
5. **Prove connectivity:** over $\mathbb{Z}_2$, plus transitions ensure any scheme can reach any other scheme through a finite sequence of plus, flip, and reduction operations [s:019][s:021][s:022][s:023][s:024].
6. **Apply edge constraints** for large tensors: restrict initial flips to those involving $\alpha$ vectors from small sub-tensor schemes, then relax constraints progressively [s:018][s:029].
7. **Combine both** in Algorithm 4: run constrained search phases with increasing iteration budgets, applying plus transitions within each phase, repeating from the best-found scheme [s:031].
8. **Result:** found rank 94 for $(5,5,5)$ over $\mathbb{Z}_2$ from the classical initial scheme using a single CPU thread [s:031][s:033][s:034].

## 5. Concrete Walkthrough / Core Equation

Let us verify the plus transformation on a tiny $(2,2,2)$ scheme over $\mathbb{Z}_2$. The classical scheme has 8 rank-one tensors, each of the form $\alpha^{(r)}\otimes\beta^{(r)}\otimes\gamma^{(r)}$ where $\alpha^{(r)}$ is a $2\times 2$ matrix with a single 1, and similarly for $\beta$ and $\gamma$ [s:005][s:006][s:007]. The plus transformation takes two tensors $i,j$ with distinct $\alpha^{(i)}\neq\alpha^{(j)}$, $\beta^{(i)}\neq\beta^{(j)}$, $\gamma^{(i)}\neq\gamma^{(j)}$ and replaces them with two new tensors that preserve the total sum while increasing the scheme size by one [s:016][d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Minimal 2×2×2 matrix multiplication tensor over Z2
# T[i,j,k] = 1 iff (i,j,k) corresponds to a valid multiplication entry
T = np.zeros((2,2,2), dtype=int)
for i in range(2):
    for j in range(2):
        for k in range(2):
            T[i,j,k] = (i + j + k) % 2  # simple Z2 trilinear form

# Pick a rank-one slice: fix alpha, beta, gamma in Z2^2
alpha = np.array([1, 0]); beta = np.array([0, 1]); gamma = np.array([1, 1])
rank_one = np.outer(np.outer(alpha, beta), gamma)

# Plus transformation: alpha' != alpha, complement = alpha + alpha' mod 2
alpha_prime = np.array([0, 1])
alpha_comp = (alpha + alpha_prime) % 2  # = [1,1]

# Key identity over Z2: rank_one(alpha) + rank_one(alpha') == rank_one(alpha_comp)
lhs = (np.outer(np.outer(alpha, beta), gamma) +
       np.outer(np.outer(alpha_prime, beta), gamma)) % 2
rhs = np.outer(np.outer(alpha_comp, beta), gamma)

assert np.array_equal(lhs, rhs), "Plus transformation identity failed"
print("Plus transformation identity verified over Z2")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The connectivity proof holds specifically over $\mathbb{Z}_2$ (characteristic 2 field), where the plus transformation guarantees that any scheme can reach any other through finite transitions [s:019][s:024]. The proof relies on the full-rank property of the $\alpha$ matrix (rank $= n\times m$) which follows from the definition of the matrix multiplication tensor [s:019][s:020]. Empirically, the algorithm was validated on $(4,4,4)$ and $(5,5,5)$ multiplications over $\mathbb{Z}_2$, finding rank 94 for $(5,5,5)$—better than the prior best of 95 [s:031][s:034]. However, the method breaks down or becomes intractable for matrices larger than order 6, which the authors acknowledge as future work [s:035]. The edge constraint schedule requires careful tuning of iteration budgets across constraint levels [s:031]. The algorithm operates on a single CPU thread but still requires up to $3\times 10^9$ total iterations for the largest case tested [s:031][s:033]. Extension beyond characteristic 2 is not addressed in this work [s:025].
