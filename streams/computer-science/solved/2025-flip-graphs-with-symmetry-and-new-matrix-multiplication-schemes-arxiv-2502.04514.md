---
schema_version: '2.1'
id: ARXIV-2502.04514
kind: solved_problem
title: Flip Graphs with Symmetry and New Matrix Multiplication Schemes
year: 2025
streams:
- computer-science
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: aae1a1b768c92fcd79d65dc5e78419712c719dd8df909b3b22ec311e7b3ecd34
raw_observation:
  what_was_getting_in_the_way: The flip graph algorithm explores matrix multiplication schemes by random
    walks, but every rank-one tensor is treated independently, making the search space enormous and hard
    to navigate for larger matrices like 5×5 or 6×6 [s:006][s:007].
  what_changed: The authors restricted the search to schemes that admit symmetry under a group G (specifically
    C₃ or C₃ × ℤ₂), allowing flips, reductions, and plus-transitions to be applied to entire orbits of
    rank-one tensors at once rather than individual tensors [s:021][s:024].
  what_moved: New schemes for 5×5 matrices using 93 multiplications (improving the previous bound of 97)
    and 6×6 matrices using 153 multiplications (improving the previous bound of 160) [s:007][s:037][s:038].
one_sentence_insight: Symmetry constraints dramatically shrink the flip graph search space while simultaneously
  making discovered schemes easier to lift to integer coefficients.
the_trick: Apply transformations (flips, reductions, plus-transitions) to orbit representatives instead
  of individual rank-one tensors, then use the orbit-stabilizer theorem to compute the full transformation
  of all orbit elements at once. This reduces the effective search space by a factor of |G| at each step,
  turning an exponentially large graph into a tractable one.
counterfactual: Without symmetry constraints, the search space for 6×6 matrices would be too large to
  find rank-153 schemes in reasonable time, and discovered schemes over 𝔽₂ would be harder to lift to
  integer coefficients, limiting their practical utility [s:038][s:042].
enabling_conditions:
- The matrix multiplication tensor M_n admits a natural cyclic symmetry (C₃) from its three-factor structure,
  allowing group actions to partition rank-one tensors into orbits.
- The orbit-stabilizer theorem guarantees that applying a transformation to an orbit representative determines
  the full orbit transformation with integer coefficients.
- A modified Hensel lifting procedure that preserves cyclic symmetry allows schemes found over 𝔽₂ to be
  lifted to ℤ.
- The group order and field characteristic must be coprime for certain schemes to be reachable in the
  flip graph.
problem_structure:
  objects: Rank-one tensor decompositions of the matrix multiplication tensor M_n, where each rank-one
    tensor is a triple product A⊗B⊗C of n×n matrices, and schemes are sets of such tensors summing to
    M_n.
  unknown: The minimum number of scalar multiplications (rank r) needed to express M_n as a sum of r rank-one
    tensors, for n = 5 and n = 6.
  constraints: Schemes must sum exactly to M_n; symmetry constraints require invariance under G = C₃ or
    C₃ × ℤ₂; group order must be coprime to the field characteristic for reachability.
  objective: Minimize the rank r (number of rank-one tensors) in a decomposition of M_n, subject to symmetry
    constraints.
  regime: Small-to-medium matrix dimensions (n = 5, 6) where exhaustive search is infeasible and random
    walk methods on the flip graph are the primary discovery tool.
  invariants: The sum of all rank-one tensors in a scheme must equal M_n; flips preserve the total rank;
    reductions decrease rank by one; the orbit structure under G is preserved throughout the search.
failed_attempts:
- approach: Unconstrained random walk on the full flip graph treating each rank-one tensor independently
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Each rank-one tensor is treated independently, so the search space grows exponentially
    with the number of tensors, making it too large for exhaustive or even effective random search on
    matrices larger than 3×3 [s:006][s:021].
  span: s:006
- approach: Prior best-known schemes for 5×5 (rank 97) and 6×6 (rank 160) found without symmetry constraints
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Without symmetry constraints the flip graph is too large to navigate efficiently, and
    these bounds proved difficult to improve upon with unconstrained random search methods [s:007].
  span: s:007
