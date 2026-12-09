---
schema_version: '2.1'
id: W2149196700
kind: solved_problem
title: Smoothness, semi-stability and alterations
year: 1996
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7aee8a03317b5655d34bbea061c8bd0bb7c522a85414433cb0bee684bcec9283
one_sentence_insight: Any variety can be dominated by a regular one via an alteration
  that resolves singularities up to generically finite maps, bypassing full resolution.
the_trick: De Jong replaces the rigid birational morphism of classical resolution
  with a generically étale alteration, allowing finite separable extensions of the
  base field to split singularities before resolving them. The proof then proceeds
  by induction on dimension, reducing to families of curves over a lower-dimensional
  base where one can explicitly blow up ideals in local rings like A[[u,v]]/(uv −
  π) to achieve semi-stable reduction.
counterfactual: Without alterations, one would be forced to rely on Hironaka's resolution
  of singularities, which is unavailable in positive characteristic or for arithmetic
  schemes, leaving semi-stable reduction and cohomological foundations unprovable
  in those settings.
enabling_conditions:
- Induction on dimension d = dim X with a working base case for curves (dimension
  1)
- Existence of generically étale (finite separable) base extensions to split non-split
  singularities
- Local structure theorem identifying semi-stable singularities as A[[u,v]]/(uv −
  π) or non-split quadratic variants
- Ability to compactify non-proper varieties and handle boundary divisors via blow-ups
problem_structure:
  objects: Algebraic varieties X over arbitrary fields k (including positive characteristic),
    closed subsets Z, local rings of singular points on special fibers, and proper
    generically finite morphisms (alterations).
  unknown: 'A regular projective variety X'' together with an alteration φ: X'' →
    X such that φ⁻¹(Z) union the boundary forms a strict normal crossings divisor.'
  constraints: The morphism φ must be proper and dominant (generically finite étale),
    X' must be regular and projective, and the preimage of Z must have strict normal
    crossings; full birationality is not required.
  objective: Construct an alteration achieving simultaneous resolution of singularities
    and semi-stable reduction for arbitrary varieties over any field, enabling cohomological
    and arithmetic applications.
  regime: Arbitrary dimension d over arbitrary fields including positive characteristic
    p, where classical resolution of singularities is unavailable.
  invariants: Dimension of X, the generic fiber structure (preserved up to finite
    separable extension), and the normal crossings property of the boundary divisor
    after alteration.
failed_attempts:
- approach: Hironaka's resolution of singularities via iterated blow-ups in characteristic
    0
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Hironaka's theorem applies only in characteristic 0 and does not
    extend to positive characteristic p, leaving a fundamental gap for arithmetic
    geometry over finite fields or their rings of integers.
  span: s:003
- approach: Semi-stable reduction assuming the variety is already smooth or the residue
    characteristic is handled separately
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing techniques for semi-stable reduction required the residue
    characteristic to be handled differently or assumed the variety was already smooth,
    providing no general method for singular arithmetic varieties.
  span: s:004
- approach: Direct resolution via proper birational morphisms without field extensions
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Birational morphisms are too rigid—they cannot split inseparable
    or non-trivial residue field extensions that arise at singular points, making
    it impossible to achieve regularity in positive characteristic without allowing
    generically finite maps.
  span: s:012
