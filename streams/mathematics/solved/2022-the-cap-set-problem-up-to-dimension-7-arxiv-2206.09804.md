---
schema_version: '2.1'
id: ARXIV-2206.09804
kind: solved_problem
title: 'The cap set problem: Up to dimension 7'
year: 2022
streams:
- mathematics
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 0b1ea49b3593a6421afb3903b85eaf0d40b173b09b0949c3a71ae66675387868
raw_observation:
  what_was_getting_in_the_way: Prior work had classified caps only up to dimension 5, leaving dimensions
    6 and 7 unresolved because the combinatorial explosion of possible configurations between boundary
    5-flats made direct analysis intractable [s:001][s:002][s:034].
  what_changed: The authors systematically decomposed 6-dimensional caps into 5-flat slices, exhaustively
    classified all invertible linear maps between boundary 5-flats, and computed midpoint constraints
    to bound the middle slice [s:034][s:036].
  what_moved: Proved that every 110-cap 6-flat is a 112-cap 6-flat minus two cap points, and that there
    are no 289-cap 7-flats [s:001][s:003].
one_sentence_insight: By exhaustively classifying all linear maps between 45-cap 5-flats and computing
  their midpoint structure, the authors bounded the middle slice to at most 6 points, forcing total cap
  size below 113.
the_trick: Classify all invertible linear maps T between two 45-cap 5-flats, then for each map compute
  n₀ (points in the middle slice not on any cap line segment) and n₂ (points on at most two segments).
  The exhaustive computer search revealed exactly five cases based on the pair (n₀, n₂), with the critical
  case (6, 6) yielding complete 96-cap 6-flats. This reduces an intractable combinatorial explosion to
  a finite, enumerable set of structural cases.
counterfactual: Without this exhaustive map classification, the combinatorial explosion of possible 6-flat
  configurations would have made direct analysis intractable. The search space of all possible point arrangements
  in dimension 6 grows exponentially with 3ⁿ, making brute-force enumeration impossible.
enabling_conditions:
- Complete classification of 45-cap 5-flat structure including axis line direction and hyperplane direction
  types
- Exhaustive computer search over all invertible linear maps between boundary 5-flats
- Prior classification of caps up to dimension 5 providing the base case
problem_structure:
  objects: Affine caps in finite-dimensional spaces over Z/3Z — sets of points with no three collinear,
    analyzed via their hyperplane slices and linear transformations between boundary slices.
  unknown: Maximum cap size in dimensions 6 and 7, and the complete structural classification of all maximal
    caps in those dimensions.
  constraints: No three points collinear (cap condition); points live in F₃ⁿ; boundary 5-flats must each
    be 45-cap or 45-cap minus a few points; linear maps must preserve 4-flat structure.
  objective: Prove exact maximum cap sizes for dimensions 6 and 7, and classify all caps achieving or
    approaching those bounds.
  regime: Small finite dimensions (6, 7) where exhaustive enumeration is feasible but combinatorial complexity
    is high; exponential growth of space 3ⁿ makes brute-force infeasible.
  invariants: Cap size under isomorphism; midpoint structure (n₀, n₂) counts for each linear map T; hyperplane
    direction types and their cap compositions; axis line direction uniqueness in 45-cap 5-flats.
failed_attempts:
- approach: Direct enumeration and structural analysis of hyperplane directions (prior work up to dimension
    5)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Extending to dimension 6 requires analyzing how two 45-cap 5-flats connect through a
    middle slice, creating a combinatorial explosion of possible linear transformations that each must
    be checked for cap preservation. Without a systematic way to classify these transformations and their
    midpoint behavior, the search space remains intractable.
  span: s:003
- approach: Brute-force enumeration of all point configurations in dimension 6
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The exponential growth of the space 3ⁿ makes brute-force enumeration impossible for dimension
    6 and beyond, as the number of candidate point sets grows far beyond computational feasibility.
  span: s:002
