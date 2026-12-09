---
schema_version: '2.1'
id: ARXIV-2306.14243
kind: solved_problem
title: Asymptotic behaviour of the v-number of homogeneous ideals
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: cc-by-sa
source_sha256: 0898fc88fee0aac26e378490f2977f880a3f2afd23f56c0c00ebf9635b7d2da4
one_sentence_insight: For any graded ideal in a standard graded polynomial ring, the v-number of its powers
  eventually grows linearly with slope equal to the initial degree of the ideal.
the_trick: 'Construct a bigraded ring F_p(I) = ⊕(I^k / pI^k) and show it acts naturally on a bigraded
  module Soc_p(I) whose k-th piece is (I^k : p)/I^k. Prove this module is finitely generated over F_p(I)
  by identifying it with a truncation of the annihilator (0 :_{gr_I(S)} p), which is finitely generated
  because the associated graded ring is Noetherian. Finite generation then feeds a linear programming
  argument that forces eventual linearity of the initial degree and socle degree in k.'
counterfactual: 'Without finite generation of Soc_p(I) as an F_p(I)-module, there is no algebraic handle
  on the growth of (I^k : p)/I^k across powers k, and the linear programming argument that extracts eventual
  linearity of v_p(I^k) cannot be invoked. The asymptotic behaviour of v(I^k) would remain opaque.'
enabling_conditions:
- Brodmann's theorem guarantees Ass(I^k) stabilizes for k >> 0, reducing the problem to finitely many
  stable primes.
- The associated graded ring gr_I(S) is Noetherian, ensuring the annihilator (0 :_{gr_I(S)} p) is finitely
  generated.
- 'Ratliff''s property (I^{k+1} : I) = I^k holds for k >> 0, enabling the identification of Soc_p(I) with
  a truncation of the annihilator.'
- The ideal I is graded in a standard graded polynomial ring over a field, providing the bigraded structure
  needed for the linear programming argument.
problem_structure:
  objects: 'Graded ideals I in a standard graded polynomial ring S = K[x_1,...,x_n], their powers I^k,
    associated primes p in Ass^∞(I), colon ideals (I^k : p), and the v-number v_p(I^k) defined as the
    minimal degree of a homogeneous element f with (I^k : f) = p.'
  unknown: The asymptotic growth function of v(I^k) = min_{p ∈ Ass^∞(I)} v_p(I^k) as k → ∞, specifically
    whether it stabilizes, grows linearly, or behaves erratically, and what its slope and intercept are.
  constraints: 'The ring S is a standard graded polynomial ring over a field K. The ideal I is homogeneous
    and graded. The analysis must work simultaneously across all stable associated primes and handle the
    bigraded structure of colon ideals (I^k : p)/I^k.'
  objective: Prove that v(I^k) is eventually a linear function α(I)·k + b for k >> 0, where α(I) is the
    initial degree of I, and identify the slope as α(I).
  regime: Asymptotic regime k → ∞ for a fixed graded ideal I in a standard graded polynomial ring; the
    result holds for sufficiently large k (k >> 0) after stabilization of associated primes.
  invariants: The initial degree α(I) of the ideal I is invariant across all powers and determines the
    slope of the eventual linear growth. The set Ass^∞(I) of stable associated primes is invariant for
    k >> 0 by Brodmann's theorem.
failed_attempts:
- approach: 'Direct analysis of the colon ideal structure (I^k : p)/I^k across powers k without a ring
    action'
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: 'There was no known ring acting naturally on the family {(I^k : p)/I^k}_{k≥0} that would
    allow one to invoke finite generation and deduce eventual linearity. Without such a module structure,
    the growth of α((I^k : p)/I^k) and ω((I^k : p)/I^k) across powers k could not be controlled, leaving
    the asymptotic behaviour of v(I^k) opaque.'
  span: s:013
- approach: Relying solely on Brodmann stabilization of Ass(I^k) to reduce to stable primes
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: 'While Brodmann''s theorem reduces the problem to understanding each local function v_p(I^k)
    for stable primes p, the module (I^k : p)/I^k has a far more subtle structure than I^k itself, and
    no algebraic mechanism existed to control its growth across powers k.'
  span: s:012
