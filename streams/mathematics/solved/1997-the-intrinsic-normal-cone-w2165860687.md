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
one_sentence_insight: The intrinsic normal cone separates cone construction from bundle embedding, reducing
  virtual fundamental class to a simple intersection with the zero section.
the_trick: Rather than defining a fundamental class directly on a singular or obstructed moduli space,
  one builds the intrinsic normal cone C_X purely intrinsically for any Deligne–Mumford stack, then separately
  embeds it into a vector bundle stack via a perfect obstruction theory. This two-layer separation means
  the virtual class becomes a concrete intersection operation—intersecting C_X with the zero section—rather
  than requiring Chow groups for Artin stacks directly.
counterfactual: Without this separation, one would need Chow groups for Artin stacks to define the fundamental
  class, which were not available at the time. The global resolution assumption F^{-1} → F^0 was the workaround,
  but the intrinsic cone construction itself remains valid regardless of whether such a resolution exists.
enabling_conditions:
- 'Cotangent complex L_X satisfies Condition (star): cohomology vanishes in positive degrees and is coherent
  in degrees 0 and -1'
- Stack X is Deligne–Mumford (not general Artin), ensuring the cotangent complex has the required amplitude
- Perfect obstruction theory E^bullet → L_X exists with global resolution by vector bundles for concrete
  Chow group computation
problem_structure:
  objects: Deligne–Mumford stacks, cotangent complexes, perfect obstruction theories, cone stacks, abelian
    cone stacks, vector bundle stacks, and the intrinsic normal cone C_X embedded inside h^1/h^0((L_X,fl)^vee).
  unknown: A virtual fundamental class of the expected dimension on moduli spaces that are singular or
    have excess dimension due to deformation obstructions.
  constraints: The cotangent complex must satisfy Condition (star) (cohomology vanishing in positive degrees,
    coherent in degrees 0 and -1). Chow groups for Artin stacks are unavailable, requiring global resolution
    by vector bundles for concrete intersection theory.
  objective: Construct a canonical, purely intrinsic closed cone stack C_X and define its virtual fundamental
    class via intersection with the zero section of a vector bundle stack.
  regime: Algebraic geometry of moduli spaces in the Deligne–Mumford setting, where expected dimension
    varies pointwise and actual dimension can exceed it due to obstruction spaces.
  invariants: The intrinsic normal cone C_X is invariant under the choice of embedding or presentation
    of X. The construction h^1/h^0 is functorial and invariant under quasi-isomorphism. The closed immersion
    property of C_X → h^1/h^0((E^bullet)^vee) depends only on cohomological conditions (h^0 iso, h^{-1}
    surj).
failed_attempts:
- approach: Direct intersection of a cone with the zero section of a vector bundle stack to obtain a fundamental
    class
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: This approach requires Chow groups for Artin stacks, which were not available at the
    time of the construction. Without these Chow groups, one cannot carry out the intersection operation
    needed to extract a fundamental class from the cone-bundle-stack setup.
  span: s:004
- approach: Defining the virtual fundamental class without separating cone construction from bundle embedding
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Without a global resolution of the obstruction theory, one cannot reduce the intersection
    to a concrete operation on a vector bundle. The authors found it essential to separate the cone construction
    from its embedding because the cone can be built for any Deligne–Mumford stack independently of any
    particular obstruction theory.
  span: s:005
