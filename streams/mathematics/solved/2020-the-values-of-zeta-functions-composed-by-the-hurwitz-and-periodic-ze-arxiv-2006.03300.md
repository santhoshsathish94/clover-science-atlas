---
schema_version: '2.1'
id: ARXIV-2006.03300
kind: solved_problem
title: The values of zeta functions composed by the Hurwitz and periodic zeta functions
  at integers
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 15713c869f1342f35eef0116cb0c1d1b5cbabf852da24611c2bc8aeed97e4579
one_sentence_insight: Symmetrized Hurwitz–periodic zeta combinations pair via functional
  equations, yielding closed-form integer evaluations as rational or trigonometric-polynomial
  expressions.
the_trick: Construct symmetrized sums and differences (Z, P, Y, O) of the Hurwitz
  and periodic zeta functions so that their functional equations map each pair onto
  each other, closing the loop between negative and positive integers. Evaluate at
  negative integers using Bernoulli polynomials and Yamamoto's formula, then transport
  to positive integers via the pairing functional equations, expanding trigonometric
  sums via de Moivre's identity into polynomials in cos(2π/q) and sin(2π/q) with rational
  coefficients.
counterfactual: Without the functional equations pairing Z with P and Y with O, one
  could only evaluate at negative integers where Bernoulli polynomials suffice, but
  the positive-integer side would remain completely opaque with no closed forms available.
enabling_conditions:
- Bernoulli polynomial formula ζ(-n,a) = -B_{n+1}(a)/(n+1) gives closed forms at negative
  integers for the Hurwitz side.
- Functional equations pair Z(1-s,a) ↔ P(s,a) and Y(1-s,a) ↔ O(s,a) with explicit
  Gamma and trigonometric factors, enabling transport between negative and positive
  integers.
- Symmetry B_n(1-a) = (-1)^n B_n(a) of Bernoulli polynomials simplifies the symmetrized
  combinations at negative integers.
- Multiplicative decomposition Li_s(e^{2πir/q}) = q^{-s} Σ e^{2πirm/q} ζ(s,m/q) connects
  periodic zeta to Hurwitz zeta at rational arguments.
- de Moivre's identity expands trigonometric sums into polynomials in cos(2π/q) and
  sin(2π/q) with rational coefficients.
- Generalized Euler polynomials E_{c,n}(t) with c = -exp(2πia) and Yamamoto's formula
  handle the irrational-a case.
problem_structure:
  objects: Hurwitz zeta function ζ(s,a), periodic zeta function Li_s(e^{2πia}), and
    their symmetrized combinations Z(s,a), P(s,a), Y(s,a), O(s,a), Q(s,a), X(s,a).
    Bernoulli polynomials B_n(t), generalized Euler polynomials E_{c,n}(t), Stirling
    numbers, Gamma function, and trigonometric fields Q[cos(2π/q), sin(2π/q)].
  unknown: Explicit closed-form evaluations of Z, P, Y, O, Q, X at all integers (positive
    and negative), and characterization of when these functions vanish identically
    in a.
  constraints: Parameter a lies in (0,1). Rational a = r/q yields values in Q[cos(2π/q),
    sin(2π/q)]; irrational a yields values as rational functions of exp(2πia). Functional
    equations require -s ∉ {-1,0} ∪ 2ℕ to avoid poles of Γ(s) and zeros of cos(πs/2).
    Zero-location theorems hold only in restricted ranges of a.
  objective: Prove that all integer values of the symmetrized combinations are either
    rational numbers or polynomials/rational functions with rational coefficients
    in cos(2π/q), sin(2π/q), or exp(2πia), and characterize identically vanishing
    cases.
  regime: All integer arguments s ∈ ℤ (both positive and negative), with a ∈ (0,1)
    split into rational (r/q) and irrational subcases.
  invariants: The functional equation pairing Z(1-s,a) ↔ P(s,a) and Y(1-s,a) ↔ O(s,a)
    is exact and preserves the algebraic structure of the coefficient field. The symmetry
    B_n(1-a) = (-1)^n B_n(a) is invariant under the symmetrization. The integral ∫₀¹
    P(s,a)² da = ζ(2s)/2 is a conserved quantity used to prove non-vanishing.
failed_attempts:
- approach: Direct evaluation of ζ(s,a) or Li_s(e^{2πia}) individually at positive
    integers without symmetrization.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Neither ζ(n,a) nor Li_n(e^{2πia}) admits a standalone closed form
    at positive integers in terms of elementary constants; their individual functional
    equations mix the two functions, so working with either alone cannot close the
    loop.
  span: s:008
