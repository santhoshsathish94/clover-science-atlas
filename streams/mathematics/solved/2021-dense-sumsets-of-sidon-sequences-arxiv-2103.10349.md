---
schema_version: '2.1'
id: ARXIV-2103.10349
kind: solved_problem
title: Dense sumsets of Sidon sequences
year: 2021
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: a7eea6ef0464e2e8562aa6831385d159f37b1b57a50ca561fad1c6e15cdb4b12
raw_observation:
  what_was_getting_in_the_way: A Sidon set is extremely sparse — its counting function satisfies A(n)
    ≤ (1+o(1))√n — which forces the lower density of its double sumset A+A to be zero, making it seem
    hopeless that even the triple sumset A+A+A could have positive density [s:008].
  what_changed: The authors constructed a random set S where each integer n is included independently
    with probability c/n^{2/3}, removed a carefully chosen "bad" subset T to enforce the Sidon property,
    and then applied the Kim–Vu concentration inequality to show the triple sumset S+S+S has positive
    lower density with probability 1 [s:014].
  what_moved: The lower asymptotic density of A+A+A for a Sidon set A was proved to be at least 0.064,
    a quantity previously known only to have zero lower density for A+A [s:008].
one_sentence_insight: A Sidon set built from a c/n^{2/3} random model, after removing a sparse correction
  set, has a triple sumset dense enough to have positive lower density.
the_trick: The representation count r₃(A, n) is a degree-3 polynomial in independent Bernoulli indicators,
  so the Kim–Vu inequality — which bounds a polynomial's tail probability using its partial derivatives
  — controls the fluctuations, and Borel–Cantelli then gives almost-sure convergence [s:013], [s:014].
  The key insight is that even though the same indicator variable appears in many summands (creating dependence),
  the polynomial structure of degree 3 is exactly what the Kim–Vu inequality was designed to handle, unlike
  standard Chernoff bounds that require full independence.
counterfactual: Without the Kim–Vu machinery, the dependence between indicator variables appearing in
  multiple summands of r₃ would make standard concentration tools (like Chernoff bounds for independent
  variables) inapplicable, leaving no way to prove the sumset density is positive [s:011].
enabling_conditions:
- The representation count r₃ must be expressible as a totally positive polynomial of degree k=3 in independent
  Bernoulli random variables, which is exactly the input type the Kim–Vu inequality requires.
- The random model c/n^{2/3} must produce a set whose counting function grows like N^{1/3}, balancing
  sparsity (needed for Sidon) against density (needed for positive sumset density).
- The correction set T removing Sidon-violating elements must be sparse enough (T(N) = o(N)) that it does
  not destroy the positive density of the triple sumset.
- The tail bound from Kim–Vu with λ = 20 log N must be summable over N, enabling the Borel–Cantelli argument
  for almost-sure concentration.
problem_structure:
  objects: Sidon sets (B₂[1] sets where all pairwise sums are distinct), their sumsets A+A and A+A+A,
    random integer sets defined by inclusion probabilities, and representation-count functions r₃(A, n)
    counting the number of ways to write n as a sum of three elements.
  unknown: Whether there exists a Sidon set A whose triple sumset A+A+A has positive lower asymptotic
    density, and if so, what density bound can be proved.
  constraints: 'The set must satisfy the Sidon (B₂[1]) condition: all pairwise sums a+a'' with a ≤ a''
    must be distinct. This forces A(n) ≤ (1+o(1))√n, an extremely sparse counting function. The triple
    sumset density must be shown positive despite this sparsity.'
  objective: Prove a lower bound on the lower asymptotic density d̲(A+A+A) for some Sidon set A, specifically
    showing d̲(A+A+A) > 0.064.
  regime: Asymptotic regime as N → ∞, working with counting functions A(N), (S+S+T)(N), and representation
    counts Z(N) for integers up to N. The random model operates at scale c/n^{2/3} inclusion probability,
    giving A(N) ~ c·3N^{1/3}.
  invariants: The Sidon property (all pairwise sums distinct) is preserved by construction through removal
    of the correction set T. The independence of Bernoulli indicators in the random model is maintained,
    which is essential for applying the Kim–Vu polynomial concentration inequality.
