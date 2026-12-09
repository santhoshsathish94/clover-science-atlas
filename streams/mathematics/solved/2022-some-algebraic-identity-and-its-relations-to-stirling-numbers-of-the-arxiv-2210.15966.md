---
schema_version: '2.1'
id: ARXIV-2210.15966
kind: solved_problem
title: Some algebraic identity and its relations to Stirling numbers of the second
  kind
year: 2022
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 2b545108e814006a303efa4e821fb5ed59ba82e3186418b269b081bdfaa48611
one_sentence_insight: A single polynomial identity equating an inclusion-exclusion
  sum to a sequential first-occupancy decomposition unifies Euler's formula, Ruiz's
  identity, and yields a new positive-term formula for Stirling numbers of the second
  kind.
the_trick: Restrict to x ≥ d, divide both sides by x^n, and reinterpret each side
  as the probability that all d boxes are occupied after n balls are thrown — one
  side via inclusion-exclusion, the other via conditioning on the exact time-steps
  at which each box first receives a ball. Since both sides are polynomials of degree
  n−d agreeing on infinitely many points, equality extends to all real x by polynomial
  identity, and evaluating at x = 0 extracts a new closed-form for S(n,d).
counterfactual: Without the probabilistic reinterpretation, one is forced to manipulate
  generating functions or induct on n and d simultaneously, which obscures the combinatorial
  structure and makes the Stirling-number corollary invisible. The clean decomposition
  into inclusion-exclusion versus sequential occupancy — and the subsequent polynomial
  extension — has no natural substitute.
enabling_conditions:
- Both sides of the identity are polynomials in x of degree n−d, so agreement on an
  infinite set (x ≥ d) forces global equality.
- The probabilistic model (n balls, d boxes, escape probability) is valid only for
  x ≥ d, which is exactly the regime needed to bootstrap the polynomial argument.
- The constant term of f_{d,n}(x) isolates cleanly by forcing j_d = n, decoupling
  the Stirling extraction from the full identity.
problem_structure:
  objects: Two families of polynomials f_{d,n}(x) and g_{d,n}(x) in a real variable
    x, indexed by positive integers n ≥ d. g_{d,n} is an alternating binomial power
    sum; f_{d,n} is a sum over ordered time-step tuples with products of powers of
    (x − r). Stirling numbers of the second kind S(n,d) are the target combinatorial
    quantity.
  unknown: A closed-form positive-term representation of S(n,d) that does not rely
    on inclusion-exclusion or recursive recurrences, plus a unified identity generalizing
    both Euler's formula and Ruiz's identity.
  constraints: n ≥ d must hold (otherwise S(n,d) = 0 by definition). The probabilistic
    interpretation requires x ≥ d. The polynomial extension step requires both sides
    to have the same degree n−d.
  objective: Prove f_{d,n}(x) = g_{d,n}(x) for all real x, then specialize to recover
    known identities and derive a new formula for S(n,d).
  regime: Finite n and d with n ≥ d; the identity is exact (no asymptotics). The polynomial
    extension covers all real x, but the probabilistic proof is valid only for x ≥
    d.
  invariants: Both f_{d,n} and g_{d,n} are polynomials of degree exactly n−d in x.
    The constant term of g_{d,n}(x) equals (−1)^d d! S(n,d) via Euler's formula. The
    constant term of f_{d,n}(x) receives contributions only from tuples with j_d =
    n.
failed_attempts:
- approach: Euler's formula as a direct route to a positive-term Stirling formula
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Euler's formula expresses S(n,d) as an alternating sum of r^n terms,
    but extracting a positive-term combinatorial formula from it requires non-trivial
    algebraic manipulation that obscures the underlying structure.
  span: s:003
- approach: Induction proof of Ruiz's identity for general x
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The known induction proof of Ruiz's identity for all real x gives
    no structural insight into why the identity holds or how to generalize it, leaving
    the combinatorial content hidden.
  span: s:003
- approach: Purely algebraic derivation connecting g_{d,n} to Stirling numbers via
    binomial expansion and Euler's formula
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The algebraic route that expands g_{d,n} using binomial expansion
    and Euler's formula to relate it to Stirling numbers obscures the combinatorial
    content and provides no direct combinatorial or probabilistic interpretation.
  span: s:016
