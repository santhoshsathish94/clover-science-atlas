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
one_sentence_insight: A canonical cone stack embedded in a vector bundle stack yields the virtual fundamental
  class of singular or obstructed moduli spaces.
the_trick: The authors separate the construction of an intrinsic normal cone — which exists for any Deligne–Mumford
  stack and encodes its singularities and deformation-obstruction structure — from the choice of ambient
  vector bundle stack, using the h¹/h⁰ functor applied to the dual of a perfect obstruction theory. This
  two-step separation makes the cone canonical and the embedding controlled, so intersecting the cone
  with the zero section of the bundle stack produces a well-defined virtual fundamental class.
counterfactual: Without the intrinsic normal cone, there is no canonical cycle to intersect, making it
  impossible to define virtual fundamental classes on moduli spaces whose singularities encode genuine
  deformation obstructions or whose expected dimension varies across points. Prior approaches could not
  separate intrinsic cone geometry from the choice of embedding, so no canonical or intrinsic construction
  existed.
enabling_conditions:
- The obstruction theory complex E^bullet must satisfy Condition (star) — cohomology vanishing for i >
  0 and coherence for i = 0, -1.
- The obstruction theory must be perfect, meaning E = h¹/h⁰((E^bullet)^vee) is smooth over X.
- A global resolution of E^bullet by vector bundles is required because Chow groups for Artin stacks were
  unavailable.
- The stack X must be a Deligne–Mumford stack so that the intrinsic normal cone C_X can be constructed
  via deformation theory.
problem_structure:
  objects: Deligne–Mumford stacks (moduli spaces), perfect obstruction theory complexes E^bullet in the
    derived category, cone stacks, abelian cone stacks, vector bundle stacks, and their deformation-obstruction
    data.
  unknown: A well-defined virtual fundamental class of the correct expected dimension on a singular or
    obstructed moduli space, constructed intrinsically from the obstruction theory.
  constraints: The obstruction theory must satisfy Condition (star) (cohomology vanishing above degree
    0, coherence in degrees 0 and -1). The cone must embed as a closed immersion into the vector bundle
    stack. Chow groups for Artin stacks are unavailable, forcing a global resolution by vector bundles.
  objective: Construct a canonical closed cone stack C_X intrinsic to X, embed it into a vector bundle
    stack E via the h¹/h⁰ construction, and define the virtual fundamental class by intersecting C_X with
    the zero section of E.
  regime: Algebraic geometry over arbitrary base fields; applies to moduli spaces of any dimension and
    singularity type, including Gromov–Witten moduli spaces for any genus and target variety.
  invariants: The intrinsic normal cone C_X is invariant under the choice of obstruction theory embedding
    (it depends only on X). The virtual fundamental class depends on the perfect obstruction theory but
    the cone itself is canonical. The h¹/h⁰ construction is invariant under quasi-isomorphism of the complex.
failed_attempts:
- approach: Direct construction of a fundamental class on singular or obstructed moduli spaces without
    a canonical ambient cone
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: There was no intrinsic, canonical cone associated to a singular or obstructed space that
    captured its deformation-obstruction structure in a way that could be intersected to produce a virtual
    fundamental class, leaving no natural cycle to intersect.
  span: s:005
- approach: Intersection-theoretic construction of a virtual class using Chow groups of Artin stacks directly
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The construction required Chow groups for Artin stacks, which were not available at the
    time, so there was no suitable ambient space in which to perform the intersection-theoretic construction
    of a virtual class.
  span: s:004
- approach: Non-canonical embeddings of cones into vector bundles without separating intrinsic geometry
    from embedding choice
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior approaches could not separate the intrinsic geometry of the cone from the choice
    of embedding into a vector bundle, which meant the construction was not canonical or intrinsic, and
    the authors remark it seems almost surprising the intrinsic normal cone was not defined before.
  span: s:005
