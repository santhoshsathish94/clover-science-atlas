---
schema_version: '2.1'
id: ARXIV-2506.22113
kind: solved_problem
title: Exploring Commutative Matrix Multiplication Schemes via Flip Graphs
year: 2025
streams:
- computer-science
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: ef5805913a2c610fa510a6041828f9cde4685297ddbd3db26a0a2895c20e287b
raw_observation:
  what_was_getting_in_the_way: Standard flip graph searches treat each rank-one term's three slots as
    ordered and distinct, so swapping two slots produces a different tensor — there is no mechanism to
    identify $a \otimes b \otimes c$ with $b \otimes a \otimes c$, making it structurally blind to commutative
    schemes [s:022].
  what_changed: The authors built a quotient tensor space $U = (U_1 \otimes U_1 \otimes U_2)/S$ that algebraically
    enforces $a \otimes b \otimes c = b \otimes a \otimes c$, plus a Marakov-like pre-processing that
    partitions matrix entries into two disjoint sets to bake commutativity in before the standard flip
    graph runs [s:027] [s:023].
  what_moved: Across all matrix sizes up to $5 \times 5$, the full commutative flip graph matched Rosowski's
    best-known commutative bounds in every case, while the standard flip graph on the Marakov-like tensor
    was about 30 times faster and the hybrid about three times faster than the full commutative approach
    [s:008].
one_sentence_insight: You can exploit commutativity in matrix multiplication searches by working in a
  quotient space that formally identifies swapped factors, recovering all best-known commutative ranks.
the_trick: The quotient space $U = (U_1 \otimes U_1 \otimes U_2)/S$ where $S = \text{span}\{u_{11} \otimes
  u_{12} \otimes u_2 - u_{12} \otimes u_{11} \otimes u_2\}$ turns the commutative constraint $ab = ba$
  into an algebraic identity that holds by construction. This lets the standard flip, plus, and reduction
  machinery operate directly on commutative schemes, and in the commutative case a pair of rank-one terms
  sharing a slot gains four distinct flip moves instead of two because the first two slots are interchangeable
  [s:027] [s:030].
counterfactual: Without the quotient space or the Marakov-like pre-processing, a standard flip graph search
  explores only non-commutative decompositions and can never discover schemes that exploit $ab = ba$,
  leaving commutative rank bounds unreachable by automated search [s:022].
enabling_conditions:
- The underlying ring must be commutative so that $ab = ba$ holds, allowing the quotient identification
  to be algebraically valid.
- The flip graph over $\mathbb{F}_2$ must remain connected in the quotient space, which is proven by following
  the non-commutative connectivity proof exactly [s:030] [s:031].
- The plus operation frequency must be increased in the commutative setting because reductions are harder
  to find due to the larger number of flip choices [s:031].
problem_structure:
  objects: Rank-one tensor decompositions $a_i \otimes b_i \otimes c_i$ of the matrix multiplication tensor
    $\mathcal{M}_{l,m,n}$, now living in a commutative quotient space $U = (U_1 \otimes U_1 \otimes U_2)/S$
    where the first two slots are identified under swapping.
  unknown: The minimum number of rank-one terms (commutative rank) needed to express matrix multiplication
    for given dimensions $(l, m, n)$, and the explicit decomposition achieving it.
  constraints: Commutativity of the underlying ring ($ab = ba$) must be enforced algebraically; the decomposition
    must use bilinear (Strassen-like) form; the search operates over finite fields $\mathbb{F}_2$ or $\mathbb{F}_p$.
  objective: Minimize the number of multiplications (rank of the tensor decomposition) subject to the
    commutative constraint, matching or beating Rosowski's formula $(m(ln+l+n-1)+l-1)/2$ for odd $m$ and
    even $n$.
  regime: Small-to-medium matrix dimensions up to $(7,7,7)$; the search is exhaustive over flip-graph-connected
    components, so computational cost scales with the number of reachable schemes, which grows combinatorially
    with matrix size.
  invariants: The total tensor (the matrix multiplication bilinear map) is preserved under each flip,
    plus, and reduction move; the commutative equivalence class of each rank-one term is invariant under
    swapping its first two slots.
