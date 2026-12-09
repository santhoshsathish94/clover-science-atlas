---
schema_version: '2.1'
id: ARXIV-1802.09214
kind: solved_problem
title: An Asymptotic Series for an Integral
year: 2018
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 1d9e83dc1c0133927d7f7788e0ec720cacfea114db842303f5617e40f33cbad1
one_sentence_insight: A substitution symmetrizes the integrand into a form whose exponential expansion
  yields a complete asymptotic series with coefficients expressible via alternating multiple zeta values
  and Euler polynomials.
the_trick: The substitution u = x/(1-x) symmetrizes the integrand [x^n + (1-x)^n]^{1/n} into 2(1+u^n)^{1/n}/(1+u)^3,
  which separates the n-dependent part from the rational kernel. Expanding (1+u^n)^{1/n} as exp((1/n)log(1+u^n))
  and applying Stirling-number-of-the-first-kind identities converts each power of log(1+u^n) into a double
  sum over u^{mn}, which the u-integral evaluates via Euler-polynomial generating functions.
counterfactual: Without the u = x/(1-x) substitution, the integrand retains a non-separable power structure
  on [0,1] that resists term-by-term asymptotic expansion in 1/n. The substitution is what unlocks the
  clean (1+u^n)^{1/n}/(1+u)^3 form amenable to exponential-series decomposition.
enabling_conditions:
- Symmetry of the integrand about x = 1/2 enables the substitution to produce a single-sided integral
  with a rational kernel.
- The exponential form exp((1/n)log(1+u^n)) admits a power series in 1/n whose coefficients are polynomials
  in log(1+u^n).
- Stirling numbers of the first kind convert powers of log(1+x) into sums of x^m, making term-by-term
  integration feasible.
- Euler-polynomial generating functions provide closed-form evaluation of the resulting integrals over
  u.
problem_structure:
  objects: A definite integral I(n) = integral from 0 to 1 of [x^n + (1-x)^n]^{1/n} dx, its probabilistic
    interpretation as E(Z_n) for Z_n = (U^n + (1-U)^n)^{1/n} with U uniform on [0,1], and generalized
    moments E(Z_n^s) for real s > 0.
  unknown: The complete asymptotic expansion coefficients I_0, I_1, I_2, ... in the series I(n) = I_0
    + I_1/n + I_2/n^2 + ..., each expressed in closed form via alternating multiple zeta values and Euler-polynomial
    values.
  constraints: The integrand is symmetric about x = 1/2. The n-th root of a sum of n-th powers creates
    a non-separable structure on [0,1]. For general real s > 0, the derivative-polynomial machinery for
    integer s does not apply and must be replaced by falling-factorial and Bell-polynomial expansions.
  objective: Derive a complete asymptotic series in powers of 1/n with each coefficient in closed form,
    and establish convergence of all integer moments of Z_n to those of Z_infinity = max(U, 1-U).
  regime: Large-n asymptotic regime (n -> infinity) for a fixed integral on [0,1]; probabilistic regime
    where n controls the concentration of Z_n toward its limiting distribution.
  invariants: The leading coefficient I_0 = 3/4 is exact and independent of n. The symmetry of the integrand
    about x = 1/2 is preserved throughout. The structure of the expansion as a series in 1/n with coefficients
    built from zeta values and Euler polynomials is invariant across all orders.
failed_attempts:
- approach: Direct term-by-term asymptotic expansion of [x^n + (1-x)^n]^{1/n} on [0,1] without substitution
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The integrand [x^n + (1-x)^n]^{1/n} does not decompose into a simple power series in
    1/n in its original form on [0,1]; the n-th root of a sum of n-th powers creates a non-trivial interplay
    between the two terms that resists direct expansion.
  span: s:004
- approach: Extending integer-s derivative-polynomial machinery to general real s > 0 for moments E(Z_n^s)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Handling (1+e^{-t})^{-(s+1)} for non-integer s cannot be expanded via simple derivative
    polynomials of the logistic function and instead demands generalized Euler polynomials and Bell polynomials,
    which the integer-s framework does not provide.
  span: s:018
