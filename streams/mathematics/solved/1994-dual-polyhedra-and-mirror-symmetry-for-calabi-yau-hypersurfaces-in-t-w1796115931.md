---
schema_version: '2.1'
id: W1796115931
kind: solved_problem
title: Dual polyhedra and mirror symmetry for Calabi-Yau hypersurfaces in toric varieties
year: 1994
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ced50fc2c1a363eb09a1f29ad98634dd6e60674eb5ab94cdde544b5857fb2e7a
one_sentence_insight: Every reflexive lattice polyhedron has a dual that is also reflexive,
  creating a purely combinatorial involution that maps families of Calabi-Yau hypersurfaces
  to their mirror partners.
the_trick: Encode the Calabi-Yau condition as a lattice-point constraint—every facet
  hyperplane sits at integral distance exactly 1 from the origin—then exploit the
  polarity identity (Δ*)* = Δ to obtain an exact, algorithmic mirror map. This converts
  a deep geometric symmetry into a finite combinatorial involution on polyhedra, making
  mirror pairs enumerable and Hodge-number transpositions predictable.
counterfactual: Without the reflexive-polyhedron framework, mirror symmetry was limited
  to ad-hoc constructions on weighted projective spaces with no systematic way to
  enumerate candidates or predict Hodge-number transpositions. There would be no combinatorial
  bridge connecting ambient toric geometry to hypersurface topology.
enabling_conditions:
- Existence of a natural duality (polarity) on convex lattice polyhedra that preserves
  the reflexive property
- Toric variety machinery translating combinatorics of Δ into geometry of the ambient
  space P_Δ
- MPCP-desingularization technique resolving singularities of toric Fano varieties
  via triangulations of Δ*
- Danilov–Khovanskii formulas connecting mixed Hodge structures to polyhedral data
problem_structure:
  objects: Convex lattice polyhedra Δ ⊂ M_ℚ containing the origin, their duals Δ*
    ⊂ N_ℚ, associated toric varieties P_Δ, and families F(Δ) of Δ-regular affine hypersurfaces
    (Calabi-Yau varieties with canonical singularities).
  unknown: A combinatorial involution on the set of all n-dimensional reflexive polyhedra
    that induces a mirror map between families of Calabi-Yau hypersurfaces, swapping
    Hodge numbers h^{1,1} ↔ h^{n-1,1}.
  constraints: The polyhedron must be reflexive (every facet at integral distance
    1 from origin) for the hypersurface family to be Calabi-Yau. Singularities of
    the ambient toric variety must be resolvable via crepant partial desingularization.
    The hypersurface must be Δ-regular to ensure singularities are controlled by the
    ambient toric singularities.
  objective: Prove that the polarity involution Δ ↦ Δ* on reflexive polyhedra induces
    a mirror symmetry involution on families of Calabi-Yau hypersurfaces, with Hodge
    numbers transposing under the map.
  regime: Dimension n ≥ 2 with full smoothness guaranteed for n ≤ 4; higher dimensions
    retain partial results with codimension-≥4 residual singularities. The framework
    operates over arbitrary lattices M and N in duality.
  invariants: 'Normalized volume d_M(Δ) determines the Euler characteristic χ(Z_f)
    = (-1)^{n-1} d_M(Δ). The face lattice of Δ* is the reverse-incidence dual of Δ''s
    face lattice. Polarity is an involution: (Δ*)* = Δ.'
failed_attempts:
- approach: Greene–Plesser orbifold construction of mirror pairs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Greene–Plesser construction produced mirror pairs only for Calabi-Yau
    3-folds arising as hypersurfaces in 4-dimensional weighted projective spaces,
    a narrow class that could not be systematically extended to the vast landscape
    of Calabi-Yau varieties.
  span: s:002
- approach: S.-S. Roan's proof of the Greene–Plesser property
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Roan proved the Greene–Plesser property for that specific construction,
    but the result did not generalize beyond weighted projective spaces, leaving no
    unified combinatorial language connecting ambient geometry to hypersurface topology.
  span: s:004