operator_interface:
  requires:
  - A counting problem expressible as "all k categories are covered after n trials"
  - A parameter x admitting a probabilistic interpretation for sufficiently large
    values (x >= k)
  - Both sides of the target identity must be polynomials in x of bounded degree
  produces:
  - A polynomial identity valid for all real x, proved by agreement on an infinite
    subset
  - A positive-term combinatorial formula extracted by evaluating at a specific point
    (x=0)
  - Unification of multiple known identities as special cases (n=d recovers Ruiz;
    general n recovers Euler)
  conflicts_with:
  - Cases where the two sides are not polynomially related (e.g., different growth
    rates or transcendental terms)
  - Problems where the event "all categories covered" has no natural probabilistic
    model (no free parameter to divide by)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Two distinct algebraic expressions for the same quantity are shown
    equal by interpreting both as probabilities of a single event computed via two
    independent methods, then extending from a restricted domain to all values by
    polynomial identity.

    '
  before_state: 'Two polynomial expressions in a free parameter x — one an alternating
    binomial power sum, one a structured sum over ordered index tuples — that are
    known to agree at isolated points but lack a unified explanation for their equality.

    '
  obstacle: 'Direct algebraic manipulation of the alternating sum obscures combinatorial
    content and yields no positive-term formula; inductive proofs of special cases
    give no structural insight into why the identity holds or how to generalize.

    '
  transformation: '(1) Restrict the free parameter to a domain where both sides admit
    a probabilistic interpretation (divide by x^n to get probabilities). (2) Compute
    the same event probability via Method A (inclusion-exclusion) and Method B (sequential
    first-occupancy decomposition). (3) Conclude polynomial equality by agreement
    on infinitely many points. (4) Evaluate at a specific point to extract a new closed-form
    positive-term expression.

    '
  invariant_exploited: 'A polynomial of degree D is uniquely determined by its values
    on any set of D+1 points; therefore agreement on an infinite subset (x >= d) forces
    global equality — the polynomial identity principle.

    '
  cost_paid: 'The probabilistic interpretation is only valid for x >= d (a restricted
    domain); the extension to all real x is free but the combinatorial extraction
    (evaluating at x=0) requires isolating the constant term, which restricts which
    index tuples contribute.

    '
  preconditions:
  - Both sides must be polynomials in the free parameter of the same degree
  - A parameter domain exists where both sides admit a shared probabilistic or combinatorial
    interpretation
  - The event being modeled has a natural inclusion-exclusion decomposition AND a
    sequential decomposition
  failure_modes:
  - If the two sides are not polynomially related (e.g., involve transcendental functions),
    the extension step fails
  - If no shared probabilistic model exists for the restricted domain, the dual-computation
    strategy is unavailable
  - The positive-term extraction via constant-term evaluation only works when the
    target quantity appears as a specific coefficient; other coefficients yield different
    (possibly less useful) formulas
sources:
- id: ARXIV-2210.15966
  title: Some algebraic identity and its relations to Stirling numbers of the second
    kind
  url: https://arxiv.org/abs/2210.15966
solves:
- P-some-algebraic-identity-and-its-relations-to-stirling-nu
uses:
- probabilistic-event-modeling
- inclusion-exclusion-counting
- sequential-first-occupancy-decomposition
- polynomial-identity-extension
breaks_obstacle:
- opaque-alternating-sum-to-positive-combinatorial-formula
- induction-only-proof-lacking-structural-insight
depends_on: []
combines_with:
- ARXIV-1704.04964
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 57.54
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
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
- **One-Sentence Insight:** A single algebraic identity $f_{d,n}(x) = g_{d,n}(x)$ — equating a combinatorially structured polynomial to an alternating binomial power sum — unifies Euler's formula, Ruiz's identity, and yields a brand-new representation of Stirling numbers of the second kind [s:005].
- **The Trick:** Interpret both sides of the identity as probabilities of the same event — "all $d$ boxes are non-empty after $n$ balls are thrown" — computed once via inclusion-exclusion and once via a sequential first-occupancy decomposition, then extend from $x \geq d$ to all $x \in \mathbb{R}$ by polynomial identity [s:007][s:014].
- **Counterfactual:** Without the probabilistic reinterpretation, one would need to manipulate generating functions or induct on $n$ and $d$ simultaneously, missing the clean combinatorial decomposition that makes the identity transparent and the Stirling-number corollary fall out by simply evaluating at $x=0$ [s:018][s:019].

## 1. What Was the Problem?