failed_attempts:
- approach: Direct construction of a Sidon set that is also an asymptotic basis of order 3
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Constructing a Sidon set that is simultaneously an asymptotic basis of order 3 "seems
    to be hopeless" because all prior density constructions fail to bridge the gap between the √n upper
    bound on Sidon set size and the n^{1/3} lower bound needed for an order-3 basis [s:005].
  span: s:005
- approach: Cilleruelo's B₂[2] construction (allowing two representations per pairwise sum)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Cilleruelo weakened the Sidon condition to B₂[2] (allowing two representations per pairwise
    sum) to construct an asymptotic basis of order 3, but this relaxation means the result does not apply
    to true Sidon sets (B₂[1]) [s:004].
  span: s:004
- approach: Deshouillers–Plagne constructions of Sidon sets as asymptotic bases of bounded order
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: 'Deshouillers and Plagne achieved Sidon sets that are asymptotic bases of order at most
    7, later improved to order 5 and then order 4, but the core difficulty persists: the representation
    function r₃(A, n) involves products of dependent random variables, so standard independence-based
    probabilistic tools break down for k > 2 [s:006], [s:011].'
  span: s:006
- approach: Standard concentration inequalities (Chernoff bounds) applied to sumset representation counts
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The representation function r₃(A, n) involves products of dependent random variables
    — the same indicator t_{(A, aᵢ)} can appear in many summands — so standard independence-based probabilistic
    tools like Chernoff bounds break down for k > 2, leaving no way to control fluctuations [s:011].
  span: s:011
operator_interface:
  requires:
  - A random model where each element is included independently with a power-law probability p(n) = c/n^α
    for tunable α ∈ (0,1)
  - A target statistic expressible as a degree-k totally positive polynomial in independent Bernoulli
    indicators
  - A known concentration inequality (e.g., Kim–Vu) bounding tail probabilities of such polynomials via
    partial derivative expectations
  - A removable "bad" correction set whose removal enforces a structural constraint (e.g., Sidon/B₂[1]
    property) without destroying the density guarantee
  produces:
  - Almost-sure positive lower asymptotic density of a k-fold sumset of a constrained (sparse) random
    set
  - A concrete numerical density bound obtained by optimizing the inclusion parameter c and evaluating
    a multi-dimensional integral
  conflicts_with:
  - When the representation count is not expressible as a totally positive polynomial of bounded degree
    in independent indicators (e.g., higher-order entanglement of dependencies)
  - When the partial derivative expectations grow faster than the threshold needed for Borel–Cantelli
    summability (e.g., E_d ≫ N^{1/3})
  - When the structural constraint (e.g., Sidon) forces the correction set T to have density comparable
    to the main set, destroying the sumset density
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Construct a random set via independent power-law inclusion, remove a sparse correction
    set to enforce a structural constraint, then apply a polynomial-degree concentration inequality to
    prove the k-fold sumset has positive lower density almost surely.

    '
  before_state: 'A structural constraint (e.g., all pairwise sums distinct) forces the set to be extremely
    sparse (counting function ≤ O(√n)), which implies the double sumset has zero lower density and makes
    it unclear whether any finite-fold sumset can achieve positive density.

    '
  obstacle: 'The representation count r_k for a k-fold sumset is a polynomial of degree k in dependent
    Bernoulli indicators (the same indicator variable appears in multiple summands), so standard independence-based
    concentration tools (Chernoff, Hoeffding) are inapplicable for k ≥ 3.

    '
  transformation: '(1) Define a random set S where each integer n is included independently with probability
    c/n^{2/3}. (2) Remove a carefully chosen correction set T to enforce the structural constraint, yielding
    S∖T. (3) Express the representation count Z(N) as a degree-3 totally positive polynomial in independent
    Bernoulli variables. (4) Apply the Kim–Vu concentration inequality to bound P(|Z − E[Z]| ≥ λ·E_d(Z))
    using partial derivative expectations. (5) Choose λ = 20 log N to make tail probabilities summable,
    then invoke Borel–Cantelli for almost-sure concentration.

    '
  invariant_exploited: 'The representation count r₃ is a degree-3 totally positive polynomial in independent
    Bernoulli indicators; the Kim–Vu inequality exploits this polynomial structure to bound fluctuations
    via partial derivative expectations, bypassing the dependence between indicators that defeats standard
    concentration tools.

    '
  cost_paid: '(1) The correction set T must be shown to have negligible density (T(N) = o(N)) so that
    S∖T retains the sumset density of S. (2) All partial derivative expectations E₁ through E₁₂ must be
    individually bounded (O(N^{1/3}) or smaller). (3) The final density constant depends on numerical
    evaluation of a triple integral (computed to lie between 10.7 and 10.8), introducing a numerical-precision
    dependency on the constant (not the qualitative result).

    '
  preconditions:
  - The target statistic must be expressible as a totally positive polynomial of bounded degree k in independent
    Bernoulli random variables
  - A concentration inequality for such polynomials (e.g., Kim–Vu) must provide tail bounds in terms of
    partial derivative expectations
  - The structural constraint must be enforceable by removing a correction set whose density is o(N)
  - The inclusion probability exponent α must be chosen so that the expected set size and sumset density
    are compatible (here α = 2/3 balances sparsity of the constraint against density of the sumset)
  failure_modes:
  - If the representation count is not a totally positive polynomial of bounded degree (e.g., for higher-order
    sumsets where dependencies become more entangled), the Kim–Vu inequality does not apply
  - If partial derivative expectations grow faster than O(N^{1/3}), the Borel–Cantelli summability condition
    fails and almost-sure concentration is lost
  - If the correction set T has density comparable to the main set, the structural constraint destroys
    the sumset density rather than merely thinning it
  - The method proves positive lower density but cannot establish that every sufficiently large integer
    is representable (i.e., asymptotic basis property), which remains strictly stronger
