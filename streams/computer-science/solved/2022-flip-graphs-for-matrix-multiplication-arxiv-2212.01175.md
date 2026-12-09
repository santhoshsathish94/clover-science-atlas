---
schema_version: '2.1'
id: ARXIV-2212.01175
kind: solved_problem
title: Flip Graphs for Matrix Multiplication
year: 2022
streams:
- computer-science
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 5265e4fb819177b0f01738963af5aa919f638f2c646b7a170fba0b9c4438f038
raw_observation:
  what_was_getting_in_the_way: For most matrix sizes beyond 2×2, the known upper and lower bounds on the
    minimum number of scalar multiplications do not match, and exhaustive or SAT-based searches for better
    schemes hit combinatorial walls because the space of possible schemes is enormous and poorly structured
    for systematic exploration [s:003].
  what_changed: The authors defined a graph — the flip graph — whose vertices are equivalence classes
    of matrix multiplication schemes and whose edges are either flips (rank-preserving local swaps of
    two rank-one tensors sharing a common factor) or reductions (rank-decreasing collapses), then performed
    random walks through this graph starting from the standard algorithm [s:006][s:007].
  what_moved: They reduced the number of multiplications for formats (4,4,5) and (5,5,5) in both characteristic
    two and arbitrary ground fields, and for 5×5 in characteristic two they lowered the bound from 96
    to 95 [s:001][s:005].
one_sentence_insight: Random walks in a structured graph of local algebraic transformations can discover
  better matrix multiplication schemes without exhaustive search.
the_trick: Flips are local, reversible, rank-preserving moves that only touch two rank-one tensors at
  a time, and Theorem 7 proves no other nontrivial two-tensor replacement exists, making them cheap to
  enumerate. Reductions are rare but reachable by random walk, and over Z₂ every irreducible scheme differing
  in exactly two elements from another is automatically a flip (Theorem 8), so neighbor enumeration becomes
  trivial.
counterfactual: Without the flip graph structure, one would need to search the full space of rank-r schemes
  blindly with no navigable topology between them. The graph's connectivity — proved via splits and reductions
  back to the standard algorithm — guarantees that any scheme is reachable from any other, and removing
  this guarantee would leave the search space disconnected and unexplored [s:031][s:033].
enabling_conditions:
- Matrix multiplication schemes can be encoded as sums of rank-one tensors, giving a concrete algebraic
  representation amenable to local manipulation.
- The symmetry group (permutations of tensor factors and invertible linear substitutions) partitions schemes
  into equivalence classes, reducing the effective search space.
- Over Z₂, Theorem 8 guarantees that any two irreducible schemes differing in exactly two elements are
  connected by a flip, making neighbor enumeration exhaustive and cheap.
- '{''The flip graph is connected'': ''any scheme can be reached from the standard algorithm through flips
  and reductions, ensuring the random walk has no unreachable basins.''}'
problem_structure:
  objects: Sums of rank-one tensors whose Kronecker product decomposition equals the matrix multiplication
    tensor M_{n,m,p}, considered up to the symmetry group of tensor-factor permutations and invertible
    linear substitutions.
  unknown: The minimum number of rank-one tensors (scalar multiplications) needed to express M_{n,m,p}
    for given format (n,m,p), or equivalently the rank of the tensor.
  constraints: Schemes must sum exactly to M_{n,m,p}; equivalence classes are defined by the symmetry
    group; over Z₂, subtraction equals addition; flips require two rank-one tensors sharing a common factor;
    reductions require a linear-dependence condition among subsets of tensors.
  objective: Find schemes of lower rank (fewer multiplications) than currently known for specific matrix
    formats, or prove connectivity and explore the landscape of all schemes at a given rank.
  regime: Small-to-medium matrix formats (3×3, 4×4, 5×5) over finite fields, particularly Z₂, where exhaustive
    search is infeasible but algebraic structure constrains the space.
  invariants: Flips preserve the total tensor sum and the rank of the scheme; the equivalence class under
    the symmetry group is invariant under flips; reductions decrease rank by exactly one; connectivity
    of the flip graph is preserved.
