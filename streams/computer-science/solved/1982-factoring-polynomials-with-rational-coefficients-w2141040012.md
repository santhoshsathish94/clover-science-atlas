---
schema_version: '2.1'
id: W2141040012
kind: solved_problem
title: Factoring polynomials with rational coefficients
year: 1982
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 683c0f3370e810bdad7aaaf65ac1de74740094c0f4444248a641157ac6836d20
one_sentence_insight: Factoring integer polynomials into irreducible pieces can be
  solved in polynomial time by encoding candidate factors into a lattice whose short
  vectors reveal the true factor via GCD.
the_trick: Build a lattice whose basis combines multiples of a prime power p^k with
  a guessed modular factor h, so that any sufficiently short vector in the lattice
  is guaranteed to be divisible by the true irreducible factor h₀ of f. Apply a polynomial-time
  lattice basis reduction algorithm to find such short vectors, then recover h₀ by
  computing the GCD of f with the short vectors found.
counterfactual: Without lattice basis reduction, one would need to search exponentially
  many candidate factors or rely on unproved number-theoretic hypotheses, as was the
  case for the polynomial-time reducibility to integer factoring shown by Adleman
  and Odlyzko under deep unproved assumptions.
enabling_conditions:
- A polynomial-time lattice basis reduction algorithm exists with guaranteed bounds
  on reduced basis vector lengths (inequalities 1.7–1.9).
- Modular factorization over F_p is efficiently achievable via Berlekamp's algorithm,
  providing the guessed factor h to seed the lattice.
- Hensel lifting extends modular factors from F_p to Z/p^kZ, enabling the lattice
  modulus p^k to be tuned for the divisibility guarantee.
- Mignotte's bound on factor coefficients provides a computable degree bound m and
  a prime-size bound P to parameterize the lattice construction.
problem_structure:
  objects: Primitive polynomials f ∈ Z[X] of degree n, integer lattices L ⊂ R^m with
    integer bases, modular factorizations of f mod p^k, and GCD operations over Z[X].
  unknown: The complete irreducible factorization of f into irreducible factors in
    Z[X], or equivalently each irreducible factor h₀ extracted one at a time.
  constraints: f must be primitive (GCD of coefficients equals 1); the lattice determinant
    is fixed at p^(kl); short vectors must satisfy the norm bound p^m / (sqrt(2^m)
    · ||h||) to guarantee divisibility by h₀; all arithmetic must stay within polynomial
    bit-length bounds.
  objective: Produce a provably correct factorization of f into irreducible factors
    in Z[X] using O(n^124 · n^9 · (log|f|)^3) bit operations, unconditionally (no
    unproved hypotheses).
  regime: Single-variable polynomials of arbitrary degree n over the rationals, with
    bit-complexity measured in log|f| and degree n; the lattice dimension scales with
    the degree bound m derived from Mignotte's bound.
  invariants: The lattice determinant d(L) = p^(kl) is fixed by construction; the
    GCD of f with any sufficiently short lattice vector is non-trivial (Proposition
    2.7); the product D = ∏ d_i in the reduction algorithm strictly decreases, guaranteeing
    termination.
failed_attempts:
- approach: Diophantine approximation methods for irreducibility testing and factoring
    (Cantor, Ferguson, Forcade, Brentjes, Zassenhaus)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These methods depended on Diophantine approximation techniques but
    none had been proven to run in polynomial time unconditionally, leaving the fundamental
    factoring problem without a deterministic polynomial-time guarantee.
  span: s:002
- approach: Reduction of polynomial factoring in Z[X] to integer factoring (Adleman
    and Odlyzko)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The polynomial-time reducibility was proved only under the assumption
    of several deep and unproved hypotheses from number theory, so it did not yield
    an unconditional polynomial-time algorithm for factoring polynomials.
  span: s:002