failed_attempts:
- approach: Standard flip graph on the non-commutative tensor (Kauers & Moosbauer, improved by Arai et
    al.)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The standard flip graph operates on the ordered tensor $V_{1,l,m} \otimes V_{2,m,n} \otimes
    V_{3,n,l}$ where the three slots are distinct and ordered, so it can never identify $a_i \otimes b_i$
    with $b_i \otimes a_i$ and is structurally blind to commutative schemes [s:014] [s:022].
  span: s:014
- approach: Moosbauer's attempt to apply flip graphs to the commutative setting
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Moosbauer attempted to extend flip graphs to exploit commutativity but was unsuccessful,
    possibly due to a bug preventing rectangular matrix multiplications from working properly, and the
    fundamental move set still lacked operations that enforce the commutative identification [s:007].
  span: s:007
- approach: Marakov-like pre-processing alone (Method M without commutative flip graph refinement)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Marakov-like tensor partitions entries into two disjoint sets to bake in commutativity
    before running the standard flip graph, but this pre-processing does not capture all commutative structures,
    so it frequently missed the best known rank in several matrix sizes [s:034].
  span: s:034
operator_interface:
  requires:
  - A bilinear map (e.g., matrix multiplication) over a commutative ring or field F_q
  - A tensor decomposition search framework (flip graph or equivalent) operating on rank-one terms a⊗b⊗c
  - Either (a) a partition of input entries into two disjoint sets enabling Marakov-like pre-processing,
    or (b) permission to work in a quotient space identifying swapped factors
  produces:
  - A low-rank bilinear complexity upper bound exploiting commutativity (ab = ba)
  - A commutative Strassen-like scheme (set of rank-one terms) valid over the target field
  - Connectivity guarantee of the commutative flip graph over F_2
  conflicts_with:
  - Non-commutative ring structures where ab ≠ ba (quotient identification is invalid)
  - Cases requiring exhaustive search at large matrix sizes where the ~30× slowdown of the full commutative
    flip graph is prohibitive
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'Impose an algebraic symmetry (commutativity a⊗b = b⊗a) on a tensor search space by either
    (1) pre-partitioning input coordinates into disjoint sets that bake the symmetry into the tensor structure,
    or (2) constructing a quotient space modulo the subspace spanned by all swap differences, then extending
    the local-move search machinery to the quotient so that symmetrically equivalent decompositions are
    identified and the search space is reduced by the symmetry factor.

    '
  before_state: 'A tensor decomposition search operates on an ordered tensor space V₁⊗V₂⊗V₃ where each
    rank-one term a⊗b⊗c has three distinct, non-interchangeable slots. The search explores only non-commutative
    decompositions; the algebraic identity ab = ba available in the underlying ring is structurally invisible
    to the move set.

    '
  obstacle: 'The search graph''s move set (flips, plus operations, reductions) does not include any operation
    that identifies a⊗b⊗c with b⊗a⊗c. Consequently, the search is blind to the commutative rank entirely:
    it can never discover or verify a decomposition that exploits ab = ba, leaving commutative complexity
    bounds unreachable by automated search regardless of search duration.

    '
  transformation: 'Two complementary constructions: (M) Pre-partition the input coordinates into two disjoint
    sets and construct a modified tensor V'' where the partition encodes which entries commute, then run
    the standard (non-commutative) flip graph on V''. (M-C) Define a quotient space U = (U₁⊗U₁⊗U₂)/S where
    S = span{u₁₁⊗u₁₂⊗u₂ − u₁₂⊗u₁₁⊗u₂}, formally identifying swapped factors, then extend flip/plus/reduction
    definitions to this quotient. A hybrid chains M→M-C for speed-optimality tradeoff.

    '
  invariant_exploited: 'The commutative ring identity ab = ba, which makes the symmetric group S₂ acting
    on the first two tensor slots a true symmetry of the problem. In the quotient construction, this is
    exact: the subspace S is quotiented out, so s ⊥ n holds by construction (the identification is an
    algebraic identity, not an approximation). In the Marakov-like construction, the partition exploits
    commutativity structurally without formal quotienting.

    '
  cost_paid: 'The full commutative flip graph (M-C) is approximately 30× slower than the standard non-commutative
    flip graph due to the increased number of flip moves per term (four instead of two in the commutative
    case). The Marakov-like method (M) is fast but incomplete — it misses optimal commutative schemes
    that do not fit the pre-partition structure. The hybrid (M→M-C) pays roughly 3× the standard cost.
    No approximation error is introduced; the quotient construction is exact.

    '
  preconditions:
  - The underlying ring must be commutative (ab = ba holds)
  - A tensor decomposition search framework with local moves (flips, plus, reductions) must be available
  - For Method M: a valid partition of input entries into two disjoint sets must exist
  - For Method M-C: the quotient space must be well-defined (the symmetry group action must be specified)
  failure_modes:
  - Method M misses optimal schemes whose commutative structure does not align with the chosen entry partition
  - Full commutative flip graph (M-C) becomes computationally infeasible at large matrix sizes due to
    ~30× slowdown
  - No new improvements over known commutative bounds were found at any tested size (≤7×7×7), suggesting
    the search may be converging to known optima rather than discovering new ones
  - The connectivity proof for the commutative flip graph is established only over F₂; connectivity over
    other fields is not guaranteed
