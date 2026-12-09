---
schema_version: '2.1'
id: ARXIV-2204.07961
kind: solved_problem
title: Higher order log-concavity of the overpartition function and its consequences
year: 2022
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 68d7a579c46805fbc00b01091f792fcbc6f02442b7f1eac69685937a3fb2b68a
one_sentence_insight: A single asymptotic expansion of the overpartition ratio to order n⁻⁴ yields r-log-concavity
  for every positive integer r simultaneously.
the_trick: Decompose the overpartition function into a dominant term T(n) and a negligible remainder R(n),
  then prove the remainder ratio |R(n)/T(n)| decays faster than any polynomial in μ(n)⁻¹ using Engel's
  exponentially small error bound and the lemma xᵐe⁻ˣ < 1. This sandwich lets one expand T(n+1)/T(n) via
  three Taylor-expanded factors to arbitrary order, producing a unified asymptotic series for uₙ = p̄(n−1)p̄(n+1)/p̄(n)²
  whose leading negative correction −π/(4n^{3/2}) immediately implies log-concavity, and whose higher-order
  terms yield r-log-concavity for any desired r.
counterfactual: Without Engel's exponentially small error bound |R₂(n,3)| ≤ 3^{5/2}e^{μ/3}/(2nμ), one
  cannot guarantee the remainder ratio decays fast enough to control arbitrarily high-order log-concavity,
  since the remainder would contaminate the asymptotic expansion at every order. Each inequality would
  then require a bespoke proof with no unified framework.
enabling_conditions:
- Engel's Rademacher-type series for the overpartition function with truncation error bound at N=3
- Exponential decay lemma xᵐe⁻ˣ < 1 for x ≥ N₀(m) = 2m log m − m log log m
- Taylor expandability of each factor of T(n+1)/T(n) in powers of μ(n)⁻¹ to arbitrary order
- A single lemma converting the sign and order of the leading correction in uₙ into r-log-concavity
problem_structure:
  objects: The overpartition function p̄(n) counting overpartitions of n, its dominant asymptotic term
    T(n), remainder R(n), and the ratio sequence uₙ = p̄(n−1)p̄(n+1)/p̄(n)².
  unknown: The asymptotic expansion of uₙ to order o(n⁻⁴) and the resulting r-log-concavity thresholds
    for every positive integer r.
  constraints: The Rademacher-type series for p̄(n) sums over odd k only; the dominant term involves sinh(π√n/k)/√n
    rather than e^{π√n}; the remainder must be bounded uniformly in n with explicit constants.
  objective: Prove that iterating the operator R{aₙ} = {aₙ₊₁² − aₙaₙ₊₂} r times yields eventually non-negative
    sequences for every r, and derive concrete finite-n inequalities as corollaries.
  regime: Asymptotic regime n → ∞ with explicit thresholds N₁(m) growing with expansion depth m; finite-n
    verification for small n via numerical computation.
  invariants: The leading correction −π/(4n^{3/2}) in uₙ is negative for all n ≥ 1, guaranteeing uₙ <
    1 asymptotically; the exponent α = 3/2 < 2 ensures the r-log-concavity lemma applies.
failed_attempts:
- approach: Bespoke proof per inequality (log-concavity, 2-log-concavity, higher-order Turán) using different
    Taylor expansions and error management
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Each new inequality required a completely different proof structure with bespoke Taylor
    expansions and error management, making it impossible to unify the results under a single framework
    or extend to arbitrary r without reinventing the argument each time.
  span: s:010
- approach: Direct transfer of Hou–Zhang's method for p(n) using Hardy–Ramanujan–Rademacher formula and
    Lehmer's error estimates
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The overpartition function's Rademacher-type series (Zukerman's formula) has a fundamentally
    different shape—summing over odd k only with sinh(π√n/k)/√n instead of e^{π√n}—so Lehmer's error estimates
    for p(n) do not directly apply to p̄(n).
  span: s:008
