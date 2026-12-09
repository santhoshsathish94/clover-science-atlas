---
schema_version: '2.1'
id: ARXIV-1704.04964
kind: solved_problem
title: The Combinatorics of Weighted Vector Compositions
year: 2017
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: de59c08c533c8724ce9ccafdeef962d400bb9475f5b8eacbf688afc4c2cf5faf
one_sentence_insight: Encoding weighted vector compositions into a multivariate generating
  function unlocks Lucas-type congruences, parity rules, and divisibility results
  via Frobenius factorization modulo primes.
the_trick: Express the weight function f as a multivariate power series F(x), so that
  F(x)^k generates all k-part vector compositions weighted by products of f-values.
  Then exploit the Frobenius endomorphism identity F(x)^p ≡ F(x^p) (mod p) to factor
  F(x)^k into a product of simpler generating functions, reducing congruence questions
  to products of smaller binomial coefficients.
counterfactual: Without the generating-function representation, each congruence would
  require direct combinatorial casework on multi-dimensional compositions, which does
  not scale because the vector structure destroys the fixed-order linear recurrence
  framework that scalar methods rely on.
enabling_conditions:
- The weight function f is encoded into a multivariate generating function F(x) whose
  k-th power directly yields the extended binomial coefficients.
- The Frobenius endomorphism provides a clean factorization modulo p, enabling Lucas-type
  theorems in the vector setting.
- Cyclic group actions on p-part compositions give fixed-point counting arguments
  that independently confirm mod-p congruences.
problem_structure:
  objects: Ordered k-tuples of vector parts (m_1, ..., m_k) in N^N summing to a target
    vector ℓ, each part carrying a weight f(m) ∈ ℕ, and the cumulative sums c_f(ℓ)
    over all k.
  unknown: Congruence properties (parity, mod p, mod p²) of the extended binomial
    coefficients and their cumulative sums, plus recurrence relations and identities
    generalizing classical binomial theorems.
  constraints: 'Parts are vectors in ℕ^N (not scalars), weights are arbitrary functions
    f: ℕ^N → ℕ, and the multi-dimensional structure breaks fixed-order linear recurrences
    when N > 1.'
  objective: Prove closed-form congruence rules (Lucas-type, parity, Glaisher-type)
    and convolution identities for weighted vector compositions that generalize classical
    binomial coefficient theorems.
  regime: Arbitrary dimension N ≥ 1, arbitrary prime modulus p, and arbitrary weight
    function f; the critical difficulty arises when N > 1 where scalar recurrence
    methods fail.
  invariants: The generating function F(x)^k encodes all composition weights; the
    Frobenius identity F(x)^p ≡ F(x^p) (mod p) is invariant under the choice of f;
    Vandermonde convolution preserves the multiplicative structure across part splits.
failed_attempts:
- approach: Scalar fixed-order linear recurrence via bijection τ from ℕ^N to ℕ
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Projecting ℕ^N onto ℕ via a bijection τ does not generally yield
    a fixed-order linear recurrence for the reindexed cumulative sums, because τ maps
    different integers to arbitrary points in ℕ^N, destroying the recurrence structure
    that scalar congruence theorems depend on.
  span: s:020
- approach: Direct combinatorial casework on compositions for each congruence
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Without the generating-function representation, proving each congruence
    requires direct combinatorial casework on compositions, which does not scale to
    the multi-dimensional vector setting where part sizes are vectors and weights
    are arbitrary functions.
  span: s:027
- approach: Extending scalar binomial congruence proofs (Lucas, Granville, Babbage-type)
    to vectors
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing congruence results for ordinary binomial coefficients modulo
    p and p² relied on scalar divisibility properties of binomial(p, n) that do not
    immediately extend to multi-dimensional weight functions, leaving no direct vector
    generalization.
  span: s:008