- approach: Using only Bernoulli polynomial evaluations at negative integers without
    functional equations to reach positive integers.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Bernoulli polynomials give ζ(-n,a) = -B_{n+1}(a)/(n+1) at negative
    integers, but without the functional equations pairing Z and P, there is no mechanism
    to transport these results to positive integers, leaving the positive-integer
    side completely opaque.
  span: s:024
operator_interface:
  requires:
  - A pair of dual functions whose functional equations map each into the other (closed
    pairing under s ↔ 1−s)
  - Closed-form evaluation available on at least one side of the pairing (e.g., negative
    integers via polynomial basis)
  - A symmetry or involution in the parameter a that allows decomposition into symmetric
    and antisymmetric combinations
  produces:
  - Closed-form evaluations at all integers for both members of the dual pair, expressed
    in a specified algebraic number field (rational, or polynomial/rational in trigonometric
    or exponential generators)
  - Characterization of identically vanishing cases via integral-norm non-vanishing
    extended by functional equation
  conflicts_with:
  - Parameter a outside the fundamental domain where symmetry B_n(1−a) = (−1)^n B_n(a)
    holds
  - Zero-location claims requiring restricted ranges of a where additional real zeros
    appear
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Construct symmetric and antisymmetric combinations of a dual function
    pair so that their functional equations close under s ↔ 1−s, enabling evaluation
    on one half-line to be transported to the other via the pairing.

    '
  before_state: 'Two functions F(s) and G(s) individually lacking closed-form evaluations
    at positive integers, with functional equations that express F(1−s) in terms of
    G(s) and vice versa, but no standalone formula for either at either half-line.

    '
  obstacle: 'The functional equations mix the two functions, so evaluating either
    at positive integers requires knowing the other at negative integers, and vice
    versa—neither can be evaluated in isolation, creating a circular dependency with
    no entry point.

    '
  transformation: 'Form symmetric/antisymmetric linear combinations (F+G, F−G) that
    inherit clean functional equations pairing them with each other; evaluate one
    side at negative integers via a polynomial-basis formula; apply the functional
    equation to transport results to positive integers; expand resulting trigonometric
    sums via de Moivre''s identity into a specified algebraic number field.

    '
  invariant_exploited: 'The involution symmetry a ↔ 1−a combined with the parity property
    B_n(1−a) = (−1)^n B_n(a) of the polynomial basis, which causes symmetric combinations
    to select only even or odd parity terms, collapsing the evaluation to a single
    polynomial expression.

    '
  cost_paid: 'Requires the dual-pair structure to exist (not all function pairs satisfy
    closed functional equations); for irrational parameters, must invoke generalized
    polynomial families with transcendental generators, losing rationality; zero-location
    results require restricting the parameter to sub-intervals where extraneous zeros
    are excluded.

    '
  preconditions:
  - Existence of a dual pair with closed functional equations under s ↔ 1−s involving
    explicit Gamma and trigonometric factors
  - Availability of a polynomial-basis closed form on at least one side of the pairing
    (negative integers)
  - Parameter confined to the fundamental domain where the involution symmetry holds
  failure_modes:
  - No closed functional equation pairing exists between the two functions (pairing
    does not close)
  - No polynomial-basis formula available on either side to serve as the entry point
    for transport
  - Parameter a lies outside the restricted sub-interval required for zero-location
    theorems, admitting extraneous real zeros
  - Gamma-function poles or trigonometric zeros at specific s values create singularities
    that block the transport step
sources:
- id: ARXIV-2006.03300
  title: The values of zeta functions composed by the Hurwitz and periodic zeta functions
    at integers
  url: https://arxiv.org/abs/2006.03300
solves:
- P-the-values-of-zeta-functions-composed-by-the-hurwitz-and
uses:
- symmetrized-functional-equation-pairing
- bernoulli-polynomial-negative-integer-evaluation
- de-moivre-trigonometric-expansion
- generalized-euler-polynomial-irrational-extension
breaks_obstacle:
- no-standalone-closed-form-at-positive-integers
- functional-equations-mix-paired-functions-preventing-isolated-evaluation
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 48.99
  clarity_editor:
    role: eng-08
    exec_on: eng-08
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
- **One-Sentence Insight:** The values of the Hurwitz–periodic zeta combinations $Z(s,a)$, $P(s,a)$, $Y(s,a)$, $O(s,a)$ at all integers are either rational numbers or polynomials/rational functions with rational coefficients in $\cos(2\pi/q)$, $\sin(2\pi/q)$, or $\exp(2\pi i a)$, depending on whether $a$ is rational or irrational [s:003].
- **The Trick:** Decompose each composite function into Hurwitz zeta and periodic zeta pieces, evaluate at negative integers via Bernoulli polynomials $B_n(t)$ and at positive integers via the functional equations linking $Z$ and $P$ (and $Y$ and $O$), then invoke de Moivre's identity to show the resulting trigonometric sums land in $\mathbb{Q}[\cos(2\pi/q),\sin(2\pi/q)]$ [s:032].
- **Counterfactual:** Without the functional equations pairing $Z\leftrightarrow P$ and $Y\leftrightarrow O$, one could only evaluate at negative integers (where Bernoulli polynomials suffice) but never obtain closed forms at positive integers, leaving the positive-integer side completely opaque [s:024].

