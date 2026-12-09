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
one_sentence_insight: A purely combinatorial intersection cohomology module IH(M) inside the Chow ring
  satisfies the full Kähler package for every matroid, resolving Top-Heavy and KL nonnegativity universally.
the_trick: The authors construct IH(M) explicitly as a submodule of the augmented Chow ring CH(M), bypassing
  any need for algebraic geometry or field realizability. They then prove Poincaré duality, hard Lefschetz,
  and Hodge–Riemann relations simultaneously via a single grand induction, because none of the three properties
  can be established in isolation—the induction rolls all three together.
counterfactual: Without the combinatorial construction, the Kähler package and hence Top-Heavy and KL
  nonnegativity would remain provable only for matroids realizable over some field, which constitute a
  vanishing fraction of all matroids as the ground set grows.
enabling_conditions:
- The augmented Chow ring CH(M) exists for every matroid (not just realizable ones) and carries a degree
  isomorphism to Q in top degree.
- The graded Möbius algebra H(M) embeds into CH(M) as a graded subalgebra, enabling Krull–Schmidt decomposition
  into indecomposable summands.
- The three Hodge-theoretic properties (Poincaré duality, hard Lefschetz, Hodge–Riemann) can be proved
  simultaneously by a single induction even though none is provable alone.
problem_structure:
  objects: Matroids M on a finite ground set E, their flat lattices L(M), the graded Möbius algebra H(M),
    the augmented Chow ring CH(M), and the combinatorial intersection cohomology module IH(M) as a graded
    H(M)-module.
  unknown: The explicit construction of IH(M) as an indecomposable direct summand of CH(M) containing
    H(M), and verification that it satisfies Poincaré duality, hard Lefschetz, and Hodge–Riemann relations
    for all matroids regardless of realizability.
  constraints: The construction must work for all matroids including non-realizable ones; the Kähler package
    must hold with respect to any positive linear combination in H^1(M); equivariant versions must track
    Gamma-representations for each flat when a finite group acts on M.
  objective: Prove the Top-Heavy conjecture (cardinality inequality and injective flat map) and nonnegativity
    of Kazhdan–Lusztig polynomial coefficients for all matroids, plus unimodality of Z_M(t) and nonnegativity
    of inverse KL polynomials Q_M(t).
  regime: All finite matroids on n elements, including the asymptotic regime where almost all matroids
    are non-realizable over any field as n grows.
  invariants: 'The flat lattice L(M) with its rank function, the graded algebra structure of H(M) and
    CH(M), the degree map deg_M: CH^d(M) -> Q, and the Krull–Schmidt decomposition type of CH(M) as an
    H(M)-module.'
failed_attempts:
- approach: l-adic étale intersection cohomology of the Schubert variety associated to a realization of
    the matroid
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This geometric approach requires the matroid to be realizable over some field F, meaning
    one must exhibit a linear map whose independent sets recover the matroid structure, but the fraction
    of matroids on [n] that are realizable over any field goes to zero as n approaches infinity, leaving
    the vast majority of matroids with no available geometric object.
  span: s:008
- approach: Classical Hodge-theoretic arguments via algebraic geometry for realizable matroids
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Even in the realizable case, l-adic étale cohomology provides no geometric analogue of
    the Hodge–Riemann relations, so the full Kähler package was inaccessible even when a realization existed.
  span: s:042
- approach: Equivariant geometric methods for Gamma-symmetric matroids
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Equivariant versions were even harder because it is much easier to construct matroids
    that are not Gamma-equivariantly realizable than matroids that are not realizable at all, making the
    geometric approach doubly insufficient for symmetry-respecting results.
  span: s:016