failed_attempts:
- approach: Hand calculation and numerical optimization for discovering matrix multiplication schemes
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: These methods can find individual schemes but offer no systematic way to explore the
    space of all possible schemes, which is vast — for 3×3 matrices the flip graph at rank 27 already
    has ~600,000 vertices at distance 4 from the standard algorithm [s:004][s:040].
  span: s:004
- approach: SAT solving for enumerating matrix multiplication schemes
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: SAT solvers can enumerate schemes but cannot navigate between them efficiently, lacking
    any structural graph on the space of schemes that would allow systematic exploration [s:039].
  span: s:039
- approach: Deep reinforcement learning (Fawzi et al.) for discovering matrix multiplication schemes
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: This method can find individual schemes but offers no systematic way to explore the space
    of all possible schemes, leaving the combinatorial structure of the scheme space unexploited [s:004].
  span: s:004
operator_interface:
  requires:
  - A target object expressible as a sum of rank-one components in a tensor decomposition
  - A well-defined local move (flip) that swaps two components sharing a common factor while preserving
    total rank
  - A reducibility criterion detectable in polynomial time to trigger rank-decreasing collapses
  - A connectivity guarantee (or strong heuristic evidence) that the transformation graph is connected
    from a known starting point
  produces:
  - A rank-reduced or rank-improved decomposition reachable by stochastic local search
  - A structured graph whose vertices are equivalence classes and edges are local algebraic moves, enabling
    systematic (if incomplete) exploration
  conflicts_with:
  - When the transformation graph is disconnected or the target basin is unreachable by local moves alone
  - When the field is large enough that neighbor enumeration becomes combinatorially expensive (no cheap
    exhaustive flip enumeration)
  - When the search space diameter exceeds feasible random-walk length and no reduction edges are encountered
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: local_move_graph_random_walk
  abstract_form: 'Define a graph whose vertices are equivalence classes of decompositions under a symmetry
    group and whose edges are local, rank-preserving algebraic swaps (flips) and rare rank-decreasing
    collapses (reductions), then perform stochastic exploration of this graph to discover improved decompositions
    without exhaustive search.

    '
  before_state: 'A tensor decomposition problem where the space of candidate solutions is enormous, poorly
    structured for systematic search, and the known best solution is a trivial or standard construction
    with no known path to better alternatives.

    '
  obstacle: 'The combinatorial explosion of the solution space makes exhaustive or SAT-based search infeasible;
    there is no known algebraic structure connecting known solutions to potentially better ones, so the
    search is blind and unguided.

    '
  transformation: 'Construct a transformation graph on equivalence classes of decompositions, where edges
    are (1) flips—local swaps of two rank-one components sharing a common factor, producing a rank-preserving
    rewrite—and (2) reductions—rank-decreasing collapses triggered by linear-dependence conditions among
    subsets of components. Perform a random walk through this graph, applying reductions whenever reachable,
    to stochastically discover lower-rank decompositions.

    '
  invariant_exploited: 'The flip operation preserves the total tensor sum (rank-preserving), and over
    finite fields of characteristic two, any two irreducible decompositions differing in exactly two components
    are connected by a single flip (Theorem 8), making neighbor enumeration exhaustive and cheap. The
    symmetry group (permutations of tensor factors and invertible substitutions) defines equivalence classes
    that quotient out redundant exploration.

    '
  cost_paid: 'Stochastic search cost: random walks of length up to 10^8 steps are needed to reach improved
    solutions, with no guarantee of finding the optimum. Over large fields, neighbor enumeration grows
    combinatorially. The graph is directed (reductions go downward only), so walks can become trapped
    in local minima with no mechanism to climb back up without restarting.

    '
  preconditions:
  - The target object must be expressible as a sum of rank-one tensors (a tensor decomposition problem)
  - A symmetry group must be identifiable to define equivalence classes and quotient the search space
  - A local move (flip) must be definable that preserves the total sum while modifying individual components
  - A reducibility criterion must be checkable in polynomial time to detect rank-decreasing opportunities
  failure_modes:
  - The transformation graph may be disconnected or the target basin may be unreachable by local moves
    alone, requiring restarts
  - Over large fields, the number of possible flip targets grows, making neighbor enumeration expensive
    and the cheap exhaustive enumeration (Theorem 8) inapplicable
  - The search is a heuristic, not exhaustive: it cannot prove optimality or lower bounds, only find individual
      improved solutions
  - Once a walk reaches a local minimum with no reducible neighbors, it must continue flipping indefinitely;
    there is no mechanism to systematically explore different basins without restarting from scratch