## 1. What Was the Problem?

The Riemann zeta function has well-known closed forms at integers: $\zeta(2n)$ is a rational multiple of $\pi^{2n}$ and $\zeta(-n)$ equals $-B_{n+1}/(n+1)$ [s:006]. For Dirichlet $L$-functions, analogous evaluations exist at integers via Gauss sums and generalized Bernoulli numbers [s:007]. However, for the Hurwitz zeta function $\zeta(s,a)$ and the periodic zeta function $\mathrm{Li}_s(e^{2\pi i a})$ individually, no such explicit evaluation formulas exist at both positive and negative integers simultaneously [s:008]. The paper's problem is to find explicit closed-form evaluations at all integers for the symmetrized combinations $Z(s,a) = \zeta(s,a)+\zeta(s,1-a)$, $P(s,a) = \mathrm{Li}_s(e^{2\pi i a})+\mathrm{Li}_s(e^{2\pi i(1-a)})$, $Y(s,a) = \zeta(s,a)-\zeta(s,1-a)$, and $O(s,a) = -i(\mathrm{Li}_s(e^{2\pi i a})-\mathrm{Li}_s(e^{2\pi i(1-a)}))$, as well as their sums $Q$ and $X$ [s:009]. The results must hold for both rational $a=r/q$ and irrational $a$, and must also characterize when these functions vanish identically in $a$ [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The Hurwitz zeta function $\zeta(s,a)$ at negative integers is expressible via Bernoulli polynomials: $\zeta(-n,a) = -B_{n+1}(a)/(n+1)$ [s:023]. The periodic zeta function at negative integers is expressible via Stirling numbers of the second kind [s:008]. But at positive integers, neither $\zeta(n,a)$ nor $\mathrm{Li}_n(e^{2\pi i a})$ admits a standalone closed form in terms of elementary constants [s:008]. The bottleneck is that the functional equations for $\zeta(s,a)$ and $\mathrm{Li}_s(e^{2\pi i a})$ individually mix the two functions — $\zeta(1-s,a)$ involves $\mathrm{Li}_s$, and vice versa [s:024]. Working with either function alone, one cannot close the loop. The symmetrized combinations $Z$ and $P$ (and $Y$ and $O$) are precisely designed so that their functional equations pair them with each other: $Z(1-s,a) = \frac{2\Gamma(s)}{(2\pi)^s}\cos(\pi s/2)\,P(s,a)$ and $P(1-s,a) = \frac{2\Gamma(s)}{(2\pi)^s}\cos(\pi s/2)\,Z(s,a)$ [s:024]. Prior work had not exploited this pairing systematically to extract explicit integer evaluations.

## 3. What Solution Worked

The solution proceeds in two parallel tracks. For rational $a = r/q$: evaluate $Z(-n,r/q)$ and $Y(-n,r/q)$ directly from the Bernoulli polynomial formula for $\zeta(-n,a)$, using the symmetry $B_n(1-a)=(-1)^n B_n(a)$ [s:023][s:027]. Evaluate $P(-n,r/q)$ and $O(-n,r/q)$ via the multiplicative decomposition $\mathrm{Li}_s(e^{2\pi i r/q}) = q^{-s}\sum_{m=1}^q e^{2\pi i r m/q}\zeta(s,m/q)$ [s:026]. Then use the functional equations to transport these negative-integer results to positive integers [s:028]. For irrational $a$: use the generalized Euler polynomials $E_{c,n}(t)$ with $c = -\exp(2\pi i a)$ and Yamamoto's formula to express $\mathrm{Li}_{-n}(e^{2\pi i a})$ in terms of Stirling numbers [s:034], then combine with Bernoulli polynomial evaluations of $\zeta(-n,a)$ and the functional equations to get all integer values as polynomials or rational functions in $\exp(2\pi i a)$ with rational coefficients [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the symmetrized combinations** $Z, P, Y, O, Q, X$ so that their functional equations pair them: $Z(1-s,a)$ maps to $P(s,a)$ and $Y(1-s,a)$ maps to $O(s,a)$, with explicit Gamma and trigonometric factors [s:024].
2. **Evaluate at negative integers** using $\zeta(-n,a) = -B_{n+1}(a)/(n+1)$ for the Hurwitz side and Yamamoto's formula for the periodic side, giving $Z(-n,r/q)$, $Y(-n,r/q)$, $P(-n,r/q)$, $O(-n,r/q)$ in closed form [s:027][s:034].
3. **Apply the functional equations** to transport negative-integer values to positive integers: e.g., $P(1-2n,a) = (-1)^n \frac{2(2n-1)!}{(2\pi)^{2n}} Z(2n,a)$, which converts the known $Z(2n,r/q)$ into $P(2n,r/q)$ [s:028].
4. **For rational $a=r/q$**, the sums $\sum_{m=1}^q \cos(2\pi r m/q) B_{2n}(m/q)$ expand via de Moivre's identity into polynomials in $\cos(2\pi/q)$ and $\sin(2\pi/q)$ with rational coefficients, since Bernoulli polynomials have rational coefficients [s:032].
5. **For irrational $a$**, the generalized Euler polynomials $E_{c,n}(t)$ with $c = -\exp(2\pi i a)$ yield expressions as rational functions of $\exp(2\pi i a)$ with rational coefficients [s:033][s:035].
6. **Characterize identically vanishing**: $P(s,a)\equiv 0$ for all $0<a<1/2$ iff $s$ is a negative even integer, proved by showing $\int_0^1 P(s,a)^2\,da = \zeta(2s)/2 \neq 0$ for $\sigma>1$, then extending via functional equations [s:042].