operator_interface:
  requires:
  - A graded algebra A with a distinguished degree-0 component isomorphic to the base field
  - A grading on A bounded above by an integer d (the rank)
  - A positive element ℓ in degree 1 of the distinguished subalgebra
  - A Krull–Schmidt category so that A decomposes uniquely into indecomposable graded modules
  produces:
  - A distinguished indecomposable graded submodule IH(M) ⊆ A satisfying Poincaré duality, hard Lefschetz,
    and Hodge–Riemann relations simultaneously
  - Hard Lefschetz injections IH^k → IH^j for k ≤ j ≤ d−k, yielding cardinality inequalities and injective
    maps on distinguished sub-levels
  - Nonnegativity of coefficients of a distinguished polynomial (Poincaré polynomial of IH) and unimodality
    of a companion polynomial
  conflicts_with:
  - Structures lacking a Krull–Schmidt decomposition (e.g., infinite-dimensional graded algebras without
    finiteness conditions)
  - Settings where the distinguished subalgebra does not sit in degree 0 with a one-dimensional component
    (breaking the uniqueness of the summand containing it)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A distinguished indecomposable summand of a graded algebra is constructed explicitly
    as a submodule, then a single simultaneous induction establishes three interdependent structural properties
    (duality, a Lefschetz-type isomorphism, and a positivity condition) that together imply multiple downstream
    conjectures.

    '
  before_state: 'A graded algebra A over ℚ with a distinguished graded subalgebra H, a top-degree isomorphism
    A^d → ℚ, and a grading bounded by d. Three desired properties—Poincaré duality, hard Lefschetz, and
    Hodge–Riemann positivity—are each known to imply important downstream results, but none is provable
    in isolation, and the existing geometric proof of one of them requires an external realizability condition
    that fails for almost all instances.

    '
  obstacle: 'The three desired properties are mutually reinforcing but individually unprovable by induction;
    moreover, the only existing proof route passes through an external geometric object whose existence
    is guaranteed only for a vanishingly small fraction of instances, leaving the vast majority of cases
    completely inaccessible.

    '
  transformation: '(1) Identify the unique indecomposable graded H-summand IH of A containing H via Krull–Schmidt.
    (2) Construct IH explicitly as a submodule of A preserved by all symmetries. (3) Prove Poincaré duality,
    hard Lefschetz, and Hodge–Riemann relations for IH in a single grand induction, rolling all three
    into one simultaneous argument. (4) Restrict the resulting Lefschetz injections to H to obtain cardinality
    inequalities and injective maps; interpret a distinguished polynomial as the Poincaré polynomial of
    IH to obtain coefficient nonnegativity.

    '
  invariant_exploited: 'The Krull–Schmidt uniqueness of the indecomposable summand containing H (guaranteed
    by A^0 = H^0 = ℚ) provides a canonical, symmetry-preserving target for the induction; the degree isomorphism
    A^d → ℚ supplies the nondegenerate pairing needed for Poincaré duality; and the join operation in
    the underlying lattice gives H its algebra structure, making multiplication by ℓ a well-defined degree-shifting
    map.

    '
  cost_paid: 'The construction of IH as an explicit submodule (rather than merely invoking Krull–Schmidt
    existence) requires a detailed combinatorial analysis of the submodule structure of A; the grand induction
    must handle all three properties simultaneously, precluding any modular or incremental proof strategy;
    and the identification of IH with a geometric intersection cohomology remains conjectural for instances
    lacking an external realization.

    '
  preconditions:
  - A graded algebra A with a distinguished subalgebra H such that A^0 = H^0 is one-dimensional over the
    base field
  - A top-degree linear functional deg: A^d → ℚ providing a perfect pairing candidate
  - A positive element ℓ ∈ H^1 (positive meaning it pairs positively with the top-degree functional on
    all relevant kernels)
  - The ambient category satisfies Krull–Schmidt (finite-length graded modules over a graded Noetherian
    algebra)
  failure_modes:
  - If the distinguished subalgebra H does not contain a one-dimensional degree-0 component, the Krull–Schmidt
    summand containing H is no longer unique, and the construction of IH fails
  - If the algebra A is not finitely generated or the grading is unbounded, the Krull–Schmidt decomposition
    may not exist
  - The grand induction cannot be decomposed: attempting to prove hard Lefschetz alone (without duality
      and Hodge–Riemann) is currently impossible, so the method does not yield any single property in
      isolation
  - The geometric interpretation of IH as intersection cohomology of a Schubert variety is only verified
    for realizable instances; for non-realizable instances, IH is defined purely combinatorially with
    no known geometric model
sources:
- id: ARXIV-2010.06088
  title: Singular Hodge theory for combinatorial geometries
  url: https://doi.org/10.1090/jams/1083
