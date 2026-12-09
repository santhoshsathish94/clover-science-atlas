---
schema_version: '2.1'
id: ARXIV-2210.08208
kind: solved_problem
title: A new type of degenerate poly-Euler polynomials
year: 2022
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: fe14776e2fb53a4597a502be7b1c060563b625751a692bfdaa98e44b53d1b1cb
one_sentence_insight: Inserting the polylogarithm Li_k(1−e^{−2t}) into the Euler generating
  function and expanding via Stirling numbers of the second kind yields explicit triple-sum
  formulas for a new family of poly-Euler polynomials.
the_trick: The authors decompose Li_k(1−e^{−2t}) into a double series by expanding
  (1−e^{−2t})^m via Stirling numbers of the second kind, converting a transcendental
  composition into a tractable power series in t. This double series is then factored
  so that one factor is the classical Euler-polynomial generating function and the
  other is a purely combinatorial series, allowing Cauchy product extraction of explicit
  coefficient formulas.
counterfactual: Without the Stirling-number bridge, the composition Li_k(1−e^{−2t})
  remains an opaque transcendental function of t whose power-series coefficients cannot
  be extracted by any known method. The generating function stays unexpanded, leaving
  the poly-Euler polynomials defined but computationally inaccessible.
enabling_conditions:
- Li_1(1−e^{−2t}) = 2t exactly, so the k=1 case collapses to the classical Euler generating
  function, providing a clean base-case anchor.
- Stirling numbers of the second kind S_2(n,m) provide a finite combinatorial expansion
  of (e^{−2t}−1)^m, converting the transcendental composition into a double power
  series.
- The Euler denominator 1/(e^t+1) already appears in the classical Euler-polynomial
  generating function, so factoring it out isolates a known series.
problem_structure:
  objects: Formal power series in t with polynomial coefficients in x; polylogarithm
    functions Li_k; Stirling numbers of the second kind S_2(n,m); classical Euler
    and Bernoulli polynomials and numbers; binomial coefficients.
  unknown: Explicit closed-form coefficient formulas for E_n^{(k)}(x) expressed as
    finite sums over Stirling numbers, binomial coefficients, and classical Euler
    or Bernoulli numbers.
  constraints: The generating function must reduce to classical Euler polynomials
    at k=1; all identities must hold as formal power-series equalities; the polylogarithm
    argument 1−e^{−2t} must remain within its convergence domain for formal manipulation.
  objective: Derive explicit triple-sum formulas for E_n^{(k)}(x), prove structural
    identities (derivative rule, binomial expansion, recurrence to poly-Bernoulli
    polynomials), and verify consistency at k=1.
  regime: Formal power-series regime in a single variable t with integer index n and
    integer parameter k ≥ 1; no asymptotic or large-n regime is analyzed.
  invariants: The k=1 specialization to classical Euler polynomials E_n(x); the derivative
    identity d/dx E_n^{(k)}(x) = n E_{n−1}^{(k)}(x); the binomial expansion E_n^{(k)}(x)
    = Σ_l C(n,l) E_{n−l}^{(k)} x^l.
failed_attempts:
- approach: Poly-Bernoulli construction via Li_k(1−e^{−t})/(e^t−1)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This construction uses the standard exponential kernel e^t and the
    argument 1−e^{−t}, which is structurally incompatible with the Euler-type denominator
    1/(t(e^t+1)) and the argument 1−e^{−2t}; the resulting generating function cannot
    be factored into a known polynomial family plus a combinatorial remainder.
  span: s:018
- approach: Type-2 degenerate poly-Euler polynomials via modified polyexponential
    Ei_k(log(1+2t))/(t(e_λ(t)+1))
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This approach substitutes the degenerate exponential e_λ(t) and a
    different poly-function (polyexponential rather than polylogarithm), producing
    a generating function whose series expansion does not connect to the classical
    Euler-polynomial generating function through a clean Stirling-number factorization.
  span: s:021