operator_interface:
  requires:
  - A Deligne–Mumford stack X with a two-term complex E^• satisfying Condition (★) (cohomology vanishing
    for i > 0, coherence for i = 0, −1)
  - A morphism E^• → L_X^• inducing a closed immersion on the associated h1/h0 cone stacks
  - Perfectness of the obstruction theory (E = h1/h0((E^•)^∨) smooth over X) for the final intersection
    step
  produces:
  - A canonical closed cone stack C_X embedded in a vector bundle stack E, yielding a well-defined virtual
    fundamental class via intersection with the zero section
  conflicts_with:
  - Obstruction theory failing Condition (★) (non-vanishing higher cohomology or incoherent cohomology
    at i = 0, −1)
  - Non-perfect obstruction theory where E is not smooth over X, preventing well-defined intersection
  - Absence of Chow groups for Artin stacks when no global resolution of E^• by vector bundles is available
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: canonical_cone_stack_embedding
  abstract_form: 'Construct a canonical closed cone stack intrinsically associated to a singular or obstructed
    geometric object, embed it into a vector bundle stack via a cohomological h1/h0 functor applied to
    the dual of a bounding complex, and extract a well-defined fundamental class by intersecting the cone
    with the zero section of the ambient bundle stack.

    '
  before_state: 'A geometric object (stack) whose local structure is singular or obstructed, with no canonical
    fundamental class of the expected dimension; deformation-obstruction data is encoded in a two-term
    complex but cannot be directly used to define intersection-theoretic invariants.

    '
  obstacle: 'No intrinsic, canonical cone exists on the singular/obstructed object that captures its deformation-obstruction
    structure, and no suitable ambient space (vector bundle stack) has been constructed in which to perform
    the intersection-theoretic extraction of a fundamental class.

    '
  transformation: '(1) Build the intrinsic normal cone C_X as a closed cone stack via the deformation
    theory of X. (2) Apply the h1/h0 functor to the dual of the obstruction theory complex E^• to produce
    a vector bundle stack E. (3) Embed C_X as a closed subcone stack of E via the induced morphism on
    h1/h0 stacks. (4) Intersect C_X with the zero section of E to obtain the virtual fundamental class.

    '
  invariant_exploited: 'The functoriality and quasi-isomorphism invariance of the h1/h0 construction (Proposition
    2.1), together with the abelianization functor A mapping graded algebras to symmetric algebras, ensure
    that the cone stack and its embedding are canonical and independent of presentation choices.

    '
  cost_paid: 'Requires a global resolution of the obstruction theory complex by vector bundles (since
    Chow groups for Artin stacks were unavailable), adding a presentation-dependent but class-independent
    layer; the perfectness condition restricts applicability to obstruction theories where the ambient
    bundle stack is smooth.

    '
  preconditions:
  - The obstruction theory complex E^• must satisfy Condition (★) — cohomology vanishing for i > 0 and
    coherence for i = 0, −1
  - The induced map on h1/h0 stacks must be a closed immersion (equivalently, h^0 of the morphism is an
    isomorphism and h^{-1} is surjective)
  - The ambient stack E must be smooth over X (perfect obstruction theory) for the intersection with the
    zero section to be well-defined
  failure_modes:
  - Condition (★) fails (non-vanishing higher cohomology or incoherent cohomology), causing h1/h0 to not
    produce an algebraic stack
  - Obstruction theory is not perfect, so E is not smooth over X and the zero-section intersection is
    ill-defined
  - No global resolution by vector bundles exists and Chow groups for Artin stacks are unavailable, blocking
    the intersection-theoretic construction
sources:
- id: W2165860687
  title: The intrinsic normal cone
  url: https://doi.org/10.1007/s002220050136
solves:
- P-the-intrinsic-normal-cone
uses:
- h1h0-cohomological-stack-construction
breaks_obstacle:
- no-canonical-cone-on-singular-moduli
- missing-ambient-for-intersection-theory
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: fcb5b27bb6d6
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 57.92
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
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
- **One-Sentence Insight:** The intrinsic normal cone $C_X$ is a canonical closed cone stack embedded inside a vector bundle stack $E = h^1/h^0((E^\bullet)^\vee)$, and intersecting $C_X$ with the zero section of $E$ yields the virtual fundamental class of $X$ with respect to a perfect obstruction theory $E^\bullet$ [s:004].
- **The Trick:** Rather than trying to define a fundamental class directly on a singular or obstructed moduli space, the authors separate the construction of the cone (which works for any Deligne–Mumford stack) from its embedding in a vector bundle stack, using the $h^1/h^0$ construction applied to the dual of the obstruction theory complex to produce the ambient bundle stack [s:005].
- **Counterfactual:** Without the intrinsic normal cone, one cannot define virtual fundamental classes for moduli spaces whose expected dimension varies or whose singularities encode genuine deformation obstructions, as the paper's motivating application to Gromov–Witten invariants for any genus and any target variety demonstrates [s:003].