operator_interface:
  requires:
  - A geometric object (variety/scheme) over a field or base ring whose singular locus
    is algebraically described
  - A dimension bound d >= 1 enabling inductive reduction to lower-dimensional fibers
  - Local rings at singular points admitting a presentation of the form A[[u,v]]/(q
    - pi) with pi a uniformizer
  produces:
  - A regular projective object X' dominating the input via a proper generically-finite
    (alteration) morphism
  - The preimage of any designated closed subset as a strict normal crossings divisor
  - Semi-stable reduction suitable for cohomological and Frobenius-eigenvalue arguments
  conflicts_with:
  - When the residue-field extension required to split the local quadratic form is
    inseparable or of unbounded degree, the alteration may fail to remain generically
    étale
  - When the input is non-proper and no canonical compactification with controlled
    boundary exists, the alteration cannot be restricted back
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A dimension-inductive strategy that reduces the resolution of singularities
    of a d-dimensional object to constructing semi-stable models of curve-fibers over
    a (d-1)-dimensional base, then glues local blow-up alterations along those fibers
    to produce a globally regular dominating object.

    '
  before_state: 'A geometric object X of dimension d over a field k, possibly singular,
    with a designated closed subset Z whose preimage must become a strict normal crossings
    divisor.

    '
  obstacle: 'Standard resolution requires a proper birational morphism from a regular
    scheme, which is unavailable in positive characteristic or for arithmetic bases;
    the singular locus cannot be resolved by a single global blow-up sequence.

    '
  transformation: 'Induct on dimension d: embed X in a projective compactification,
    construct a fibration f: X -> Y with dim(Y) = d-1 and geometrically connected
    curve fibers, resolve each fiber''s singularities by blowing up specific ideals
    (u, pi) or (v, pi) in local rings B = A[[u,v]]/(uv - pi), then patch the local
    alterations into a global proper generically-étale morphism X'' -> X.

    '
  invariant_exploited: 'The local algebraic structure uv = pi of semi-stable singularities:
    the Jacobian of the blow-up chart (grad F = (2ut, u^2, -1)) is nowhere vanishing
    due to the constant -1 entry, guaranteeing regularity of the blown-up total space
    regardless of characteristic.

    '
  cost_paid: 'The alteration is generically finite but not birational (the generic
    fiber may be a non-trivial finite separable extension of the original), so one
    pays a degree cost in the function field extension; additionally, a finite étale
    base extension may be required to split non-split quadratic forms in the local
    rings before the blow-up strategy applies.

    '
  preconditions:
  - The object admits a fibration onto a lower-dimensional base with curve fibers
    satisfying geometric connectivity
  - Local rings at singular points of special fibers have the semi-stable presentation
    A[[u,v]]/(uv - pi) (or can be brought to this form after a finite base extension)
  - The base field k allows finite separable extensions (i.e., is perfect or the inseparability
    is handled)
  failure_modes:
  - In mixed-characteristic arithmetic settings, residue-field extensions may be inseparable
    or of unbounded degree, breaking the generically-étale guarantee
  - If the local quadratic form q does not split over the residue field and no controlled
    finite étale base change exists, the blow-up strategy cannot be applied directly
  - For non-proper inputs without a canonical compactification with controlled boundary,
    the alteration cannot be restricted back to the original open set
sources:
- id: W2149196700
  title: Smoothness, semi-stability and alterations
  url: https://doi.org/10.1007/bf02698644
solves:
- P-smoothness-semi-stability-and-alterations
uses:
- blow-up-ideal-resolution
- dimension-inductive-fibration-reduction
breaks_obstacle:
- positive-characteristic-singularity-resolution
- semi-stable-reduction-without-birationality
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3b0487fb88f7
  domain_engineer:
    role: eng-00
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 59.29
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
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Any variety $X$ over a field $k$ admits an alteration $\varphi: X' \to X$ — a dominant proper morphism — where $X'$ is a regular projective variety and the preimage of a proper closed subset $Z$ together with the boundary forms a strict normal crossings divisor [s:017][s:002].
- **The Trick:** The proof proceeds by induction on $\dim X$, reducing the problem to families of curves over a base $Y$; at singular points of the special fiber the local ring takes the form $B \cong A[[u,v]]/(uv - \pi)$, and blowing up specific ideals such as $(u, \pi)$ or $(v, \pi)$ in these local rings resolves the singularity and produces a semi-stable curve [s:015][s:016].
- **Counterfactual:** Without alterations — which permit dominant proper morphisms that are generically finite but not necessarily birational — one would need full resolution of singularities, which is unavailable in positive characteristic or for arithmetic schemes; the alteration framework sidesteps this by allowing generically étale (separable) finite extensions of the function field [s:012][s:003].