## 5. Concrete Walkthrough / Core Equation

Let us verify the formula $Z(-n, r/q) = \frac{(-1)^n - 1}{n+1} B_{n+1}(r/q)$ for a concrete case. Take $n=1$, $r/q = 1/3$ (so $q=3$, $r=1$). The formula predicts $Z(-1, 1/3) = \frac{(-1)^1 - 1}{2} B_2(1/3) = -B_2(1/3)$ [s:027]. We have $B_2(t) = t^2 - t + 1/6$, so $B_2(1/3) = 1/9 - 1/3 + 1/6 = (2 - 6 + 3)/18 = -1/18$ [s:023]. Thus $Z(-1,1/3) = -(-1/18) = 1/18$. We verify this equals $\zeta(-1,1/3) + \zeta(-1,2/3)$, where $\zeta(-1,a) = -B_2(a)/2$ [s:023].

```python
# [d:toy_check]
from sympy import Rational, simplify, Symbol

# Bernoulli polynomial B_2(t) = t^2 - t + 1/6
def B2(t):
    return t**2 - t + Rational(1, 6)

# zeta(-1, a) = -B_2(a) / 2
def zeta_neg1(a):
    return -B2(a) / 2

# Z(-1, 1/3) = zeta(-1, 1/3) + zeta(-1, 2/3)
Z_val = zeta_neg1(Rational(1, 3)) + zeta_neg1(Rational(2, 3))

# Formula: Z(-n, r/q) = ((-1)^n - 1)/(n+1) * B_{n+1}(r/q)
# n=1: ((-1)^1 - 1)/2 * B_2(1/3) = -1 * B_2(1/3)
formula_val = Rational((-1)**1 - 1, 2) * B2(Rational(1, 3))

assert simplify(Z_val - formula_val) == 0, f"Mismatch: {Z_val} vs {formula_val}"
assert Z_val == Rational(1, 18), f"Expected 1/18, got {Z_val}"
print(f"Z(-1, 1/3) = {Z_val} ✓")
```

The direct computation gives $Z(-1,1/3) = 1/18$, matching the closed-form formula exactly [d:toy_check].

## 6. Verification & Where It Breaks

The rationality results for $a = r/q$ are verified through the explicit Bernoulli polynomial and de Moivre machinery, which is algebraically exact [s:032]. The irrational-$a$ results rely on the generalized Euler polynomials $E_{c,n}(t)$ and Yamamoto's formula, which are valid for all $0 < a < 1$ with $c = -\exp(2\pi i a)$ [s:033][s:034]. The identically-vanishing characterization for $P(s,a)$ uses the integral $\int_0^1 P(s,a)^2\,da = \zeta(2s)/2$, which is nonzero for $\sigma > 1$ since $\zeta(2s) \neq 0$ there; extension to all $s$ proceeds via the functional equation, but the argument requires $-s \notin \{-1,0\}\cup 2\mathbb{N}$ to avoid poles of $\Gamma(s)$ and zeros of $\cos(\pi s/2)$ [s:042]. The zero-location theorems (Theorems B and C) hold only in restricted ranges of $a$: $Z(s,a)$ has all real zeros at non-positive even integers only for $1/4 \le a \le 1/2$, and $Q(s,a)$ requires $a_0 < a \le 1/2$ where $a_0 = 0.1183751396\ldots$ [s:010][s:011]. Outside these ranges, additional real zeros appear, so the clean integer-evaluation and vanishing results do not extend to arbitrary $a$ for the zero-location claims [s:013].