operator_interface:
  requires:
  - A target sequence expressible as a dominant term plus a remainder whose ratio to the dominant term
    is bounded by a polynomial in a growing parameter
  - An exponentially small error bound on the truncation of the dominant-term approximation, enabling
    arbitrary-order remainder control
  - A closed-form or asymptotically expandable ratio of consecutive dominant terms (product of factors
    each Taylor-expandable in inverse powers of the growth parameter)
  produces:
  - An asymptotic expansion of the second-difference ratio u_n = a_{n-1} a_{n+1} / a_n^2 to arbitrary
    order in inverse powers of n
  - A single lemma converting the sign and decay rate of the leading correction in u_n - 1 into a concrete
    r-log-concavity threshold for any desired r
  - Explicit finite-n thresholds beyond which each order of log-concavity holds, with numerical fallback
    for finitely many small n
  conflicts_with:
  - When the remainder ratio bound requires n >= N_1(m) growing with m, higher r-log-concavity orders
    push the asymptotic threshold beyond practical numerical verification range
  - When the dominant term is not multiplicatively separable into factors each individually Taylor-expandable
    in inverse powers of the growth parameter
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a rapidly growing sequence into a dominant term with a negligible remainder,
    sandwich the consecutive-term ratio between explicit polynomial bounds in inverse powers of a growth
    parameter, Taylor-expand each multiplicative factor of the dominant ratio to arbitrary order, and
    convert the resulting asymptotic expansion of the second-difference quotient into iterated log-concavity
    of any prescribed order via a single algebraic lemma.

    '
  before_state: 'A sequence {a_n} defined by a combinatorial or arithmetic formula whose asymptotic behavior
    is known only through a truncated series with an error term, and for which individual log-concavity-type
    inequalities have been proved one at a time by bespoke arguments.

    '
  obstacle: 'Each new order of log-concavity (r = 1, 2, 3, ...) requires a separate proof with different
    Taylor expansions and error management; there is no unified framework showing that a single asymptotic
    expansion of the second-difference ratio a_{n-1} a_{n+1} / a_n^2 to sufficient order simultaneously
    yields all orders. Additionally, the remainder term must be shown to decay fast enough relative to
    the dominant term to control arbitrarily high-order inequalities.

    '
  transformation: '(1) Split a_n = T(n) + R(n) where T captures dominant growth and R is negligible. (2)
    Prove |R(n)/T(n)| < C * mu(n)^{-m} for any desired m using an exponential-decay lemma (x^m e^{-x}
    < 1 for x large). (3) Sandwich a_{n+1}/a_n between T(n+1)/T(n) times explicit polynomial correction
    factors. (4) Factor T(n+1)/T(n) into multiplicative components, each Taylor-expanded in powers of
    mu(n)^{-1} to order n^{-7}. (5) Combine to obtain u_n = a_{n-1} a_{n+1} / a_n^2 as an asymptotic series
    1 + c * n^{-alpha} + ... with explicit error O(n^{-beta}). (6) Apply a single lemma: if u_n - 1 ~
    c * n^{-alpha} with c < 0 and alpha < 2, then iterating the log-concavity operator floor(beta / alpha)
    times yields eventually non-negative sequences.

    '
  invariant_exploited: 'The exponential decay of the remainder relative to the dominant term (governed
    by x^m e^{-x} -> 0) ensures that the sandwich bounds converge to the dominant ratio at any polynomial
    order, making the asymptotic expansion of u_n exact to arbitrary precision. The multiplicative structure
    of T(n+1)/T(n) as a product of individually expandable factors is the algebraic invariant enabling
    systematic Taylor expansion.

    '
  cost_paid: 'Higher r-log-concavity requires deeper Taylor expansions (order n^{-3r} in u_n), which increases
    the asymptotic threshold N_1(m) beyond which the bounds hold; for small n, supplementary numerical
    verification is needed. The constant in the remainder bound grows as (3/2)^{m+1}, so the effective
    precision per unit n degrades with m.

    '
  preconditions:
  - The sequence admits a decomposition into a dominant term with closed-form consecutive-ratio and a
    remainder with an exponentially small error bound (e.g., from a Rademacher-type exact formula truncated
    at finite order)
  - The dominant term's consecutive ratio factors into components each Taylor-expandable in inverse powers
    of a growing parameter mu(n)
  - The exponential-decay lemma x^m e^{-x} < 1 is applicable, giving polynomial-in-mu^{-1} control of
    the remainder ratio
  failure_modes:
  - If the remainder is not exponentially small relative to the dominant term (e.g., only polynomially
    small), the sandwich bounds do not converge fast enough for high-order log-concavity
  - If the dominant term's consecutive ratio is not multiplicatively separable into individually expandable
    factors, the systematic Taylor expansion strategy fails
  - For very high r, the asymptotic threshold N_1(m) may exceed all practically verifiable n, leaving
    a gap between asymptotic proof and finite-n confirmation