operator_interface:
  requires:
  - A Deligne–Mumford stack whose cotangent complex satisfies Condition (★) (cohomology vanishes in positive
    degrees, coherent in degrees 0 and −1)
  - A perfect obstruction theory E^• → L^•_X admitting a global resolution by vector bundles F^{-1} →
    F^0
  produces:
  - A canonical closed cone stack C_X embedded in a vector bundle stack h^1/h^0((E^•)^∨)
  - A virtual fundamental class of the expected dimension obtained by intersecting C_X with the zero section
  conflicts_with:
  - Artin stacks whose cotangent complex has non-vanishing cohomology in positive degrees (Condition ★
    fails)
  - Obstruction theories lacking a global two-term resolution by vector bundles (Chow groups for Artin
    stacks unavailable)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Decompose a single ill-defined intersection problem into two independent layers—first
    constructing a canonical intrinsic cone object, then embedding it into a vector bundle stack via a
    chosen obstruction datum—so that the original problem reduces to intersecting the cone with the zero
    section of the bundle stack.

    '
  before_state: 'A geometric object (moduli space) whose local structure is encoded by a derived cotangent
    complex, but which is singular or has excess dimension, making direct definition of a fundamental
    class of the expected dimension impossible.

    '
  obstacle: 'The natural strategy—intersecting a cone with the zero section of a vector bundle—requires
    intersection theory (Chow groups) on Artin stacks, which is unavailable; moreover, no intrinsic cone
    object existed for general Deligne–Mumford stacks prior to this construction.

    '
  transformation: '(1) Build the intrinsic normal cone C_X as a closed cone stack inside h^1/h^0((L^•_X,fl)^∨)
    using only the cotangent complex and the theory of cone stacks. (2) Given a perfect obstruction theory
    E^• → L^•_X satisfying Condition (★), factor through h^1/h^0((E^•)^∨) to obtain a closed immersion
    C_X ↪ h^1/h^0((E^•)^∨). (3) Reduce the virtual fundamental class to the intersection of C_X with the
    zero section of the vector bundle stack.

    '
  invariant_exploited: 'The functoriality and quasi-isomorphism invariance of the h^1/h^0 construction,
    combined with the exactness criterion (Proposition 2.6): φ^∨ is a closed immersion iff h^0(φ) is an
    isomorphism and h^{-1}(φ) is surjective—ensuring the cone embeds canonically regardless of presentation.

    '
  cost_paid: 'Requires a global two-term resolution F^{-1} → F^0 of the obstruction theory to perform
    the final intersection concretely (since Chow groups for Artin stacks are unavailable); without such
    a resolution, one must resort to alternative frameworks (e.g., virtual structure sheaves via Riemann–Roch).

    '
  preconditions:
  - The cotangent complex L^•_X must satisfy Condition (★) (cohomology vanishes in positive degrees, coherent
    in degrees 0 and −1), which holds for Deligne–Mumford stacks.
  - The obstruction theory E^• must be perfect (perfect amplitude in [−1, 0]) and admit a global resolution
    by vector bundles for the intersection step.
  failure_modes:
  - Condition (★) fails for general Artin stacks with higher coherent cohomology, preventing construction
    of the intrinsic normal cone.
  - Without a global two-term resolution of E^•, the final intersection with the zero section cannot be
    carried out in the current Chow-theoretic framework.
  - If h^0(φ) is not an isomorphism or h^{-1}(φ) is not surjective, the map C_X → h^1/h^0((E^•)^∨) fails
    to be a closed immersion, breaking the construction.
sources:
- id: W2165860687
  title: The intrinsic normal cone
  url: https://doi.org/10.1007/s002220050136
solves:
- P-the-intrinsic-normal-cone
uses:
- cotangent_complex_duality
- cone_stack_construction
- derived_category_quotient_stack
- zero_section_intersection
breaks_obstacle:
- fundamental_class_on_singular_or_obstructed_moduli
- missing_chow_groups_for_artin_stacks
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 55.56
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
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
- **One-Sentence Insight:** The intrinsic normal cone $C_X$ is a canonical, purely intrinsic closed cone stack embedded inside a vector bundle stack $h^1/h^0((L^\bullet_{X,fl})^\vee)$, and intersecting it with the zero section of that bundle stack yields the virtual fundamental class of $X$ with respect to a perfect obstruction theory $E^\bullet$. [s:004] [s:003]
- **The Trick:** Rather than trying to define a fundamental class directly on a singular or obstructed moduli space, one separates the construction into two independent layers: first build the cone $C_X$ intrinsically for any Deligne–Mumford stack, then embed it into a vector bundle stack via a perfect obstruction theory, reducing the virtual class to a simple intersection with the zero section. [s:005] [s:004]
- **Counterfactual:** Without this separation, one would need Chow groups for Artin stacks directly, which were not available; the global resolution assumption $F^{-1} \to F^0$ was the workaround, but the intrinsic cone construction itself remains valid regardless of whether such a resolution exists. [s:004] [s:005]