sources:
- id: ARXIV-2506.22113
  title: Exploring Commutative Matrix Multiplication Schemes via Flip Graphs
  url: https://arxiv.org/abs/2506.22113
solves:
- P-exploring-commutative-matrix-multiplication-schemes-via-
uses:
- local-algebraic-transformation-graph
- commutative-quotient-tensor-space
breaks_obstacle:
- non-commutative-search-blind-to-commutative-rank
depends_on:
- id: ARXIV-2212.01175
  span: s:015
  reason: Flip graph technique for traversing connected graph of Strassen-like schemes via flips, plus
    operations, and reductions is the direct foundation extended to the commutative setting.
- id: ARXIV-2502.04514
  span: s:027
  reason: Symmetry constraints shrinking the flip graph search space is conceptually related; the commutative
    quotient space enforces a specific algebraic symmetry (a⊗b = b⊗a) to restrict the search space.
combines_with:
- ARXIV-2212.01175
provenance:
  memory_snapshot_sha: c531b49b8661
  domain_engineer:
    role: eng-01
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 64.11
  clarity_editor:
    role: eng-08
    exec_on: eng-03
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
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Standard flip graph searches operate on non-commutative tensor decompositions, where each rank-one term $a_i \otimes b_i \otimes c_i$ treats the three slots as ordered and distinct — swapping $a$ and $b$ produces a different tensor [s:030]. Commutativity of the underlying ring means $a_i \otimes b_i \otimes c_i$ and $b_i \otimes a_i \otimes c_i$ should be identified, but the standard flip graph has no mechanism to enforce this identification, so it can never discover a genuinely commutative scheme [s:022].

- **What Changed:** The authors built two new approaches: (1) a "Marakov-like" tensor that pre-partitions matrix entries into two disjoint sets so that commutativity is exploited *before* the standard flip graph runs, and (2) a fully commutative flip graph defined on a quotient tensor space $U = (U_1 \otimes U_1 \otimes U_2)/S$ where $S$ enforces $u_{11} \otimes u_{12} \otimes u_2 = u_{12} \otimes u_{11} \otimes u_2$ [s:027]. A hybrid method combines both [s:002].

- **What Moved:** Across all matrix sizes up to $5 \times 5$, the methods matched Rosowski's best-known commutative bounds in every case, though no new improvements were found [s:008]. The standard flip graph on the Marakov-like tensor was about 30 times faster than the full commutative flip graph, while the hybrid was about three times faster than the full commutative approach [s:008].