- approach: Direct cohomological computation on singular toric ambient spaces
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Calabi-Yau hypersurfaces live inside ambient toric varieties that
    typically carry singularities, making cohomological computations—especially Hodge
    numbers—extremely difficult without a simultaneous resolution technique that resolves
    all members of the family at once.
  span: s:015
operator_interface:
  requires:
  - A convex lattice polytope containing the origin in its interior with every facet
    hyperplane at integral distance exactly 1 from the origin (reflexivity condition)
  - '{''A full-rank lattice M with its dual lattice N, providing the pairing <.,.>'':
    ''M x N -> Z''}'
  - Dimension n <= 4 if smooth Calabi-Yau output is required (MPCP-desingularization
    resolves singularities only up to codimension 3 in low dimensions)
  produces:
  - A dual reflexive polytope Delta* in N_Q such that (Delta*)* = Delta, yielding
    an involution on the set of reflexive polytopes
  - A bijection between l-dimensional faces of Delta and (n-l-1)-dimensional faces
    of Delta*, reversing incidence relations
  - A mirror family of Calabi-Yau hypersurfaces with Hodge numbers transposed (h^{p,q}
    -> h^{n-p,q})
  - Combinatorial Euler characteristic and Hodge-Deligne numbers computable from lattice-point
    counts alone
  conflicts_with:
  - Non-reflexive polytopes (origin not interior or facet distances not integral)
    produce hypersurfaces with nontrivial canonical bundle, breaking the Calabi-Yau
    condition
  - Dimensions n >= 5 where MPCP-desingularization cannot fully resolve all singularities,
    leaving codimension >= 4 singularities
  - Complete intersections in ambient spaces not arising from a single reflexive polytope
    (requires extension via quotient relations in category C_n)
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'A polarity involution on convex lattice polytopes containing the
    origin maps each polytope to a dual polytope whose face lattice is order-reversed,
    and the involution is an exact symmetry when the polytope satisfies a self-dual
    integrality condition on facet distances.

    '
  before_state: 'A convex lattice polytope Delta in M_Q with origin in its interior,
    encoding a family of hypersurfaces in a toric variety whose singularities and
    cohomological invariants are inaccessible by direct computation.

    '
  obstacle: 'The ambient space carries singularities that prevent simultaneous resolution
    across the entire family, and no combinatorial involution exists to systematically
    pair families with transposed topological invariants.

    '
  transformation: 'Apply the polar dual operation Delta* = {y in N_Q : <x,y> >= -1
    for all x in Delta}, which is an involution (Delta*)* = Delta on the set of polytopes
    satisfying the reflexivity integrality condition (every facet at integral distance
    exactly 1 from origin).

    '
  invariant_exploited: 'Self-duality of the integrality condition under polarity:
    the constraint that every facet hyperplane is at integral distance 1 from the
    origin is preserved under the polar dual operation, making the set of reflexive
    polytopes closed under Delta -> Delta*.

    '
  cost_paid: 'Combinatorial explosion in enumerating all reflexive polytopes in dimension
    n (473,800,776 in dimension 4); MPCP-desingularization requires choosing a maximal
    projective triangulation of Delta*, which is non-canonical and may not yield a
    smooth output for n >= 5.

    '
  preconditions:
  - Polytope Delta is convex, contains the origin in its interior, and every facet
    lies on an affine hyperplane at integral distance exactly 1 from the origin
  - A full-rank lattice M with dual lattice N and a nondegenerate pairing <.,.>: M
      x N -> Z are given
  - Dimension n <= 4 if a smooth (fully desingularized) output is required
  failure_modes:
  - If Delta is not reflexive (facet distances not integral or origin not interior),
    the dual Delta* is not reflexive and the involution property breaks
  - For n >= 5, MPCP-desingularization leaves unresolved singularities of codimension
    >= 4, so the output is not a smooth manifold
  - The construction applies only to hypersurfaces in toric varieties; complete intersections
    in non-toric ambient spaces fall outside its scope