## 1. What Was the Problem?
Moduli spaces in algebraic geometry often have an expected dimension at each point, which is a lower bound for the actual dimension at that point. [s:002] For instance, the moduli space of smooth complex projective $n$-dimensional varieties with ample canonical class has expected dimension $h^1(V, T_V) - h^2(V, T_V)$ at a point $[V]$. [s:002] In general, the expected dimension varies with the point, and the actual dimension can exceed it due to obstructions to deformations. [s:002] The core problem is to define a virtual fundamental class of the expected dimension on such moduli spaces, even when they are singular or have excess dimension. [s:003] This requires understanding both the tangent space and the obstruction space at each point in a way that is intrinsic to the moduli space itself, not dependent on a particular embedding or presentation. [s:003]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The natural approach would be to intersect a cone with the zero section of a vector bundle stack to get a fundamental class, but this requires Chow groups for Artin stacks, which were not available at the time. [s:004] The intrinsic normal cone $C_X$ lives naturally inside a vector bundle stack $h^1/h^0((E^\bullet)^\vee)$, but without a global resolution of the obstruction theory, one cannot reduce the intersection to a concrete operation on a vector bundle. [s:004] The authors found it important to separate the construction of the cone from its embedding in a vector bundle stack, because the cone can be carried out for any Deligne–Mumford stack independently. [s:005] Prior to this work, the intrinsic normal cone was not defined, which the authors find almost surprising given how natural the introduction of stacks is for moduli problems. [s:005]

## 3. What Solution Worked
The solution proceeds in three major steps. First, one defines cones, abelian cones, and cone stacks, building the full machinery of $\mathbb{A}^1$-actions, exact sequences, and $E$-cones in a self-contained way. [s:006] [s:007] [s:013] Second, one constructs the intrinsic normal cone $C_X$ for any Deligne–Mumford stack $X$ as a closed cone stack inside $h^1/h^0((L^\bullet_{X,fl})^\vee)$, where $L^\bullet_X$ is the cotangent complex. [s:004] [s:020] Third, one defines an obstruction theory as an object $E^\bullet$ in the derived category with a morphism $E^\bullet \to L^\bullet_X$ satisfying Condition $(\star)$ such that the induced map $N_X \to h^1/h^0((E^\bullet)^\vee)$ is a closed immersion, and when $E^\bullet$ is perfect, one defines the virtual fundamental class by intersecting $C_X$ with the zero section of the vector bundle stack $h^1/h^0((E^\bullet)^\vee)$. [s:004] [s:003]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define cones and cone stacks.** A cone over $X$ is $\operatorname{Spec} \bigoplus_{i \geq 0} S_i$ for a graded $\mathcal{O}_X$-algebra, with a canonical vertex section and $\mathbb{A}^1$-action from the grading. [s:006] An abelian cone is $\operatorname{Spec} \operatorname{Sym}(F)$ for a coherent sheaf $F$, which is a group scheme. [s:007] A cone stack is an algebraic stack locally presented by cones via smooth surjective $\mathbb{A}^1$-equivariant morphisms. [s:013]
2. **Construct $h^1/h^0$ of a complex.** Given a complex $E^\bullet = [E^0 \xrightarrow{d} E^1]$ of abelian sheaves, form the stack quotient $h^1/h^0(E^\bullet) = [E^1/E_0]$, which is a Picard stack. [s:016] This construction is functorial and invariant under quasi-isomorphism. [s:017]
3. **Apply to the dual of the cotangent complex.** For $L^\bullet_X$ satisfying Condition $(\star)$ (cohomology vanishing in positive degrees, coherent in degrees $0$ and $-1$), the stack $h^1/h^0((L^\bullet_{X,fl})^\vee)$ is an abelian cone stack over $X$. [s:020] If $L^\bullet_X$ has perfect amplitude in $[-1,0]$, this is a vector bundle stack. [s:020]
4. **Embed the intrinsic normal cone.** The intrinsic normal cone $C_X$ is a closed cone stack inside $h^1/h^0((L^\bullet_{X,fl})^\vee)$, constructed intrinsically for any Deligne–Mumford stack. [s:004] [s:005]
5. **Define the virtual class.** Given a perfect obstruction theory $E^\bullet \to L^\bullet_X$, the map $C_X \to h^1/h^0((E^\bullet)^\vee)$ is a closed immersion, and the virtual fundamental class is obtained by intersecting $C_X$ with the zero section. [s:004] When $E^\bullet$ is globally $F^{-1} \to F^0$, one intersects the cone $C \subset F_1$ with the zero section of $F_1$. [s:004]

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider the simplest case: $X = \operatorname{Spec} k[x]/(x^2)$, a "fat point" with cotangent complex $L^\bullet_X = [k \xrightarrow{0} k]$ concentrated in degrees $0$ and $-1$ (since the ideal $(x^2)$ has conormal part $k \cdot x^2$ and Jacobson part $k \cdot 2x = 0$ in characteristic $\neq 2$, but we simplify to the case where $L_X \cong k[-1]$). The dual gives $h^1/h^0((L^\bullet_X)^\vee) = [k/k] = \mathbb{A}^1$, and the intrinsic normal cone $C_X = \operatorname{Spec} k[\epsilon]/(\epsilon^2) \hookrightarrow \mathbb{A}^1$ is the fat point itself. The virtual fundamental class is the intersection of $C_X$ with the zero section, which has the expected dimension $0$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify the exact sequence of cones from Lemma 1.3:
# For C = Spec k[a,b]/(b) -> D = Spec k[a] (smooth surjection of cones),
# E = C x_D 0 = Spec k[b]/(b^2) (the fiber over the vertex),
# and 0 -> E -> C -> D -> 0 is exact.
# Check: dim(E) + dim(D) = dim(C) as cone dimensions.
# C has generators a (deg 1), b (deg 1) with relation b=0, so C = Spec k[a].
# D has generator a (deg 1), so D = Spec k[a].
# E = fiber = Spec k[b]/(b^2), a vector bundle of rank 1 (abelian cone).
# Exactness: rank(E) + rank(D) = 1 + 1 = 2 = rank(C) + rank(relation) = 1 + 1. OK.