- approach: Schemes discovered over 𝔽₂ without symmetry-preserving lifting
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Schemes found over 𝔽₂ often cannot be lifted to integer coefficients, limiting their
    practical utility for real-valued computation [s:042].
  span: s:042
operator_interface:
  requires:
  - A search space of decompositions into rank-one components closed under a group action G
  - A local transformation graph (flip/reduce/expand edges) defined on individual components
  - A group G whose order is coprime to the field characteristic
  produces:
  - Orbit-level transformations that collapse the search space by a factor of |G|
  - Symmetric decompositions that are amenable to symmetry-preserving Hensel lifting to characteristic-zero
    coefficients
  conflicts_with:
  - When group order and field characteristic share a common factor, certain schemes become unreachable
    in the restricted graph
  - When the optimal solution lacks the assumed symmetry, the constrained search cannot find it (e.g.,
    rank-47 for n=4 requires non-symmetric schemes)
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'Restrict a combinatorial search space to elements invariant under a group action G,
    then apply local transformations to orbit representatives and expand to full orbits via the orbit-stabilizer
    theorem, reducing the effective search space by |G| while preserving the algebraic structure of the
    transformation graph.

    '
  before_state: 'A search space of decompositions into rank-one components, each treated as an independent
    element, with a local transformation graph (flip, reduce, expand) connecting nearby decompositions.

    '
  obstacle: 'The search space grows exponentially with the number of components, making random walks on
    the transformation graph unable to reach low-cost solutions within feasible time.

    '
  transformation: 'Impose a group G acting on the component indices; partition components into G-orbits;
    apply each local transformation (flip, reduce, expand) only to orbit representatives; reconstruct
    the full orbit transformation deterministically via the orbit-stabilizer theorem, collapsing |G| independent
    operations into one.

    '
  invariant_exploited: 'The group action commutes with the local algebraic transformations (flip, reduce,
    plus-transition), so orbit-level application is equivalent to simultaneous application on all orbit
    elements—exact group equivariance with zero signal loss.

    '
  cost_paid: 'Restriction to G-symmetric solutions only, potentially excluding the true optimum if it
    lacks the assumed symmetry; additionally, the group order must be coprime to the field characteristic
    to avoid unreachable components.

    '
  preconditions:
  - The search space admits a non-trivial group action G that commutes with the local transformations
  - The group order |G| is coprime to the characteristic of the underlying field
  - A symmetric starting decomposition exists within the constrained subspace
  failure_modes:
  - When |G| and the field characteristic are not coprime, certain schemes become topologically disconnected
    in the restricted transformation graph
  - When the global optimum lacks G-symmetry, the constrained search cannot reach it (e.g., rank-47 for
    n=4 is non-symmetric)
  - Symmetry-preserving lifting to characteristic-zero coefficients may fail if the modified Hensel procedure
    encounters singular linear systems at some 2-adic order
sources:
- id: ARXIV-2502.04514
  title: Flip Graphs with Symmetry and New Matrix Multiplication Schemes
  url: https://arxiv.org/abs/2502.04514
solves:
- P-flip-graphs-with-symmetry-and-new-matrix-multiplication-
uses:
- local-algebraic-transformation-graph
breaks_obstacle:
- combinatorial-explosion-of-scheme-search-space
depends_on:
- id: ARXIV-2212.01175
  span: s:018
  reason: '[s:018] explicitly describes the flip graph algorithm (vertices = schemes, edges = flips/reductions/plus-transitions)
    introduced in that paper; this work extends it with symmetry constraints.'