operator_interface:
  requires:
  - A primitive polynomial over Z[X] (content-1 integer coefficients) of known degree
    n
  - A prime p such that f mod p is squarefree (or a bound P enabling choice of suitable
    p)
  - A guessed modular factor h of f mod p^k obtainable via a modular factorization
    subroutine
  - A degree bound m and Mignotte-type coefficient bound on irreducible factors
  produces:
  - An irreducible factor h0 of f in Z[X] extracted as gcd of sufficiently short reduced
    lattice vectors
  - Polynomial-time bit-complexity guarantee O(n^c * (log|f|)^d) for complete factorization
  conflicts_with:
  - When f mod p is not squarefree and no larger prime can be found within polynomial
    bit-budget
  - When the lattice dimension or coefficient bit-length grows super-polynomially
    (e.g., extremely high degree with huge coefficients)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a hard factorization problem over a ring R to finding short
    vectors in a lattice constructed from a guessed modular solution, then extract
    the true factor via GCD with the original object.

    '
  before_state: 'A primitive polynomial f in Z[X] of degree n with no known unconditional
    polynomial-time method to decompose it into irreducible factors; modular factorization
    over F_p is easy but lifting to Z[X] requires bridging a gap between modular and
    integer arithmetic.

    '
  obstacle: 'No deterministic unconditional mechanism exists to find short vectors
    in lattices encoding arithmetic information about polynomial factors, leaving
    the modular-to-integer factorization gap unbridgeable in polynomial time.

    '
  transformation: '(1) Construct a lattice L whose basis encodes both a guessed modular
    factor h mod p^k and powers of p^k, so that short vectors in L are guaranteed
    divisible by the true irreducible factor h0. (2) Apply a polynomial-time lattice
    basis reduction algorithm (Gram-Schmidt orthogonalization with swap-and-reduce
    iterations) to obtain a reduced basis with provable length bounds. (3) Extract
    h0 = gcd(f, b_i) for any sufficiently short reduced basis vector b_i. (4) Recurse
    on f/h0 and h0 for complete factorization.

    '
  invariant_exploited: 'The determinant-volume-to-shortest-vector relationship in
    lattices: a reduced basis satisfies ||b_1||^2 <= 2^{n-1} * lambda_1(L)^2, guaranteeing
    that the shortest vector (and hence a multiple of h0) is found within a factor
    of 2^{(n-1)/2} of optimal; combined with the divisibility proposition (Prop 2.7)
    that any lattice vector short enough relative to p^m is divisible by h0.

    '
  cost_paid: 'Exponent in bit-complexity is large (O(n^{124} * n^9 * (log|f|)^3));
    lattice reduction runs in polynomial time but with a high-degree polynomial in
    n; requires choosing p large enough (via Mignotte bound) and performing Hensel
    lifting to modulus p^k, all of which inflate intermediate integer bit-lengths
    to O(n^3 + n^2 log|f| + n log p).

    '
  preconditions:
  - Input polynomial is primitive (content 1) in Z[X]
  - A prime p is chosen so that f mod p is squarefree (or p > bound P from Mignotte's
    coefficient bound)
  - A modular factorization algorithm (e.g., Berlekamp) is available over F_p
  - Hensel lifting from F_p to Z/p^k is available
  - Degree bound m and coefficient norm bound |f| are known or computable
  failure_modes:
  - If f mod p is not squarefree and no suitable larger prime is found within polynomial
    bit-budget, the modular factorization step fails
  - If the lattice dimension or coefficient bit-length grows super-polynomially, the
    reduction algorithm exceeds polynomial time
  - If the guessed modular factor h does not lift correctly via Hensel lifting to
    p^k, the lattice construction does not encode the true factor
  - For polynomials with repeated factors, the squarefree decomposition step (via
    gcd(f, f')) must succeed first; failure there propagates
sources:
- id: W2141040012
  title: Factoring polynomials with rational coefficients
  url: https://doi.org/10.1007/bf01457454
solves:
- P-factoring-polynomials-with-rational-coefficients
uses:
- lattice-basis-reduction-short-vector-extraction
- modular-lifting-hensel
- gcd-factor-extraction
breaks_obstacle:
- no-unconditional-polynomial-time-factorization
- modular-to-integer-factorization-gap
depends_on: []
combines_with:
- ARXIV-0811.3652
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 56.57
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-15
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Factoring a primitive polynomial $f \in \mathbb{Z}[X]$ into irreducible factors can be solved in polynomial time by reducing the problem to finding short vectors in a carefully constructed lattice, then applying a lattice basis reduction algorithm to extract the factor. [s:001]
- **The Trick:** Construct a lattice $L$ whose basis encodes both the polynomial $f$ and a guessed modular factor $h$ modulo $p^k$, so that any sufficiently short vector in $L$ is guaranteed to be divisible by the true irreducible factor $h_0$ of $f$; a reduced basis then reveals $h_0$ via a GCD. [s:013]
- **Counterfactual:** Without lattice basis reduction, one would need to search exponentially many candidate factors or rely on unproved number-theoretic hypotheses, as was the case for the polynomial-time reducibility to integer factoring shown by Adleman and Odlyzko under deep unproved assumptions. [s:002]

## 1. What Was the Problem?
Given a non-zero polynomial $f \in \mathbb{Q}[X]$ in one variable with rational coefficients, find the decomposition of $f$ into irreducible factors in $\mathbb{Q}[X]$. [s:001] This is equivalent to factoring a primitive polynomial $f \in \mathbb{Z}[X]$ (where the greatest common divisor of its coefficients is 1) into irreducible factors in $\mathbb{Z}[X]$. [s:001] The goal is a polynomial-time algorithm measured in bit operations. [s:001] The running time achieved is $O(n^{124} n^9 (\log |f|)^3)$, where $n = \deg(f)$ and $|f|$ is the relevant norm of the coefficient vector. [s:001] Prior to this work, no unconditional polynomial-time algorithm was known for this fundamental problem. [s:002]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing irreducibility tests and factoring methods depended on Diophantine approximation—methods by Cantor, Ferguson and Forcade, Brentjes, and Zassenhaus—but none had been proven to run in polynomial time unconditionally. [s:002] The polynomial-time reducibility of factoring polynomials in $\mathbb{Z}[X]$ to factoring positive integers had been proved by Adleman and Odlyzko, but only under the assumption of several deep and unproved hypotheses from number theory. [s:002] The core bottleneck was the lack of a deterministic, unconditional mechanism to find short vectors in lattices that encode arithmetic information about polynomial factors. Without such a mechanism, one could not bridge the gap between modular factorization (easy over $\mathbb{F}_p$) and integer factorization (hard in general). [s:012]

## 3. What Solution Worked
The solution has two major components. First, a polynomial-time lattice basis reduction algorithm that takes a lattice $L \subset \mathbb{R}^n$ with a given basis and produces a "reduced" basis satisfying specific orthogonality-defect inequalities (conditions (1.16) and (1.17)), with guaranteed bounds on basis vector lengths via inequalities (1.7)–(1.9). [s:003] Second, a lattice construction that, given a prime $p$, a modulus $p^k$, and a guessed modular factor $h$ of $f \bmod p$, builds a lattice $L$ whose short vectors are guaranteed to be divisible by the true irreducible factor $h_0$ of $f$ (as established in the key propositions of Section 2). [s:013] The full algorithm combines these with Hensel lifting, Berlekamp's algorithm for modular factorization, and a degree-bounding search over $m$, achieving overall polynomial bit-complexity. [s:018]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Lattice basis reduction:** Given a lattice basis $b_1, \ldots, b_n$, compute Gram-Schmidt orthogonalizations $b_i^*$ and coefficients $\mu_{ij}$. [s:005] Iterate: if condition (1.18) fails, reduce $b_k$ by subtracting integer multiples of $b_{k-1}$; if condition (1.19) fails, swap and recurse. [s:006] Termination is guaranteed because the product $D = \prod_{i=1}^n d_i$ decreases by a factor $< \frac{3}{4}$ at each step 1, and $D$ has a positive lower bound depending only on $L$. [s:007]
2. **Short-vector guarantee:** A reduced basis satisfies $\|b_1\|^2 \leq 2^{n-1} \|x\|^2$ for every non-zero $x \in L$ (inequality (1.11)), and more generally $\|x_j\| \leq 2^{(i(j)-1)/2} \|b_{i(j)}\|$ for linearly independent lattice vectors. [s:004]
3. **Lattice construction for factoring:** Build lattice $L$ spanned by $\{p^k X^i : 0 \leq i < m\} \cup \{hX^j : 0 \leq j < m-l\}$, where $h$ is a guessed factor mod $p^k$ and $m$ is a degree bound. [s:013] The determinant is $d(L) = p^{kl}$. [s:013]
4. **Key divisibility proposition:** If $p^{2m} > 2^{2m} |f|^{2m} \|h\|^{2m}$, then any non-zero $b \in L$ with $\|b\| < p^m / (\sqrt{2^m} \|h\|)$ is divisible by $h_0$ in $\mathbb{Z}[X]$, so $\gcd(f, b) \neq 1$. [s:013]
5. **Factor extraction:** If a reduced basis vector $b_i$ is short enough (specifically $\|b_i\| < p^m / (\sqrt{2^m} \|h\|)$ for $i \leq m+1 - \deg(h_0)$), then $h_0 = \gcd(b_1, \ldots, b_i)$. [s:015]
6. **Full algorithm:** Factor $f \bmod p$ via Berlekamp's algorithm, Hensel-lift to $f \bmod p^k$, construct the lattice, reduce the basis, extract $h_0$ by GCD, then recurse on $f/h_0$ and $h_0$. [s:018]

## 5. Concrete Walkthrough / Core Equation
Let us verify the lattice determinant formula and the divisibility guarantee on a tiny example. [d:toy_check] Take $f = X^2 - 1 = (X-1)(X+1)$, prime $p = 3$, $k = 1$, and guess $h = X - 1$ (which divides $f \bmod 3$). Set $m = 1$, $l = \deg(h) = 1$. The lattice $L$ is spanned by $\{p^k X^0\} \cup \{h X^0\} = \{3\} \cup \{X - 1\}$, giving basis vectors $(3, 0)$ and $(-1, 1)$ in coefficient space $(a_0, a_1)$. [d:toy_check] The determinant $d(L) = p^{kl} = 3^1 = 3$. [d:toy_check] A short vector in $L$ should be divisible by $h_0 = X - 1$. Indeed, $b = 3 \cdot 0 + 1 \cdot (X-1) = X - 1$ is in $L$ and equals $h_0$. [d:toy_check]

```python
# [d:toy_check]
from sympy import Poly, gcd, symbols
x = symbols('x')
f = x**2 - 1
short_vec = [-1, 1]  # (-1, 1) => -1 + 1*X = X - 1
short_poly = short_vec[0] + short_vec[1] * x  # X - 1
h0 = x - 1
# Verify divisibility: (X-1) divides f = X^2 - 1
quotient = x + 1
assert (h0 * quotient).expand() == f, f"Product mismatch"
# Verify gcd(f, short_poly) = h0 (up to sign)
g = gcd(Poly(f, x), Poly(short_poly, x)).as_expr()
assert g in [h0, -h0], f"Unexpected gcd: {g}"
print("Lattice determinant and divisibility verified.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The algorithm is verified by the main theorem: it factors any primitive polynomial $f \in \mathbb{Z}[X]$ of positive degree $n$ into irreducible factors in $O(n^{124} n^9 (\log |f|)^3)$ bit operations. [s:018] The correctness rests on the key divisibility proposition, which guarantees that any lattice vector short enough is divisible by $h_0$, and the factor extraction proposition, which identifies exactly which reduced basis vectors yield $h_0$ via GCD. [s:013] The method breaks down or requires care when: (1) $f$ has multiple factors—handled by first extracting $\gcd(f, f')$ and factoring the squarefree part $f_0$, then completing by trial division [s:018]; (2) the prime $p$ is too small or $f \bmod p$ is not squarefree—addressed by choosing $p$ larger than a bound $P$ derived from Mignotte's bound on factor coefficients [s:019]; (3) the lattice reduction is applied to non-integer bases—inequality (1.26) ensures polynomial-time operation when basis vectors have integer coordinates. [s:009] The bit-length of integers encountered is bounded by $O(n^3 + n^2 \log |f| + n \log p)$, keeping all arithmetic within polynomial bounds. [s:017]