solves:
- P-singular-hodge-theory-for-combinatorial-geometries
uses:
- combinatorial_intersection_cohomology_construction
- simultaneous_induction_kahler_package
- krull_schmidt_indecomposable_summand_extraction
breaks_obstacle:
- nonrealizability_barrier_to_geometric_methods
- inseparability_of_hodge_properties_under_isolated_proof
depends_on: []
combines_with:
- ARXIV-1904.08287
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 56.36
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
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
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The intersection cohomology module $\operatorname{IH}(\mathrm{M})$ of any matroid $\mathrm{M}$—defined as the unique indecomposable summand of the augmented Chow ring $\operatorname{CH}(\mathrm{M})$ containing $\operatorname{H}(\mathrm{M})$—satisfies the full Kähler package (Poincaré duality, hard Lefschetz, and Hodge–Riemann relations), which immediately yields the Top-Heavy conjecture and nonnegativity of Kazhdan–Lusztig polynomial coefficients for all matroids [s:002][s:024].
- **The Trick:** Rather than relying on algebraic geometry (which only works for realizable matroids), the authors construct $\operatorname{IH}(\mathrm{M})$ purely combinatorially as an explicit submodule of $\operatorname{CH}(\mathrm{M})$, then prove by a grand induction that it is an indecomposable direct summand satisfying the Kähler package—rolling all three Hodge-theoretic properties into a single simultaneous induction [s:023][s:030].
- **Counterfactual:** Without this combinatorial construction, the Kähler package and hence the Top-Heavy conjecture and KL nonnegativity would remain accessible only for matroids realizable over some field, which constitute a vanishing fraction of all matroids as $n \to \infty$ [s:008].

## 1. What Was the Problem?

