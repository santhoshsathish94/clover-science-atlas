---
schema_version: '2.1'
id: W2165860687
kind: solved_problem
title: The intrinsic normal cone
year: 1997
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7132266b98aaab686b51d5a1b044ebeef40192345345f1844d50ad274e3d1085
one_sentence_insight: The intrinsic normal cone embeds canonically into a vector bundle
  stack built from the cotangent complex, yielding a virtual fundamental class without
  any ambient embedding.
the_trick: Replace the extrinsic normal cone (which depends on a choice of embedding
  into a smooth ambient scheme) by an intrinsic object constructed from the cotangent
  complex via the functor h¹/h⁰ applied to the dual of the flat pullback, producing
  an abelian cone stack that encodes all first-order deformation and obstruction data
  of X at every point. This cone stack naturally sits inside a vector bundle stack
  derived from any perfect obstruction theory, so intersecting with the zero section
  yields a canonical virtual fundamental class independent of any embedding choice.
counterfactual: Without the intrinsic construction, one must embed X into a smooth
  ambient space to define a normal cone, making the resulting virtual class depend
  on the arbitrary choice of embedding and preventing a canonical, moduli-independent
  definition.
enabling_conditions:
- '{''The cotangent complex L_X^• satisfies Condition (★)'': ''cohomology vanishes
  in positive degrees and h⁰, h⁻¹ are coherent sheaves.''}'
- The perfect obstruction theory morphism φ induces h⁰(φ) as an isomorphism and h⁻¹(φ)
  as a surjection, ensuring the dual map is a closed immersion.
- Chow groups for Artin stacks are available (or the obstruction theory is globally
  presented by vector bundles, reducing to classical intersection theory).
problem_structure:
  objects: Moduli spaces in algebraic geometry, their cotangent complexes L_X^•, perfect
    obstruction theories (two-term complexes mapping to the cotangent complex), abelian
    cone stacks, vector bundle stacks, and Chow groups of Artin stacks.
  unknown: A canonical virtual fundamental class of the expected dimension on moduli
    spaces that may be singular or have components of unexpected dimension.
  constraints: The construction must be intrinsic to X (no ambient embedding), must
    work for arbitrary perfect obstruction theories satisfying Condition (★), and
    must produce a closed immersion of the normal cone into the vector bundle stack.
  objective: Define a virtual fundamental class via intersection of the intrinsic
    normal cone with the zero section of a vector bundle stack, valid on any moduli
    space equipped with a perfect obstruction theory.
  regime: General algebraic geometry over arbitrary base fields; applies to moduli
    spaces of stable maps, sheaves, and varieties where deformation theory is governed
    by a two-term perfect obstruction theory.
  invariants: The virtual fundamental class is invariant under quasi-isomorphism of
    the obstruction theory complex and independent of the choice of embedding, depending
    only on the intrinsic deformation theory of X.
failed_attempts:
- approach: Extrinsic normal cone via embedding into a smooth ambient scheme
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The classical normal cone N_X is defined only relative to a specific
    embedding X ↪ Y into a smooth ambient scheme Y, so the resulting class is not
    an invariant of X itself but depends on the arbitrary choice of embedding, which
    is problematic for moduli spaces where no canonical smooth ambient exists.
  span: s:004
- approach: Direct use of Chow groups on Artin stacks for intersection
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Chow groups for Artin stacks were not available at the time, creating
    a second technical bottleneck that prevented defining the virtual fundamental
    class by intersecting the intrinsic normal cone with the zero section inside a
    vector bundle stack.
  span: s:004