sources:
- id: ARXIV-2103.10349
  title: Dense sumsets of Sidon sequences
  url: https://arxiv.org/abs/2103.10349
solves:
- P-dense-sumsets-of-sidon-sequences
uses:
- chung-erdos-injection-lower-bound
breaks_obstacle:
- sparse-set-zero-density-sumset
depends_on: []
combines_with:
- ARXIV-2609.09221
provenance:
  memory_snapshot_sha: 1224e22a7d92
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 64.26
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** A Sidon set is extremely sparse — its counting function satisfies $A(n)\leq(1+o(1))\sqrt{n}$ — which forces the lower density of its double sumset $A+A$ to be zero, making it seem hopeless that even the triple sumset $A+A+A$ could have positive density [s:008].
- **What Changed:** The authors constructed a random set $S$ where each integer $n$ is included independently with probability $c/n^{2/3}$, removed a carefully chosen "bad" subset $T$ to enforce the Sidon property, and then applied the Kim–Vu concentration inequality to show the triple sumset $S+S+S$ has positive lower density with probability 1 [s:014].
- **What Moved:** The lower asymptotic density of $A+A+A$ for a Sidon set $A$ was proved to be at least $0.064$, a quantity previously known only to have zero lower density for $A+A$ [s:008].
- **One-Sentence Insight:** A Sidon set built from a $c/n^{2/3}$ random model, after removing a sparse correction set, has a triple sumset dense enough to have positive lower density [s:014].
- **The Trick:** The representation count $r_3(\mathcal{A},n)$ is a degree-3 polynomial in independent Bernoulli indicators, so the Kim–Vu inequality — which bounds a polynomial's tail probability using its partial derivatives — controls the fluctuations, and Borel–Cantelli then gives almost-sure convergence [s:013], [s:014].
- **Counterfactual:** Without the Kim–Vu machinery, the dependence between indicator variables appearing in multiple summands of $r_3$ would make standard concentration tools (like Chernoff bounds for independent variables) inapplicable, leaving no way to prove the sumset density is positive [s:011].