## 1. What Was the Problem?
The central problem is to replace an arbitrary variety $X$ over a field $k$ with a "better" variety $X'$ via a morphism $\varphi: X' \to X$ that is dominant and proper, such that $X'$ is regular and the preimage of a designated closed subset $Z$ together with the boundary divisor forms a strict normal crossings divisor on $X'$ [s:017]. This is needed because cohomological computations — for instance, determining eigenvalues of Frobenius on $H^i(\bar{X} \otimes \bar{k}, \mathbb{Q}_\ell)$ — require working with smooth projective varieties that are complements of strict normal crossing divisors [s:003]. The paper also addresses the semi-stable reduction problem for $S$-varieties over a trait $S = \operatorname{Spec} R$, where $R$ is a complete discrete valuation ring, seeking a finite extension $R \subset R'$ and a strict semi-stable model over $R'$ [s:010][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches depended on resolution of singularities à la Hironaka, which is available in characteristic 0 but not in positive characteristic $p$; the paper explicitly notes that the method works "in place of Hironaka" using Theorem 4.1 instead [s:002]. For arithmetic applications over local fields, existing semi-stable reduction techniques required the variety to already be smooth or imposed restrictions on the residue characteristic [s:004]. The key bottleneck was the absence of a general procedure to produce regular models with normal crossing divisors for singular or arithmetic varieties without assuming resolution of singularities as a prerequisite [s:005]. The introduction of alterations — dominant proper morphisms that are generically finite but not necessarily birational — relaxes the rigidity of birational maps and makes the induction feasible [s:012].

## 3. What Solution Worked
De Jong proves **Theorem 4.1**: for any variety $X$ over a field $k$ and proper closed subset $Z \subset X$, there exists an alteration $\varphi: X' \to X$ with $X'$ regular and projective, such that $\varphi^{-1}(Z) \cup (X' \setminus \varphi^{-1}(X))$ is a strict normal crossings divisor on $X'$; if $k$ is perfect, the alteration may be chosen generically étale [s:017]. The proof uses induction on $d = \dim X$, reducing step by step to the case of families of curves over a base variety $Y$ of dimension $d - 1$ [s:017][s:020]. For curves, the local structure at a singular point is $B \cong A[[u, v]]/(uv - \pi)$, and the resolution is achieved by blowing up ideals in these local rings, producing charts where the total space becomes regular [s:014][s:015]. The relative case — schemes over a complete discrete valuation ring — is handled in Section 6 by combining the curve-level alterations with strict transforms over modifications of the base [s:005][s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Induction on dimension:** The proof proceeds by induction on $d = \dim X$; the base cases $d = 0$ and $d = 1$ are handled by normalization [s:017].
2. **Reduction to projective:** The variety $X$ is embedded into a projective variety $\bar{X}$, and the problem is localized by blowing up the ideal sheaf of $Z$, reducing to the case where $X$ is projective and $Z$ is the support of a divisor [s:018].
3. **Fibration to curves:** A morphism $f: X \to Y$ is constructed with $\dim Y = d - 1$, where all fibers are nonempty, geometrically connected, equidimensional of dimension 1, and the generic fiber is smooth [s:020].
4. **Divisor $H$ construction:** A divisor $H \subset X$ is chosen so that $H \to Y$ is finite and generically étale, and $H$ meets each irreducible component of each fiber $f^{-1}(y)$ in at least 3 points, ensuring enough "marked points" for semi-stable reduction [s:020][s:021].
5. **Local blow-up at singular points:** At a singular point $x$ of the special fiber, the complete local ring is $B \cong A[[u, v]]/(uv - \pi)$; blowing up the ideal $(u, \pi)$ (or $(v, \pi)$) produces charts where the algebra becomes regular, as verified by checking the Jacobian criterion in each affine chart [s:014][s:015][s:016].
6. **Global assembly via strict transforms:** The local alterations are assembled globally by taking strict transforms with respect to projective alterations $\psi: Y' \to Y$ of the base, using the transitivity of strict transforms and the fact that $\varphi: X' \to X$ remains a projective alteration that is generically étale [s:022][s:011].

## 5. Concrete Walkthrough / Core Equation
We verify the local algebraic structure of a semi-stable singularity and its resolution via blow-up. The local ring at a singular point of a semi-stable curve over a base with uniformizer $\pi$ is $B = A[[u, v]]/(uv - \pi)$, where the singular locus is the maximal ideal $(u, v)$ [s:014]. Blowing up the ideal $(u, \pi)$ introduces a new variable $t = \pi / u$, so $v = ut$ and $\pi = u \cdot v = u \cdot (ut) = u^2 t$ [s:015]. The blown-up total space in this chart is defined by $u^2 t - \pi = 0$ in coordinates $(u, t, \pi)$, whose Jacobian $(2ut,\, u^2,\, {-1})$ never vanishes, confirming regularity [d:toy_check].

```python
# [d:toy_check]
import sympy as sp

u, v, pi, t = sp.symbols('u v pi t')

# Semi-stable curve local equation: uv = pi
eq_curve = u * v - pi

# Singular locus via Jacobian of the fiber (pi = 0): d/du = v, d/dv = u
# => singular ideal is (u, v), confirming the node at the origin
jac_u = sp.diff(eq_curve, u)  # v
jac_v = sp.diff(eq_curve, v)  # u
assert jac_u == v and jac_v == u, "Singular locus of uv=pi is (u,v)"

# Blow-up chart: substitute v = u*t into uv - pi = 0
eq_blown = eq_curve.subs(v, u * t)  # u^2*t - pi
assert eq_blown.expand() == u**2 * t - pi, "Blow-up equation mismatch"

# Total space F(u,t,pi) = u^2*t - pi has Jacobian (2ut, u^2, -1)
# The -1 entry ensures the gradient never vanishes => regular
F = u**2 * t - pi
grad = [sp.diff(F, u), sp.diff(F, t), sp.diff(F, pi)]
assert grad == [2*u*t, u**2, -1], "Jacobian of blown-up total space"
# Since grad contains -1, the total space is smooth everywhere

# Blow-up map (u,t) -> (u, u*t): Jacobian determinant = u
# Isomorphism away from u=0 (the resolved locus)
J = sp.Matrix([[1, 0], [t, u]])
assert J.det() == u, "Blow-up map is iso away from u=0"
```

## 6. Verification & Where It Breaks
The local verification in Section 5 confirms the blow-up computation described in Sections 3.3–3.4 of the paper, where the chart algebra $A[u, v, t]/(v - ut,\, \pi - u^2 t)$ is shown to be regular [s:015]. The method works for varieties over any field $k$, but with important caveats. In the **non-split case**, where the quadratic form $q$ in $B \cong A[[u, v]]/(q - \pi)$ does not split over the residue field, one must first perform a finite étale base extension to split the curve before the blow-up strategy applies [s:013][s:015]. In the **arithmetic case** over a trait $S = \operatorname{Spec} R$ with mixed characteristic, residue field extensions can be complicated, and one may need finite extensions $R \subset R'$ to achieve a strict semi-stable model [s:004][s:008]. For **non-proper varieties**, the theorem produces a proper $X'$, so one must first compactify $X$ into $\bar{X}$, apply the theorem to the pair $(\bar{X}, Z \cup (\bar{X} \setminus X))$, and then restrict back [s:018]. Finally, if $k$ is not perfect, the alteration $\varphi: X' \to X$ may require a finite purely inseparable extension $k \subset k'$, so $X'$ is smooth over $k'$ rather than $k$ [s:017][s:007].
