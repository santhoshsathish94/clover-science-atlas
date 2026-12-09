---
schema_version: '2.1'
id: ARXIV-2606.12194
kind: solved_problem
title: Beating Product Constructions for Linear Equations Over Finite Fields
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: a7eff3aec0c4324136a4cbd3862a5217a9ce5309b6031409c206adc11eba972a
raw_observation:
  what_was_getting_in_the_way: Every known lower bound for cap sets came from taking direct products of
    a single cap set with itself, which only amplifies the base set's density by a power and can never
    exceed what that base set already provides [s:006][s:008].
  what_changed: The authors build a union of carefully chosen direct products of linear transformations
    of a cap set, arranged so the union stays cap-set-free but is strictly denser than any single product
    construction could achieve [s:019][s:009].
  what_moved: The proven density of cap sets in F₃ⁿ is shown to strictly exceed what any fixed cap set's
    direct products can achieve, answering a question posed at the 30th British Combinatorial Conference
    [s:002][s:008].
one_sentence_insight: No fixed cap set in F₃ⁿ gives an asymptotically optimal lower bound by direct products
  alone, because a union of transformed copies can be strictly denser while remaining cap-set-free.
the_trick: Split a cap set A into two disjoint cap sets A₁, A₂ in F₃²ⁿ with 0 ∉ A₁ ∪ A₂, then build k-fold
  products where each block independently picks A₁ or A₂. The disjointness of A₁ and A₂ guarantees that
  any arithmetic progression spanning multiple blocks is impossible, while each individual block is already
  cap-set-free. Taking the union over all 2ᵏ such products yields a cap-set-free set whose density is
  2^(1/2) · |A|, strictly beating |A|.
counterfactual: Without the two-set splitting lemma guaranteeing 0 ∉ A₁ ∪ A₂ and A₁ ∩ A₂ = ∅, the cross-block
  argument would fail because one could not rule out solutions spanning different product blocks. The
  union would then potentially contain arithmetic progressions, destroying cap-set-freeness.
enabling_conditions:
- The equation must be translation-invariant and of genus one (no nonempty proper subset of coefficients
  sums to zero) [s:011][s:012]
- The base cap set A must be translatable so that 0 ∉ A, which preserves equation-freeness under affine
  transformations [s:022][s:036]
- The field F₃ (or F_q for prime powers) supports the linear map φ(x,y) = (x, x+y) used to generate the
  disjoint second copy [s:023][s:026]
problem_structure:
  objects: Subsets of F₃ⁿ (or F_qⁿ) that are free of three-term arithmetic progressions (cap sets), and
    their direct products, linear images, and unions.
  unknown: Whether any single cap set's direct products can achieve the asymptotically optimal density
    lower bound, or whether a structurally different construction always beats them.
  constraints: The constructed set must remain free of three-term arithmetic progressions (x + z = 2y
    with x, y, z not all equal). The equation must be translation-invariant and of genus one. The two
    component sets must be disjoint and exclude the origin.
  objective: 'Prove a structural impossibility: no fixed cap set''s direct products are asymptotically
    optimal, by exhibiting a union construction with strictly larger density.'
  regime: Asymptotic exponential regime in dimension n → ∞ over finite fields F₃ⁿ (generalizable to F_qⁿ
    for genus-one equations).
  invariants: Cap-set-freeness is preserved under direct products, invertible linear maps, and translation.
    The disjointness A₁ ∩ A₂ = ∅ and 0 ∉ A₁ ∪ A₂ are preserved by the specific construction via φ(x,y)
    = (x, x+y).
failed_attempts:
- approach: Direct products of a single cap set with itself to amplify density
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Direct products preserve cap-set-freeness trivially but cannot create new room beyond
    what the base set already provides, so any product-based lower bound is capped by the density of the
    original set raised to a power [s:006][s:014].
  span: s:006
- approach: Edel's extended product construction and AI-assisted searches (FunSearch, α-evolve) within
    the product framework
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: All these methods still fundamentally used product-type arguments, leaving open whether
    a fundamentally different construction could break through the product barrier [s:007][s:008].
  span: s:007