operator_interface:
  requires:
  - A generating function expressible as a product of a known-series factor and a
    transcendental-composite factor
  - The transcendental factor admits a power-series expansion via a known combinatorial
    basis (e.g., Stirling numbers)
  - A parameter specialization exists that recovers a classical base case (sanity
    anchor)
  produces:
  - Explicit multi-sum closed-form formulas for polynomial coefficients in terms of
    known combinatorial quantities
  - Structural identities (derivative rules, recurrences, binomial expansions) derivable
    from the generating-function factorization
  conflicts_with:
  - Generating functions whose transcendental factor lacks a tractable power-series
    decomposition in the formal variable
  - Cases where the combinatorial basis expansion diverges or has uncontrolled growth
    at the evaluation boundary
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'A composite generating function is re-expressed as a product of
    a known-series factor and a combinatorial-basis-expanded factor, enabling closed-form
    coefficient extraction via convolution.

    '
  before_state: 'A generating function whose transcendental factor is a composition
    of a special function with an exponential argument, yielding an opaque power series
    resistant to direct coefficient extraction.

    '
  obstacle: 'The transcendental factor cannot be expanded term-by-term in the formal
    variable because it is a composition of a transcendental function with an exponential,
    so no known series identity applies directly to read off coefficients.

    '
  transformation: 'Expand the transcendental factor into a double series using a combinatorial
    basis (Stirling numbers of the second kind), then factor the full generating function
    into a product of a recognized generating function and a purely combinatorial
    series; extract coefficients via Cauchy product convolution.

    '
  invariant_exploited: 'The algebraic identity expressing powers of (e^t − 1) as a
    Stirling-number-weighted power series in t, which converts a transcendental composition
    into a tractable double sum; additionally, the specialization at a boundary parameter
    value collapses the transcendental factor to a linear term, recovering a classical
    base case.

    '
  cost_paid: 'The resulting explicit formulas are multi-fold sums (triple sums over
    binomial coefficients, Stirling numbers, and known polynomial values), so computational
    complexity grows factorially with the polynomial degree; no convergence analysis
    is provided at the boundary of the polylogarithm series.

    '
  preconditions:
  - The transcendental factor must admit a power-series expansion in the formal variable
    via a known combinatorial basis
  - A second factor in the generating function must match a recognized generating
    function with known coefficients
  - A parameter specialization must exist that recovers a classical (non-deformed)
    base case for verification
  failure_modes:
  - If the transcendental factor has no tractable power-series decomposition in the
    formal variable, the factorization step fails and coefficients remain inaccessible
  - If the combinatorial basis expansion has uncontrolled growth or divergence at
    the evaluation boundary, the resulting formulas are formally valid but computationally
    intractable
  - If no parameter specialization recovers a classical base case, the sanity-check
    anchor is lost and errors in the expansion go undetected
sources:
- id: ARXIV-2210.08208
  title: A new type of degenerate poly-Euler polynomials
  url: https://arxiv.org/abs/2210.08208
solves:
- P-a-new-type-of-degenerate-poly-euler-polynomials
uses:
- generating-function-coefficient-extraction
- stirling-number-power-expansion
- cauchy-product-convolution
breaks_obstacle:
- transcendental-composition-in-generating-function
- coefficient-extraction-from-composite-series
depends_on: []
combines_with:
- ARXIV-2210.15966
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 55.75
  clarity_editor:
    role: eng-08
    exec_on: eng-11
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The authors define a new family of poly-Euler polynomials $E_n^{(k)}(x)$ by inserting the polylogarithm $\mathrm{Li}_k(1-e^{-2t})$ into the generating function denominator $\frac{1}{t(e^t+1)}$, recovering classical Euler polynomials at $k=1$ and yielding explicit triple-sum formulas via Stirling numbers of the second kind [s:024][s:027].
- **The Trick:** Decompose $\mathrm{Li}_k(1-e^{-2t})$ into a double series using the Stirling-number expansion $(e^{-2t}-1)^m = m!\sum_{n\ge m} S_2(n,m)(-2)^n t^n/n!$, then factor the generating function as a product of the Euler-polynomial series and a purely combinatorial series, enabling Cauchy product extraction [s:026][s:031].
- **Counterfactual:** Without the Stirling-number bridge, the composition $\mathrm{Li}_k(1-e^{-2t})$ cannot be expanded into a tractable power series in $t$, leaving the generating function opaque and resistant to coefficient extraction [s:026].