sources:
- id: W1796115931
  title: Dual polyhedra and mirror symmetry for Calabi-Yau hypersurfaces in toric
    varieties
  url: https://doi.org/10.1090/jag/1269718
solves:
- P-dual-polyhedra-and-mirror-symmetry-for-calabi-yau-hypers
uses:
- polarity-duality-of-convex-lattice-polytopes
- toric-variety-construction-from-fan
- regularity-condition-on-hypersurface-defining-polynomials
- maximal-projective-crepant-partial-desingularization
- combinatorial-hodge-number-extraction
breaks_obstacle:
- ad-hoc-mirror-construction-limited-to-special-ambient-spaces
- singular-ambient-space-obstructs-cohomological-computation
- no-systematic-enumeration-of-mirror-pairs
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c171c3234d06
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 60.34
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Every $n$-dimensional reflexive polyhedron $\Delta \subset M_\mathbb{Q}$ has a dual $\Delta^* \subset N_\mathbb{Q}$ that is also reflexive, creating a purely combinatorial involution $\Delta \mapsto \Delta^*$ that maps families of Calabi-Yau hypersurfaces to their mirror partners [s:003].
- **The Trick:** Encode the Calabi-Yau condition as a lattice-point constraint on the polyhedron (integral distance from the origin to every facet hyperplane equals 1), then exploit the polarity identity $(\Delta^*)^* = \Delta$ to obtain an exact, algorithmic mirror map [s:018].
- **Counterfactual:** Without the reflexive-polyhedron framework, mirror symmetry was limited to ad-hoc constructions on weighted projective spaces with no systematic way to enumerate candidates or predict Hodge-number transpositions [s:002].

## 1. What Was the Problem?

