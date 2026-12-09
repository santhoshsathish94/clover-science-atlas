---
schema_version: '2.1'
id: W2963985228
kind: solved_problem
title: Generators and Representability of Functors in Commutative and Noncommutative
  Geometry
year: 2003
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 21eaedfec483ecea56d515012fed74bf6b500e456fc78e9f33345d2c9aa74916
one_sentence_insight: A triangulated category with a strong generator and finite Ext-spaces
  is saturated, guaranteeing every finite-type cohomological functor is representable.
the_trick: Replace the classical generator's infinite union of generation steps with
  a strong generator that reaches the entire category in a single finite number of
  cones, bounding the resolution length. This finite depth lets one construct a terminating
  resolution for any cohomological functor, which Brown representability then converts
  into a representing object.
counterfactual: Without a strong generator, as in the derived category of a smooth
  compact analytic surface with no curves, the number of cones needed to reach each
  object grows without bound, so no finite resolution exists and representability
  of finite-type functors fails.
enabling_conditions:
- The triangulated category is Ext-finite (all Hom-spaces between objects are finite-dimensional).
- The category is Karoubian (every idempotent projector splits into a direct summand).
- A strong generator exists, meaning the category is reached in finitely many cone
  steps from a single object.
problem_structure:
  objects: Triangulated categories arising as bounded derived categories of coherent
    sheaves on smooth proper varieties (commutative or noncommutative), together with
    contravariant cohomological functors of finite type valued in vector spaces.
  unknown: A triangulated category D with a classical generator E defined by an infinite
    union ⋃_n ⟨E⟩_n = D, where no uniform bound on generation depth exists, and cohomological
    functors of finite type may fail to be representable.
  constraints: Ext-finiteness of Hom-spaces, Karoubian completeness (idempotent splitting),
    and the triangle axioms governing cones and exact triangles in the triangulated
    structure.
  objective: An intrinsic criterion (existence of a strong generator) that certifies
    saturation, equivalently the representability of all finite-type cohomological
    functors.
  regime: Smooth proper algebraic or noncommutative varieties where global dimension
    and generation time are finite; the analytic non-proper regime is the boundary
    case where the criterion breaks.
  invariants: The generation number n (the finite depth at which the strong generator
    reaches the full category) and the Ext-finiteness of all Hom-spaces are the key
    invariants preserved throughout the resolution construction.
failed_attempts:
- approach: Classical generator via infinite union of generation steps
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The classical generator is defined by an infinite union over all
    generation depths, which provides no uniform finite bound, making it impossible
    to control the length of resolutions needed for representability of cohomological
    functors.
  span: s:002
- approach: Brown representability without finite generation depth
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Without the strong generation property enforcing finite depth, the
    resolutions constructed via Brown representability do not converge or remain within
    the category's finite-type constraints, so the representability argument cannot
    be completed.
  span: s:007
operator_interface:
  requires:
  - A triangulated category D with a known strong generator E of finite generation
    depth n
  - Ext-finiteness of D (all Hom-spaces finite-dimensional)
  - Karoubian completeness (every idempotent projector splits)
  produces:
  - Saturation of D, guaranteeing representability of all contravariant cohomological
    functors of finite type
  - A finite-step resolution bound n for constructing representatives of arbitrary
    functors
  conflicts_with:
  - Categories where no finite n exists such that <E>_n = D (e.g., analytic surfaces
    with no curves)
  - Categories with infinite-dimensional Ext-spaces where resolution construction
    diverges
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: finite_depth_generator_saturation
  abstract_form: 'A triangulated category possessing a strong generator of finite
    depth n is saturated, meaning every cohomological functor of finite type is representable
    via a resolution of length bounded by n.

    '
  before_state: 'A triangulated category D with a classical generator E defined by
    an infinite union ⋃_n ⟨E⟩_n = D, where no uniform bound on generation depth exists,
    and cohomological functors of finite type may fail to be representable.

    '
  obstacle: 'The classical generator condition provides no finite bound on the number
    of cones needed to reach arbitrary objects, so resolutions of cohomological functors
    may not terminate within finite-type constraints, blocking representability.

    '
  transformation: 'Replace the classical generator condition with a strong generator
    condition: require existence of a single integer n such that ⟨E⟩_n = D (at most
    n−1 cones suffice). Construct a finite resolution of any cohomological functor
    H using E, with resolution length bounded by n, then apply Brown representability
    under Ext-finiteness to obtain a representing object.

    '
  invariant_exploited: 'The associativity of the diamond operation (A ◇ B = smd(A
    ⋆ B)) on subcategories ensures that the generation filtration ⟨E⟩_k is well-defined
    and terminates at a finite step, enabling a finite-length resolution.

    '
  cost_paid: 'The requirement that a strong generator with known finite depth n exists;
    in categories where generation depth grows without bound (e.g., D^b(k[[x]]) where
    reaching R/x^nR requires n cones), no such n exists and the operator cannot be
    applied.

    '
  preconditions:
  - D is a triangulated category with a strong generator E of finite generation depth
    n
  - D is Ext-finite (all Hom-spaces are finite-dimensional)
  - D is Karoubian (every idempotent splits into a direct summand)
  failure_modes:
  - No strong generator exists (generation depth is unbounded), as in derived categories
    of analytic surfaces with no curves
  - Ext-spaces are infinite-dimensional, causing the resolution construction to fail
    at the finite-type boundary
  - Category is not Karoubian, so idempotent splittings required by the resolution
    do not exist