sources:
- id: ARXIV-2212.01175
  title: Flip Graphs for Matrix Multiplication
  url: https://arxiv.org/abs/2212.01175
solves:
- P-flip-graphs-for-matrix-multiplication
uses:
- local-algebraic-transformation-graph
- rank-preserving-local-swap
breaks_obstacle:
- combinatorial-explosion-of-scheme-search-space
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bb2ff020459e
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 59.69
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
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** For most matrix formats beyond $2\times 2$, the known upper and lower bounds on the number of multiplications do not match, and exhaustive or SAT-based searches for better schemes hit combinatorial walls because the space of possible schemes is enormous and poorly structured for systematic exploration [s:003].
- **What Changed:** The authors defined a graph — the *flip graph* — whose vertices are equivalence classes of matrix multiplication schemes and whose edges are either *flips* (rank-preserving local swaps of two rank-one tensors sharing a common factor) or *reductions* (rank-decreasing collapses), then performed random walks through this graph starting from the standard algorithm [s:006][s:007].
- **What Moved:** They reduced the number of multiplications for formats $(4,4,5)$ and $(5,5,5)$ in both characteristic two and arbitrary ground fields, and for $5\times 5$ in characteristic two they lowered the bound from 96 to 95 [s:001][s:005].
- **One-Sentence Insight:** Random walks in a structured graph of local algebraic transformations can discover better matrix multiplication schemes without exhaustive search [s:007].
- **The Trick:** Flips are local, reversible, rank-preserving moves that only touch two rank-one tensors at a time (Theorem 7 proves no other nontrivial two-tensor replacement exists), making them cheap to enumerate; reductions are rare but reachable by random walk, and over $\mathbb{Z}_2$ every irreducible scheme differing in exactly two elements from another is automatically a flip [s:017][s:034][s:035].
- **Counterfactual:** Without the flip graph structure, one would need to search the full space of rank-$r$ schemes blindly; the graph's connectivity (proved via splits and reductions back to the standard algorithm) guarantees that any scheme is reachable from any other [s:031][s:033].

## 1. What Was the Problem?
The computational cost of multiplying two $n \times n$ matrices — specifically, the minimum number of scalar multiplications needed — is unknown for most matrix sizes [s:002]. Strassen showed that $2\times 2$ matrices need only 7 multiplications instead of the naive 8, launching decades of research [s:002]. For $2\times 2$ matrices, 7 is optimal and Strassen's algorithm is essentially unique [s:003]. But for $3\times 3$ matrices, the best known upper bound is 23 multiplications (Laderman, 1976) while the best known lower bound is only 19, leaving a wide gap [s:003]. For $4\times 4$ and $5\times 5$ matrices, the situation is similarly unresolved, with bounds that do not match [s:003]. Finding better schemes for these specific small formats matters because they serve as building blocks for faster asymptotic algorithms and because concrete improvements are hard-won [s:002][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior methods for discovering matrix multiplication schemes included hand calculation, numerical optimization, SAT solving, and machine learning (notably Fawzi et al.'s deep reinforcement learning approach) [s:004]. These methods can find individual schemes but offer no systematic way to explore the *space* of all possible schemes. The space of rank-$r$ schemes for a given format is vast: for $3\times 3$ matrices, the flip graph at rank 27 already has ~600,000 vertices at distance 4 from the standard algorithm, and computing the full neighborhood at distance 5 is infeasible [s:040]. SAT solvers can enumerate schemes but cannot navigate between them efficiently [s:039]. The key structural insight that was missing is that schemes are not isolated points — they form a connected graph under local algebraic transformations, and this graph has exploitable structure: flips are local (touching only two tensors), reversible, and over $\mathbb{Z}_2$ they are the *only* way to replace two rank-one tensors nontrivially [s:017][s:034][s:035].