operator_interface:
  requires:
  - A weight function f defined on a discrete multi-dimensional lattice N^N with values
    in N
  - A formal power series F(x) = sum f(s) x^s with well-defined coefficient extraction
  - A prime modulus p for modular congruence results
  produces:
  - Closed-form or recursive congruence relations for weighted composition counts
    modulo p and p^2
  - A Lucas-type digit-expansion theorem reducing mod-p computation to base-p digits
    of k and ell
  - Parity and divisibility rules derived from Vandermonde convolution
  conflicts_with:
  - When N > 1, cumulative sums c_f(ell) do not satisfy fixed-order linear recurrences,
    so scalar recurrence-based congruence theorems (e.g., linear-recurrence periodicity)
    do not apply
  - Glaisher-type congruences require p ≡ 1 (mod m_i) for every component m_i, which
    may fail for arbitrary primes
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Encode a multi-dimensional weighted composition count as the coefficient
    extraction of a k-th power of a multivariate generating function, then exploit
    the Frobenius endomorphism modulo p to factor that power into a product of generating
    functions evaluated at p^j-scaled arguments, reducing a single high-power congruence
    to a product of low-power congruences indexed by base-p digits.

    '
  before_state: 'A combinatorial count defined as a sum over all ordered k-tuples
    of multi-dimensional parts summing to a target vector, each part weighted by an
    arbitrary function f, with no known modular structure or recurrence.

    '
  obstacle: 'In multi-dimensional indexing (N > 1), projecting to a single dimension
    destroys any fixed-order linear recurrence, so scalar congruence theorems for
    binomial coefficients (Lucas, Granville) cannot be applied directly; direct combinatorial
    casework does not scale with dimensionality.

    '
  transformation: '(1) Encode the weight function into a multivariate generating function
    F(x). (2) Express the k-th power F(x)^k whose coefficients are the desired counts.
    (3) Apply the Frobenius identity F(x)^p ≡ F(x^p) (mod p) to factor F(x)^k = prod_j
    F(x^{p^j})^{k_j} where k = sum k_j p^j. (4) Extract coefficients digit-by-digit,
    reducing the problem to products of smaller-instance counts. (5) For prime-power
    moduli, apply a cyclic group action on p-part compositions and count fixed points.

    '
  invariant_exploited: 'The Frobenius endomorphism in characteristic p: (sum a_s x^s)^p
    ≡ sum a_s x^{ps} (mod p), which is the algebraic identity that makes the multiscale
    digit decomposition possible. Additionally, the cyclic group action of order p
    on p-tuples with the fixed-point congruence |S| ≡ |Fix(g)| (mod p) provides an
    independent combinatorial route to the same mod-p result.

    '
  cost_paid: 'The generating function F(x) is a formal power series in N variables;
    coefficient extraction requires enumerating vector compositions or performing
    multivariate convolution, which grows combinatorially with k and N. The Lucas-type
    factorization requires base-p digit decomposition of both k and ell, adding O(log_p
    k) factors.

    '
  preconditions:
  - The weight function f maps from a discrete lattice to non-negative integers (so
    that F(x) has non-negative integer coefficients)
  - The modulus p is prime (for Frobenius and group-action arguments)
  - The target vector ell lies in the lattice N^N (non-negative integer components)
  failure_modes:
  - Cumulative sums c_f(ell) over all k do not admit fixed-order linear recurrences
    when N > 1, so periodicity-based congruence methods fail
  - Glaisher-type higher-power congruences require p ≡ 1 (mod m_i) for all components,
    which is a restrictive number-theoretic condition
  - The Frobenius factorization gives mod-p results but does not automatically lift
    to mod p^2 without additional Granville-type corrections
sources:
- id: ARXIV-1704.04964
  title: The Combinatorics of Weighted Vector Compositions
  url: https://arxiv.org/abs/1704.04964