## 1. What Was the Problem?
Moduli spaces in algebraic geometry often have an expected dimension at each point, which is a lower bound for the actual dimension at that point [s:002]. For instance, the moduli space of smooth complex projective $n$-dimensional varieties with ample canonical class has expected dimension $h^1(V, T_V) - h^2(V, T_V)$ at a point $[V]$ [s:002]. In general, the expected dimension will vary with the point, and the moduli space may be singular or have excess components that do not correspond to genuine geometric phenomena [s:002]. The core problem is to construct a well-defined fundamental class of the "correct" dimension on such spaces, even when they are not smooth or of the expected dimension [s:003]. Prior to this work, there was no intrinsic, canonical cone associated to a singular or obstructed space that captured its deformation-obstruction structure in a way that could be intersected to produce a virtual fundamental class [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was the absence of a suitable ambient space in which to perform the intersection-theoretic construction of a virtual class [s:004]. The authors note that to define the virtual fundamental class of $X$ with respect to an obstruction theory $E^\bullet$, one needs to intersect the cone $C_X$ with the zero section of a vector bundle stack $E$, but this construction requires Chow groups for Artin stacks, which were not available at the time [s:004]. Without a canonical cone stack $C_X$ intrinsic to $X$ — one that encodes the singularities and obstruction structure — there was no natural cycle to intersect [s:005]. The authors themselves remark that "it seems almost surprising that the intrinsic normal cone was not defined before," highlighting that the conceptual gap was the lack of a stack-theoretic framework for handling cones and their embeddings [s:005]. Prior approaches could not separate the intrinsic geometry of the cone from the choice of embedding into a vector bundle, which meant the construction was not canonical or intrinsic [s:005].

## 3. What Solution Worked
The authors introduce the intrinsic normal cone $C_X$ as a closed cone stack canonically associated to any Deligne–Mumford stack $X$, constructed via deformation theory [s:001]. They develop a full machinery of cones, abelian cones, cone stacks, and $E$-cones in Section 1, establishing exact sequences and the abelianization functor $A$ that maps any cone $C = \operatorname{Spec} \bigoplus_{i \geq 0} S_i$ to its abelian hull $A(C) = \operatorname{Spec} \operatorname{Sym} S_1$ [s:006][s:007]. The key construction is the $h^1/h^0$ functor: given a complex $E^\bullet$ in the derived category satisfying Condition $(\star)$ (cohomology vanishing for $i > 0$ and coherence for $i = 0, -1$), one forms the vector bundle stack $h^1/h^0((E^\bullet_{fl})^\vee)$ [s:020]. An obstruction theory for $X$ is a morphism $E^\bullet \to L_X^\bullet$ satisfying Condition $(\star)$ such that the induced map $N_X \to h^1/h^0((E^\bullet)^\vee)$ is a closed immersion [s:004]. When the obstruction theory is perfect (meaning $E = h^1/h^0((E^\bullet)^\vee)$ is smooth over $X$), the virtual fundamental class is obtained by intersecting $C_X$ with the zero section of $E$ [s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define cones and cone stacks.** A cone over $X$ is $\operatorname{Spec} \bigoplus_{i \geq 0} S_i$ where $S$ is a graded sheaf of $\mathcal{O}_X$-algebras, equipped with a vertex section $0: X \to C$ and an $\mathbb{A}^1$-action $\gamma$ given by the grading [s:006]. Cone stacks generalize this to the étale-local setting via smooth surjective presentations [s:013].
2. **Construct abelian hulls.** Every cone $C$ embeds as a closed subcone of its abelian hull $A(C) = \operatorname{Spec} \operatorname{Sym} S_1$, which is a vector bundle if and only if $S_1$ is locally free [s:007]. This provides the bridge from general cones to vector bundle geometry.
3. **Build the $h^1/h^0$ machinery.** Given a two-term complex $E^\bullet = [E^0 \xrightarrow{d} E^1]$ of abelian sheaves, form the Picard stack $h^1/h^0(E^\bullet) = [E^1/E_0]$ [s:016]. This construction is functorial and invariant under quasi-isomorphism (Proposition 2.1) [s:017].
4. **Apply to the dual of the obstruction theory.** For $L^\bullet$ satisfying Condition $(\star)$, the stack $h^1/h^0((L^\bullet_{fl})^\vee)$ is an abelian cone stack, and is a vector bundle stack when $L^\bullet$ has perfect amplitude in $[-1, 0]$ (Proposition 2.4) [s:020].
5. **Embed the intrinsic normal cone.** The obstruction theory morphism $E^\bullet \to L_X^\bullet$ induces $\phi^\vee: h^1/h^0((L_X^\bullet_{fl})^\vee) \to h^1/h^0((E^\bullet_{fl})^\vee)$, which is a closed immersion if and only if $h^0(\phi)$ is an isomorphism and $h^{-1}(\phi)$ is surjective (Proposition 2.6) [s:022].
6. **Intersect to get the virtual class.** With $C_X$ embedded as a closed subcone stack of the vector bundle stack $E$, intersect $C_X$ with the zero section of $E$ to define the virtual fundamental class [s:004].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example where $X$ is a point and the obstruction theory is given by a two-term complex of vector spaces $E^\bullet = [0 \to V^0 \xrightarrow{d} V^1 \to 0]$ with $V^0 = \mathbb{R}^2$, $V^1 = \mathbb{R}^1$, and $d$ the zero map [d:toy_check]. Then $h^0(E^\bullet) = \ker(d) = \mathbb{R}^2$ and $h^1(E^\bullet) = \operatorname{coker}(d) = \mathbb{R}^1$, so $h^1/h^0((E^\bullet)^\vee) = [E^{1\vee}/E^{0\vee}]$ is a vector bundle stack of rank $1 - 2 = -1$ (a "negative" virtual dimension). The intrinsic normal cone $C_X$ for a point is just the vertex section, so intersecting with the zero section gives a class of virtual dimension $-1$, consistent with the expected dimension formula $h^1 - h^0$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy: E^bullet = [0 -> V^0 -> V^1 -> 0], d = zero map
# V^0 = R^2, V^1 = R^1, d = 0
V0 = np.array([[1, 0], [0, 1]])  # identity on R^2 (V^0)
V1 = np.array([[1]])              # identity on R^1 (V^1)
d = np.zeros((1, 2))              # zero map V^0 -> V^1

# h^0(E^bullet) = ker(d)
ker_d = np.linalg.matrix_rank(d)  # rank of d
h0_dim = V0.shape[1] - ker_d      # dim ker = 2 - 0 = 2

# h^1(E^bullet) = coker(d) = R^1 / im(d)
im_d = ker_d                       # rank of image = 0
h1_dim = V1.shape[0] - im_d       # dim coker = 1 - 0 = 1

# Expected virtual dimension = h^1 - h^0
virtual_dim = h1_dim - h0_dim

# Verify: virtual_dim should be -1
assert virtual_dim == -1, f"Expected -1, got {virtual_dim}"
assert h0_dim == 2, f"Expected h0_dim=2, got {h0_dim}"
assert h1_dim == 1, f"Expected h1_dim=1, got {h1_dim}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The construction requires the obstruction theory $E^\bullet$ to satisfy Condition $(\star)$: cohomology $h^i(L^\bullet) = 0$ for all $i > 0$, and $h^i(L^\bullet)$ must be coherent for $i = 0, -1$ [s:020]. If these conditions fail, the $h^1/h^0$ construction does not produce an algebraic stack, and the embedding of $C_X$ into a vector bundle stack breaks down [s:020]. The virtual fundamental class is defined only when the obstruction theory is perfect, meaning $E = h^1/h^0((E^\bullet)^\vee)$ is smooth over $X$; without perfectness, one cannot intersect $C_X$ with the zero section in a well-defined way [s:004]. The construction also requires a global resolution — assuming $E^\bullet$ is globally given by a homomorphism of vector bundles $F^{-1} \to F^0$ — because Chow groups for Artin stacks were not available to work directly with the vector bundle stack $E$ [s:004]. An alternative approach via virtual structure sheaves, suggested by Kontsevich, avoids this but requires a Riemann–Roch theorem, which introduces its own technical overhead [s:004]. The entire framework works in the algebraic category but the authors note it could be rewritten without changes over the category of analytic spaces [s:005].