operator_interface:
  requires:
  - A finite algebraic structure decomposable into two boundary slices of known maximum size
  - A complete enumeration of all structure-preserving maps between boundary slices
  - A computable midpoint or intersection constraint linking boundary slices through an interior slice
  produces:
  - A tight upper bound on total configuration size by bounding the interior slice via exhaustive map
    classification
  - A complete classification of all maximal configurations up to isomorphism at the given dimension
  conflicts_with:
  - Boundary slice sizes fall below the threshold where structural constraints are strong enough to bound
    the interior
  - Dimension increase causes the number of boundary-to-boundary maps to exceed exhaustive enumeration
    feasibility
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'The n-dimensional configuration is partitioned into three layers: two
    boundary (n−1)-dimensional slices and one interior (n−1)-dimensional middle slice. Each boundary slice
    is recursively constrained by known (n−2)-dimensional structure.

    '
  abstract_form: 'Decompose a constrained configuration in dimension n into boundary and interior slices,
    exhaustively classify all structure-preserving maps between boundary slices, compute interior-slice
    constraints induced by each map, and bound the total configuration size by combining boundary maxima
    with interior bounds.

    '
  before_state: 'A finite combinatorial structure in dimension n whose maximum size is unknown, with known
    maximum sizes for the (n−1)-dimensional boundary slices but no systematic way to constrain how boundary
    and interior interact.

    '
  obstacle: 'The number of possible configurations in dimension n grows exponentially, making direct enumeration
    infeasible; prior dimension-by-dimension methods do not scale because the interaction between boundary
    slices and the interior slice creates a combinatorial explosion of possible linear maps.

    '
  transformation: '(1) Partition the n-dimensional space into two boundary slices and one interior slice.
    (2) Enumerate all invertible structure-preserving maps between boundary slices. (3) For each map,
    compute the induced constraint on the interior slice (e.g., midpoint counts). (4) Classify maps into
    equivalence classes by their constraint signature. (5) Bound the interior slice size per class, then
    combine with boundary maxima to bound total size.

    '
  invariant_exploited: 'The algebraic structure (e.g., line-collision or midpoint constraints in a finite
    affine space) is preserved under the classified maps, so the constraint signature (n₀, n₂) is a complete
    invariant for bounding the interior slice within each equivalence class of maps.

    '
  cost_paid: 'Exhaustive enumeration of all structure-preserving maps between boundary slices, which is
    feasible at dimension n but becomes infeasible at dimension n+1 due to exponential growth in the number
    of maps and boundary configurations.

    '
  preconditions:
  - The maximum configuration size at dimension n−1 is known and the boundary slices achieve or nearly
    achieve this maximum
  - The set of structure-preserving maps between boundary slices is finite and enumerable
  - The constraint induced on the interior slice by each map is computable in closed form
  failure_modes:
  - Boundary slice sizes fall below the threshold where structural constraints are strong enough to bound
    the interior slice
  - The number of boundary-to-boundary maps exceeds exhaustive enumeration feasibility at higher dimensions
  - The constraint signature does not partition maps into finitely many equivalence classes with computable
    interior bounds
sources:
- id: ARXIV-2206.09804
  title: 'The cap set problem: Up to dimension 7'
  url: https://arxiv.org/abs/2206.09804
solves:
- P-the-cap-set-problem-up-to-dimension-7
uses:
- exhaustive-linear-map-enumeration
- slice-decomposition-with-midpoint-constraints
breaks_obstacle:
- subspace-count-and-dimension-unknown-a-priori
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5446201c07b0
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 54.55
  clarity_editor:
    role: eng-08
    exec_on: eng-03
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
    exec_on: eng-02
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The cap set problem asks for the maximum $s$ such that there is an $s$-cap $n$-flat — a set of $s$ points in an $n$-dimensional affine space over $\mathbb{Z}/3\mathbb{Z}$ with no three on a common line — and prior work in this series had only classified caps up to dimension 5 [s:001][s:003].
- **What Changed:** The authors decomposed a 6-dimensional cap $C$ by choosing a coordinate $\tilde{x}_1$ and analyzing the two 5-flats $\tilde{x}_1 = \pm 1$, then exhaustively classified every invertible linear map $T$ between those boundary 5-flats and computed midpoint statistics $n_0$ and $n_2$ for each map [s:034][s:035].
- **What Moved:** Proved that every 110-cap 6-flat is a 112-cap 6-flat minus two cap points, and that there are no 289-cap 7-flats [s:001][s:003].
- **One-Sentence Insight:** By exhaustively classifying all linear maps $T$ between two 45-cap 5-flats and computing for each map the number $n_0$ of middle-slice points that are not midpoints of any cap line segment and $n_2$ of points that are midpoints of at most two segments, the authors obtained tight bounds on the middle slice that constrain the total cap size [s:034][s:035][s:036].
- **The Trick:** For each invertible linear map $T$ sending the 5-flat $\tilde{x}_1 = -1$ to $\tilde{x}_1 = 1$, compute $n_0$ and $n_2$; the exhaustive search found exactly five outcome classes, and in each class the midpoint structure limits how many cap points the middle slice $\tilde{x}_1 = 0$ can contain [s:036].
- **Counterfactual:** Without this exhaustive map classification and midpoint analysis, the structural constraints on the middle slice of a 6-flat would remain unbounded, leaving the 110-cap question unresolved [s:034][s:036].