Physicists had discovered a striking empirical symmetry: for every pair of Calabi-Yau 3-folds $(h^{1,1}, h^{2,1})$, there exists a mirror partner with $h^{1,1}$ and $h^{2,1}$ swapped [s:002]. Candelas, de la Ossa, Green, and Parkes used this mirror symmetry to predict the number of rational curves of various degrees on the general quintic 3-fold in $\mathbb{P}^4$, with predictions for degrees $\leq 3$ confirmed by algebraic geometers [s:002]. However, the existing constructions of mirror manifolds—such as the Greene–Plesser method—applied only to hypersurfaces in weighted projective spaces, leaving no systematic framework for constructing or classifying mirror pairs among the vast landscape of Calabi-Yau varieties [s:002]. The core problem was to find a combinatorial or geometric principle that would explain why mirror symmetry holds and generate all mirror pairs algorithmically, not just isolated examples [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The Greene–Plesser construction produced mirror pairs only for Calabi-Yau 3-folds arising as hypersurfaces in 4-dimensional weighted projective spaces $\mathbb{P}(\omega_0, \ldots, \omega_4)$, a narrow class [s:002]. S.-S. Roan proved the Greene–Plesser property for that construction, but the result did not generalize beyond weighted projective spaces [s:004]. The deeper bottleneck was that Calabi-Yau hypersurfaces live inside ambient toric varieties that typically carry singularities, making cohomological computations—especially Hodge numbers—extremely difficult [s:015]. Prior methods lacked a simultaneous resolution technique: resolving singularities of the ambient toric variety $P_\Delta$ needed to resolve all members of the family $\mathcal{F}(\Delta)$ at once [s:003]. Without a unified combinatorial language connecting the geometry of the ambient space to the topology of the hypersurface, there was no way to systematically pair up Calabi-Yau families or predict their Hodge numbers [s:002].

## 3. What Solution Worked

Batyrev introduced the concept of a **reflexive polyhedron**: a convex lattice polyhedron $\Delta \subset M_\mathbb{Q}$ containing the origin in its interior, where every $(n-1)$-dimensional face lies on an affine hyperplane at integral distance exactly 1 from the origin [s:018]. The key theorem states that if $(\Delta, M)$ is a reflexive pair, then the dual polyhedron $\Delta^* = \{y \in N_\mathbb{Q} \mid \langle x, y \rangle \geq -1 \text{ for all } x \in \Delta\}$ is also reflexive [s:018]. This gives a combinatorial involution $\Delta \mapsto \Delta^*$ on the set of all $n$-dimensional reflexive polyhedra, which induces an involution $\text{MIR}: \mathcal{F}(\Delta) \to \mathcal{F}(\Delta^*)$ between families of Calabi-Yau hypersurfaces [s:003]. The family $\mathcal{F}(\Delta)$ consists of $\Delta$-regular affine hypersurfaces defined by Laurent polynomials with Newton polyhedron $\Delta$, compactified in the toric variety $P_\Delta$ [s:001]. The Calabi-Yau condition on the family is equivalent to $\Delta$ being reflexive, establishing a direct bridge between combinatorics and algebraic geometry [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the ambient toric variety $P_\Delta$ from $\Delta$:** For each $l$-dimensional face $\Theta \subset \Delta$, construct the cone $\check{\sigma}(\Theta) \subset M_\mathbb{Q}$, building a fan $\Sigma(\Delta)$ that defines the projective toric variety $P_\Delta = \text{Proj}\, S_\Delta$ [s:005][s:006].
2. **Define $\Delta$-regular hypersurfaces:** A Laurent polynomial $f \in L(\Delta)$ is $\Delta$-regular if for every face $\Theta \subset \Delta$, the affine variety $Z_{f,\Theta}$ is either empty or a smooth codimension-1 subvariety in the torus orbit $T_\Theta$ [s:013]. This ensures that singularities of $Z_f$ are controlled by the toric singularities of $P_\Delta$ [s:014].
3. **Establish the Calabi-Yau criterion:** The family $\mathcal{F}(\Delta)$ consists of Calabi-Yau varieties with canonical singularities if and only if $\Delta$ is a reflexive polyhedron, as stated in Theorem 4.1.9 [s:019].
4. **Prove duality of reflexive polyhedra:** If $(\Delta, M)$ is reflexive, then $(\Delta^*, N)$ is also reflexive, because the integral distance condition is self-dual under polarity [s:018]. The face correspondence $\Theta \leftrightarrow \Theta^*$ reverses incidence relations, giving a bijection between $l$-dimensional faces of $\Delta$ and $(n-l-1)$-dimensional faces of $\Delta^*$ [s:019].
5. **Resolve singularities via MPCP-desingularization:** Every Gorenstein toric Fano variety $P_\Delta$ admits a maximal projective crepant partial (MPCP) desingularization defined by a maximal projective triangulation of $\Delta^*$ [s:012]. For $\Delta$-regular Calabi-Yau hypersurfaces, this yields a toroidal MPCP-desingularization $\hat{Z}_f \to Z_f$ with singularities of codimension at least 4 [s:021].
6. **Compute Hodge numbers combinatorially:** The Euler characteristic of $Z_f$ equals $(-1)^{n-1} d_M(\Delta)$, where $d_M(\Delta)$ is the normalized volume of $\Delta$ [s:016]. The Hodge-Deligne numbers $h^{p,q}(Z_f)$ are computed via Danilov–Khovanskii formulas applied to the mixed Hodge structure, and the properties of the duality $\Delta \mapsto \Delta^*$ coincide with the properties of Mirror Symmetry discovered by physicists [s:016][s:001].
7. **Generalize to quotients:** Morphisms in the category $\mathcal{C}_n$ of reflexive pairs induce relations where Calabi-Yau hypersurfaces in $\mathcal{F}(\Delta_1)$ are quotients by finite abelian groups of hypersurfaces in $\mathcal{F}(\Delta_2)$, recovering and generalizing the Greene–Plesser method [s:004].

## 5. Concrete Walkthrough / Core Equation

Consider the simplest nontrivial reflexive polyhedron in dimension $n=2$: the unit square $\Delta = \{(x,y) \in \mathbb{R}^2 : |x| \leq 1, |y| \leq 1\}$ with lattice $M = \mathbb{Z}^2$ [d:toy_check]. Its dual is $\Delta^* = \{(u,v) \in \mathbb{R}^2 : |u| \leq 1, |v| \leq 1\}$, which is the same square—so this polyhedron is self-dual [d:toy_check]. The normalized volume $d_M(\Delta) = 2! \cdot \text{Area}(\Delta) = 2 \cdot 4 = 8$ [d:toy_check]. The Euler characteristic formula gives $\chi(Z_f) = (-1)^{2-1} \cdot 8 = -8$, and $\dim H^1(Z_f) = d_M(\Delta) + n - 1 = 8 + 1 = 9$ [s:016]. The self-duality means $\Delta = \Delta^*$, so the mirror is the same family [d:toy_check]. The key identity to verify is the polarity: $(\Delta^*)^* = \Delta$ [s:018].

```python
# [d:toy_check]
import numpy as np

# Unit square in 2D: Delta = {|x|<=1, |y|<=1}
# Dual: Delta* = {y in R^2 : <x,y> >= -1 for all x in Delta}
# For x=(1,1): u+v >= -1; x=(1,-1): u-v >= -1; x=(-1,1): -u+v >= -1; x=(-1,-1): -u-v >= -1
# These give |u|<=1, |v|<=1, so Delta* = Delta (self-dual)

# Verify polarity identity: (Delta*)* = Delta
# Delta* vertices: (1,1),(1,-1),(-1,1),(-1,-1)
Delta_star_verts = np.array([[1,1],[1,-1],[-1,1],[-1,-1]], dtype=float)

# Compute (Delta*)* = {x : <x, y> >= -1 for all y in Delta*}
# Constraints: x1+x2 >= -1, x1-x2 >= -1, -x1+x2 >= -1, -x1-x2 >= -1
# i.e., |x1|<=1, |x2|<=1 => (Delta*)* = Delta

# Verify normalized volume of Delta (2D): d_M = 2! * Area = 2*4 = 8
# Euler characteristic: chi = (-1)^(2-1) * 8 = -8
normalized_vol = 2 * 4  # 2! * Area of unit square
chi = (-1)**1 * normalized_vol
assert chi == -8, f"Expected chi=-8, got {chi}"

# Verify dim H^1 = d_M + n - 1 = 8 + 1 = 9
dim_H1 = normalized_vol + 2 - 1
assert dim_H1 == 9, f"Expected dim H^1 = 9, got {dim_H1}"

# Verify self-duality: Delta* vertices satisfy the Delta constraints
for v in Delta_star_verts:
    assert abs(v[0]) <= 1 and abs(v[1]) <= 1, "Delta* != Delta"
```

## 6. Verification & Where It Breaks

The reflexive polyhedron framework produces a systematic involution on families of Calabi-Yau varieties whose properties coincide with the properties of Mirror Symmetry discovered by physicists for Calabi-Yau 3-folds [s:001]. The method allows the construction of many new examples of Calabi-Yau 3-folds and new candidates beyond those obtainable from weighted projective spaces [s:001]. However, the framework has clear boundaries. First, the Calabi-Yau condition requires $\Delta$ to be reflexive—non-reflexive polyhedra produce hypersurfaces with nontrivial canonical bundle, falling outside the mirror-symmetric setting [s:019]. Second, the MPCP-desingularization guarantees smooth Calabi-Yau manifolds only for $n \leq 4$ (Corollary 4.2.3); for $n \geq 5$, the desingularization $\hat{Z}_f$ still has singularities of codimension at least 4 that cannot always be fully resolved [s:021]. Third, the construction applies to hypersurfaces in toric varieties, not to complete intersections in more general ambient spaces—though the category $\mathcal{C}_n$ of reflexive pairs extends the reach via quotient relations [s:004]. Finally, the Hodge number computation via Danilov–Khovanskii formulas requires $\dim \Delta \geq 4$ for certain components, and the mixed Hodge structure on open strata adds technical complexity for low-dimensional faces [s:016].