## 1. What Was the Problem?

P. Erdős, A. Sárközy, and V. T. Sós posed the question: does there exist a Sidon set that is an asymptotic basis of order 3? [s:003] A Sidon set requires all pairwise sums to be distinct (it is a $B_2[1]$ set), while an asymptotic basis of order 3 requires every sufficiently large integer to be expressible as a sum of three elements from the set [s:003]. These two properties pull in opposite directions: Sidon sets must be sparse (at most $\sim\sqrt{n}$ elements up to $n$), while asymptotic bases of order 3 need at least $\sim\sqrt[3]{6}\cdot n^{1/3}$ elements up to $n$ [s:004]. The original question remains open [s:004]. This paper tackles a weaker but still meaningful version: does there exist a Sidon set whose triple sumset $A+A+A$ has positive lower asymptotic density? [s:007] The answer is yes — the authors prove $\underline{d}(A+A+A)>0.064$ for some Sidon set $A$ [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Constructing dense infinite Sidon sets is notoriously hard: the best known constructions give $A(n)\gg n^{\sqrt{2}-1+o(1)}$ (Ruzsa), far below the $\sqrt{n}$ upper bound [s:005]. Directly constructing a Sidon set that is also an asymptotic basis of order 3 "seems to be hopeless" — all prior density constructions fail to bridge the gap [s:005]. Cilleruelo weakened the problem by constructing a $B_2[2]$ set (allowing two representations per pairwise sum) that is an asymptotic basis of order 3 [s:004]. Deshouillers and Plagne achieved Sidon sets that are asymptotic bases of order at most 7, later improved to order 5 and then order 4 [s:006]. But the core difficulty persists: the representation function $r_3(\mathcal{A},n)$ involves products of dependent random variables (the same indicator $t_{(\mathcal{A},a_i)}$ can appear in many summands), so standard independence-based probabilistic tools break down for $k>2$ [s:011].

## 3. What Solution Worked

The authors define a random set $S$ by including each positive integer $n$ independently with probability $c/n^{2/3}$ for a constant $0<c<1$, then remove a set $T$ to ensure $S\setminus T$ is a Sidon set [s:014]. The key analytical tool is the Kim–Vu inequality for totally positive polynomials of degree $k$ in independent binary random variables: it bounds $\mathbb{P}(|Y-\mathbb{E}(Y)|\geq\lambda\,\mathbb{E}_d(Y))$ using the maximum expectation of partial derivatives $\mathbb{E}_d(Y)$ [s:013]. The representation count $r_3$ is a degree-3 polynomial in the indicators, so the Kim–Vu inequality applies with $k=3$. The authors show that with probability 1, the counting function $(S+S+T)(N)$ is well-controlled (equation (1)), and then use the Kim–Vu inequality with $\lambda=20\log N$ together with Borel–Cantelli to prove that $Z(N)$, the count of triple-sum representations, concentrates around its expectation [s:023]. The final density bound comes from optimizing over $c$ and evaluating a triple integral numerically (found to be between $10.7$ and $10.8$) [s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the random model.** Each integer $n$ enters the set $S$ independently with probability $c/n^{2/3}$, giving $S(N)\sim c\cdot 3N^{1/3}$ by the Euler–Maclaurin estimate [s:014], [s:017].
2. **Remove a correction set $T$.** The set $T$ collects "bad" elements that would violate the Sidon condition; $T(N)\leq Z(N)$ where $Z$ counts problematic configurations, so $S\setminus T$ is a Sidon set [s:014].
3. **Bound $(S+S+T)(N)$ from above.** Using Lemma 4 (which relates counting functions of sumsets to integrals), the authors show $(S+S+T)(N)$ is $o(N)$ with probability 1, meaning the sumset misses a density-1 fraction but still has room to be dense [s:015].
4. **Bound the triple sumset from below.** The authors show that if $n\in S+S$ and $n/2\notin S$, then $R_{S+S}(n)\geq 2$, which feeds into a lower bound on $R_{S+S+S}(n)$ [s:015].
5. **Apply Kim–Vu concentration.** The representation count $Z(N)$ is a degree-3 totally positive polynomial in independent Bernoulli variables. The authors estimate all partial derivative expectations $\mathbb{E}_3$ through $\mathbb{E}_{12}$, showing they are $O(N^{1/3})$ or smaller [s:020], [s:021], [s:022], [s:023].
6. **Conclude via Borel–Cantelli.** With $\lambda=20\log N$, the Kim–Vu tail bound is summable, so Borel–Cantelli gives almost-sure concentration of $Z(N)$ around its expectation, yielding $\underline{d}(A+A+A)>0.064$ [s:023], [s:015].

## 5. Concrete Walkthrough / Core Equation

The core algebraic identity we verify is the integral computation underlying the density bound. The authors compute $\int_0^1(1-x^{1/\alpha})^\beta\,dx$ by substituting $y=x^{1/\alpha}$, which yields a Beta-function expression involving $\Gamma$ functions [s:017]. Specifically, with $\alpha=2/3$ and $\beta=1/3$ (matching the $c/n^{2/3}$ probability model), the substitution gives $\int_0^1(1-x^{3/2})^{1/3}\,dx$. We verify this integral identity numerically using `sympy`. [d:toy_check]

```python
# [d:toy_check]
import sympy as sp

x = sp.Symbol('x')
# The integral from the paper: ∫₀¹ (1 - x^{1/α})^β dx with α=2/3, β=1/3
# Substituting y = x^{1/α} = x^{3/2}, so x = y^{2/3}, dx = (2/3)y^{-1/3} dy
# Integral becomes (2/3) ∫₀¹ (1-y)^{1/3} y^{-1/3} dy = (2/3) B(2/3, 4/3)
# where B is the Beta function.

alpha_val = sp.Rational(2, 3)
beta_val = sp.Rational(1, 3)

# Direct integral
direct = sp.integrate((1 - x**sp.Rational(3, 2))**sp.Rational(1, 3), (x, 0, 1))

# Beta function route: (2/3) * Beta(2/3, 4/3)
beta_route = sp.Rational(2, 3) * sp.beta(sp.Rational(2, 3), sp.Rational(4, 3))

# Verify they match
assert sp.simplify(direct - beta_route) == 0, "Integral identity failed"

# Numerical check
direct_num = float(direct.evalf())
beta_num = float(beta_route.evalf())
assert abs(direct_num - beta_num) < 1e-10, f"Mismatch: {direct_num} vs {beta_num}"
print(f"Integral value: {direct_num:.10f}")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The proof relies on three pillars whose failure modes are worth noting. First, the Kim–Vu inequality requires the polynomial $Y$ to be **totally positive** of degree $k$; if the representation count were not expressible as such a polynomial (e.g., for higher-order sumsets where dependencies become more entangled), the concentration bound would not apply [s:012], [s:013]. Second, the numerical evaluation of the triple integral $\iiint_D f(x,y,z)\,dV$ was computed via Matlab to lie between $10.7$ and $10.8$ [s:020]; the final density bound of $0.064$ depends on this numerical range, so a significant error in the integral evaluation would weaken the constant (though not the qualitative result) [s:015]. Third, the Borel–Cantelli argument requires $\lambda=20\log N$ to make the tail probabilities summable; if the derivative estimates $\mathbb{E}_d$ grew faster than $O(N^{1/3})$, the summability would fail [s:023]. The method does not resolve the original Erdős–Sárközy–Sós question — whether a Sidon set is an asymptotic basis of order 3 — since positive lower density of $A+A+A$ is strictly weaker than every large integer being representable [s:007], [s:008]. The question of whether $\overline{d}(A+A+A)=1$ for some Sidon set remains open [s:008].