combines_with: []
provenance:
  memory_snapshot_sha: 55943dac58ba
  domain_engineer:
    role: eng-01
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 61.06
  clarity_editor:
    role: eng-08
    exec_on: eng-00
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
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The flip graph algorithm explores matrix multiplication schemes by random walks, but the search space is enormous because every rank-one tensor is treated independently, making it hard to find low-rank schemes for larger matrices like $5 \times 5$ or $6 \times 6$ [s:006][s:007].
- **What Changed:** The authors restricted the search to schemes that admit symmetry under a group $G$ (specifically $C_3$ or $C_3 \times \mathbb{Z}_2$), allowing them to apply flips, reductions, and plus-transitions to entire orbits of rank-one tensors at once rather than individual tensors [s:021][s:024].
- **What Moved:** New schemes for $5 \times 5$ matrices using 93 multiplications (improving the previous bound of 97) and $6 \times 6$ matrices using 153 multiplications (improving the previous bound of 160) [s:007][s:037][s:038].
- **One-Sentence Insight:** Symmetry constraints dramatically reduce the flip graph search space while simultaneously making schemes easier to lift from $\mathbb{F}_2$ to $\mathbb{Z}$ [s:007][s:042].
- **The Trick:** Apply transformations to orbit representatives instead of individual rank-one tensors, then use the orbit-stabilizer theorem to compute the full transformation of all orbit elements at once [s:021][s:022].
- **Counterfactual:** Without symmetry constraints, the search space for $6 \times 6$ matrices would be too large to find rank-153 schemes in reasonable time, and discovered schemes would be harder to lift to integer coefficients [s:038][s:042].

## 1. What Was the Problem?