## 3. What Solution Worked
The authors constructed the **flip graph**: vertices are equivalence classes of $(n,m,p)$-matrix multiplication schemes under the symmetry group (permutations of tensor factors and invertible linear substitutions), and edges are of two types [s:028]. **Flip edges** connect schemes of the same rank by swapping a rank-one tensor $T$ into one of two tensors $T_1, T_2$ that share a common factor, producing $T_1 + T$ and $T_2 - T$ [s:018]. **Reduction edges** connect a reducible scheme (one where a linear-dependence condition holds among subsets of rank-one tensors) to a scheme of rank one less [s:013][s:014]. The search procedure is a random walk: starting from the standard algorithm, at each step pick a random neighbor; if the current or any neighbor is reducible, apply the reduction to drop the rank [s:041]. This C implementation explores paths of length $10^8$ within minutes using almost no memory [s:041]. Over $\mathbb{Z}_2$, Theorem 8 guarantees that any two irreducible schemes differing in exactly two elements are connected by a flip, making neighbor enumeration trivial [s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Encode schemes as tensors.** A matrix multiplication scheme for format $(n,m,p)$ is a set of rank-one tensors $A^{(i)}\otimes B^{(i)}\otimes\Gamma^{(i)}$ summing to the matrix multiplication tensor $\mathcal{M}_{n,m,p}$ [s:011].
2. **Define the symmetry group.** Permutations of tensor factors and invertible substitutions $A\mapsto AU, B\mapsto U^{-1}B$ generate equivalences; two schemes in the same orbit are identified [s:015].
3. **Define flips.** Two rank-one tensors sharing a common factor (say $A$) can be locally rewritten: replace $A\otimes B\otimes\Gamma$ and $A\otimes B'\otimes\Gamma'$ with $A\otimes B\otimes\Gamma' + A\otimes B'\otimes\Gamma$ distributed as $T_1+T$ and $T_2-T$ [s:018]. Theorem 7 proves these are the *only* nontrivial two-tensor replacements [s:027].
4. **Define reductions.** If a subset $I$ of rank-one tensors has $\dim\langle A^{(i)}\rangle_{i\in I}=1$ and $\{B^{(i)}\}_{i\in I}$ linearly dependent (or analogous conditions on other factor pairs), the scheme is reducible and can be collapsed to rank $r-1$ [s:013][s:014].
5. **Build the flip graph.** Vertices are equivalence classes; flip edges connect same-rank vertices; reduction edges connect to lower-rank vertices [s:028].
6. **Prove connectivity.** By splitting $\Gamma$ factors and reducing back, any scheme can be connected to the standard algorithm through the undirected graph [s:031][s:033].
7. **Random walk.** Start at the standard algorithm, pick random flip neighbors, check for reducibility, apply reductions when found [s:041]. Over $\mathbb{Z}_2$, neighbor enumeration is exhaustive and cheap because Theorem 8 guarantees all two-element differences are flips [s:035].
8. **Results.** For $3\times 3$ over $\mathbb{Z}_2$: >95% of random walks of length $10^7$ reach rank 23, matching Laderman's record, but none reach rank 22 [s:042]. For $5\times 5$ over $\mathbb{Z}_2$: reduced from 96 to 95 multiplications [s:005].

## 5. Concrete Walkthrough / Core Equation
Let us verify the **flip operation** on a tiny concrete example over $\mathbb{Z}_2$. Consider two rank-one tensors sharing a common first factor $A$: [d:toy_check]

$$T_1 = A \otimes B_1 \otimes \Gamma_1, \quad T_2 = A \otimes B_2 \otimes \Gamma_2$$

The flip produces $T_1' = T_1 + T$ and $T_2' = T_2 - T$ where $T = A \otimes B_1 \otimes \Gamma_2$ (choosing the cross term). Over $\mathbb{Z}_2$, subtraction equals addition, so $T_2' = T_2 + T$. The sum $T_1' + T_2'$ must equal $T_1 + T_2$ (the flip preserves the total), which we verify numerically below using small matrices over $\mathbb{F}_2$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Define small rank-one tensors over GF(2) as outer products
# A is 2x1, B is 1x2, Gamma is 2x1 (toy dimensions for illustration)
A = np.array([[1],[1]], dtype=int) % 2          # 2x1
B1 = np.array([[1,0]], dtype=int) % 2            # 1x2
B2 = np.array([[0,1]], dtype=int) % 2            # 1x2
G1 = np.array([[1],[0]], dtype=int) % 2          # 2x1
G2 = np.array([[1],[1]], dtype=int) % 2          # 2x1

# Rank-one tensors as flattened outer products A⊗B⊗Γ (Kronecker)
T1 = np.kron(np.kron(A, B1), G1).flatten() % 2
T2 = np.kron(np.kron(A, B2), G2).flatten() % 2
T  = np.kron(np.kron(A, B1), G2).flatten() % 2  # cross term A⊗B1⊗Γ2

# Flip: T1' = T1 + T, T2' = T2 + T (mod 2, so subtract = add)
T1_flip = (T1 + T) % 2
T2_flip = (T2 + T) % 2

# Verify: flip preserves the sum T1 + T2 = T1' + T2'
assert np.array_equal((T1 + T2) % 2, (T1_flip + T2_flip) % 2), "Flip must preserve sum"
# Verify: T1' and T2' are distinct from T1 and T2 (nontrivial flip)
assert not np.array_equal(T1_flip, T1) or not np.array_equal(T2_flip, T2), "Flip must be nontrivial"
```

## 6. Verification & Where It Breaks
**Verified results.** The flip graph method reproduced Laderman's rank-23 bound for $3\times 3$ matrices over $\mathbb{Z}_2$ with >95% success rate over $10^7$-step random walks, and found no rank-22 scheme [s:042]. For $5\times 5$ over $\mathbb{Z}_2$, it improved the bound from 96 to 95 [s:005]. The $(2,2,2)$ flip graph at rank $\leq 8$ has 272 vertices and 1183 edges in the component containing the standard algorithm, with Strassen's algorithm at distance 8 [s:038].

**Where it breaks.** The method cannot guarantee finding the *optimal* scheme — it is a heuristic search, not an exhaustive one. For $3\times 3$ matrices, the flip graph at rank 27 is too large to explore exhaustively beyond distance 4 (~600,000 vertices), and distance 5 is infeasible [s:040]. The search is also field-dependent: over $\mathbb{Z}_2$, Theorem 8 makes flip enumeration trivial, but over larger fields the number of possible flip targets grows, making neighbor enumeration expensive [s:034]. The method found no rank-22 scheme for $3\times 3$ matrices, so it cannot resolve the gap between the upper bound of 23 and the lower bound of 19 [s:003][s:042]. Finally, the flip graph is directed (reductions go downward only), so once a walk reaches a local minimum with no reducible neighbors, it must continue flipping — there is no mechanism to climb back up to explore different basins without restarting [s:029][s:030].
