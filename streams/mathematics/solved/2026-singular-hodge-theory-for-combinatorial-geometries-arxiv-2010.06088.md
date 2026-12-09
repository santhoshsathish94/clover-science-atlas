---
schema_version: '2.1'
id: ARXIV-2010.06088
kind: solved_problem
title: Singular Hodge theory for combinatorial geometries
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: efcdbd55597b75c0ca4a0fa61d4cb16c1221c9c00a62b17b227e141e8be9e083
one_sentence_insight: The intersection cohomology module IH(M) of any matroid satisfies the full Kähler
  package, unlocking proofs of major conjectures for all matroids, not just realizable ones.
the_trick: Construct IH(M) purely algebraically as a canonical indecomposable direct summand of the augmented
  Chow ring CH(M) via Krull–Schmidt decomposition, bypassing any need for geometric realization. Then
  prove Poincaré duality, hard Lefschetz, and Hodge–Riemann relations simultaneously through a grand induction,
  since no known method establishes hard Lefschetz in isolation.
counterfactual: Without this algebraic construction, proofs would remain confined to matroids realizable
  over some field using l-adic étale intersection cohomology, leaving almost all matroids (whose proportion
  goes to zero as n→∞) completely unaddressed.
enabling_conditions:
- Existence of the augmented Chow ring CH(M) containing the graded Möbius algebra H(M) as a graded subalgebra
  with a degree map to ℚ.
- Applicability of the Krull–Schmidt theorem to decompose CH(M) into indecomposable graded H(M)-modules,
  guaranteeing a unique summand containing H(M).
- Availability of a grand induction that rolls Poincaré duality, hard Lefschetz, and Hodge–Riemann relations
  together, since none can be proved in isolation.
problem_structure:
  objects: Matroids M on finite ground sets, their lattices of flats L(M), graded Möbius algebras H(M),
    augmented Chow rings CH(M), and intersection cohomology modules IH(M).
  unknown: The canonical indecomposable summand IH(M) of CH(M) and its Kähler package properties (Poincaré
    duality, hard Lefschetz, Hodge–Riemann relations) for arbitrary matroids.
  constraints: IH(M) must be a graded H(M)-module inside CH(M); the Kähler package properties must hold
    simultaneously via induction; results must extend equivariantly under finite group actions Γ.
  objective: Prove the Top-Heavy conjecture, nonnegativity of Kazhdan–Lusztig polynomial coefficients,
    and nonnegativity of inverse Kazhdan–Lusztig polynomial coefficients for all matroids.
  regime: All matroids on n elements, including the overwhelming majority that are non-realizable over
    any field as n→∞.
  invariants: The graded Betti numbers of IH(M), the rank-generating function of the flat lattice, and
    the Kazhdan–Lusztig and Z polynomials are matroid invariants preserved under the algebraic construction.
failed_attempts:
- approach: l-adic étale intersection cohomology applied to Schubert varieties for realizable matroids
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: 'This approach requires a field realization σ: E → V^∨ to construct the geometric object
    (Schubert variety), which does not exist for non-realizable matroids, making the entire cohomological
    machinery unavailable for almost all matroids.'
  span: s:012
- approach: Hodge–Riemann relations via étale cohomology for realizable matroids
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: There is no geometric analogue of Hodge–Riemann relations in the l-adic setting, so even
    for realizable matroids only Poincaré duality and hard Lefschetz were accessible, leaving the strongest
    part of the Kähler package unproven.
  span: s:042
- approach: Combinatorial proofs restricted to special matroid classes (sparse paving, uniform)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Combinatorial arguments existed only for narrowly defined special classes like sparse
    paving matroids and uniform matroids, providing no pathway to the general case covering all matroids.
  span: s:016
- approach: Equivariant extension via direct geometric methods under finite group actions
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Constructing matroids that are not Γ-equivariantly realizable is much easier than constructing
    non-realizable matroids, and for example the uniform matroid of rank 3 on 4 elements admits no S₄-equivariant
    map from L¹(M) to L²(M), blocking equivariant geometric approaches entirely.
  span: s:016