solves:
- P-the-combinatorics-of-weighted-vector-compositions
uses:
- multivariate_generating_function_encoding
- frobenius_modular_factorization
- cyclic_group_action_fixed_point_counting
- vandermonde_convolution_recursion
breaks_obstacle:
- scalar_recurrence_breakdown_in_multidimensional_indexing
- no_direct_modular_congruence_for_vector_compositions
depends_on: []
combines_with:
- W2179438025
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 47.86
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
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
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The extended binomial coefficient $\binom{k}{\ell}_f$ for $f$-weighted vector compositions satisfies a Vandermonde-type convolution identity $\binom{k}{\ell}_f = \sum_{\mathbf{s}}f(\mathbf{s})\binom{k-1}{\ell-\mathbf{s}}_f$, which together with the generating function $F(\mathbf{x})^k = \sum_{\ell}\binom{k}{\ell}_f\mathbf{x}^{\ell}$ unlocks parity rules, Lucas-type congruences mod $p$, and divisibility results for arbitrary weight functions $f:\mathbb{N}^N\to\mathbb{N}$ [s:002][s:008].
- **The Trick:** The key move is to encode $f$ into the power series $F(\mathbf{x})=\sum_{\mathbf{s}}f(\mathbf{s})\mathbf{x}^{\mathbf{s}}$, then exploit the Frobenius identity $F(\mathbf{x})^p \equiv F(\mathbf{x}^p) \pmod{p}$ to factor $F(\mathbf{x})^k$ modulo $p$ and reduce $\binom{k}{\ell}_f$ to products of smaller coefficients, while a cyclic group action on $p$-part compositions gives a combinatorial proof of the mod-$p$ result [s:003][s:008][s:009].
- **Counterfactual:** Without the generating-function representation, proving congruences would require direct combinatorial casework on compositions, which does not extend naturally to the multi-dimensional vector setting where part sizes are vectors in $\mathbb{N}^N$ and weights are arbitrary functions $f$ [s:027][s:028].

## 1. What Was the Problem?
The paper generalizes $f$-weighted integer compositions—where each part of size $s$ appears in $f(s)$ colors—to **weighted vector compositions**, where a vector $\ell\in\mathbb{N}^N$ is decomposed into an ordered sum of vector parts $\mathbf{m}_1+\cdots+\mathbf{m}_k=\ell$, each part $\mathbf{m}$ carrying $f(\mathbf{m})$ color choices [s:024][s:025]. The central object is the extended binomial coefficient $\binom{k}{\ell}_f = \sum_{\mathbf{m}_1+\cdots+\mathbf{m}_k=\ell}f(\mathbf{m}_1)\cdots f(\mathbf{m}_k)$, which counts total weight of all $k$-part vector compositions of $\ell$ [s:027]. The problem is to establish congruence properties (parity, mod $p$, mod $p^2$), recurrence relations for cumulative sums $c_f(\ell)=\sum_{k\ge 0}\binom{k}{\ell}_f$, and identities for these coefficients, generalizing known results for ordinary binomial coefficients and $s$-color integer compositions to the vector setting [s:011][s:028].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior congruence results for $s$-color integer compositions and ordinary binomial coefficients operated in the scalar case $N=1$ [s:034]. When $N>1$, the vector structure breaks the fixed-order linear recurrence framework: projecting $\mathbb{N}^N$ onto $\mathbb{N}$ via a bijection $\tau$ does not generally yield a fixed-order linear recurrence for $\tilde{c}_f(n)=c_f(\tau(n))$, because $\tau$ can map different integers to "arbitrary" points in $\mathbb{N}^N$, destroying the recurrence structure [s:020]. Existing congruence results for ordinary binomial coefficients modulo $p$ and $p^2$ had no direct vector generalization, and the combinatorial proofs relied on scalar divisibility properties that do not immediately extend to multi-dimensional weight functions [s:008][s:009].

## 3. What Solution Worked
The solution is a **generating-function approach**: encode the weight function $f$ into the power series $F(\mathbf{x})=\sum_{\mathbf{s}}f(\mathbf{s})\mathbf{x}^{\mathbf{s}}$, so that $F(\mathbf{x})^k = \sum_{\ell}\binom{k}{\ell}_f\mathbf{x}^{\ell}$ [s:008][s:036]. This single identity unlocks all major results:

- **Parity (Theorem 1):** Case analysis on whether $k$ is even/odd and whether $\ell$ has odd entries, using the Vandermonde convolution $\binom{k}{\ell}_f = \sum_{\mathbf{s}}f(\mathbf{s})\binom{k-1}{\ell-\mathbf{s}}_f$ [s:001][s:002].
- **Mod $p$ (Theorem 3):** A cyclic group action (shifting parts right by one position modulo $p$) on $p$-part compositions, with fixed points counted via Lemma 2, gives $\binom{p}{\ell}_f \equiv f(\mathbf{m})\pmod{p}$ if $\ell=p\mathbf{m}$, else $0$ [s:003][s:004].
- **Lucas' theorem (Theorem 5):** Factor $F(\mathbf{x})^k = \prod_{j=0}^r F(\mathbf{x}^{p^j})^{k_j}$ modulo $p$, using the Frobenius identity $F(\mathbf{x})^p\equiv F(\mathbf{x}^p)\pmod{p}$ [s:008][s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the generating function.** Set $F(\mathbf{x})=\sum_{\mathbf{s}}f(\mathbf{s})\mathbf{x}^{\mathbf{s}}$. Then $F(\mathbf{x})^k=\sum_{\ell}\binom{k}{\ell}_f\mathbf{x}^{\ell}$, because expanding the $k$-th power collects all ordered $k$-tuples summing to $\ell$, each weighted by the product of $f$-values [s:027][s:036].
2. **Vandermonde convolution.** Split $k=k_1+k_2$ to get $\binom{k}{\ell}_f=\sum_{\mathbf{s}}f(\mathbf{s})\binom{k_1}{\ell-\mathbf{s}}_f$, which is the key recursive identity for induction arguments [s:002].
3. **Parity proof.** When $k$ is even and $\ell$ has an odd entry, the Vandermonde identity with $k_1=1$ forces every term to pair an odd entry with an even remainder, yielding evenness [s:001].
4. **Mod $p$ via group action.** Define $g$ as cyclic shift of $p$ parts. By Lemma 2 (if $g^p=\text{id}$, then $|S|\equiv|\text{Fix}(g)|\pmod{p}$), fixed points exist only when $\ell=p\mathbf{m}$, giving exactly $f(\mathbf{m})$ fixed points [s:003][s:004].
5. **Lucas' theorem via Frobenius.** Since $F(\mathbf{x})^p\equiv F(\mathbf{x}^p)\pmod{p}$, write $k=\sum k_jp^j$ and factor $F(\mathbf{x})^k=\prod_j F(\mathbf{x}^{p^j})^{k_j}$, reducing $\binom{k}{\ell}_f$ mod $p$ to a sum of products of smaller binomial coefficients [s:008][s:009].
6. **Partial derivatives of $G\circ F$.** The coefficient extraction $[\mathbf{z}^{\ell}](G\circ F)(\mathbf{z})=\sum_n g_n\binom{n}{\ell}_f$ translates Faà di Bruno's formula into a sum over vector compositions, recovering Hardy's multivariate derivative formula [s:035][s:036][s:037].

## 5. Concrete Walkthrough / Core Equation
Let $N=2$, $f((1,0))=1$, $f((0,1))=1$, $f((1,1))=2$, and $f(\mathbf{s})=0$ otherwise. We compute $\binom{3}{(2,1)}_f$ by enumerating all ordered 3-tuples of parts summing to $(2,1)$ [d:toy_check].

The valid parts are $(1,0)$, $(0,1)$, $(1,1)$. We need $\mathbf{m}_1+\mathbf{m}_2+\mathbf{m}_3=(2,1)$. Since $f((0,0))=0$, any composition containing $(0,0)$ contributes weight zero. The only valid compositions use parts from $\{(1,0),(0,1),(1,1)\}$ summing to $(2,1)$ with exactly 3 parts. Three parts each contributing at least total sum 1 gives total sum at least 3, matching $(2,1)$ whose total is 3. So all three parts must have total sum 1, meaning they are each either $(1,0)$ or $(0,1)$. We need two $(1,0)$'s and one $(0,1)$: that gives $\binom{3}{1}=3$ orderings, each with weight $1\cdot1\cdot1=1$, total $3$. Using $(1,1)$ would require the other two parts to sum to $(1,0)$, but one of them would need to be $(0,0)$ with weight $0$. So $\binom{3}{(2,1)}_f=3$ [d:toy_check].