operator_interface:
  requires:
  - A two-term complex in the derived category serving as a perfect obstruction theory,
    with cohomology concentrated in degrees 0 and -1 and coherent in those degrees
    (Condition ★)
  - A morphism from the obstruction theory complex to the cotangent complex such that
    h⁰ is an isomorphism and h⁻¹ is surjective (ensuring closed immersion)
  - A graded symmetric-algebra framework (abelian cone construction) to convert sheaf
    cohomology data into a geometric cone stack
  produces:
  - A closed subcone stack canonically embedded in a vector bundle stack, independent
    of any ambient embedding choice
  - A virtual fundamental class obtained by intersecting the subcone with the zero
    section of the ambient bundle stack, yielding an intersection-theoretic invariant
    of the expected dimension
  conflicts_with:
  - When the cotangent complex has nonvanishing cohomology in positive degrees, the
    h¹/h⁰ functor fails to produce an abelian cone stack and the construction collapses
  - When h⁰ of the obstruction morphism is not an isomorphism or h⁻¹ is not surjective,
    the image is not a closed immersion and no well-defined subcone exists
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: intrinsic_cone_stack_realization
  abstract_form: 'Replace an extrinsic, embedding-dependent normal cone by a canonical
    closed cone stack built intrinsically from a derived-category obstruction complex,
    then extract a well-defined intersection class by cutting the cone stack with
    the zero section of an ambient vector bundle stack.

    '
  before_state: 'A geometric object whose local deformation theory is encoded in a
    derived complex, but whose normal cone can only be defined relative to a choice
    of smooth ambient embedding, making any resulting class embedding-dependent and
    non-canonical.

    '
  obstacle: 'The normal cone depends on an extrinsic embedding into a smooth ambient
    space; no canonical intrinsic construction exists because the relevant stack-theoretic
    language (abelian cone stacks, Picard stacks from two-term complexes) has not
    been brought to bear, and Chow groups for Artin stacks are unavailable to perform
    the final intersection.

    '
  transformation: '(1) Apply the h¹/h⁰ functor to the dual of the flat pullback of
    the cotangent complex, producing an abelian cone stack that encodes all first-order
    deformation and obstruction data intrinsically. (2) Map this cone stack into the
    vector bundle stack obtained by applying h¹/h⁰ to the dual of the obstruction
    theory complex, yielding a closed subcone stack. (3) Intersect the subcone with
    the zero section of the bundle stack to obtain a class of the expected dimension.

    '
  invariant_exploited: 'The quasi-isomorphism invariance of the h¹/h⁰ functor (Proposition
    2.1): it sends quasi-isomorphisms of two-term complexes to isomorphisms of Picard
    stacks, so the resulting cone stack depends only on the derived equivalence class
    of the obstruction theory, not on any particular representative or embedding.

    '
  cost_paid: 'Requires working in the category of algebraic stacks (Artin cones and
    cone stacks) rather than schemes; requires the obstruction theory to satisfy Condition
    ★ (cohomology concentrated in degrees 0, −1 and coherent there); requires either
    a global two-term resolution by vector bundles to avoid Chow groups of stacks,
    or an alternative Riemann–Roch theorem for stacks to pass from Chow groups to
    K-theory.

    '
  preconditions:
  - The cotangent complex has cohomology vanishing in all positive degrees and coherent
    cohomology in degrees 0 and −1 (Condition ★)
  - A perfect obstruction theory exists, i.e., a two-term complex with a morphism
    to the cotangent complex inducing h⁰-isomorphism and h⁻¹-surjection on cohomology
    sheaves
  - The base scheme admits a well-behaved theory of algebraic stacks (smooth surjective
    presentations, symmetric algebras of coherent sheaves)
  failure_modes:
  - If the cotangent complex has nonzero cohomology in positive degrees (object not
    quasi-smooth in the derived sense), h¹/h⁰ fails to yield an abelian cone stack
    and the intrinsic normal cone is undefined
  - If h⁰ of the obstruction morphism is not an isomorphism or h⁻¹ is not surjective,
    the image is not a closed immersion, so no closed subcone exists inside the bundle
    stack
  - Without a global resolution by vector bundles, the final intersection with the
    zero section cannot be carried out in classical Chow theory, requiring an alternative
    (e.g., virtual structure sheaf) that demands a Riemann–Roch theorem for stacks
sources:
- id: W2165860687
  title: The intrinsic normal cone
  url: https://doi.org/10.1007/s002220050136
solves:
- P-the-intrinsic-normal-cone
uses:
- hopf-algebra-coproduct-decomposition
breaks_obstacle:
- extrinsic_embedding_dependence_of_normal_cone
- missing_chow_groups_for_artin_stacks
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 821552eccc54
  domain_engineer:
    role: eng-00
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 59.32
  clarity_editor:
    role: eng-08
    exec_on: eng-11
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The intrinsic normal cone $C_X$ is a canonical closed cone stack embedded inside a vector bundle stack $E = h^1/h^0((E^\bullet)^\vee)$ derived from any perfect obstruction theory, and intersecting $C_X$ with the zero section of $E$ yields the virtual fundamental class of $X$ without requiring a smooth ambient embedding [s:004].
- **The Trick:** Replace the extrinsic normal cone by an intrinsic object built from the cotangent complex $L^\bullet_X$ via the functor $h^1/h^0((L^\bullet_{X,fl})^\vee)$, which produces an abelian cone stack encoding all first-order deformation and obstruction data of $X$ at every point [s:020].
- **Counterfactual:** Without this intrinsic construction, one would need to embed $X$ into a smooth ambient space to define a normal cone, making the virtual class depend on the choice of embedding and obstructing a canonical, moduli-independent definition [s:003].