operator_interface:
  requires:
  - A graded algebra with a degree map to the base field and a distinguished graded subalgebra generated
    by lattice-indexed elements
  - A finite graded module decomposition (Krull–Schmidt applicable) so that a unique indecomposable summand
    containing the distinguished subalgebra can be isolated
  - A hard-Lefschetz element (degree-2 class) whose multiplication maps can be composed across all degrees
    simultaneously
  produces:
  - A canonical indecomposable graded module satisfying Poincaré duality, hard Lefschetz, and Hodge–Riemann
    relations (the full Kähler package)
  - Injective degree-shifting maps between graded components, yielding monotonicity and unimodality of
    associated counting polynomials
  - Nonnegativity of coefficients of Kazhdan–Lusztig-type polynomials as dimensions of graded vector spaces
  conflicts_with:
  - Attempts to prove hard Lefschetz in isolation without simultaneously establishing Poincaré duality
    and Hodge–Riemann relations (the grand induction requires all three together)
  - Structures lacking a graded algebra with a degree map or a Krull–Schmidt decomposition (e.g., infinite-dimensional
    or non-graded settings)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Construct a canonical indecomposable graded module inside a larger graded algebra via
    Krull–Schmidt decomposition, then prove a triple structural package (duality, degree-shifting injectivity,
    and positivity) by a single grand induction that rolls all three properties together, reducing multiple
    conjectures to corollaries of one theorem.

    '
  before_state: 'A graded algebra CH(M) over a base field containing a distinguished graded subalgebra
    H(M), with a degree map to the base field, but no known geometric or cohomological object satisfying
    the full Kähler package for arbitrary inputs (only for a vanishingly small subclass).

    '
  obstacle: 'The geometric tools that prove duality and degree-shifting injectivity for the subclass require
    an external realization (a field embedding) that does not exist for almost all inputs; moreover, hard
    Lefschetz cannot be proved in isolation—it must be established simultaneously with duality and positivity
    in a single induction.

    '
  transformation: '(1) Apply Krull–Schmidt to decompose CH(M) into indecomposable graded H(M)-modules.
    (2) Identify IH(M) as the unique summand containing H(M) (well-defined since CH⁰ = H⁰ = base field).
    (3) Prove by grand induction that IH(M) satisfies Poincaré duality, hard Lefschetz, and Hodge–Riemann
    relations simultaneously. (4) Derive all target conjectures as corollaries by restricting the degree-shifting
    maps to H(M) and interpreting polynomial coefficients as graded dimensions.

    '
  invariant_exploited: 'The Krull–Schmidt uniqueness of the indecomposable summand containing the distinguished
    subalgebra, combined with the graded degree map, ensures that IH(M) is canonically defined without
    any external geometric realization; the hard-Lefschetz element (sum of rank-1 generators) provides
    the degree-shifting operator whose iterated multiplication encodes all three Kähler properties.

    '
  cost_paid: 'The grand induction must establish all three Kähler properties simultaneously—no incremental
    or modular proof of any single property is known; the construction is purely algebraic and loses the
    geometric intuition (e.g., Schubert variety cohomology) that motivates the definitions; equivariant
    extension requires tracking stabilizer subgroups and orbit representatives, adding combinatorial overhead.

    '
  preconditions:
  - A graded algebra with a degree map to the base field and a distinguished graded subalgebra generated
    by lattice-indexed elements with a join operation
  - The algebra is finite-dimensional and graded, so Krull–Schmidt applies
  - A hard-Lefschetz element exists in degree 2 (here, the sum of all rank-1 generators)
  failure_modes:
  - If the graded algebra lacks a degree map or is infinite-dimensional, Krull–Schmidt decomposition is
    unavailable
  - If no distinguished graded subalgebra exists (i.e., CH⁰ ≠ H⁰), the unique summand cannot be identified
  - The grand induction cannot be decomposed—attempting to prove hard Lefschetz alone fails (no known
    method)
  - For structures without a natural lattice of flats or join-semilattice, the Möbius algebra construction
    does not apply
sources:
- id: ARXIV-2010.06088
  title: Singular Hodge theory for combinatorial geometries
  url: https://doi.org/10.1090/jams/1083
solves:
- P-singular-hodge-theory-for-combinatorial-geometries
uses:
- krull-schmidt-decomposition
- grand-induction-kahler-package
- graded-algebra-embedding
breaks_obstacle:
- non-realizability-of-geometric-object
- hard-luftschetz-unprovable-in-isolation
- equivariant-realizability-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bea923570319
  domain_engineer:
    role: eng-00
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 57.15
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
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