Matrix multiplication is fundamental to scientific computing, with complexity determined by the number of scalar multiplications needed [s:003]. Strassen showed $2 \times 2$ matrices can be multiplied in 7 multiplications instead of 8, but finding efficient schemes for larger matrices remains difficult [s:003][s:009]. The problem is to find low-rank decompositions of the matrix multiplication tensor $\mathcal{M}_n$ into rank-one tensors [s:010]. For $n \times n$ matrices, a rank-$r$ scheme consists of $r$ rank-one tensors that sum to $\mathcal{M}_n$ [s:010]. Small matrix multiplication schemes serve as building blocks for larger schemes, making improvements to small cases valuable [s:008]. The challenge is that the space of possible schemes is vast, and random search methods struggle to find low-rank solutions for matrices larger than $3 \times 3$ [s:006][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The flip graph algorithm represents matrix multiplication schemes as vertices and transformations (flips, reductions, plus-transitions) as edges [s:018]. A flip replaces two rank-one tensors with two or three different rank-one tensors while preserving rank [s:019]. A reduction decreases the rank by replacing two rank-one tensors with one [s:018][s:019]. Random walks on this graph can discover new schemes, but the graph is too large for exhaustive search [s:027]. The bottleneck is that each rank-one tensor is treated independently, so the search space grows exponentially with the number of tensors [s:006][s:021]. Prior work found schemes for $5 \times 5$ matrices using 97 multiplications (or 94 over $\mathbb{F}_2$) and $6 \times 6$ matrices using 160 multiplications, but these bounds were difficult to improve [s:007]. Additionally, schemes discovered over $\mathbb{F}_2$ often cannot be lifted to integer coefficients, limiting their practical utility [s:042].

## 3. What Solution Worked

The authors introduced symmetry constraints into the flip graph search [s:007]. They consider schemes invariant under the group $C_3 \times \mathbb{Z}_2$, where $C_3$ cyclically permutes the three tensor factors and $\mathbb{Z}_2$ reverses rows and columns [s:016]. A $G$-invariant scheme partitions into orbits under the group action, where each orbit consists of tensors related by group elements [s:015]. The key insight is that flips, reductions, and plus-transitions can be applied to orbit representatives, and the full orbit transformation is determined by the orbit-stabilizer theorem [s:021][s:022]. This reduces the search space by a factor of $|G|$ at each step [s:024]. The authors also developed a modified Hensel lifting procedure that preserves cyclic symmetry, making discovered schemes easier to lift to $\mathbb{Z}$ [s:039][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the symmetry group:** Consider $G = C_3 \times \mathbb{Z}_2$, where $C_3$ cyclically permutes tensor factors and $\mathbb{Z}_2$ reverses rows and columns [s:016].
2. **Construct a symmetric starting point:** Choose a diagonal partition $\mathcal{P}$ of $\{1, \ldots, n\}$ and build a $G$-invariant scheme with full orbits [s:029][s:030].
3. **Apply orbit flips:** Select two orbit representatives $A \otimes B \otimes C$ and $A \otimes B' \otimes C'$, apply a flip to get $A \otimes (B + B') \otimes C$ and $A \otimes (B' - B) \otimes C'$, then compute orbit coefficients $\lambda, \lambda'$ using the orbit-stabilizer theorem [s:021][s:022].
4. **Search for reductions:** Follow random flips until a reduction occurs (when a tensor becomes zero) or a flip limit $M$ is reached [s:036].
5. **Use plus-transitions to escape:** If no reduction is found, apply a random plus-transition (inverse reduction followed by a flip) to explore new regions of the graph [s:018][s:036].
6. **Track minimal rank:** Keep the best rank found during the search, resetting the limit whenever a new minimum is discovered [s:036].
7. **Lift to $\mathbb{Z}$:** Apply modified Hensel lifting that preserves cyclic symmetry, solving linear systems over $\mathbb{F}_2$ at each $2$-adic order [s:039][s:041].

## 5. Concrete Walkthrough / Core Equation

Let's verify the orbit flip formula for a simple case. Consider $n = 2$ with $G = C_3$. Take two rank-one tensors sharing the first factor: $A \otimes B \otimes C$ and $A \otimes B' \otimes C'$. A flip produces $A \otimes (B + B') \otimes C$ and $A \otimes (B' - B) \otimes C'$. Under $C_3$ action, these tensors cycle through three positions. The orbit-stabilizer theorem guarantees that applying the group action and summing gives integer coefficients [s:022].

```python
# [d:toy_check]
import numpy as np

# Simple 2x2 case with C3 symmetry
# Let A, B, C be 2x2 matrices (using identity for simplicity)
A = np.eye(2)
B = np.array([[1, 0], [0, 1]])
C = np.array([[1, 0], [0, 1]])
B_prime = np.array([[1, 1], [0, 1]])
C_prime = np.array([[1, 0], [1, 1]])

# Apply flip: replace A⊗B⊗C and A⊗B'⊗C' with
# A⊗(B+B')⊗C and A⊗(B'-B)⊗C'
B_sum = B + B_prime
B_diff = B_prime - B

# Verify flip preserves the sum (key property)
# Original sum: A⊗B⊗C + A⊗B'⊗C'
# New sum: A⊗(B+B')⊗C + A⊗(B'-B)⊗C'
# These should be equal

# For rank-one tensors, A⊗B⊗C represents the tensor with entries
# T[i,j,k] = A[i,j] * B[j,k] * C[k,i]
def rank_one_tensor(A, B, C):
    n = A.shape[0]
    T = np.zeros((n, n, n))
    for i in range(n):
        for j in range(n):
            for k in range(n):
                T[i, j, k] = A[i, j] * B[j, k] * C[k, i]
    return T

# Original tensors
T1 = rank_one_tensor(A, B, C)
T2 = rank_one_tensor(A, B_prime, C_prime)
original_sum = T1 + T2

# Flipped tensors
T3 = rank_one_tensor(A, B_sum, C)
T4 = rank_one_tensor(A, B_diff, C_prime)
flipped_sum = T3 + T4

# Verify the flip preserves the sum
assert np.allclose(original_sum, flipped_sum), "Flip should preserve tensor sum"
```

## 6. Verification & Where It Breaks

The authors verified their schemes by finding a rank-93 scheme for $5 \times 5$ matrices within minutes on a laptop using $G = C_3$ and diagonal partition $\{\{1,5\},\{2,4\},\{3\}\}$ with a flip limit of $10^8$ [s:037]. For $6 \times 6$ matrices, they found a rank-153 scheme using $G = C_3 \times \mathbb{Z}_2$ and diagonal partition $\{\{1,2\},\{3,4\},\{5,6\}\}$ with a flip limit of $10^9$, taking about 80 hours of CPU time [s:038]. All discovered schemes were successfully lifted to integer coefficients using modified Hensel lifting [s:039][s:042]. The method breaks down when the group order and field characteristic are not coprime, as certain schemes cannot be connected in the flip graph [s:025][s:026]. For example, over $\mathbb{F}_2$, Strassen's algorithm contains a rank-one tensor that would become zero if generated by orbit flips, making it unreachable from other $C_3 \times \mathbb{Z}_2$-invariant schemes [s:026]. The authors also note that for $n = 4$, they could not find any symmetric scheme with rank less than 49, while non-symmetric schemes with rank 47 exist [s:038].