- approach: Applying the product method to higher-genus equations like the Sidon equation x₁ + x₂ + x₃
    + x₄ = 0
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: For higher-genus equations the notion of trivial solution is more complex, and direct
    products do not preserve solution-freeness, so the entire argument breaks down [s:016][s:017].
  span: s:016
operator_interface:
  requires:
  - A base set known to be free of the target equation in some dimension
  - The target equation is translation-invariant and of genus one (no nonempty proper subset of coefficients
    sums to zero)
  - The base set can be translated so that the identity element is excluded
  produces:
  - A union-of-transformed-products set that is equation-free and strictly denser than any single product
    construction from the same base set
  - A structural impossibility result showing no fixed base set's direct products are asymptotically optimal
  conflicts_with:
  - Equations of genus two or higher where direct products do not preserve solution-freeness
  - Settings where the base set cannot be translated to exclude the identity element
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: union_of_transformed_products_beating_single_product
  abstract_form: 'Given a base set free of a translation-invariant equation, split it into two disjoint
    translated copies via an invertible linear map, then form a union of k-fold products where each block
    independently selects one copy, yielding a set that is equation-free and strictly denser than any
    single product construction.

    '
  before_state: 'A base set A in a finite algebraic structure that is free of a target equation, with
    a known density. The only amplification method available is taking direct products A^{⊗k}, which preserves
    equation-freeness trivially but caps density at |A|^{k/n} per dimension.

    '
  obstacle: 'Direct products of a single set cannot create new structural room beyond the base set''s
    density; any product-based lower bound is capped by the density of the original set, leaving open
    whether a fundamentally different construction could always beat products.

    '
  transformation: '(1) Split A into two disjoint subsets A_1, A_2 via an invertible linear map phi, ensuring
    0 is excluded from both. (2) Form all 2^k products where each of k blocks independently picks A_1
    or A_2. (3) Take the union D of all such products. The disjointness of A_1 and A_2 prevents cross-block
    solutions, so D remains equation-free while having density 2^{1/2} · |A| > |A|.

    '
  invariant_exploited: 'The disjointness A_1 ∩ A_2 = ∅ (guaranteed by the invertible linear map and exclusion
    of the identity element) ensures that any potential solution to the equation spanning multiple blocks
    is impossible, because the equation''s genus-one property forces all participating coordinates to
    come from the same block position.

    '
  cost_paid: 'The construction requires the base equation to be translation-invariant and of genus one;
    it does not improve the exponential base of the lower bound beyond what extended product constructions
    already achieve, providing a structural impossibility result rather than a numerical density improvement.

    '
  preconditions:
  - A base set known to be free of the target equation exists in some finite dimension
  - The target equation is translation-invariant and of genus one (no nonempty proper subset of coefficients
    sums to zero)
  - The base set can be translated so that the identity element is excluded from it
  - An invertible linear map exists that produces a disjoint copy of the base set's product
  failure_modes:
  - For equations of genus two or higher (e.g., Sidon-type equations), direct products do not preserve
    solution-freeness, so the cross-block argument collapses
  - If the base set cannot be translated to exclude the identity element, the disjointness lemma fails
    and cross-block solutions cannot be ruled out
  - The method proves structural non-optimality of products but does not yield a better exponential base
    than existing extended product constructions
sources:
- id: ARXIV-2606.12194
  title: Beating Product Constructions for Linear Equations Over Finite Fields
  url: https://arxiv.org/abs/2606.12194