```python
# [d:toy_check]
from itertools import product

f = {(1,0): 1, (0,1): 1, (1,1): 2}

def weighted_vector_comp(k, target):
    """Compute binom(k, target)_f by brute force."""
    parts = list(f.keys())
    total = 0
    for combo in product(parts, repeat=k):
        if sum(c[0] for c in combo) == target[0] and sum(c[1] for c in combo) == target[1]:
            weight = 1
            for c in combo:
                weight *= f[c]
            total += weight
    return total

# Verify binom(3, (2,1))_f = 3
assert weighted_vector_comp(3, (2, 1)) == 3, "Expected 3"

# Verify Vandermonde: binom(3,(2,1))_f = sum_s f(s)*binom(2,(2,1)-s)_f
lhs = weighted_vector_comp(3, (2, 1))
rhs = 0
for s, w in f.items():
    diff = (2 - s[0], 1 - s[1])
    if diff[0] >= 0 and diff[1] >= 0:
        rhs += w * weighted_vector_comp(2, diff)
assert lhs == rhs, f"Vandermonde failed: {lhs} != {rhs}"

# Verify parity theorem: k=3 (odd), binom(3,(2,1))_f mod 2 should be 1
assert lhs % 2 == 1, "Parity check failed"

# Verify mod-p: p=3, ell=(2,1) is NOT of the form 3*m for integer m,
# so Theorem 3 gives binom(3,(2,1))_f ≡ 0 (mod 3)
assert weighted_vector_comp(3, (2, 1)) % 3 == 0, "Mod-p check failed"

# Verify Lucas mod 3: binom(4,(2,1))_f, k=4=1+1*3, ell=(2,1)=(2,1)+0*3
# Lucas: sum over m_0+3*m_1=(2,1) of binom(1,m_0)_f * binom(1,m_1)_f
# Only m_1=(0,0), m_0=(2,1): binom(1,(2,1))_f=0, binom(1,(0,0))_f=0
# So binom(4,(2,1))_f ≡ 0 (mod 3)
lhs4 = weighted_vector_comp(4, (2, 1))
assert lhs4 % 3 == 0, f"Lucas mod-p check failed: {lhs4} % 3 = {lhs4 % 3}"
```

## 6. Verification & Where It Breaks
The framework is verified across multiple independent checks: the Vandermonde convolution identity, the parity theorem, the mod-$p$ theorem, and Lucas' theorem all hold by construction from the generating function $F(\mathbf{x})^k$ [s:008][s:009]. The combinatorial proof of Theorem 3 via cyclic group action is independently confirmed by the algebraic proof using the Frobenius identity, providing cross-validation [s:003][s:004]. The partial derivative formula (Theorem 6) is verified by showing it recovers Hardy's multivariate Faà di Bruno formula via a bijection between vector partitions of $\mathbf{1}_n$ and set partitions of $[n]$ [s:040][s:041].

**Where it breaks:** The congruence results for sums $c_f(\ell)$ (Section 3) rely on linear recurrences that only have fixed order when $N=1$; for $N>1$, no fixed-order recurrence is available, so scalar congruence theorems do not directly apply [s:019][s:020]. The Glaisher-type congruence (Theorem 8) requires $p\equiv 1\pmod{m_i}$ for all components $m_i$ of $\mathbf{m}$, which restricts applicability [s:022]. The $s$-color composition generalization to vectors uses $f(\mathbf{s})=s_1\cdots s_N$, which is a specific choice that may not capture all natural multi-dimensional coloring schemes [s:015].