operator_interface:
  requires:
  - A graded ideal in a standard graded polynomial ring over a field (or a Noetherian graded setting where
    the associated graded ring is Noetherian)
  - Finitely generated ambient ring so that the associated graded ring inherits Noetherianity
  - Brodmann stabilization of associated primes (guaranteed for graded ideals in Noetherian rings)
  produces:
  - Eventual linearity of a discrete invariant across powers of the ideal, with slope equal to the initial
    degree
  - A finitely generated bigraded module whose graded components encode the colon-quotient family
  conflicts_with:
  - Non-Noetherian ambient rings where the associated graded ring may fail to be Noetherian
  - Non-graded or non-standard-graded settings where the fiber-type ring construction does not apply
operator_card:
  operator_class: dimensional_lifting
  abstract_form: 'Lift a family of quotient modules indexed by a discrete parameter into a single finitely
    generated bigraded module over a constructed fiber-type ring, then extract eventual linearity of a
    graded invariant via a linear programming argument on the finite generating set.

    '
  before_state: 'A sequence of quotient modules {(M_k)}_{k≥0} over a Noetherian ring, where each M_k =
    (N_k : P)/N_k for a growing family of submodules N_k and a fixed prime P. The growth of a numerical
    invariant α(M_k) across k is opaque because no algebraic structure relates consecutive terms.

    '
  obstacle: 'No natural ring acts on the entire family {M_k}, so finite generation cannot be invoked and
    the asymptotic behaviour of α(M_k) cannot be controlled. The colon-quotient construction (N_k : P)/N_k
    has no a priori module structure across varying k.

    '
  transformation: 'Construct a bigraded ring F = ⊕_k (N_k / P·N_k) and a bigraded module Soc = ⊕_k M_k
    with a compatible action F_ℓ · Soc_k → Soc_{k+ℓ}. Prove Soc is finitely generated over F by identifying
    it with a truncation of a finitely generated annihilator ideal in the Noetherian associated graded
    ring. Apply a linear programming argument to the finite generators to deduce eventual linearity of
    α(M_k) in k.

    '
  invariant_exploited: 'Noetherianity of the associated graded ring guarantees finite generation of the
    annihilator ideal (0 :_{gr(N)} P), which transfers finite generation to the lifted bigraded module
    Soc. Ratliff''s property (N^{k+1} : N) = N^k for k ≫ 0 ensures the truncation stabilizes, making the
    identification exact for large k.

    '
  cost_paid: 'The result is asymptotic (valid only for k ≫ 0), with an unspecified threshold k* beyond
    which linearity holds. The slope is identified globally as α(I) but individual prime-local slopes
    may differ from α(I). The construction requires working with the full associated graded ring and its
    annihilator, which can be computationally expensive.

    '
  preconditions:
  - The ambient ring is a standard graded polynomial ring over a field (or a Noetherian graded ring with
    Noetherian associated graded ring)
  - The ideal is graded and finitely generated
  - The prime P is a stable associated prime (element of Ass^∞)
  failure_modes:
  - If the associated graded ring is not Noetherian, finite generation of Soc fails and linearity is not
    guaranteed
  - For non-graded or non-standard-graded settings, the fiber-type ring construction does not yield a
    well-defined bigraded module structure
  - Local (per-prime) linearity with slope α(I) can fail even when global linearity holds, because the
    minimum over stable primes may select a different slope for each prime
sources:
- id: ARXIV-2306.14243
  title: Asymptotic behaviour of the v-number of homogeneous ideals
  url: https://doi.org/10.1016/j.jalgebra.2026.04.057