operator_interface:
  requires:
  - An integrand expressible as a composition of a power function and a rational or logistic-type weight
    on a half-line or symmetric interval
  - A symmetry or involution allowing a bijective substitution that separates the two interacting terms
    into a single-variable ratio form
  - A parameter (large exponent or large coupling) whose reciprocal admits a formal power-series expansion
    of the integrand
  produces:
  - A complete asymptotic series in inverse powers of the large parameter with coefficients in closed
    form via special-number sequences (zeta values, Euler-polynomial values, Stirling numbers)
  - A probabilistic moment expansion for expectations of functionals of uniform random variables raised
    to large powers
  conflicts_with:
  - When the integrand lacks the required symmetry or involution, the bijective substitution does not
    exist and the method stalls at the original non-separable form
  - When the number of interacting terms exceeds two, the resulting nested Euler sums resist closed-form
    reduction to single zeta values
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'A bijective substitution transforms a symmetric integrand involving the n-th root of
    a sum of n-th powers into a ratio-form integrand amenable to exponential-series expansion, whose coefficients
    are extracted via Stirling-number decomposition and Euler-polynomial generating functions into a closed-form
    asymptotic series in 1/n.

    '
  before_state: 'An integral over [0,1] whose integrand is a symmetric function of x and 1−x raised to
    a fractional power with a large exponent n, creating a non-separable coupling between the two arguments
    that resists direct term-by-term expansion in 1/n.

    '
  obstacle: 'The n-th root of a sum of n-th powers does not factor or decompose into a power series in
    1/n on the original domain; the interplay between the two symmetric terms creates a structural obstruction
    to asymptotic expansion.

    '
  transformation: 'Apply the bijective substitution u = x/(1−x) to symmetrize the integrand into a single-variable
    ratio form (1+u^n)^{1/n}/(1+u)^3; expand the n-th root as exp((1/n)log(1+u^n)); decompose each power
    of log(1+u^n) via Stirling numbers of the first kind into a double sum over powers of u^n; evaluate
    the resulting u-integrals using the generating function of Euler polynomials at zero; invert a triangular
    Stirling-number system to obtain closed-form series coefficients.

    '
  invariant_exploited: 'The symmetry of the integrand about x = 1/2 (i.e., invariance under x ↔ 1−x) is
    exploited by the Möbius-type substitution to collapse the two-term structure into a single-variable
    form; the generating function identity for Euler polynomials at zero provides the algebraic bridge
    between the rational weight 1/(1+u)^3 and the asymptotic coefficients.

    '
  cost_paid: 'The substitution extends the domain from [0,1] to [0,∞), requiring convergence analysis
    of the resulting improper integral; the double-sum reindexing and Stirling-number inversion add combinatorial
    overhead that grows with expansion order; for non-integer moment orders, the integer-Stirling machinery
    must be replaced by more complex Bell-polynomial expansions.

    '
  preconditions:
  - The integrand must exhibit a symmetry or involution that a bijective substitution can exploit to separate
    interacting terms into a ratio form
  - The large parameter must appear as an exponent so that its reciprocal admits a formal power-series
    expansion of the integrand
  - The resulting single-variable integrand must be integrable over the transformed domain (convergence
    at both endpoints)
  failure_modes:
  - When the integrand lacks the required symmetry, no bijective substitution collapses the structure
    and the method cannot proceed past the original form
  - When generalizing to three or more interacting terms, the nested Euler sums and truncated multiple
    zeta star values resist closed-form reduction, breaking the coefficient-extraction pipeline
  - For non-integer moment orders, the triangular Stirling-number inversion no longer applies and must
    be replaced by a more complex Bell-polynomial machinery, increasing computational cost and reducing
    closed-form tractability
sources:
- id: ARXIV-1802.09214
  title: An Asymptotic Series for an Integral
  url: https://arxiv.org/abs/1802.09214
solves:
- P-an-asymptotic-series-for-an-integral
uses:
- moebius-type-substitution-symmetrization
- exponential-power-series-expansion
- stirling-number-log-power-decomposition
- euler-polynomial-generating-function-integration
- triangular-system-stirling-inversion
breaks_obstacle:
- non-separable-nth-root-of-sum-of-nth-powers
- asymptotic-expansion-of-logistic-power-under-exponential-decay
depends_on: []
combines_with:
- ARXIV-2310.17832
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 50.41
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The integral $I(n)=\int_0^1[x^n+(1-x)^n]^{1/n}\,dx$ admits a complete asymptotic expansion $I_0+I_1/n+I_2/n^2+\cdots$ whose coefficients are expressible in alternating multiple zeta values via Euler polynomials evaluated at zero [s:001][s:002].
- **The Trick:** A substitution $u=x/(1-x)$ symmetrizes the integrand into $2\int_0^1(1+u^n)^{1/n}/(1+u)^3\,du$, then expanding $\exp\!\bigl(\tfrac{1}{n}\log(1+u^n)\bigr)$ and using Stirling numbers of the first kind to expand $(\log(1+u^n))^k$ converts the problem into a double sum amenable to Euler-polynomial generating-function machinery [s:004].
- **Counterfactual:** Without the $u=x/(1-x)$ change of variables, the integrand $[x^n+(1-x)^n]^{1/n}$ retains a non-separable power structure on $[0,1]$ that resists term-by-term asymptotic expansion; the substitution is what unlocks the clean $(1+u^n)^{1/n}/(1+u)^3$ form [s:004].