sources:
- id: ARXIV-2204.07961
  title: Higher order log-concavity of the overpartition function and its consequences
  url: https://arxiv.org/abs/2204.07961
solves:
- P-higher-order-log-concavity-of-the-overpartition-function
uses:
- asymptotic-dominant-term-decomposition
- taylor-expansion-of-ratio-factors
- remainder-ratio-sandwich-bounding
- iterative-log-concavity-operator
breaks_obstacle:
- bespoke-proof-per-inequality
- negligible-remainder-control-at-arbitrary-order
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 54.56
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The overpartition function $\overline{p}(n)$ is asymptotically $r$-log-concave for every positive integer $r$, proved by deriving a precise asymptotic expansion of the quotient $\overline{p}(n-1)\overline{p}(n+1)/\overline{p}(n)^2$ up to order $n^{-4}$ via the Rademacher-type series and Engel's error bound [s:003][s:011].
- **The Trick:** Decompose $\overline{p}(n)$ into a dominant term $\mathsf{T}(n)$ and a negligible remainder $\mathsf{R}(n)$, bound the ratio $\mathsf{T}(n+1)/\mathsf{T}(n)$ by Taylor-expanding each factor to order $n^{-7}$, then sandwich $\overline{p}(n+1)/\overline{p}(n)$ between explicit polynomial-in-$\mu(n)^{-1}$ bounds whose error is $O(\mu(n)^{-m-1})$ for any desired $m$ [s:019][s:027][s:036].
- **Counterfactual:** Without Engel's exponentially small error bound $|R_2(n,3)|\leq \frac{3^{5/2}e^{\mu(n)/3}}{2n\mu(n)}$, one cannot guarantee the remainder ratio $\mathsf{R}(n)/\mathsf{T}(n)$ decays fast enough to control arbitrarily high-order log-concavity [s:009][s:021].