The Top-Heavy conjecture, originally posed by Dowling and Wilson, asserts that for any matroid $\mathrm{M}$ on a finite set $E$ with flat lattice $\mathcal{L}(\mathrm{M})$, the cardinality of $\mathcal{L}^{k}(\mathrm{M})$ is at most the cardinality of $\mathcal{L}^{j}(\mathrm{M})$ for $k \leq j \leq \operatorname{rk}\mathrm{M} - k$, and there exists an injective map $\iota\colon\mathcal{L}^{k}(\mathrm{M})\to\mathcal{L}^{j}(\mathrm{M})$ satisfying $F\leq\iota(F)$ [s:004]. Equivariantly, there should be an injection of permutation representations $\mathbb{Q}\mathcal{L}^{k}(\mathrm{M})\to\mathbb{Q}\mathcal{L}^{j}(\mathrm{M})$ for any finite group $\Gamma$ acting on $\mathrm{M}$ [s:005]. Separately, the nonnegativity of coefficients of Kazhdan–Lusztig polynomials $P_{\mathrm{M}}(t)$ for all matroids was conjectured in [21, Conjecture 2.3] and remained open for non-realizable matroids [s:012]. Both problems were known for Boolean lattices and projective geometries via classical arguments [s:007], and for matroids realizable over some field via $l$-adic étale intersection cohomology [s:008][s:012], but almost all matroids are non-realizable over any field [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The existing proofs for realizable matroids relied on $l$-adic étale intersection cohomology of the Schubert variety $Y$ associated to a realization $\sigma\colon E \to V^{\vee}$ [s:032][s:042]. This geometric approach requires a matroid to be realizable over some field $\mathbb{F}$, meaning one must exhibit a linear map whose independent sets recover the matroid structure [s:032]. The bottleneck is fundamental: the portion of matroids on $[n]$ that are realizable over some field goes to zero as $n$ goes to infinity [s:008]. No algebraic-geometric object is available for the vast majority of matroids. Furthermore, even in the realizable case, $l$-adic étale cohomology provides no geometric analogue of the Hodge–Riemann relations, so the full Kähler package was inaccessible [s:042]. The equivariant versions of these results were even harder, since it is much easier to construct matroids that are not $\Gamma$-equivariantly realizable than matroids that are not realizable at all [s:016].

## 3. What Solution Worked

The authors introduce a purely combinatorial intersection cohomology module $\operatorname{IH}(\mathrm{M})$ defined inside the augmented Chow ring $\operatorname{CH}(\mathrm{M})$ of the matroid [s:021][s:023]. The graded Möbius algebra $\operatorname{H}(\mathrm{M})$ sits inside $\operatorname{CH}(\mathrm{M})$ as a graded subalgebra [s:021], and by the Krull–Schmidt theorem, $\operatorname{CH}(\mathrm{M})$ decomposes uniquely into indecomposable graded $\operatorname{H}(\mathrm{M})$-modules [s:022]. The module $\operatorname{IH}(\mathrm{M})$ is defined as the unique summand containing $\operatorname{H}(\mathrm{M})$, but the key work is constructing it explicitly as a submodule of $\operatorname{CH}(\mathrm{M})$ and proving it is indeed an indecomposable direct summand [s:023]. The central result (Theorem 1.6) establishes that $\operatorname{IH}(\mathrm{M})$ satisfies Poincaré duality, hard Lefschetz, and Hodge–Riemann relations with respect to any positive linear combination $\ell \in \operatorname{H}^{1}(\mathrm{M})$ [s:024]. From this, the Top-Heavy conjecture follows by restricting the hard Lefschetz injection to the subalgebra $\operatorname{H}(\mathrm{M})$ [s:025], and KL nonnegativity follows because $P_{\mathrm{M}}(t)$ becomes the Poincaré polynomial of a graded vector space [s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the algebraic framework.** For a matroid $\mathrm{M}$ of rank $d$, form the graded Möbius algebra $\operatorname{H}(\mathrm{M})$ with grading by flat rank and multiplication via the join operation $\vee$ in $\mathcal{L}(\mathrm{M})$ [s:020]. Embed it into the augmented Chow ring $\operatorname{CH}(\mathrm{M})$, which carries a degree isomorphism $\deg_{\mathrm{M}}\colon\operatorname{CH}^{d}(\mathrm{M})\to\mathbb{Q}$ [s:021].

2. **Identify $\operatorname{IH}(\mathrm{M})$ via Krull–Schmidt.** Since $\operatorname{CH}^{0}(\mathrm{M})=\operatorname{H}^{0}(\mathrm{M})=\mathbb{Q}$, there is a unique indecomposable summand containing $\operatorname{H}(\mathrm{M})$; call it $\operatorname{IH}(\mathrm{M})$ [s:022]. Then construct $\operatorname{IH}(\mathrm{M})$ explicitly as a submodule of $\operatorname{CH}(\mathrm{M})$ preserved by all symmetries of $\mathrm{M}$ [s:023].

3. **Prove the Kähler package by grand induction.** Establish Poincaré duality (nondegenerate pairing $\operatorname{IH}^{k}(\mathrm{M})\times\operatorname{IH}^{d-k}(\mathrm{M})\to\mathbb{Q}$), hard Lefschetz (multiplication by $\ell^{d-2k}$ is an isomorphism), and Hodge–Riemann relations (positivity on kernels) simultaneously in a single induction [s:024]. The authors note they know of no way to prove hard Lefschetz alone, so all three are rolled together [s:030].

4. **Derive Top-Heavy from hard Lefschetz.** The hard Lefschetz map $\ell^{j-k}\colon\operatorname{IH}^{k}(\mathrm{M})\to\operatorname{IH}^{j}(\mathrm{M})$ is injective for $j\leq d-k$; restricting to $\operatorname{H}(\mathrm{M})\subseteq\operatorname{IH}(\mathrm{M})$ and taking $\ell$ to be the sum of all $y_F$ over rank-1 flats yields the injective map $\iota$ and the cardinality inequality [s:025].

5. **Derive KL nonnegativity via Proposition 1.8.** The vanishing of $\operatorname{IH}(\mathrm{M})_{\varnothing}$ in degrees $\geq \operatorname{rk}\mathrm{M}/2$ and the canonical isomorphism for $\mathfrak{m}^{p}\operatorname{IH}(\mathrm{M})/\mathfrak{m}^{p+1}\operatorname{IH}(\mathrm{M})$ yield, by induction on rank, that $P_{\mathrm{M}}(t)$ is a Poincaré polynomial of a graded vector space (hence nonneg) and $Z_{\mathrm{M}}(t)$ is unimodal by hard Lefschetz [s:026][s:028][s:029].

6. **Equivariant strengthening.** All steps persist when a finite group $\Gamma$ acts on $\mathrm{M}$, giving honest (not virtual) representation coefficients for $P_{\mathrm{M}}^{\Gamma}(t)$ and subrepresentation inclusions for $Z_{\mathrm{M}}^{\Gamma}(t)$ [s:015][s:029].

7. **Inverse KL polynomials.** The nonnegativity of $Q_{\mathrm{M}}(t)$ is proved by interpreting it as the graded multiplicity of the trivial module in a Rouquier complex of $\operatorname{H}(\mathrm{M})$-modules, using Theorem 1.6 [s:031][s:019].

## 5. Concrete Walkthrough / Core Equation

Let us verify the Top-Heavy cardinality inequality for the uniform matroid $U_{2,3}$ on ground set $E = \{1,2,3\}$ of rank 2. The flats are: $\emptyset$ (rank 0), $\{1\}, \{2\}, \{3\}$ (rank 1), and $E$ itself (rank 2). So $|\mathcal{L}^0| = 1$, $|\mathcal{L}^1| = 3$, $|\mathcal{L}^2| = 1$. The Top-Heavy condition requires $|\mathcal{L}^k| \leq |\mathcal{L}^j|$ for $k \leq j \leq \operatorname{rk}\mathrm{M} - k$, i.e., $k \leq j \leq 2-k$. For $k=0, j=1$: $1 \leq 3$ ✓. For $k=0, j=2$: $1 \leq 1$ ✓. There is no valid $k=1$ case since $j \leq 2-1=1$ forces $j=1$ (trivial). We also verify the injective map $\iota\colon\mathcal{L}^0\to\mathcal{L}^1$ with $\emptyset \leq \iota(\emptyset)$: map $\emptyset \mapsto \{1\}$, which satisfies $\emptyset \leq \{1\}$ [s:004][d:toy_check].

```python
# [d:toy_check]
import numpy as np
from itertools import combinations

# Uniform matroid U_{2,3} on E = {1,2,3}
E = {1, 2, 3}
rank = 2

# Enumerate flats: all subsets of size <= rank that are closed
# In U_{2,3}: flats are all subsets of size 0, 1, and 2 (the full set)
flats_rank0 = [frozenset()]
flats_rank1 = [frozenset([e]) for e in E]
flats_rank2 = [frozenset(E)]

L0, L1, L2 = len(flats_rank0), len(flats_rank1), len(flats_rank2)

# Top-Heavy: |L^k| <= |L^j| for k <= j <= rank - k
assert L0 <= L1, f"|L^0|={L0} should be <= |L^1|={L1}"
assert L0 <= L2, f"|L^0|={L0} should be <= |L^2|={L2}"

# Injective map iota: L^0 -> L^1 with F <= iota(F)
# iota(empty) = {1}, and empty <= {1} is true
iota_map = {frozenset(): frozenset([1])}
for F, G in iota_map.items():
    assert F.issubset(G), f"Flat {F} should be <= {G}"

# Verify cardinality inequality holds
assert L0 <= L1 <= L2 or L0 <= L2, "Top-Heavy cardinality check passed"
print(f"|L^0|={L0}, |L^1|={L1}, |L^2|={L2} — Top-Heavy verified for U_{{2,3}}")
```

## 6. Verification & Where It Breaks

The proof is verified through a grand induction that simultaneously establishes all three parts of the Kähler package (Poincaré duality, hard Lefschetz, Hodge–Riemann) [s:024][s:030]. The authors explicitly note that they know of no way to prove hard Lefschetz in isolation—the three properties are inseparable within the induction [s:030]. The construction of $\operatorname{IH}(\mathrm{M})$ as an explicit submodule of $\operatorname{CH}(\mathrm{M})$ (Section 3 of the paper) is essential for the proofs but not for the statements of the main theorems [s:023]. The equivariant versions require tracking $\Gamma_F$-representations for each flat $F$, with the isomorphism in Proposition 1.8 being one of $\Gamma_F$-representations rather than $\Gamma$-representations [s:027]. The geometric motivation via Schubert varieties and wonderful compactifications provides strong evidence that $\operatorname{IH}(\mathrm{M})$ is a Chow analogue of intersection cohomology of $Y$, but this identification is conjectural for non-realizable matroids [s:042]. The proof of nonnegativity of inverse Kazhdan–Lusztig polynomials $Q_{\mathrm{M}}(t)$ relies on a separate argument via the Rouquier complex, which also depends on Theorem 1.6 [s:031].