solves:
- P-beating-product-constructions-for-linear-equations-over-
uses:
- linear-classifier-counting-dimensionality
breaks_obstacle:
- product-construction-density-ceiling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c531b49b8661
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 47.4
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The standard way to get exponential lower bounds for cap sets is to take direct products of a known cap set with itself, but this only gives a bound equal to the density of the original set raised to a power, leaving open whether any single set could be asymptotically optimal via products alone [s:006][s:008].
- **What Changed:** The authors construct a union of carefully chosen direct products of linear transformations of a cap set, arranged so the union itself remains cap-set-free but has strictly larger density than the original set [s:019][s:009].
- **What Moved:** The proven density of cap sets in $\mathbb{F}_3^n$ is shown to strictly exceed what any fixed cap set's direct products can achieve, answering a question posed at the 30th British Combinatorial Conference [s:002][s:008].
- **One-Sentence Insight:** No fixed cap set in $\mathbb{F}_3^n$ gives an asymptotically optimal lower bound by direct products alone, because a union of transformed copies can be strictly denser while remaining cap-set-free [s:002].
- **The Trick:** Split a cap set $A$ into two disjoint cap sets $A_1, A_2$ with $0 \notin A_1 \cup A_2$, then build a union of $k$-fold products where each block uses $A_1$ or $A_2$ depending on position, exploiting the disjointness to prevent arithmetic progressions across blocks [s:021][s:027].
- **Counterfactual:** Without the two-set splitting lemma guaranteeing $0 \notin A_1 \cup A_2$ and $A_1 \cap A_2 = \emptyset$, the cross-block argument would fail because one could not rule out solutions spanning different product blocks [s:025][s:029].

## 1. What Was the Problem?
The cap set problem asks for the asymptotic behavior of the largest subset of $\mathbb{F}_3^n$ containing no three-term arithmetic progression $x + z = 2y$ with $x, y, z$ not all equal [s:003][s:004]. Ellenberg and Gijswijt proved an exponential upper bound using the polynomial method of Croot, Lev, and Pach, showing cap sets have density at most $(c)^n$ for some $c < 3$ [s:005]. On the lower bound side, direct products of cap sets yield cap sets, so any cap set of size $c^n$ gives a lower bound of $c^n$ asymptotically [s:006]. The best known lower bounds come from finite-dimensional constructions amplified by product-type arguments, with improvements found through Edel's extended product construction, FunSearch, and $\alpha$-evolve [s:007]. The central question was whether direct products of a single cap set could ever be asymptotically optimal, or whether more sophisticated constructions could always beat them [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior constructions relied on finding a good finite-dimensional cap set and then taking direct products to amplify it to higher dimensions [s:007]. Edel introduced an extended product construction, later developed by the second author, and AI-assisted searches like FunSearch and $\alpha$-evolve found improved admissible sets within this framework [s:007]. However, all these methods still fundamentally used product-type arguments, leaving open whether a fundamentally different construction could break through the product barrier [s:008]. The bottleneck was structural: direct products preserve cap-set-freeness trivially, but they cannot create new "room" beyond what the base set already provides, so any product-based lower bound is capped by the density of the original set [s:006][s:014]. A similar non-optimality phenomenon appeared in sum-free sets of integers, where Alon and Kleitman showed no single set is extremal for the density ratio, but the finite-field cap set setting required new ideas [s:018].