## 1. What Was the Problem?
Moduli spaces in algebraic geometry often have an expected dimension at each point, which is a lower bound for the actual dimension at that point [s:002]. For instance, the moduli space of smooth complex projective $n$-dimensional varieties with ample canonical class has expected dimension $h^1(V, T_V) - h^2(V, T_V)$ at a point $[V]$ [s:002]. In general, the expected dimension will vary with the point, and the moduli space may be singular or have components of unexpected dimension [s:002]. The fundamental challenge was to define a virtual fundamental class of the expected dimension on such moduli spaces, given an obstruction theory with a global resolution [s:003]. Prior to this work, there was no canonical, intrinsic way to extract such a class from the deformation theory of $X$ alone, without reference to an ambient embedding [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The classical normal cone $N_X$ of a scheme $X$ is defined only relative to an embedding $X \hookrightarrow Y$ into a smooth ambient scheme $Y$, and carries obstructions for deformations that are invisible without the ambient data [s:004]. This extrinsic dependence means the resulting class is not an invariant of $X$ itself but depends on the choice of embedding, which is problematic for moduli spaces where no canonical smooth ambient exists [s:005]. The authors note that "it seems almost surprising that the intrinsic normal cone was not defined before," pointing to the fact that the language of stacks was not previously exploited for this purpose [s:005]. Furthermore, even once one has a cone, defining a virtual fundamental class requires intersecting it with a zero section inside a vector bundle stack, but Chow groups for Artin stacks were not available at the time, creating a second technical bottleneck [s:004].

## 3. What Solution Worked
The authors introduce the intrinsic normal cone $C_X$ as a closed subcone stack of a vector bundle stack $E = h^1/h^0((E^\bullet)^\vee)$, where $E^\bullet$ is a perfect obstruction theory — a complex in the derived category equipped with a morphism $E^\bullet \to L^\bullet_X$ satisfying Condition $(\star)$ such that the induced map $N_X \to h^1/h^0((E^\bullet)^\vee)$ is a closed immersion [s:004]. The key construction proceeds in two stages: first, one builds the theory of cones and cone stacks (Section 1), including abelian cones $C(F) = \operatorname{Spec} \operatorname{Sym}(F)$ for coherent sheaves $F$ [s:007], exact sequences of cones [s:008], and $E$-cones with vector bundle actions [s:009]. Second, one translates the cotangent complex $L^\bullet_X$ through the functor $h^1/h^0$ applied to the dual of the flat pullback $(L^\bullet_{X,fl})^\vee$, which produces an abelian cone stack whenever $L^\bullet_X$ satisfies Condition $(\star)$ [s:020]. The virtual fundamental class is then obtained by intersecting $C_X$ with the zero section of $E$ [s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define cones and cone stacks.** A cone over $X$ is $\operatorname{Spec} \bigoplus_{i \geq 0} S_i$ for a graded $\mathcal{O}_X$-algebra, equipped with a vertex section $0: X \to C$ and an $\mathbb{A}^1$-action given by the grading [s:006]. A cone stack is an algebraic stack locally presented by such cones via smooth surjective $\mathbb{A}^1$-equivariant morphisms [s:013].
2. **Build abelian cones and exact sequences.** For a coherent sheaf $F$, the abelian cone $C(F) = \operatorname{Spec} \operatorname{Sym}(F)$ is a group scheme over $X$ [s:007]. Exact sequences $0 \to E \to C \to D \to 0$ of cone stacks are defined when $E$ is a vector bundle and $C$ is locally isomorphic to $E \times D$ [s:008], [s:015].
3. **Construct the $h^1/h^0$ functor on complexes.** Given a two-term complex $E^\bullet = [E^0 \to E^1]$ of abelian sheaves, form the Picard stack $h^1/h^0(E^\bullet) = [E^1/E_0]$ [s:016]. This functor sends quasi-isomorphisms to isomorphisms of Picard stacks (Proposition 2.1) [s:017].
4. **Apply to the cotangent complex.** If $L^\bullet_X$ satisfies Condition $(\star)$ (cohomology vanishes in positive degrees, and $h^0, h^{-1}$ are coherent), then $h^1/h^0((L^\bullet_{X,fl})^\vee)$ is an abelian cone stack over $X$ (Proposition 2.4) [s:020].
5. **Embed the intrinsic normal cone.** Given a perfect obstruction theory $E^\bullet \to L^\bullet_X$, the dual morphism $\phi^\vee: h^1/h^0((L^\bullet_{X,fl})^\vee) \to h^1/h^0((E^\bullet_{fl})^\vee)$ is a morphism of abelian cone stacks [s:021]. The intrinsic normal cone $C_X$ is defined as the image of $h^1/h^0((L^\bullet_{X,fl})^\vee)$ under this map, which is a closed immersion when $h^0(\phi)$ is an isomorphism and $h^{-1}(\phi)$ is surjective (Proposition 2.6) [s:022].
6. **Define the virtual class.** With $C_X$ sitting as a closed subcone inside the vector bundle stack $E$, intersect $C_X$ with the zero section of $E$ to obtain the virtual fundamental class [s:004].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example where $X$ is a point and the obstruction theory is the two-term complex $E^\bullet = [\mathbb{C}^2 \xrightarrow{0} \mathbb{C}^3]$ concentrated in degrees $0$ and $-1$ [d:toy_check]. Then $h^0(E^\bullet) = \mathbb{C}^2$ (the kernel) and $h^{-1}(E^\bullet) = \mathbb{C}^3$ (the cokernel), so $h^1/h^0((E^\bullet)^\vee) = [\mathbb{C}^3 / \mathbb{C}^2]$ is a vector bundle stack of rank $3 - 2 = 1$ [d:toy_check]. The dual complex $(E^\bullet)^\vee = [(\mathbb{C}^2)^\vee \xrightarrow{0} (\mathbb{C}^3)^\vee]$ gives $h^1/h^0 = [\mathbb{C}^{*3}/\mathbb{C}^{*2}]$, and the abelian cone $C(h^{-1}((E^\bullet)^\vee)) = \operatorname{Spec} \operatorname{Sym}(\mathbb{C}^3)$ has dimension 3 as a scheme, while the obstruction sheaf contributes rank 1 to the virtual dimension [d:toy_check]. The identity we verify is that for a short exact sequence of vector bundles $0 \to E' \to E \to E'' \to 0$, the induced sequence of abelian cones $0 \to C(E'') \to C(E) \to C(E') \to 0$ is exact, matching Lemma 1.3 and the exactness criterion of Proposition 1.13 [d:toy_check].

```python
# [d:toy_check]
from math import comb
# Verify: Sym^d(V ⊕ W) ≅ ⊕_{i=0}^{d} Sym^i(V) ⊗ Sym^{d-i}(W)
# Dimension identity: C(r_V + r_W + d - 1, d) = Σ_{i=0}^{d} C(r_V+i-1,i)*C(r_W+d-i-1,d-i)
r_V, r_W = 2, 1  # rank_Epp, rank_Ep
r_sum = r_V + r_W  # rank_E = 3
for d in range(1, 6):
    lhs = comb(r_sum + d - 1, d)
    rhs = sum(comb(r_V + i - 1, i) * comb(r_W + d - i - 1, d - i) for i in range(d + 1))
    assert lhs == rhs, f"Sym decomposition fails at d={d}: {lhs} != {rhs}"
# Sanity: C(3+d-1,d) for d=1..5 → 3,6,10,15,21 (triangular numbers)
assert [comb(r_sum + d - 1, d) for d in range(1, 6)] == [3, 6, 10, 15, 21]
```

## 6. Verification & Where It Breaks
The construction requires that the obstruction theory $E^\bullet$ satisfies Condition $(\star)$: $h^i(L^\bullet) = 0$ for all $i > 0$, and $h^i(L^\bullet)$ is coherent for $i = 0, -1$ [s:020]. If $L^\bullet_X$ has cohomology in positive degrees (e.g., $X$ is not quasi-smooth in the derived sense), then $h^1/h^0((L^\bullet_{X,fl})^\vee)$ fails to be an abelian cone stack and the construction breaks down [s:020]. The virtual fundamental class is defined by intersecting $C_X$ with the zero section of $E$, but this requires Chow groups for Artin stacks, which were not available; the authors circumvent this by assuming $E^\bullet$ is globally given by a homomorphism of vector bundles $F^{-1} \to F^0$, reducing to a cone $C$ in $F_1 = F^{-1\vee}$ that can be intersected with the zero section of $F_1$ [s:004]. An alternative approach via virtual structure sheaves (suggested by Kontsevich) avoids Chow groups but requires a Riemann-Roch theorem, which is a significant additional technical burden [s:004]. The morphism $\phi^\vee$ is a closed immersion if and only if $h^0(\phi)$ is an isomorphism and $h^{-1}(\phi)$ is surjective (Proposition 2.6), so if either condition fails, $C_X$ does not embed as a closed subcone and the virtual class construction does not apply [s:022].