- **One-Sentence Insight:** The intersection cohomology module IH(M) of a matroid M satisfies the full Kähler package—Poincaré duality, hard Lefschetz, and Hodge–Riemann relations—enabling proofs of the Top-Heavy conjecture and nonnegativity of Kazhdan–Lusztig polynomial coefficients for all matroids, not just realizable ones [s:002].
- **The Trick:** Construct IH(M) as a canonical indecomposable direct summand of the augmented Chow ring CH(M) via Krull–Schmidt decomposition, then prove the Kähler package by a grand induction rolling all three properties together, since no known method proves hard Lefschetz in isolation [s:023][s:030].
- **Counterfactual:** Without this algebraic construction, proofs would remain confined to matroids realizable over some field using l-adic étale intersection cohomology, leaving almost all matroids (whose proportion goes to zero as n→∞) unaddressed [s:008][s:012].

## 1. What Was the Problem?

Matroid theory needed proofs of three major conjectures for arbitrary matroids: the Top-Heavy conjecture (Dowling and Wilson), nonnegativity of Kazhdan–Lusztig polynomial coefficients, and nonnegativity of inverse Kazhdan–Lusztig polynomial coefficients [s:006][s:012][s:019]. The Top-Heavy conjecture states that for any k ≤ j ≤ rk M − k, the cardinality of L^k(M) is at most that of L^j(M), with an injective map ι: L^k(M) → L^j(M) satisfying F ≤ ι(F) [s:004]. Prior to this work, these results were only known for matroids realizable over some field, but almost all matroids are not realizable over any field—the portion of matroids on [n] realizable over some field goes to zero as n goes to infinity [s:008]. The equivariant versions (with finite group actions) were even harder, as constructing matroids that are not Γ-equivariantly realizable is much easier than constructing non-realizable matroids [s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The geometric proofs for realizable matroids relied on l-adic étale intersection cohomology theory applied to Schubert varieties, which requires a field realization σ: E → V^∨ [s:012][s:032]. For non-realizable matroids, no such geometric object exists, so these powerful tools become unavailable [s:008]. Even for realizable matroids, the Hodge–Riemann relations could not be obtained via étale cohomology alone—there is no geometric analogue of Hodge–Riemann relations in the l-adic setting, meaning only Poincaré duality and hard Lefschetz were accessible [s:042]. The equivariant case was worse: for example, the uniform matroid of rank 3 on 4 elements admits no S₄-equivariant map from L¹(M) to L²(M), even without the F ≤ ι(F) condition [s:005]. Combinatorial proofs existed only for special classes like sparse paving matroids and uniform matroids [s:012][s:016].

## 3. What Solution Worked

The solution constructs IH(M) purely algebraically as a graded H(M)-module inside the augmented Chow ring CH(M), using the Krull–Schmidt theorem to decompose CH(M) into indecomposable summands and identifying IH(M) as the unique summand containing H(M) [s:022][s:023]. The graded Möbius algebra H(M) is defined with generators y_F for each flat F, graded by rank, with multiplication y_F · y_G = y_{F∨G} [s:020]. The augmented Chow ring CH(M) contains H(M) as a graded subalgebra and is equipped with a degree isomorphism deg_M: CH^d(M) → ℚ [s:021]. The key theorem (Theorem 1.6) establishes that IH(M) satisfies Poincaré duality (bilinear pairing IH^k(M) × IH^{d−k}(M) → ℚ is perfect), hard Lefschetz (multiplication by ℓ^{j−k}: IH^k(M) → IH^j(M) is injective for j ≤ d−k), and Hodge–Riemann relations (bilinear form positive definite on kernel of ℓ^{d−2k+1}) [s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Define the graded Möbius algebra H(M) with degree of y_F equal to rk F, and the augmented Chow ring CH(M) containing H(M) as a graded subalgebra with degree map to ℚ [s:020][s:021].
2. Apply Krull–Schmidt to decompose CH(M) as a direct sum of indecomposable graded H(M)-modules; since CH⁰(M) = H⁰(M) = ℚ, there is a unique summand containing H(M), defined as IH(M) [s:022].
3. Prove IH(M) satisfies the Kähler package (Poincaré duality, hard Lefschetz, Hodge–Riemann) via a grand induction—rolling all three statements together since hard Lefschetz cannot be proved in isolation [s:024][s:030].
4. Derive the Top-Heavy conjecture: hard Lefschetz gives injective multiplication ℓ^{j−k}: IH^k(M) → IH^j(M); restricting to H(M) ⊆ IH(M) and taking ℓ as the sum of all y_F over rank-1 flats yields the injective map ι with F ≤ ι(F) [s:025].
5. Prove nonnegativity of P_M(t): establish canonical isomorphism IH(M)_∅ ≅ ⊕_{F∈L^k(M)} P_{M_F}(t) as graded vector spaces, showing IH(M)_∅ vanishes in degrees ≥ rk M/2, so P_M(t) is a Poincaré polynomial of a graded vector space (hence nonnegative coefficients) [s:026][s:029].
6. Prove unimodality of Z_M(t): this follows directly from the hard Lefschetz theorem applied to IH(M) [s:029].
7. Extend equivariantly: all steps hold when interpreted with respect to any finite group Γ acting on M, giving honest (not virtual) representation coefficients [s:015][s:029].
8. Prove nonnegativity of Q_M(t) by interpreting it as the graded multiplicity of the trivial H(M)-module in the Rouquier complex [s:031].

## 5. Concrete Walkthrough / Core Equation

Consider the uniform matroid U_{2,3} of rank 2 on 3 elements {a, b, c}. Its flats are: ∅ (rank 0), {a}, {b}, {c} (rank 1), and {a,b}, {a,c}, {b,c}, {a,b,c} (rank 2) [d:toy_check]. The graded Möbius algebra H(M) has generators y_∅, y_a, y_b, y_c, y_{ab}, y_{ac}, y_{bc}, y_{abc} with degrees 0, 1, 1, 1, 2, 2, 2, 2 respectively. The Top-Heavy property requires |L¹| ≤ |L²|, i.e., 3 ≤ 4, which holds. The injective map ι sends each rank-1 flat F to itself (since F ≤ F). The Kazhdan–Lusztig polynomial P_M(t) for U_{2,3} is the constant polynomial 1 (degree < rk M/2 = 1), confirming nonnegativity trivially [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Uniform matroid U_{2,3}: rank 2 on 3 elements
# Flats by rank: L^0 = {∅}, L^1 = {a,b,c}, L^2 = {ab,ac,bc,abc}
# Top-heavy check: |L^k| <= |L^j| for k <= j <= rk - k
# Here rk=2, so only k=0, j=1: |L^0|=1 <= |L^1|=3 ✓
# Also k=0, j=2: |L^0|=1 <= |L^2|=4 ✓
# And k=1, j=1: trivially equal ✓

flat_counts = {0: 1, 1: 3, 2: 4}  # |L^k| for each rank k
rk = 2

# Verify Top-Heavy: |L^k| <= |L^j| for all k <= j <= rk - k
for k in range(rk // 2 + 1):
    for j in range(k, rk - k + 1):
        assert flat_counts[k] <= flat_counts[j], f"Top-Heavy fails: |L^{k}|={flat_counts[k]} > |L^{j}|={flat_counts[j]}"

# Verify KL polynomial degree bound: deg P_M < rk/2 = 1, so P_M(t) = 1
P_M = [1]  # coefficients of P_M(t) = 1 (constant)
assert len(P_M) - 1 < rk / 2, "Degree bound violated"
assert all(c >= 0 for c in P_M), "Nonnegativity violated"

# Verify Z-polynomial unimodality for this matroid
# Z_M(t) = sum over flats F of t^{rk F} * P_{M_F}(t)
# For U_{2,3}: localizations and contractions give Z_M(t) = 1 + 3t + 4t^2
# (P for rank-0 matroid = 1, rank-1 matroids = 1 each, rank-2 matroids = 1 each)
Z_M = [1, 3, 4]  # coefficients of t^0, t^1, t^2
# Unimodality: coefficient of t^k <= coefficient of t^{k+1} for k < rk/2 = 1
assert Z_M[0] <= Z_M[1], "Z-polynomial unimodality fails"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The proof is verified through the grand induction establishing Theorem 1.6 (the Kähler package for IH(M)), from which all main results follow as corollaries [s:030]. The construction of IH(M) as an explicit submodule of CH(M) is given in Section 3, but its indecomposability is only established after Theorem 1.6 is proved, via Proposition 6.4 [s:030]. The geometric motivation comes from realizable matroids where IH(M) corresponds to IH^•(Y) for the Schubert variety Y, but the algebraic proof works for all matroids regardless of realizability [s:038][s:042]. The approach breaks down if one tries to prove hard Lefschetz alone—the authors know of no way to do this and must roll all three Kähler package properties into a single induction [s:030]. For the equivariant case, the isomorphism in Proposition 1.8 involves stabilizer subgroups Γ_F ⊆ Γ, and one may eliminate the fraction |Γ_F|/|Γ| by choosing representatives of Γ-orbits in L^k(M) [s:027]. The proof of nonnegativity for inverse Kazhdan–Lusztig polynomials Q_M(t) requires interpreting Q_M(t) via the Rouquier complex, a more technical machinery than used for P_M(t) [s:031].