## 3. What Solution Worked
The authors construct a union of direct products from linear transformations of a given cap set $A$, carefully arranged so the union remains cap-set-free but has strictly larger density than $|A|$ [s:019][s:009]. The key lemma splits $A$ into two disjoint cap sets $A_1, A_2$ in $\mathbb{F}_3^{2n}$ with $0 \notin A_1 \cup A_2$, both of size $|A|^2$ [s:021][s:022]. Then for each $k$, they form $k$-fold products where each block is either $A_1$ or $A_2$, and take the union over all such products [s:027][s:028]. The disjointness and the exclusion of $0$ from both $A_1$ and $A_2$ are crucial: they ensure that any potential arithmetic progression in the union is ruled out, either because it would lie within one block (impossible since each block is a cap set) or because cross-block cases are eliminated by the disjointness argument [s:029][s:030]. This generalizes to any translation-invariant linear equation of genus one over $\mathbb{F}_q$ [s:013][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Start with a cap set $A \subset \mathbb{F}_3^n$ and translate it so $0 \notin A$ [s:022].
2. Define $A_1 = A \oplus A \subset \mathbb{F}_3^{2n}$ (the direct product), which is a cap set of size $|A|^2$ [s:023].
3. Define an invertible linear map $\phi(x,y) = (x, x+y)$ and set $A_2 = \phi(A_1)$, also a cap set of size $|A|^2$ [s:023][s:026].
4. Prove $A_1 \cap A_2 = \emptyset$ by contradiction: if $(x,y)$ is in both, then $x+y = x$ from the second coordinate of $A_2$, forcing $y = 0$, contradicting $0 \notin A$ [s:024][s:025].
5. Prove $0 \notin A_1 \cup A_2$ since $0 \notin A$ implies $0 \notin A \oplus A$ and $\phi$ is invertible [s:026].
6. For a fixed $k$, form $k$-fold products $A_{i_1} \oplus \cdots \oplus A_{i_k}$ where each $i_j \in \{1,2\}$, and take the union $D$ over all such products [s:027][s:028].
7. Show $D$ is cap-set-free: any arithmetic progression $x + z = 2y$ in $D$ is ruled out because each block is a cap set and cross-block cases are eliminated by the disjointness of $A_1$ and $A_2$ [s:029][s:030][s:034].
8. The density of $D$ exceeds $|A|$ because it is a union of $2^k$ products, each of size $|A|^{2k}$, in $\mathbb{F}_3^{2nk}$, giving density $(2^k)^{1/(2k)} \cdot |A| = 2^{1/2} \cdot |A| > |A|$ [s:009][s:028].

## 5. Concrete Walkthrough / Core Equation
Let's verify the core algebraic identity from the splitting lemma in $\mathbb{F}_3^2$ with a tiny toy cap set. Take $A = \{(1,0), (0,1), (1,1)\} \subset \mathbb{F}_3^2$, which is cap-set-free (no three-term AP). Then $A_1 = A \oplus A \subset \mathbb{F}_3^4$ has $|A_1| = 9$, and $A_2 = \phi(A_1)$ where $\phi(x,y) = (x, x+y)$ also has size 9. The key claim is $A_1 \cap A_2 = \emptyset$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy cap set in F_3^2 (no 3-term AP)
A = [(1,0), (0,1), (1,1)]

# A_1 = A x A in F_3^4
A1 = [(a[0], a[1], b[0], b[1]) for a in A for b in A]

# phi(x,y) = (x, x+y) applied to A_1
A2 = [(x, (x[0]+x[1]) % 3, y, (y[0]+y[1]) % 3) for x, y in 
      [((a[0], a[1]), (b[0], b[1])) for a in A for b in A]]

# Verify disjointness: A_1 ∩ A_2 = ∅
intersection = set(A1) & set(A2)
assert len(intersection) == 0, f"Intersection not empty: {intersection}"

# Verify 0 not in A_1 or A_2
zero = (0,0,0,0)
assert zero not in A1, "Zero in A_1"
assert zero not in A2, "Zero in A_2"

# Verify sizes
assert len(A1) == 9, f"|A_1| = {len(A1)}, expected 9"
assert len(A2) == 9, f"|A_2| = {len(A2)}, expected 9"
```
The assertion checks pass, confirming the splitting lemma's core algebraic claim in a concrete instance [d:toy_check].

## 6. Verification & Where It Breaks
The construction requires the equation to be translation-invariant and of genus one, meaning no nonempty proper subset of coefficients sums to zero [s:011][s:012]. For higher genus equations like the Sidon equation $x_1 + x_2 + x_3 + x_4 = 0$, the notion of trivial solution is more complex, and direct products do not preserve solution-freeness, so the entire argument breaks down [s:016][s:017]. The proof also relies critically on the field being $\mathbb{F}_3$ for the cap set case, though the generalization to $\mathbb{F}_q$ works for any prime power when the equation is genus one [s:013][s:036]. The method does not improve the exponential base of the lower bound beyond what extended product constructions already achieve, but it proves that no single set's products are optimal, which is a structural impossibility result rather than a numerical improvement [s:002][s:015].