## 1. What Was the Problem?
Many mathematicians had been studying degenerate versions of special polynomials and numbers for their combinatorial and arithmetic significance [s:003][s:004]. Carlitz introduced degenerate Bernoulli and Euler polynomials, and Kim-Kim later introduced degenerate polylogarithm functions and degenerate poly-Bernoulli polynomials [s:005][s:011][s:013]. However, no one had constructed a **new type of poly-Euler polynomials** using the polylogarithm function in the generating function with the specific structure $\frac{\mathrm{Li}_k(1-e^{-2t})}{t(e^t+1)}e^{xt}$ [s:024]. The goal was to define these polynomials, derive explicit computational formulas, and establish combinatorial identities relating them to Stirling numbers, ordinary Euler polynomials, Bernoulli polynomials, and poly-Bernoulli polynomials [s:003][s:022].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work had established poly-Bernoulli numbers via $\frac{\mathrm{Li}_k(1-e^{-t})}{e^t-1}$ [s:018] and type-2 degenerate poly-Euler polynomials via a modified polyexponential function $\frac{\mathrm{Ei}_k(\log(1+2t))}{t(e_\lambda(t)+1)}$ [s:021]. These constructions used different kernel functions—either the standard exponential $e^t$ or the degenerate exponential $e_\lambda(t)$—and different poly-function inputs [s:018][s:021]. The bottleneck was that combining the polylogarithm $\mathrm{Li}_k$ with the Euler-type denominator $\frac{1}{t(e^t+1)}$ and the argument $1-e^{-2t}$ produced a generating function whose coefficients could not be extracted by simply reading off known series, because $\mathrm{Li}_k(1-e^{-2t})$ is a composition of a transcendental function with an exponential, requiring a non-trivial series expansion [s:024][s:026].