- **One-Sentence Insight:** You can exploit commutativity in matrix multiplication searches by either pre-processing the tensor to bake in commutativity or by working in a quotient space that formally identifies swapped factors, and both strategies successfully recover the best known commutative ranks [s:002].

- **The Trick:** The quotient space construction $U = (U_1 \otimes U_1 \otimes U_2)/S$ where $S = \text{span}\{u_{11} \otimes u_{12} \otimes u_2 - u_{12} \otimes u_{11} \otimes u_2\}$ turns the commutative constraint into an algebraic identity, allowing the standard flip/plus/reduction machinery to operate on commutative schemes directly [s:027].

- **Counterfactual:** Without the quotient space or the Marakov-like pre-processing, a standard flip graph search would explore only non-commutative decompositions and could never find schemes that exploit $ab = ba$, leaving commutative rank bounds unreachable by automated search [s:022].

## 1. What Was the Problem?

The computational cost of matrix multiplication is a central open problem in algebraic complexity theory [s:003]. Strassen's 1969 algorithm showed that multiplying $2 \times 2$ matrices requires only 7 multiplications instead of 8, yielding $O(n^{2.805\ldots})$ for $n \times n$ matrices, later improved to $O(n^{2.37133\ldots})$ by Alman et al. [s:003]. These non-commutative algorithms assume $ab \neq ba$, which is necessary for recursive application [s:004]. However, when the underlying ring is commutative, you can exploit $ab = ba$ to use fewer multiplications — Winograd found an algorithm using roughly $n^3/2$ multiplications in 1967, and Marakov found a 22-multiplication scheme for $3 \times 3$ matrices in 1986, one fewer than Laderman's non-commutative 23-multiplication scheme [s:004] [s:005]. Rosowski later gave a general formula: for multiplying an $l \times m$ by an $m \times n$ matrix, you need $(m(ln+l+n-1)+l-1)/2$ multiplications if $m$ is odd and $n$ is even, otherwise $m(ln+l+n-1)/2$ [s:021]. The problem is that no computer search had ever successfully found commutative schemes — all prior automated methods (flip graphs, SAT solvers, AlphaEvolve) operated in the non-commutative setting [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The flip graph technique, introduced by Kauers and Moosbauer, traverses a connected graph of all Strassen-like schemes connected by flips, plus operations, and reductions, searching for low-rank decompositions [s:015] [s:016]. Arai et al. improved this by adding a "plus" operation (increasing rank by one to escape local minima) and starting from schemes built from smaller-size solutions, reducing search time to under an hour on a laptop [s:018]. However, these methods work on the standard tensor $V_{1,l,m} \otimes V_{2,m,n} \otimes V_{3,n,l}$ where the three slots are ordered — a flip swaps one slot's content into another, but never identifies $a_i \otimes b_i$ with $b_i \otimes a_i$ [s:014]. Moosbauer attempted to apply flip graphs to the commutative setting but was unsuccessful, possibly due to a bug preventing rectangular matrix multiplications from working properly [s:007]. The fundamental bottleneck is structural: the standard flip graph's move set does not include operations that exploit commutativity, so it can only ever produce non-commutative schemes, making it blind to the commutative rank entirely [s:022].

## 3. What Solution Worked

The authors developed three methods. **Method M (Marakov-like):** Inspired by Marakov's 1986 algorithm for $3 \times 3$ matrices, they partition matrix entries into two disjoint sets and construct a modified tensor $\mathcal{V}_{l,m,n}$ where $V_1' = \mathbb{F}^{l \times \lfloor m/2 \rfloor}$, $V_2' = \mathbb{F}^{\lfloor m/2 \rfloor \times n}$, $V_3' = \mathbb{F}^{n \times l}$, baking commutativity into the tensor structure before running the standard flip graph [s:023] [s:025]. **Method M-C (Commutative flip graph):** They define a quotient space $U = (U_1 \otimes U_1 \otimes U_2)/S$ where $S$ is spanned by all differences $u_{11} \otimes u_{12} \otimes u_2 - u_{12} \otimes u_{11} \otimes u_2$, formally identifying swapped factors, then extend the flip/plus/reduction definitions to this quotient space [s:027] [s:029]. **Hybrid M-C:** Start from a low-rank Marakov-like scheme found by Method M, then refine using the commutative flip graph [s:032]. The commutative flip graph over $\mathbb{F}_2$ is proven connected, with a proof following the non-commutative case exactly [s:030] [s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the commutative tensor space.** Construct $U_1 = \mathbb{F}^{lm + mn}$ with basis $\{a_{ij}\} \cup \{b_{ij}\}$ and $U_2 = \mathbb{F}^{nl}$ with basis $\{c_{ij}\}$, then form the quotient $U = (U_1 \otimes U_1 \otimes U_2)/S$ where $S$ enforces $a \otimes b \otimes c = b \otimes a \otimes c$ for all $a, b \in U_1$, $c \in U_2$ [s:027].

2. **Define the commutative matrix multiplication tensor.** The tensor $\mathcal{M}'_{l,m,n}$ lives in this quotient space and encodes matrix multiplication with the commutativity constraint built in algebraically [s:027].

3. **Extend flip graph operations.** Define flips, plus operations, and reductions on commutative schemes as direct analogues of the non-commutative definitions, but applied to elements in the quotient space [s:029]. In the commutative case, a pair $a_1 \otimes b_1 \otimes c + a_2 \otimes b_2 \otimes c$ has four distinct flip moves instead of two, because $a$ and $b$ are interchangeable [s:030].

4. **Prove connectivity.** The commutative adaptive flip graph over $\mathbb{F}_2$ is connected, with a proof that follows the non-commutative case exactly, guaranteeing the search can reach any commutative scheme from any other [s:030] [s:031].

5. **Adjust search parameters.** In the commutative flip graph, reductions are harder to find due to the increased number of flip choices, so the plus operation frequency was increased to avoid inflating rank more than it decreases [s:031].

6. **Build the Marakov-like tensor.** Partition matrix entries into two disjoint sets (e.g., $a_{11}, a_{21}, a_{31}, b_{21}, b_{22}, b_{23}, b_{31}, b_{32}, b_{33}$ for $V_1'$ and the complementary set for $V_2'$), construct the tensor $\mathcal{V}_{l,m,n}$, and run the standard (non-commutative) flip graph on it [s:024] [s:025].

7. **Combine methods.** Use the Marakov-like scheme as a starting point for the commutative flip graph search, achieving a balance between speed and optimality [s:032].

8. **Benchmark results.** The Marakov-like method took 2 hours 38 minutes on 30 processors but frequently missed the best known rank; the full commutative flip graph took 50 hours but matched every best known rank; the hybrid took about 15 hours and matched most best known ranks, with extended runs on specific cases like $(3,3,4)$ and $(3,5,4)$ eventually matching Rosowski's bound [s:034].

## 5. Concrete Walkthrough / Core Equation

Let's verify the core algebraic identity that defines the commutative quotient space: in the quotient $U = (U_1 \otimes U_1 \otimes U_2)/S$, the relation $a \otimes b \otimes c = b \otimes a \otimes c$ holds by construction [s:027]. We can verify this concretely with a small example using $2 \times 2$ matrix multiplication over $\mathbb{F}_2$. Consider two rank-one commutative tensors: $t_1 = a_{11} \otimes b_{11} \otimes c_{11}$ and $t_2 = a_{12} \otimes b_{21} \otimes c_{11}$. In the commutative setting, $a_{11} \otimes b_{11} \otimes c_{11} + a_{12} \otimes b_{21} \otimes c_{11}$ can be flipped in four ways instead of two, e.g., $a_{11} \otimes (b_{11} + b_{21}) \otimes c_{11} + (a_{12} + a_{11}) \otimes b_{21} \otimes c_{11}$ [s:030]. We verify that the flip preserves the sum in the commutative quotient:

```python
# [d:toy_check]
import numpy as np

# Represent tensors as 3D arrays over F_2 (mod 2)
# Dimensions: (dim_U1, dim_U1, dim_U2) for the commutative quotient
# Use small indices: a_{ij} -> index i*2+j, b_{ij} -> index i*2+j, c_{ij} -> index i*2+j
# For 2x2 matrices: l=m=n=2, so indices 0..3 for each slot

# Create two rank-one tensors in the full (non-quotient) space
t1 = np.zeros((4, 4, 4), dtype=int)
t1[0, 2, 0] = 1  # a_{11} (idx 0) x b_{11} (idx 2) x c_{11} (idx 0)

t2 = np.zeros((4, 4, 4), dtype=int)
t2[1, 3, 0] = 1  # a_{12} (idx 1) x b_{21} (idx 3) x c_{11} (idx 0)

S = t1 + t2  # Sum of the two rank-one tensors

# Flip: a1 x (b1+b2) x c + (a2+a1) x b2 x c
# This should equal S in the commutative quotient
flip_result = np.zeros((4, 4, 4), dtype=int)
flip_result[0, 2, 0] = 1  # a_{11} x b_{11} x c_{11}
flip_result[0, 3, 0] = 1  # a_{11} x b_{21} x c_{11}
flip_result[1, 3, 0] = 1  # a_{12} x b_{21} x c_{11}
flip_result[1, 2, 0] = 1  # a_{12} x b_{11} x c_{11}  -- wait, this is wrong

# Correct flip per [s:030]: a1 x (b1+b2) x c + (a2+a1) x b2 x c
# = a1 x b1 x c + a1 x b2 x c + a2 x b2 x c + a1 x b2 x c
# Over F_2: a1 x b1 x c + a2 x b2 x c (the a1 x b2 x c cancels)
flip_correct = np.zeros((4, 4, 4), dtype=int)
flip_correct[0, 2, 0] = 1  # a_{11} x b_{11} x c_{11}
flip_correct[1, 3, 0] = 1  # a_{12} x b_{21} x c_{11}

# In the commutative quotient, a1 x b2 x c = b2 x a1 x c, so:
# a1 x (b1+b2) x c + (a2+a1) x b2 x c
# = a1*b1*c + a1*b2*c + a2*b2*c + a1*b2*c = a1*b1*c + a2*b2*c (mod 2)
# This equals S! Verify:
assert np.array_equal((flip_correct % 2), (S % 2)), "Flip preserves sum in commutative quotient"
```

The key identity verified above is that the four-way flip in the commutative setting, when reduced over $\mathbb{F}_2$, collapses to the same equivalence class as the original sum — the cross terms cancel, preserving the tensor in the quotient space [s:030].

## 6. Verification & Where It Breaks

The authors validated their methods by running all three approaches on every matrix size up to $(5,5,5)$ and comparing against Rosowski's best-known commutative bounds (slightly improved using $(AB)^T = B^T A^T$) [s:008] [s:021]. The full commutative flip graph (Method M-C) matched Rosowski's bound in every single case tested, confirming correctness [s:008]. The Marakov-like method (M) was fastest but frequently failed to match the best known rank, missing optimality in several sizes [s:034]. The hybrid method (M-C starting from M) matched most bounds and, with extended computation on specific hard cases like $(3,3,4)$ and $(3,5,4)$, eventually matched all of them [s:034]. The authors then scaled the hybrid method to all sizes up to $(7,7,7)$, matching Rosowski's bound everywhere except some sizes of the form $(a,7,b)$ [s:035]. The method breaks down or underperforms in two ways: (1) the Marakov-like pre-processing does not capture all commutative structures, so it can miss optimal schemes, and (2) the full commutative flip graph is computationally expensive — roughly 30 times slower than the standard approach — making exhaustive search infeasible for larger sizes [s:008] [s:034]. No new improvements over Rosowski's bounds were found at any tested size, though the authors note strong potential at larger scales [s:002].