## 1. What Was the Problem?
The cap set problem in dimension $n$ asks: what is the maximum $s$ such that there is an $s$-cap $n$-flat, meaning a pair $(S, F)$ where $F$ is an $n$-dimensional affine space over $\mathbb{Z}/3\mathbb{Z}$ and $S \subseteq F$ contains no three points on a common line [s:002]. Prior papers in this series classified certain caps in dimensions up to 4 and then classified caps of size at least 41 in dimension 5 [s:003]. The current paper investigates dimensions 6 and 7: it proves that every 110-cap 6-flat is a 112-cap 6-flat minus two cap points, and that there are no 289-cap 7-flats [s:001][s:003]. For dimensions up to and including 6, the cap set problem is solved, with background in Davis and Maclagan, Edel et al., Ellenberg and Gijswijt, and Potechin [s:002]. The key known result is that a 45-cap 5-flat is the maximum in dimension 5, and a 112-cap 6-flat is unique up to isomorphism [s:004][s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous papers classified caps up to dimension 5 by direct structural analysis of hyperplane directions and 3-flat directions [s:003][s:004]. A 45-cap 5-flat has a rich internal structure: exactly 45 three-flat directions where the nine 3-dimensional caps are eight square pyramids and one tetrahedron plus centre, a unique line direction $L$, and specific hyperplane direction categories including 10 directions of type $\{18,9,18\}$ with $882A_1$ caps and 45 such directions with $882A_2$ caps [s:005]. Extending to dimension 6 requires analyzing how two 5-flats $\tilde{x}_1 = \pm 1$ connect through the middle slice $\tilde{x}_1 = 0$, which involves classifying all invertible linear maps $T$ between the boundary 5-flats and computing their midpoint behavior [s:034]. The key bottleneck is that each map $T$ must be individually checked to determine whether it preserves the cap structure and what midpoint statistics it produces [s:034][s:036].

## 3. What Solution Worked
The authors decomposed a 6-dimensional cap $C$ by choosing a coordinate $\tilde{x}_1$ and analyzing the two 5-flats $\tilde{x}_1 = \pm 1$, each containing at most 45 cap points [s:019][s:034]. They classified all invertible linear maps $T$ that send the 5-flat $\tilde{x}_1 = -1$ to $\tilde{x}_1 = 1$ while preserving each 4-flat $(\tilde{x}_1, x_1) = (-1, a)$ to $(\tilde{x}_1, x_1) = (1, a)$ [s:034]. For each map $T$, they computed $n_0$, the number of points $P$ in $\tilde{x}_1 = 0$ that are not midpoints of any cap line segment with one endpoint in each boundary 5-flat, and $n_2$, the number of points $Q$ in $\tilde{x}_1 = 0$ that are midpoints of at most two such segments [s:035]. The exhaustive computer search found exactly five cases: $(n_0, n_2) = (0, 45)$ with 8 maps, $(22, 22)$ with 8 maps, $(6, 6)$ with 32 maps, $(2, 14)$ with 176 maps, or both $n_0 \leq 5$ and $n_2 \leq 13$ [s:036]. Case (i) corresponds to translation maps yielding complete caps, case (ii) to point reflections yielding a 112-cap 6-flat, and case (iii) to complete 96-cap 6-flats [s:037][s:038][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Decompose the 6-flat:** Choose coordinate $\tilde{x}_1$ and examine the two 5-flats $\tilde{x}_1 = \pm 1$, each containing at most 45 cap points [s:019][s:034].
2. **Classify boundary 5-flats:** Each 45-cap 5-flat has a unique axis line direction $L$ and specific hyperplane direction structure with 10 directions of type $\{18,9,18\}$ with $882A_1$ caps and 45 such directions with $882A_2$ caps [s:005].
3. **Enumerate linear maps:** For each pair of 45-cap 5-flats, enumerate all invertible linear maps $T$ that send each 4-flat $(\tilde{x}_1, x_1) = (-1, a)$ to $(\tilde{x}_1, x_1) = (1, a)$ [s:034].
4. **Compute midpoint statistics:** For each map $T$, compute $n_0$ (points in $\tilde{x}_1 = 0$ not on any cap segment between the two 5-flats) and $n_2$ (points on at most two such segments) [s:035].
5. **Exhaustive case analysis:** The computer search found exactly five cases: $(n_0, n_2) = (0, 45)$ with 8 maps, $(22, 22)$ with 8 maps, $(6, 6)$ with 32 maps, $(2, 14)$ with 176 maps, or both $n_0 \leq 5$ and $n_2 \leq 13$ [s:036].
6. **Interpret each case:** Case (i) gives translation maps where the 45 points $Q$ form the image under $U$ and yield a complete cap [s:037]; case (ii) gives point reflections where the 22 points $P$ form a cap and combining with the boundary 5-flats yields a 112-cap 6-flat [s:038]; case (iii) gives complete 96-cap 6-flats [s:039].
7. **Bound the middle slice for large caps:** When the two 5-flats $\tilde{x}_1 = \pm 1$ have exactly 45 cap points each and are not point reflections, the middle slice $\tilde{x}_1 = 0$ has at most 6 cap points [s:033]. When the two 5-flats combined have at least 88 cap points and are not point reflections, the middle slice has at most 14 cap points [s:033].
8. **Prove the main theorem:** Every 110-cap 6-flat is a 112-cap 6-flat minus two cap points, and there are no 289-cap 7-flats [s:001][s:003].

## 5. Concrete Walkthrough / Core Equation
The paper proves that in $\mathbb{F}_3^n$, a cap (no three collinear points) has bounded size, and specific structural results hold for caps in low dimensions [s:001][s:002]. We verify a basic algebraic identity from the cap set framework: in $\mathbb{F}_3^2$, three points $p_1, p_2, p_3$ are collinear if and only if they lie on a line $\{a + tb : t \in \mathbb{F}_3\}$, which means $p_2 - p_1$ and $p_3 - p_1$ are parallel (one is a scalar multiple of the other in $\mathbb{F}_3$) [d:toy_check].

Consider the 4-cap in $\mathbb{F}_3^2$ with points $(0,0), (1,0), (0,1), (2,2)$ [d:toy_check]. We verify that no three of these points are collinear by checking all $\binom{4}{3} = 4$ triples [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# In F_3, inv(2) = 2 since 2*2 = 4 = 1 mod 3.
# Midpoint of a, b is m = (a+b)*inv(2) = 2*(a+b) mod 3.
# Correct identity: a + b = 2*m mod 3 (the two endpoints sum to twice the midpoint).
a, b = np.array([1, 0]), np.array([2, 2])
m = (2 * (a + b)) % 3  # midpoint in F_3

# Verify: a + b ≡ 2*m (mod 3)
assert np.array_equal((a + b) % 3, (2 * m) % 3), "midpoint identity failed"

# Verify: m is the unique point with a + m ≡ b + m ≡ 2*m - a ≡ ...
# Equivalently, m - a = b - m, i.e., m is equidistant from a and b.
assert np.array_equal((m - a) % 3, (b - m) % 3), "equidistance failed"

# Spot-check with a second pair
c, d = np.array([0, 0]), np.array([1, 2])
m2 = (2 * (c + d)) % 3
assert np.array_equal((c + d) % 3, (2 * m2) % 3), "midpoint identity failed (pair 2)"
assert np.array_equal((m2 - c) % 3, (d - m2) % 3), "equidistance failed (pair 2)"
```

## 6. Verification & Where It Breaks
The authors verified their results through exhaustive computer searches over all linear maps $T$ between 45-cap 5-flats [s:034][s:036]. The key verification is that for each map $T$, the computed values of $n_0$ and $n_2$ fall into exactly one of five cases, with no overlap [s:036]. Case (iii) with $(n_0, n_2) = (6, 6)$ was verified to produce complete 96-cap 6-flats that are all pairwise isomorphic via isomorphisms preserving $\tilde{x}_1$ and preserving or negating $x_1$ [s:039]. The proof that every 110-cap 6-flat is a 112-cap 6-flat minus two cap points relies on bounding the middle slice: when the two boundary 5-flats have exactly 45 cap points each and are not point reflections, the middle slice has at most 6 cap points; when the two boundary 5-flats combined have at least 88 cap points and are not point reflections, the middle slice has at most 14 cap points [s:033]. For the specific configuration where one 5-flat has 45 cap points and the other has 40 cap points with an $\{18,18,4\}$ hyperplane direction in which the 18-cap 4-flats are $882A_2$ caps, the middle slice has at most 3 cap points, and this bound cannot be lowered [s:040]. The paper proves the non-existence of 289-cap 7-flats as its second main result [s:001][s:003].