## 3. What Solution Worked
The authors defined the new poly-Euler polynomials by the generating function $\frac{\mathrm{Li}_k(1-e^{-2t})}{t(e^t+1)}e^{xt} = \sum_{n=0}^\infty E_n^{(k)}(x)\frac{t^n}{n!}$ [s:024]. The key solution step was Lemma 1, which expands $\mathrm{Li}_k(1-e^{-2t})$ as a double series involving Stirling numbers of the second kind $S_2(n,m)$ [s:025][s:026]. This expansion is then substituted into the generating function and factored so that one factor is the Euler-polynomial generating function $\frac{2}{e^t+1}e^{xt}$ and the other is a purely combinatorial series in $t$ [s:031]. The Cauchy product of these two series yields explicit formulas for $E_n^{(k)}(x)$ as triple sums over binomial coefficients, Stirling numbers, and either Euler or Bernoulli numbers [s:027][s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the generating function.** Set $\frac{\mathrm{Li}_k(1-e^{-2t})}{t(e^t+1)}e^{xt} = \sum_{n\ge 0} E_n^{(k)}(x)\frac{t^n}{n!}$. At $k=1$, $\mathrm{Li}_1(1-e^{-2t}) = 2t$, recovering classical Euler polynomials $E_n(x)$ [s:024].
2. **Expand $\mathrm{Li}_k(1-e^{-2t})$ via Stirling numbers.** Write $\mathrm{Li}_k(1-e^{-2t}) = \sum_{m\ge 1}\frac{1}{m^k}(1-e^{-2t})^m$, then use $(e^{-2t}-1)^m = m!\sum_{n\ge m}S_2(n,m)(-2)^n t^n/n!$ to get a double series in $t$ with coefficients involving $S_2(n,m)$ [s:026].
3. **Factor the generating function.** Separate $\frac{e^{xt}}{t(e^t+1)}$ into $\frac{2}{e^t+1}e^{xt}\cdot\frac{1}{2t}$ and absorb the $1/(m+1)$ factors from the Stirling expansion, producing a product of the Euler-polynomial series and a combinatorial series [s:031].
4. **Extract coefficients via Cauchy product.** Multiply the two series and compare coefficients of $t^n/n!$ to obtain $E_n^{(k)}(x) = \sum_{m=0}^n\sum_{l=1}^{m+1}\binom{n}{m}\frac{2^m(-1)^{m+1+l}l!}{l^k(m+1)}S_2(m+1,l)E_{n-m}(x)$ [s:030].
5. **Derive a Bernoulli-based formula.** Alternatively, rewrite $\frac{1}{t(e^{2t}-1)}(e^t-1)$ using Bernoulli polynomials $B_s(x/2)$ to obtain a triple-sum formula involving $B_{n-l}(x/2)$ [s:027][s:028].
6. **Establish structural identities.** Prove the derivative rule $\frac{d}{dx}E_n^{(k)}(x) = nE_{n-1}^{(k)}(x)$, the binomial expansion $E_n^{(k)}(x) = \sum_l \binom{n}{l}E_{n-l}^{(k)}x^l$, and a recurrence linking $E_n^{(k)}$ to poly-Bernoulli polynomials $\beta_n^{(k)}$ [s:035][s:033][s:039].

## 5. Concrete Walkthrough / Core Equation

Let us verify the core identity for $n=2$, $k=1$, recovering the classical Euler polynomial $E_2(x) = x^2 - x$. [d:toy_check]

For $k=1$, the formula from Theorem 2 [s:030] gives:
$$E_2^{(1)}(x) = \sum_{m=0}^{2}\sum_{l=1}^{m+1}\binom{2}{m}\frac{2^m(-1)^{m+1+l}l!}{1^k(m+1)}S_2(m+1,l)E_{2-m}(x).$$

We compute term by term using $S_2(n,l)$ values and $E_0(x)=1$, $E_1(x)=x-\frac{1}{2}$, $E_2(x)=x^2-x$ [s:006]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np
from sympy import symbols, S, factorial, Rational, simplify

x = symbols('x')

# Stirling numbers of the second kind S2(n, l)
def S2(n, l):
    if l == 0 and n == 0:
        return 1
    if l == 0 or l > n:
        return 0
    return S2(n-1, l-1) + l * S2(n-1, l)

# Classical Euler polynomials E_n(x)
def Euler_poly(n, x):
    if n == 0:
        return S(1)
    if n == 1:
        return x - S(1)/2
    if n == 2:
        return x**2 - x
    raise ValueError("n too large for this check")

# Compute E_2^{(1)}(x) using the formula from Theorem 2 (k=1, n=2)
k = 1
n = 2
result = S(0)
for m in range(n + 1):
    for l in range(1, m + 2):
        coeff = (
            S(factorial(n) // (factorial(m) * factorial(n - m)))  # C(n,m)
            * S(2)**m
            * S((-1))**(m + 1 + l)
            * S(factorial(l))
            / (S(l)**k * S(m + 1))
            * S(S2(m + 1, l))
        )
        result += coeff * Euler_poly(n - m, x)

result = simplify(result)
expected = x**2 - x  # E_2(x)
assert simplify(result - expected) == 0, f"Got {result}, expected {expected}"
print(f"E_2^(1)(x) = {result} ✓ matches E_2(x) = x^2 - x")
```

The computation confirms that at $k=1$ the new poly-Euler polynomials reduce exactly to the classical Euler polynomials, consistent with the observation that $\mathrm{Li}_1(1-e^{-2t})=2t$ [s:024]. [d:toy_check]

## 6. Verification & Where It Breaks
The paper verifies its main formulas by comparing coefficients on both sides of generating-function identities, a standard and rigorous technique [s:028][s:031][s:034]. The $k=1$ reduction to classical Euler polynomials provides a critical sanity check [s:024]. The derivative identity $\frac{d}{dx}E_n^{(k)}(x)=nE_{n-1}^{(k)}(x)$ is proved directly from the binomial expansion formula [s:035][s:036]. The recurrence linking $E_n^{(k)}$ to poly-Bernoulli polynomials $\beta_n^{(k)}$ is verified by an algebraic manipulation of generating functions [s:039][s:040][s:041]. However, the paper's formulas are stated for $k\in\mathbb{Z}$ without explicit convergence analysis of the polylogarithm series at the boundary $|1-e^{-2t}|=1$, and the degenerate poly-Euler section (Section 3) is announced but its full identities are not detailed in the provided spans [s:042]. The reliance on Stirling numbers of the second kind means computational complexity grows factorially with $n$, limiting practical evaluation to small indices without additional recurrences.