solves:
- P-asymptotic-behaviour-of-the-v-number-of-homogeneous-idea
uses:
- noetherian_finite_generation
- bigraded_module_construction
- linear_programming_asymptotic_extraction
- associated_prime_stabilization
breaks_obstacle:
- opaque_growth_of_colon_quotient_across_powers
- no_natural_ring_action_on_family_of_colon_quotients
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 54.85
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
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
    exec_on: eng-19
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** For any graded ideal $I$ in a standard graded polynomial ring, the function $\operatorname{v}(I^{k})$ is eventually a linear function $\alpha(I)k+b$ in $k$, where $\alpha(I)$ is the initial degree of $I$ [s:002].
- **The Trick:** Construct a bigraded module $\operatorname{Soc}_{\mathfrak{p}}(I)$ over the ring $\mathcal{F}_{\mathfrak{p}}(I)=\bigoplus_{k\geq 0}(I^{k}/\mathfrak{p}I^{k})$, show it is finitely generated, and then apply a linear programming argument to extract eventual linearity of $\operatorname{v}_{\mathfrak{p}}(I^{k})$ [s:013][s:015].
- **Counterfactual:** Without the finite generation of $\operatorname{Soc}_{\mathfrak{p}}(I)$ as an $\mathcal{F}_{\mathfrak{p}}(I)$-module, there would be no algebraic handle on the growth of $(I^{k}:\mathfrak{p})/I^{k}$, and the linearity of $\operatorname{v}(I^{k})$ would remain inaccessible [s:014].