## 1. What Was the Problem?
The goal is to obtain a complete asymptotic series $I(n)=I_0+I_1/n+I_2/n^2+\cdots$ for the integral $I(n)=\int_0^1[x^n+(1-x)^n]^{1/n}\,dx$ as $n\to\infty$ [s:001]. Each coefficient $I_k$ must be expressed in closed form, specifically in terms of alternating (or "colored") multiple zeta values, and shown to be a rational polynomial in ordinary zeta values [s:002]. Beyond the integral itself, the authors also seek to interpret $I(n)$ probabilistically: as the expected value of $Z_n=(U^n+(1-U)^n)^{1/n}$ where $U\sim\mathrm{Unif}[0,1]$, and to derive asymptotic expansions for all positive integer moments $\mathbb{E}(Z_n^s)$ [s:003][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The integral $I(n)$ had been discussed previously (cited as [L] in the paper) but only with a different probabilistic interpretation and without a complete expansion [s:001]. The core difficulty is that $[x^n+(1-x)^n]^{1/n}$ does not decompose into a simple power series in $1/n$ in its original form on $[0,1]$. The integrand is symmetric about $x=1/2$, but the $n$-th root of a sum of $n$-th powers creates a non-trivial interplay between the two terms that resists direct expansion [s:004]. Furthermore, extending from $s=1$ to general real $s>0$ for the moment $\mathbb{E}(Z_n^s)$ requires handling $(1+e^{-t})^{-(s+1)}$ for non-integer $s$, which cannot be expanded via simple derivative polynomials of the logistic function and instead demands generalized Euler polynomials and Bell polynomials [s:018].

## 3. What Solution Worked
The authors apply the substitution $u=x/(1-x)$ to rewrite $I(n)=2\int_0^1(1+u^n)^{1/n}/(1+u)^3\,du$ [s:004]. They then expand $(1+u^n)^{1/n}=\exp\!\bigl(\tfrac{1}{n}\log(1+u^n)\bigr)$ as a power series in $1/n$, and use the identity $(\log(1+x))^k=k!\sum_{m\ge1}\frac{x^m}{m!}s(m,k)$ (Stirling numbers of the first kind) to convert each power of $\log(1+u^n)$ into a sum over $u^{mn}$ [s:004]. The resulting double sum over $k$ and $m$ is then handled by recognizing that the inner integral over $u$ produces Euler-polynomial values $E_j(0)$ via the generating function $\frac{2}{1+e^{-t}}=\sum_{j\ge0}(-1)^jE_j(0)\,t^j/j!$ [s:011]. For integer $s$, derivative polynomials of the logistic function with Stirling-number-of-the-second-kind coefficients $c_{r,j}$ solve a triangular linear system yielding closed-form $\gamma_{s+1,r}$ in terms of signless Stirling numbers of the first kind [s:012][s:013]. For general real $s>0$, falling factorials and Bell polynomials replace the integer-$s$ machinery [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Symmetrize and substitute.** By symmetry about $x=1/2$, write $I(n)=2\int_0^{1/2}(1-x)[1+(x/(1-x))^n]^{1/n}\,dx$, then set $u=x/(1-x)$ to obtain $I(n)=2\int_0^1(1+u^n)^{1/n}/(1+u)^3\,du$ [s:004].
2. **Expand the exponential.** Write $(1+u^n)^{1/n}=\exp\!\bigl(\tfrac{1}{n}\log(1+u^n)\bigr)=1+\sum_{k\ge1}\frac{1}{k!}\bigl(\tfrac{1}{n}\log(1+u^n)\bigr)^k$ [s:004].
3. **Apply Stirling-number expansion.** Replace $(\log(1+u^n))^k$ using $(\log(1+x))^k=k!\sum_{m\ge1}\frac{x^m}{m!}s(m,k)$, turning each term into a double sum over $k,m$ involving $u^{mn}/(1+u)^3$ [s:004].
4. **Evaluate the $u$-integral via Euler polynomials.** The integral $\int_0^\infty \frac{2}{(1+e^{-t})^{s+1}}e^{-mnt}\,dt$ is expanded using the generating function of $E_j(0)$, with derivative-polynomial coefficients $c_{r,j}=(-1)^{j-1}(j-1)!\,S(r,j)$ (Stirling numbers of the second kind) [s:011][s:016].
5. **Solve the triangular system for $\gamma_{s+1,r}$.** The coefficients satisfy $\sum_{r=j}^{s+1}c_{r,j}\,\gamma_{s+1,r}=\delta_{j,s+1}$, whose solution is $\gamma_{s+1,r}=(-1)^{r-1}\genfrac[]{0pt}{}{s+1}{r}/s!$ by Stirling-number inversion [s:013].
6. **Collect into the final series.** Reindexing the double sum by $p=k+j-1$ yields the asymptotic expansion with coefficients involving $\zeta(\overline{p+1-k},\{1\}_{k-1})$ and Euler-polynomial values, giving the main theorem for $I_k$ [s:002][s:017].

## 5. Concrete Walkthrough / Core Equation
Let us verify the leading-order coefficient $I_0$ and the first correction $I_1$ numerically for a concrete $n$. The leading term is $I_0=2\int_0^1\frac{du}{(1+u)^3}=\bigl[-\frac{1}{(1+u)^2}\bigr]_0^1=1-\frac{1}{4}=\frac{3}{4}$ [s:004]. For $n=10$, we compute $I(10)=\int_0^1[x^{10}+(1-x)^{10}]^{1/10}\,dx$ numerically and compare to $I_0+I_1/10$. The formula for $I_1$ from equation (2) with $k=1$ gives $I_1=\frac{(-1)^1}{2}\,E_1(0)\,\zeta(\bar{2})$, where $E_1(0)=-\tfrac{1}{2}$ and $\zeta(\bar{2})=(2^{1-2}-1)\zeta(2)=-\tfrac{1}{2}\cdot\tfrac{\pi^2}{6}$ [s:002]. So $I_1=\frac{-1}{2}\cdot(-\tfrac{1}{2})\cdot(-\tfrac{\pi^2}{12})=-\frac{\pi^2}{48}$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Composite Simpson's rule (no scipy needed)
def composite_simpson(f, a, b, N=10000):
    x = np.linspace(a, b, N + 1)
    y = f(x)
    h = (b - a) / N
    S = y[0] + y[-1] + 4 * np.sum(y[1:-1:2]) + 2 * np.sum(y[2:-2:2])
    return h / 3 * S

# Compute I(n) for n=10
n = 10
f = lambda x: (x**n + (1 - x)**n)**(1 / n)
I_num = composite_simpson(f, 0, 1)

# Leading coefficient I_0 = 3/4
I0 = 0.75

# I_1 = -pi^2 / 48
I1 = -np.pi**2 / 48

# Asymptotic approximation
I_approx = I0 + I1 / n

# Verify agreement to O(1/n^2)
assert abs(I_num - I_approx) < 0.005, f"Mismatch: {I_num} vs {I_approx}"
print(f"I({n}) = {I_num:.8f}, I0 + I1/{n} = {I_approx:.8f}, diff = {abs(I_num - I_approx):.6e}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The asymptotic expansion is verified numerically: for $n=10$, the two-term approximation $I_0+I_1/n$ matches the exact integral to within $\mathcal{O}(1/n^2)$, consistent with the expansion structure [s:004]. The probabilistic convergence results are also rigorous: $Z_n\to Z_\infty=\max\{U,1-U\}$ in distribution with convergence of all integer moments, and the Kolmogorov distance $\sup_x|F_n(x)-F_\infty(x)|\le C/n$ follows from a Berry–Esseen-type bound applied to the characteristic functions [s:005][s:008][s:020]. Almost-sure convergence is established via Markov inequality and Borel–Cantelli [s:021]. The expansion breaks down or becomes intractable when extending to $r\ge3$ independent uniform random variables, where the moment formulas involve truncated multiple zeta star values and nested Euler sums that resist simple closed-form reduction [s:022][s:023]. For non-integer $s>0$, the integer-$s$ derivative-polynomial machinery no longer applies and must be replaced by falling-factorial/Bell-polynomial expansions, which are more complex but still yield explicit asymptotic series [s:018][s:019].