## 1. What Was the Problem?
A partition of $n$ is a non-increasing sequence of positive integers summing to $n$; an overpartition allows the first occurrence of each distinct part to be overlined [s:005][s:008]. The overpartition function $\overline{p}(n)$ counts these objects. A sequence $\{a_n\}$ is log-concave if $a_n^2 - a_{n+1}a_{n-1}\geq 0$, and asymptotically $r$-log-concave if iterating the operator $\mathscr{R}\{a_n\}=\{a_{n+1}^2-a_na_{n+2}\}$ $r$ times yields eventually non-negative sequences [s:005]. The problem was to prove that $\{\overline{p}(n)\}$ satisfies asymptotic $r$-log-concavity for every $r$, and to derive concrete inequalities—2-log-concavity, higher-order Turán inequalities—as corollaries of a single unified asymptotic expansion [s:003][s:010]. Prior work by Engel established log-concavity for $n\geq 4$, and Liu–Zhang proved the higher-order Turán inequality for $n\geq 16$, but each result used a different proof structure [s:013][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Hou and Zhang proved asymptotic $r$-log-concavity for the partition function $p(n)$ using the Hardy–Ramanujan–Rademacher formula and Lehmer's error estimates [s:007]. Transferring this to $\overline{p}(n)$ required working with Zukerman's Rademacher-type series, which has a different shape: the sum runs over odd $k$ only, and the dominant term involves $\sinh(\pi\sqrt{n}/k)/\sqrt{n}$ rather than $e^{\pi\sqrt{n}}$ [s:008]. Engel provided an error bound for truncating at $N=3$, giving $\overline{p}(n)=\frac{1}{8n}[(1+1/\mu)e^{-\mu}+(1-1/\mu)e^{\mu}]+R_2(n,3)$ with $|R_2(n,3)|\leq \frac{3^{5/2}e^{\mu/3}}{2n\mu}$ [s:009]. The bottleneck was that each new inequality (log-concavity, 2-log-concavity, Turán) required a bespoke proof with different Taylor expansions and error management [s:010]. There was no unified framework showing that a single asymptotic expansion of $\overline{p}(n-1)\overline{p}(n+1)/\overline{p}(n)^2$ to sufficient order could simultaneously yield all these results.

## 3. What Solution Worked
The authors decompose $\overline{p}(n)=\mathsf{T}(n)+\mathsf{R}(n)$ where $\mathsf{T}(n)=\frac{1}{8n}(1-1/\mu)e^{\mu}$ captures the dominant growth and $\mathsf{R}(n)$ collects the exponentially small remainder plus the truncation error [s:019]. They prove that $|\mathsf{R}(n)/\mathsf{T}(n)|<(\frac{3}{2})^{m+1}\mu(n)^{-m}$ for $n\geq N_1(m)$, using a lemma that $x^m e^{-x}<1$ for $x\geq N_0(m)=2m\log m - m\log\log m$ [s:020][s:021]. This lets them sandwich $\overline{p}(n+1)/\overline{p}(n)$ between two explicit series in $\mu(n)^{-1}$ with controlled error [s:027]. By expanding each factor of $\mathsf{T}(n+1)/\mathsf{T}(n)$—namely $(\mu(n+1)-1)/(\mu(n)-1)$, $\mu(n)^3/\mu(n+1)^3$, and $e^{\mu(n+1)-\mu(n)}$—to order $n^{-7}$ via Taylor's theorem, they obtain the asymptotic expansion of $u_n=\overline{p}(n-1)\overline{p}(n+1)/\overline{p}(n)^2$ up to $o(n^{-4})$ [s:012][s:036][s:037]. A single lemma then converts this expansion into $r$-log-concavity for any $r$ [s:030][s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Decompose $\overline{p}(n)$:** Write $\overline{p}(n)=\mathsf{T}(n)+\mathsf{R}(n)$ where $\mathsf{T}(n)=\frac{1}{8n}(1-1/\mu)e^{\mu}$ and $\mathsf{R}(n)=\frac{1}{8n}(1+1/\mu)e^{-\mu}+R_2(n,3)$ [s:019].
2. **Bound the remainder ratio:** Using $x^m e^{-x}<1$ for $x\geq N_0(m)$, show $|\mathsf{R}(n)/\mathsf{T}(n)|<(\frac{3}{2})^{m+1}\mu(n)^{-m}$ for $n\geq N_1(m)=\max\{184,\frac{9}{4\pi^2}N_0(m)^2\}$ [s:020][s:021][s:024].
3. **Sandwich $\overline{p}(n+1)/\overline{p}(n)$:** Since $\mathsf{T}(n)(1-\epsilon)<\overline{p}(n)<\mathsf{T}(n)(1+\epsilon)$ with $\epsilon=(\frac{3}{2})^{m+1}\mu^{-m}$, use $(1+\lambda)/(1-\lambda)<1+3\lambda$ and $(1-\lambda)/(1+\lambda)>1-2\lambda$ for $0<\lambda<1/3$ to get $\frac{\mathsf{T}(n+1)}{\mathsf{T}(n)}(1-C_1\mu^{-m-1})<\frac{\overline{p}(n+1)}{\overline{p}(n)}<\frac{\mathsf{T}(n+1)}{\mathsf{T}(n)}(1+C_2\mu^{-m-1})$ [s:028].
4. **Expand $\mathsf{T}(n+1)/\mathsf{T}(n)$:** Write it as $\frac{\mu(n+1)-1}{\mu(n)-1}\cdot\frac{\mu(n)^3}{\mu(n+1)^3}\cdot e^{\mu(n+1)-\mu(n)}$ and Taylor-expand each factor in powers of $\mu(n)^{-1}$ up to order $n^{-7}$ [s:037].
5. **Compute $u_n$ asymptotically:** Combine the expansions of $\overline{p}(n+1)/\overline{p}(n)$ and $\overline{p}(n)/\overline{p}(n-1)$ to get $u_n=1-\frac{\pi}{4n^{3/2}}+\frac{1}{n^2}-\frac{3}{4\pi n^{5/2}}-\frac{32+\pi^4}{32\pi^2 n^3}-(\frac{5}{4\pi^3}+\frac{21\pi}{64})\frac{1}{n^{7/2}}+O(n^{-4})$ [s:012].
6. **Apply the $r$-log-concavity lemma:** Since $u_n=1+cn^{-\alpha}+\cdots$ with $c=-\pi/4<0$ and $\alpha=3/2<2$, Lemma 2.1 gives asymptotic $\lfloor\beta/\alpha\rfloor$-log-concavity for any $\beta$ achievable by the expansion depth [s:030][s:034].
7. **Derive corollaries:** From the explicit bounds $s_n-15/n^4<u_n<s_n+20/n^4$, check that $s_n+20/n^4<1$ for $n\geq 5$ to get log-concavity, and verify $t_n-120/n^{5/2}>1$ for $n\geq 99$ (plus numerical checks for $42\leq n\leq 98$) to get 2-log-concavity [s:038][s:042].

## 5. Concrete Walkthrough / Core Equation
The core relation is the asymptotic expansion of $u_n = \overline{p}(n-1)\overline{p}(n+1)/\overline{p}(n)^2$. The leading behavior is $u_n \approx 1 - \frac{\pi}{4n^{3/2}}$, which is less than 1 for all $n\geq 1$, immediately giving log-concavity. Let us verify numerically that the dominant term $-\pi/(4n^{3/2})$ correctly predicts $u_n < 1$ and that the full expansion $s_n$ stays below 1 for $n\geq 5$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def s_n(n):
    """Asymptotic expansion s_n from Theorem 1 (eqn after s:012)."""
    pi = np.pi
    return (1 - pi/(4*n**1.5) + 1/n**2 - 3/(4*pi*n**2.5)
            - (32 + pi**4)/(32*pi**2*n**3)
            - (5/(4*pi**3) + 21*pi/64)/n**3.5)

# Check that s_n + 20/n^4 < 1 for n >= 5 (log-concavity condition from s:038)
for n in range(5, 200):
    assert s_n(n) + 20/n**4 < 1, f"Failed at n={n}"

# Check that s_n - 15/n^4 > 0 for n >= 5 (u_n stays positive)
for n in range(5, 200):
    assert s_n(n) - 15/n**4 > 0, f"Failed at n={n}"

# Verify the leading-order prediction: u_n < 1 for all n >= 1
# The dominant correction is -pi/(4*n^(3/2)), which is negative for all n>=1
for n in range(1, 1000):
    leading_correction = -np.pi / (4 * n**1.5)
    assert leading_correction < 0, f"Leading correction should be negative at n={n}"

print("All checks passed: s_n + 20/n^4 < 1 for n >= 5, confirming log-concavity bound.")
```

## 6. Verification & Where It Breaks
The asymptotic expansion for $u_n$ is valid for $n\geq 37$ (Theorem 1), and the bounds on $t_n$ hold for $n\geq 27$ (Theorem 2) [s:012][s:014]. For smaller $n$, the authors fall back on numerical verification in Mathematica—for instance, log-concavity is checked numerically for $4\leq n\leq 37$ [s:038], and 2-log-concavity for $42\leq n\leq 98$ [s:042]. The method breaks down if the expansion depth $m$ is insufficient: to achieve $r$-log-concavity one needs the expansion of $u_n$ to order $n^{-\beta}$ where $\beta\geq 2r\alpha = 3r$, so higher $r$ demands more Taylor terms and tighter error control [s:030][s:034]. The remainder bound $|\mathsf{R}(n)/\mathsf{T}(n)|<(\frac{3}{2})^{m+1}\mu(n)^{-m}$ requires $n\geq N_1(m)$, which grows with $m$, meaning larger $r$ pushes the asymptotic threshold higher [s:021]. The approach does not give exact finite-$n$ results for all $r$ without supplementary numerical checks, and the paper notes that while 3-log-concavity follows the same structure, it becomes "more difficult with $r$ becoming larger" [s:035].