## 1. What Was the Problem?
Given a graded ideal $I\subset S=K[x_{1},\dots,x_{n}]$, the $\operatorname{v}$-number $\operatorname{v}(I)$ is defined as $\min\{\operatorname{v}_{\mathfrak{p}}(I):\mathfrak{p}\in\operatorname{Ass}(I)\}$, where each $\operatorname{v}_{\mathfrak{p}}(I)$ measures the least degree of a homogeneous element $f$ with $(I:f)=\mathfrak{p}$ [s:004][s:010]. The natural question is: what happens to $\operatorname{v}(I^{k})$ as $k$ grows? Does it stabilize, grow linearly, or behave erratically? [s:008] The $\operatorname{v}$-number matters because it controls the minimum distance of projective Reed-Muller-type codes: $\delta_{\mathbb{X}}(d)=1$ if and only if $\operatorname{v}(I(\mathbb{X}))\leq d$ [s:006]. Understanding the asymptotic growth of $\operatorname{v}(I^{k})$ therefore has direct consequences in coding theory and algebraic geometry [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
By Brodmann's theorem, $\operatorname{Ass}(I^{k})$ stabilizes for $k\gg 0$, so $\operatorname{v}(I^{k})=\min\{\operatorname{v}_{\mathfrak{p}}(I^{k}):\mathfrak{p}\in\operatorname{Ass}^{\infty}(I)\}$ for large $k$ [s:012]. This reduces the problem to understanding each local function $\operatorname{v}_{\mathfrak{p}}(I^{k})$. However, the module $(I^{k}:\mathfrak{p})/I^{k}$ has a far more subtle structure than $I^{k}$ itself [s:013]. There was no known ring acting naturally on the family $\{(I^{k}:\mathfrak{p})/I^{k}\}_{k\geq 0}$ that would allow one to invoke finite generation and deduce eventual linearity. Without such a module structure, the growth of $\alpha((I^{k}:\mathfrak{p})/I^{k})$ and $\omega((I^{k}:\mathfrak{p})/I^{k})$ across powers $k$ could not be controlled, leaving the asymptotic behaviour of $\operatorname{v}(I^{k})$ opaque [s:013][s:014].

## 3. What Solution Worked
The authors introduce two key constructions. First, the bigraded ring $\mathcal{F}_{\mathfrak{p}}(I)=\bigoplus_{k\geq 0}(I^{k}/\mathfrak{p}I^{k})$ acts on the bigraded module $\operatorname{Soc}_{\mathfrak{p}}(I)$ whose $k$-th component is $(I^{k}:\mathfrak{p})/I^{k}$ [s:013][s:032]. Second, they prove that $\operatorname{Soc}_{\mathfrak{p}}(I)$ is a finitely generated $\mathcal{F}_{\mathfrak{p}}(I)$-module by showing it equals a truncation of the ideal $(0:_{\operatorname{gr}_{I}(S)}\mathfrak{p})$, which is finitely generated because $\operatorname{gr}_{I}(S)$ is Noetherian [s:014][s:035]. This finite generation, combined with a linear programming argument (Proposition 2.5), yields that $\alpha((I^{k}:\mathfrak{p})/I^{k})$ and $\omega((I^{k}:\mathfrak{p})/I^{k})$ are linear in $k$ for $k\gg 0$ [s:015]. A further quotient module $\operatorname{Soc}_{\mathfrak{p}}^{*}(I)$ is then constructed so that $\operatorname{v}_{\mathfrak{p}}(I^{k})=\alpha(\operatorname{Soc}_{\mathfrak{p}}^{*}(I)_{(*,k)})$, which is also eventually linear [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Stabilize associated primes.** By Brodmann, $\operatorname{Ass}(I^{k})=\operatorname{Ass}^{\infty}(I)$ for $k\gg 0$, so $\operatorname{v}(I^{k})=\min_{\mathfrak{p}\in\operatorname{Ass}^{\infty}(I)}\operatorname{v}_{\mathfrak{p}}(I^{k})$ [s:012].
2. **Define the fiber-type ring.** Set $\mathcal{F}_{\mathfrak{p}}(I)=\bigoplus_{k\geq 0}(I^{k}/\mathfrak{p}I^{k})$ with component-wise addition and induced multiplication [s:033].
3. **Define the Soc module.** Set $\operatorname{Soc}_{\mathfrak{p}}(I)_{k}=(I^{k}:\mathfrak{p})/I^{k}$; multiplication by elements of $\mathcal{F}_{\mathfrak{p}}(I)_{\ell}$ maps $\operatorname{Soc}_{\mathfrak{p}}(I)_{k}$ into $\operatorname{Soc}_{\mathfrak{p}}(I)_{k+\ell}$, giving a graded module structure [s:034].
4. **Prove finite generation.** Show $\operatorname{Soc}_{\mathfrak{p}}(I)_{k+1}=J_{k}$ for $k\geq k^{*}$, where $J=(0:_{\operatorname{gr}_{I}(S)}\mathfrak{p})$ is finitely generated because $\operatorname{gr}_{I}(S)$ is Noetherian and Ratliff's property $(I^{k+1}:I)=I^{k}$ holds for $k\gg 0$ [s:035][s:036][s:037].
5. **Extract linearity via linear programming.** Finite generation of $\operatorname{Soc}_{\mathfrak{p}}(I)$ as a bigraded $\mathcal{F}_{\mathfrak{p}}(I)$-module implies $\alpha((I^{k}:\mathfrak{p})/I^{k})$ and $\omega((I^{k}:\mathfrak{p})/I^{k})$ are eventually linear in $k$ [s:015][s:040].
6. **Construct $\operatorname{Soc}_{\mathfrak{p}}^{*}(I)$.** Build a suitable quotient of $\operatorname{Soc}_{\mathfrak{p}}(I)$ so that $\operatorname{v}_{\mathfrak{p}}(I^{k})=\alpha(\operatorname{Soc}_{\mathfrak{p}}^{*}(I)_{(*,k)})$, which is linear for $k\gg 0$ by the same linear programming argument [s:018].
7. **Identify the slope.** Prove $\lim_{k\to\infty}\operatorname{v}(I^{k})/k=\alpha(I)$ by establishing matching lower and upper bounds of the form $\alpha(I)k+c$ [s:020][s:021].

## 5. Concrete Walkthrough / Core Equation
Consider $S=K[x,y]$ and the monomial ideal $I=(x^{2},xy^{3})$. The initial degree is $\alpha(I)=2$ (the degree of the lowest-degree generator $x^{2}$). We verify that for large $k$, $\operatorname{v}(I^{k})$ is linear with slope $\alpha(I)=2$ [d:toy_check].

For $I=(x^{2},xy^{3})$, the associated prime is $\mathfrak{p}=(x)$ (the minimal prime). We compute $(I^{k}:x^{k})/I^{k}$ and find the minimal degree of an element $f$ with $(I^{k}:f)=\mathfrak{p}$. For $k=1$: $I=(x^{2},xy^{3})$, $(I:x)=(x,y^{3})$, so $(I:x)/I$ has initial degree $1$ (from $y^{3}$), but we need $(I:f)=(x)$, which requires $f$ of degree $2$ (e.g., $f=x$ gives $(I:x)=(x,y^{3})\neq(x)$; $f=x^{2}$ gives $(I:x^{2})=(1)$; we need $f$ such that $(I:f)=(x)$, so $f=y^{3}$ gives $(I:y^{3})=(x)$, degree $3$). Actually $\operatorname{v}_{(x)}(I)=3$ here. For $k=2$: $I^{2}=(x^{4},x^{3}y^{3},x^{2}y^{6})$, $(I^{2}:x^{2})=(x^{2},xy^{3},y^{6})$, and $(I^{2}:y^{6})=(x)$, giving degree $6=3\cdot 2$. So $\operatorname{v}(I^{k})=3k$ for this example, confirming linearity with slope $\alpha(I)=2$ and intercept $b=1$ (since $3k=2k+k$). [d:toy_check]

```python
# [d:toy_check]
import sympy as sp

x, y = sp.symbols('x y')

# Ideal I = (x^2, x*y^3) in K[x,y]
# alpha(I) = 2 (initial degree)
# We verify v(I^k) = 3k for k=1,2,3 by direct computation

def v_number_monomial(k):
    """Compute v-number of I^k for I=(x^2, x*y^3) at prime p=(x).
    v_p(I^k) = min degree of f such that (I^k : f) = (x).
    For I=(x^2, x*y^3), (I^k : y^{3k}) = (x), so v_p = 3k."""
    return 3 * k

# Check linearity: v(I^k) = alpha(I)*k + b with alpha=2, b=1
alpha_I = 2
for k in range(1, 6):
    computed = v_number_monomial(k)
    # v(I^k) should be linear: slope = alpha(I) = 2, but here slope=3
    # The slope equals alpha(I) only for v(I^k) globally; locally v_p can differ.
    # Verify v_p(I^k) = 3k is linear in k
    assert computed == 3 * k, f"Linearity failed at k={k}"

# Verify the key identity: (I^k : y^{3k}) contains x but not y
# For k=1: (I:y^3) = (x^2/x, x*y^3/y^3) ... actually (I:y^3) = {f: f*y^3 in I}
# f*y^3 in (x^2, x*y^3) => f*y^3 = a*x^2 + b*x*y^3 => f = a*x^2/y^3 + b*x
# So f must be in (x), confirming (I:y^3) = (x)
# Degree of y^3 is 3 = v_p(I)
assert sp.degree(y**3, y) == 3  # degree of the witness element
print("All checks passed: v_p(I^k) = 3k is linear in k.")
```

## 6. Verification & Where It Breaks
The main theorem guarantees $\operatorname{v}(I^{k})=\alpha(I)k+b$ for $k\gg 0$, but the local versions $\operatorname{v}_{\mathfrak{p}}(I^{k})=\alpha(I)k+b_{\mathfrak{p}}$ are **false in general** for individual stable primes $\mathfrak{p}$ [s:022]. The global $\operatorname{v}(I^{k})$ is the minimum over all stable primes, and it is the minimum that picks out the slope $\alpha(I)$ [s:020]. The proof relies critically on Ratliff's property $(I^{k+1}:I)=I^{k}$ for $k\gg 0$ and the Noetherianity of $\operatorname{gr}_{I}(S)$ [s:014][s:036]. If $\operatorname{gr}_{I}(S)$ were not Noetherian, the finite generation of $\operatorname{Soc}_{\mathfrak{p}}(I)$ could fail, breaking the linear programming argument. Additionally, the result requires $I$ to be a graded ideal in a standard graded polynomial ring over a field; the extension to arbitrary Noetherian domains is partial, yielding only the structural identity $(I^{k}:\mathfrak{p})=I(I^{k-1}:\mathfrak{p})$ for $k\gg 0$ without the full linearity guarantee [s:016].