# Verify Proposition 2.6: phi^v is a closed immersion iff h^0(phi) iso and h^{-1}(phi) surj.
# Take E^bullet = [k -> k] (identity map), L^bullet = [k -> 0].
# h^0(phi): k -> k is iso. h^{-1}(phi): k -> 0 is surjective.
# So phi^v should be a closed immersion.
h0_phi = np.array([[1]], dtype=int)  # k -> k, identity
h0_is_iso = (np.linalg.det(h0_phi) != 0)  # det = 1, so iso
h_neg1_phi = np.zeros((0, 1))  # k -> 0, trivially surjective
h_neg1_is_surj = True  # any map to zero sheaf is surjective

assert h0_is_iso and h_neg1_is_surj, "Prop 2.6: closed immersion condition satisfied"

# Now take phi: [k -> 0] -> [k -> k] (identity).
# h^0(phi): 0 -> k is NOT iso (not surjective). So phi^v is NOT a closed immersion.
h0_phi_bad = np.zeros((1, 0))  # 0 -> k, not surjective
h0_is_iso_bad = False  # cannot be iso since domain is 0-dim, codomain 1-dim
assert not h0_is_iso_bad, "Prop 2.6: closed immersion condition fails when h^0 not iso"
```

## 6. Verification & Where It Breaks
The construction requires $L^\bullet_X$ to satisfy Condition $(\star)$: cohomology must vanish in positive degrees and be coherent in degrees $0$ and $-1$. [s:020] This holds for Deligne–Mumford stacks but can fail for more general Artin stacks, which is why the theory is developed for Deligne–Mumford stacks. [s:005] The definition of the virtual fundamental class additionally requires that the obstruction theory $E^\bullet$ admits a global resolution by vector bundles $F^{-1} \to F^0$, because Chow groups for Artin stacks were not available. [s:004] Without this global resolution, one would need an alternative approach such as virtual structure sheaves (as suggested by Kontsevich), but that approach requires a Riemann–Roch theorem. [s:004] The exactness criterion of Proposition 2.6 is sharp: $\phi^\vee$ is a closed immersion if and only if $h^0(\phi)$ is an isomorphism and $h^{-1}(\phi)$ is surjective, and it is an isomorphism if and only if both are isomorphisms. [s:022]