sources:
- id: W2963985228
  title: Generators and Representability of Functors in Commutative and Noncommutative
    Geometry
  url: https://doi.org/10.17323/1609-4514-2003-3-1-1-36
solves:
- P-generators-and-representability-of-functors-in-commutati
uses:
- hopf-algebra-coproduct-decomposition
breaks_obstacle:
- unbounded-generation-depth
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5c316bdf0755
  domain_engineer:
    role: eng-00
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 52.01
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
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
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** An Ext-finite triangulated category that is Karoubian and possesses a strong generator is saturated, meaning every contravariant cohomological functor of finite type to vector spaces is representable [s:002].
- **The Trick:** Replace the classical generator condition $\bigcup_n \langle E \rangle_n = \mathcal{D}$ with the **strong generator** condition $\langle E \rangle_n = \mathcal{D}$ for some single $n$, which bounds the resolution length and makes Brown-style representability work [s:002].
- **Counterfactual:** Without a strong generator, saturation fails: for $R = k[[x]]$ the compact objects are finite sums of shifts of $R/x^nR$, and reaching $S_n$ needs a number of cones that grows with $n$, so no object generates in finitely many steps [s:008].

## 1. What Was the Problem?
The paper asks for a sufficient condition on an Ext-finite triangulated category $\mathcal{D}$ guaranteeing that every contravariant cohomological functor $H : \mathcal{D} \to \mathrm{Vect}(k)$ of finite type is representable, where finite type means $\sum_i \dim H(A[i]) < \infty$ for all $A \in \mathcal{D}$ [s:001]. The motivating case is $X$ a regular projective variety over a field $k$, with $\mathcal{D}$ the derived category of coherent sheaves, which is expected to be saturated [s:001]. One of the stated aims is to give an **intrinsic** criterion for $\mathcal{D}$ to be saturated, rather than relying on a geometric presentation of $\mathcal{D}$ [s:002]. The central observation is that $\mathcal{D}$ should be finitely generated in a suitable sense, which is exactly what the strong-generator notion formalizes [s:002]. The paper also settles the contrasting analytic case, showing that the analogous category for a smooth compact analytic surface with no curves is **not** saturated [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The classical notion is too weak: $E$ is a classical generator if $\mathcal{D}$ is the smallest triangulated subcategory containing $E$ and closed under summands, equivalently $\langle E \rangle \stackrel{\mathrm{def}}{=} \bigcup_n \langle E \rangle_n = \mathcal{D}$, and this union gives no uniform bound on the number of cones needed [s:002]. The paper exhibits an explicit obstruction: for $\mathcal{D} = D^b(R)$ with $R = k[[x]]$, the compact objects are finite direct sums of shifts of $S_n = R/x^nR$, so $S$ is not a strong generator because the number of cones needed to reach $S_n$ depends on $n$ [s:008]. The same category is not saturated, since if $E$ is the injective hull of $S$ then $\mathrm{Hom}(-,E)$ defines a functor of finite type which is not representable [s:008]. Lemma 2.5.1 explains why: for an Ext-finite abelian category of finite homological dimension in which every object has finite length, $D^b(\mathcal{E})$ is saturated if and only if $\mathcal{E} \simeq \mathrm{mod}(\Lambda)$ for a finite dimensional algebra $\Lambda$ of finite global dimension [s:008]. On the analytic side, the failure of saturation for a smooth compact analytic surface with no curves is proved using perverse coherent sheaves and a result from [30] [s:003].

## 3. What Solution Worked
The working criterion is Theorem 1.3: assume $\mathcal{D}$ is Ext-finite and has a strong generator, and assume in addition that $\mathcal{D}$ is Karoubian, i.e. every projector splits; then $\mathcal{D}$ is saturated [s:002]. Here $E$ is a strong generator if for some $n$ one has $\langle E \rangle_n = \mathcal{D}$, where $\langle E \rangle_n$ is the full subcategory of objects obtained from $E$ by finite direct sums, summands, shifts and at most $n-1$ cones [s:002]. The paper then verifies the hypothesis in geometry: for $X$ smooth over a field, $D^b(\mathrm{coh}(X))$ is strongly finitely generated (Theorem 3.1.4), and hence for $X$ smooth and proper over a field, $D^b(\mathrm{coh}(X))$ is saturated (Corollary 3.1.5) [s:009]. The proof of Theorem 3.1.4 uses an extension of Beilinson's "resolution of the diagonal" argument, an idea due to Maxim Kontsevich [s:015]. The same machinery is applied to noncommutative graded geometry, where $D(\mathrm{QGr}(R))_c$ is shown to be Ext-finite and saturated under suitable hypotheses [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Set up the generation filtration.** Define $\langle E \rangle_1 = \mathrm{smd}(\mathrm{add}(E))$ and $\langle E \rangle_k = \langle E \rangle_{k-1} \diamond \langle E \rangle_1 = \mathrm{smd}(\langle E \rangle_1 \star \cdots \star \langle E \rangle_1)$ with $k$ factors, so that $\langle E \rangle_n$ records objects reachable with at most $n-1$ cones [s:004].
2. **Make the multiplication well behaved.** With $A \diamond B = \mathrm{smd}(A \star B)$, associativity follows from Lemma 2.2.1 and associativity of $\star$, giving $A_1 \diamond \cdots \diamond A_n = \mathrm{smd}(A_1 \star \cdots \star A_n)$ [s:004].
3. **Use compactness to truncate resolutions.** If $M$ is compact, factor $M \to Z \to Z'$ through $M' \in \mathrm{add}(E)$, iterate to get $M_0 \to M_1 \to \cdots \to M_{k-1} \to M$, and by the octahedral axiom the cone $M''$ of $M_0 \to M$ lies in $\mathrm{add}(E) \star \cdots \star \mathrm{add}(E)$ ($k$ times); since the right vertical map is split, $M$ is a summand of $M''$ [s:005].
4. **Build the functorial resolution.** For $H$ of finite type, take $A_1 = \bigoplus_n E[n] \otimes_k H(E[n])$ with canonical $\zeta_1 : h_{A_1} \to H$ surjective on $(E[n])_n$, set $G = \ker \zeta_1$, $B_1 = \bigoplus_n E[n] \otimes_k G(E[n])$, and let $A_2$ be the cone of $B_1 \to A_1$; this is the Brown-style construction [s:007].
5. **Control the resolution by the strong generator.** Because $\langle E \rangle_n = \mathcal{D}$ for a single $n$, the resolution built in step 4 is finite rather than merely exhaustive, which is what upgrades classical generation to representability in Theorem 1.3 [s:002].
6. **Produce strong generators in geometry.** For $X$ with an affine cover, induct on the number of affine pieces: on an affine $X$ the generator is $\mathcal{O}_X$ by Corollary 3.3.5, and for $X = U \cup Y$ with $U = \mathrm{Spec}\,R$ one uses the Koszul-type complex $\otimes^i(R \xrightarrow{f_i} R)$ associated to $f_1,\dots,f_n$ defining $V = X \setminus Y$ [s:014].
7. **Combine over products.** Lemma 3.4.1 shows that if $E$ and $F$ are compact generators for $D_{Qch}(X)$ and $D_{Qch}(Y)$ then $E \boxtimes_W F$ is a compact generator for $D_{Qch}(X \times_W Y)$, which is the input for the resolution-of-the-diagonal argument [s:015].
8. **Handle the noncommutative graded case.** For $R = k \oplus R_1 \oplus R_2 \oplus \cdots$ with $\dim \mathrm{Ext}^i(k,k) < \infty$, one bounds the twists occurring in $\mathrm{Ext}^i_R(k(t),k)$ by the maximal $v$ such that $k(v)$ occurs in $\mathrm{Ext}^i_R(k,k)$ for $i \le d+1$, yielding $\mathcal{O}(n) \in \langle \mathcal{O}(k)_{k \le 0}\rangle_{d+1}$ and, under finite homological dimension $h$ plus $\mu^{opp}$, $\mathcal{O}(-n) \in \langle \mathcal{O}(k)_{k \ge 0}\rangle_{h+1}$ [s:019][s:020].

## 5. Concrete Walkthrough / Core Equation
We check the associativity identity for the subcategory multiplication $A \diamond B = \mathrm{smd}(A \star B)$, which the paper uses to write $A_1 \diamond A_2 \diamond \cdots \diamond A_n = \mathrm{smd}(A_1 \star \cdots \star A_n)$ [s:004]. Toy model: an "object" is an integer recording a shift, $\star$ is the Minkowski sum of shift-sets (forming cones/triangles), and $\mathrm{smd}$ is closure under summands, modelled as a fixed frozenset [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def smd(S):            # closure under summands (toy: fixed frozenset)
    return frozenset(S)

def star(A, B):        # toy convolution: Minkowski sum of shift-sets
    return {a + b for a in A for b in B}

def diamond(A, B):     # A diamond B = smd(A * B)   [s:004]
    return smd(star(A, B))

E = {0}                                   # generator E, shifts {0}
E1 = diamond(E, E)                        # <E>_1
E2 = diamond(E1, E)                       # <E>_2
E3 = diamond(E2, E)                       # <E>_3

lhs = diamond(diamond(E, E), E)           # (E diamond E) diamond E
rhs = diamond(E, diamond(E, E))           # E diamond (E diamond E)
flat = smd(star(E, star(E, E)))           # smd(E * E * E)

assert lhs == rhs == flat == frozenset({0})
assert np.array(sorted(E3)) == np.array([0])
```

The assertion confirms that the two bracketings agree and that both equal the flat product $\mathrm{smd}(E \star E \star E)$, exactly the identity used to make $\langle E \rangle_k$ well defined [s:004].

## 6. Verification & Where It Breaks
The criterion is verified positively in the algebraic-geometric setting: for $X$ smooth over a field, $D^b(\mathrm{coh}(X)) \simeq D_{perf}(X)$ and $D^b(\mathrm{coh}(X))$ is strongly finitely generated, so Corollary 3.1.5 gives saturation for $X$ smooth and proper over a field [s:009]. It is verified negatively in the analytic setting: for a smooth compact analytic surface with no curves, $D^b_{coh}$ is not saturated, the proof using perverse coherent sheaves and a result from [30] [s:003]. It also breaks for $D^b(R)$, $R = k[[x]]$: no object of $D^c$ is a strong generator, and $\mathrm{Hom}(-,E)$ for $E$ the injective hull of $S = R/xR$ is a functor of finite type that is not representable [s:008]. Lemma 2.5.1 pins down exactly when such an Ext-finite abelian category of finite homological dimension with all objects of finite length has a saturated $D^b(\mathcal{E})$: only when $\mathcal{E} \simeq \mathrm{mod}(\Lambda)$ for $\Lambda$ of finite global dimension [s:008]. Finally, the geometric input requires hypotheses: Theorem 3.1.3 (equivalence $D(Qch(X)) \to D_{Qch}(X)$) is false for merely quasi-compact quasi-separated $X$, by Verdier's counterexample [s:009], and Theorem 3.1.4 is stated for $X$ smooth over a field, with the noetherian-and-regular case only "presumably" true [s:009].