Stirling numbers of the second kind $S(n,d)$ count the ways to partition a set of $n$ objects into $d$ non-empty subsets [s:003]. The classical Euler formula $\sum_{r=0}^d (-1)^r \binom{d}{r} r^n = (-1)^d d!\, S(n,d)$ already connects $S(n,d)$ to alternating binomial sums [s:003]. A related identity, $\sum_{r=0}^d (-1)^r \binom{d}{r}(x-r)^d = d!$, was known for $x=0$ and later proved for all real $x$ by induction [s:003]. The problem was to find a single algebraic identity that generalizes both of these results — replacing $(x-r)^d$ with $(x-r)^n$ for any $n \geq d$ — and to extract from it a genuinely new closed-form representation of $S(n,d)$ that does not rely on inclusion-exclusion or recursive recurrences [s:002][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Euler's formula gives $S(n,d)$ via an alternating sum of $r^n$ terms, but extracting a positive-term combinatorial formula from it requires non-trivial algebraic manipulation [s:003]. Ruiz's identity for general $x$ was proved by induction, which gives no structural insight into why the identity holds or how to generalize it [s:003]. The known relation $g_{d,n}(x) = d!\sum_{k=d}^n \binom{n}{k}(-1)^{d-k} x^{n-k} S(k,d)$ connects $g_{d,n}$ to Stirling numbers but was derived via binomial expansion and Euler's formula — a purely algebraic route that obscures the combinatorial content [s:016]. The bottleneck was the absence of a direct combinatorial or probabilistic interpretation that simultaneously explains both sides of the identity and naturally produces a new positive-term formula for $S(n,d)$ without cancellation [s:007].

## 3. What Solution Worked

The author defines $f_{d,n}(x)$ as a sum over ordered time-steps $1 \leq j_1 < j_2 < \cdots < j_d \leq n$ involving products of powers of $(x - (d-r))$, and $g_{d,n}(x) = \sum_{r=0}^d (-1)^r \binom{d}{r}(x-r)^n$, then proves $f_{d,n}(x) = g_{d,n}(x)$ for all real $x$ [s:005]. The proof works by restricting to $x \geq d$, dividing both sides by $x^n$, and recognizing both sides as $\Pr(B)$ — the probability that all $d$ boxes are occupied when $n$ balls are thrown independently into boxes $0, 1, \ldots, d$ with each ball landing in box $i \in \{1,\ldots,d\}$ with probability $1/x$ and in box $0$ with probability $1 - d/x$ [s:007]. Method 1 computes $\Pr(B)$ via inclusion-exclusion, yielding $g_{d,n}(x)/x^n$ [s:008]. Method 2 computes $\Pr(B)$ by conditioning on the exact time-steps at which each box first becomes occupied, yielding $f_{d,n}(x)/x^n$ [s:009][s:013]. Since both $f_{d,n}$ and $g_{d,n}$ are polynomials of degree $n-d$ agreeing on infinitely many points, they are identical everywhere [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the two sides.** Set $g_{d,n}(x) = \sum_{r=0}^d (-1)^r \binom{d}{r}(x-r)^n$ and $f_{d,n}(x) = d!\, x^{n-d} \sum_{1 \leq j_1 < \cdots < j_d \leq n} x^{d-j_d} \prod_{r=0}^{d-1}(x-(d-r))^{j_{r+1}-j_r-1}$ [s:005].
2. **Restrict to $x \geq d$ and divide by $x^n$.** Both sides become probabilities of the event $B$: all boxes $1,\ldots,d$ are non-empty after $n$ balls are thrown [s:007].
3. **Method 1 (inclusion-exclusion).** Compute $\Pr(B) = \sum_{r=0}^d (-1)^r (1 - r/x)^n = g_{d,n}(x)/x^n$ by subtracting the probability that at least one box is empty [s:008].
4. **Method 2 (sequential occupancy).** Condition on the exact steps $j_1 < \cdots < j_d$ at which each box first receives a ball; multiply by $d!$ for box-label permutations to get $\Pr(B) = f_{d,n}(x)/x^n$ [s:009][s:013].
5. **Polynomial extension.** Both $f_{d,n}$ and $g_{d,n}$ are polynomials of degree $n-d$; agreement on $x \geq d$ forces equality for all $x \in \mathbb{R}$ [s:014].
6. **Extract $S(n,d)$.** Set $n = d$ to recover Ruiz's identity $d! = g_{d,d}(x)$ [s:015]. Evaluate $S(n,d) = g_{d,n}(0)/((-1)^d d!)$ via Euler's formula, then extract the constant term $a_0$ of $f_{d,n}(x)$ by requiring $j_d = n$, yielding $S(n,d) = \frac{1}{d!}\sum_{1 \leq j_1 < \cdots < j_{d-1} < n} 1 \cdot 2^{j_{d-1}-j_{d-2}} \cdots d^{j_1}$ [s:018][s:020].

## 5. Concrete Walkthrough / Core Equation

Let us verify the new Stirling representation for $n=4, d=3$. We need $S(4,3) = \frac{1}{3!}\sum_{1 \leq j_1 < j_2 < 4} 1 \cdot 2^{j_2 - j_1} \cdot 3^{j_1}$ [s:002][s:020]. The valid triples $(j_1, j_2)$ with $1 \leq j_1 < j_2 < 4$ are $(1,2), (1,3), (2,3)$ [d:toy_check]. Computing each term: $1 \cdot 2^{2-1} \cdot 3^1 = 6$, $1 \cdot 2^{3-1} \cdot 3^1 = 12$, $1 \cdot 2^{3-2} \cdot 3^2 = 18$. Sum $= 36$, so $S(4,3) = 36/6 = 6$, which is correct (there are 6 ways to partition 4 elements into 3 non-empty subsets) [d:toy_check]. We also verify Ruiz's identity for $d=3$: $\sum_{r=0}^3 (-1)^r \binom{3}{r}(x-r)^3 = 6$ for any $x$ [s:015].

```python
# [d:toy_check]
from math import factorial, comb

# Verify new Stirling formula: S(4,3) = (1/3!) * sum over 1<=j1<j2<4 of 1*2^(j2-j1)*3^j1
terms = []
for j1 in range(1, 4):
    for j2 in range(j1 + 1, 4):
        terms.append(1 * 2**(j2 - j1) * 3**j1)
S43_new = sum(terms) / factorial(3)
assert S43_new == 6, f"Expected S(4,3)=6, got {S43_new}"

# Verify via Euler's formula: S(4,3) = (-1)^3/3! * sum_{r=0}^3 (-1)^r C(3,r) r^4
S43_euler = ((-1)**3 / factorial(3)) * sum((-1)**r * comb(3, r) * r**4 for r in range(4))
assert S43_euler == 6, f"Euler formula gave {S43_euler}"

# Verify Ruiz identity for d=3, x=5: sum_{r=0}^3 (-1)^r C(3,r)(5-r)^3 = 6
ruiz = sum((-1)**r * comb(3, r) * (5 - r)**3 for r in range(4))
assert ruiz == 6, f"Ruiz identity gave {ruiz}"

# Verify main identity f_{d,n}(x) = g_{d,n}(x) at x=7, d=3, n=4
# f_{d,n}(x) = d! * sum_{1<=j1<j2<j3<=n} x^{n-j3} * prod_{r=0}^{d-1} (x-(d-r))^{j_{r+1}-j_r-1}
# with j_0=0, so exponents are: j1-0-1=j1-1, j2-j1-1, j3-j2-1
d, n, x = 3, 4, 7
g = sum((-1)**r * comb(d, r) * (x - r)**n for r in range(d + 1))
f = 0
for j1 in range(1, n + 1):
    for j2 in range(j1 + 1, n + 1):
        for j3 in range(j2 + 1, n + 1):
            # j_0=0, j_1, j_2, j_3=j_d
            # prod_{r=0}^{d-1} (x-(d-r))^{j_{r+1}-j_r-1}
            # r=0: (x-3)^{j1-1}, r=1: (x-2)^{j2-j1-1}, r=2: (x-1)^{j3-j2-1}
            prod = (x - 3)**(j1 - 1) * (x - 2)**(j2 - j1 - 1) * (x - 1)**(j3 - j2 - 1)
            f += x**(n - j3) * prod
f *= factorial(d)
assert g == f, f"Identity failed: g={g}, f={f}"
print("All checks passed.")
```

## 6. Verification & Where It Breaks

The identity $f_{d,n}(x) = g_{d,n}(x)$ is proven for all $x \in \mathbb{R}$ by polynomial extension from $x \geq d$, so it holds universally [s:014]. The new Stirling formula $S(n,d) = \frac{1}{d!}\sum_{1 \leq j_1 < \cdots < j_{d-1} < n} 1 \cdot 2^{j_{d-1}-j_{d-2}} \cdots d^{j_1}$ requires $n \geq d$; for $n < d$, $S(n,d) = 0$ by definition [s:003]. The derivation of the new formula relies on extracting the constant term of $f_{d,n}(x)$, which only receives contributions from terms with $j_d = n$ — this is exact, not approximate [s:019]. The connection to $S_2(n,d)$ (sum of products of $d$ integers taken $n-d$ at a time with repetitions) via $S(n,d) = S_2(d, n-d)$ is a known relation that the paper confirms by combining the new formula with the definition of $S_2$ [s:020][s:022]. The paper also notes a parallel identity involving sums of reciprocals $s_n(d)$, where the roles of $n$ and $d$ are swapped and weak inequalities replace strict ones — a structural distinction that prevents direct interchange [s:024].
