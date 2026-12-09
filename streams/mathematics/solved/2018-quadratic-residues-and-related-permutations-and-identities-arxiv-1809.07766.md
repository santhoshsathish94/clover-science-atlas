---
schema_version: '2.1'
id: ARXIV-1809.07766
kind: solved_problem
title: Quadratic residues and related permutations and identities
year: 2018
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: bd422faf49225c9995ab6ffe0f152a44bc437a69289be35aa28a66f7aa4295b0
one_sentence_insight: The sign of the permutation mapping k to k-squared-mod-p on
  quadratic residues equals (-1) raised to (h(-p)+1)/2, tying a combinatorial parity
  to the class number of Q(sqrt(-p)).
the_trick: Evaluate the product of cotangent differences over all pairs of quadratic
  residues, which encodes the permutation sign via the monotonicity of cotangent on
  (0, pi). Then apply Dirichlet's class number formula and Galois theory to express
  this product in terms of h(-p), the class number of the imaginary quadratic field
  Q(sqrt(-p)).
counterfactual: Without the analytic bridge through cotangent products and class number
  formulas, determining the sign would require ad-hoc combinatorial arguments for
  each prime individually, since the parity depends on h(-p) which has no simple modular
  characterization.
enabling_conditions:
- p is an odd prime so that quadratic residues form a well-defined set of size (p-1)/2
- Cotangent is strictly decreasing on (0, pi), converting residue ordering into sign
  information
- Dirichlet's class number formula connects trigonometric products to algebraic invariants
  of Q(sqrt(-p))
- Galois theory of cyclotomic fields provides the algebraic structure to evaluate
  the cotangent product
problem_structure:
  objects: Quadratic residues modulo an odd prime p, the permutation induced by the
    squaring map k -> {k^2}_p on the set {1, ..., (p-1)/2}, and the class number h(-p)
    of the imaginary quadratic field Q(sqrt(-p)).
  unknown: The sign of the permutation sigma defined by sigma(k) = {k^2}_p, equivalently
    (-1)^Inv(sigma), expressed in terms of h(-p) and p mod 8.
  constraints: The squaring map folds the domain (k and p-k map to the same residue),
    so only k = 1, ..., (p-1)/2 are considered. The sign is a global parity invariant,
    not decomposable via local modular arithmetic alone.
  objective: Prove a closed-form formula for the permutation sign as a function of
    the class number h(-p) and the residue class of p modulo 8.
  regime: Finite algebraic number theory for all odd primes p; the formula is exact
    (not asymptotic) and depends on p mod 8 to split cases.
  invariants: The class number h(-p) is an algebraic invariant of Q(sqrt(-p)) independent
    of the permutation construction. The sign of the permutation is a combinatorial
    invariant of the squaring map modulo p.
failed_attempts:
- approach: Zolotarev's lemma and linear permutation sign analysis via Legendre/Jacobi
    symbols
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Standard permutation sign analysis relies on linear maps k -> ak
    where Zolotarev's lemma applies directly, but the quadratic map k -> k^2 folds
    the domain, requiring analysis of the set {k^2}_p rather than a full group permutation,
    making linear techniques insufficient.
  span: s:003
- approach: Direct modular arithmetic to determine the sign
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Simple modular arithmetic determines the product modulo p but fails
    to yield the integer sign (-1)^Inv, because the inversion count is a global combinatorial
    quantity not captured by congruence conditions alone.
  span: s:006
- approach: Elementary congruence arguments connecting inversion parity to h(-p)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The bottleneck is connecting the discrete inversion count to the
    algebraic invariant h(-p), the class number of Q(sqrt(-p)), which does not appear
    in elementary congruences and requires analytic tools to bridge the gap.
  span: s:011
operator_interface:
  requires:
  - A finite set equipped with a nonlinear (quadratic) folding map whose image is
    a permutation of a sorted subset
  - A known analytic formula (e.g., class number formula) linking a product over algebraic
    quantities to a discrete invariant
  - A monotone real-valued function on the domain that faithfully encodes the ordering
    of the target set
  produces:
  - Exact sign (parity) of a combinatorial permutation expressed as a closed-form
    formula in terms of an algebraic invariant (class number)
  - A deterministic evaluation of inversion parity without enumerating inversions
  conflicts_with:
  - Modulus is composite (formula requires prime-specific class number theory)
  - No closed-form analytic formula exists for the relevant algebraic invariant
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce the sign of a nonlinearly-induced permutation to the evaluation
    of a trigonometric product via a monotone encoding, then compute that product
    in closed form using a known analytic identity from algebraic number theory, yielding
    an exact formula for the parity in terms of a class invariant.

    '
  before_state: 'A set of quadratic residues modulo a prime arranged in two orderings
    (ascending vs. image-of-squares), with an unknown sign of the permutation relating
    them; no direct combinatorial formula for the inversion parity is available.

    '
  obstacle: 'The nonlinear (quadratic) folding map prevents application of linear
    permutation sign techniques (e.g., Zolotarev''s lemma for k→ak); the inversion
    count is a discrete combinatorial quantity with no elementary closed form, and
    the target algebraic invariant (class number) does not appear in any simple congruence.

    '
  transformation: '(1) Encode the ordering of residues via a strictly monotone real
    function (cotangent) evaluated at rational multiples of π, converting the discrete
    inversion count into the sign of a product of differences. (2) Evaluate this product
    in closed form by invoking an analytic class-number formula and Galois-theoretic
    congruence counting, reducing the combinatorial sign to an explicit formula in
    the class number.

    '
  invariant_exploited: 'The monotonicity of cotangent on (0,π) faithfully preserves
    the ordering of residues, allowing the sign of a permutation to be read off from
    a product of real differences; Dirichlet''s class number formula provides an exact
    analytic evaluation of that product, bridging discrete combinatorics to algebraic
    invariants.

    '
  cost_paid: 'Requires prior knowledge of the class number h(-p) (or an analytic formula
    for it); the evaluation is non-constructive in the sense that computing h(-p)
    for large primes remains expensive; the method is specific to quadratic fields
    and does not generalize to arbitrary algebraic invariants without an analogous
    analytic formula.

    '
  preconditions:
  - The modulus must be an odd prime (so that quadratic residues form a well-defined
    set of size (p-1)/2 and class number theory applies)
  - A monotone real encoding of the discrete ordering must exist (here, cotangent
    on (0,π))
  - A closed-form analytic formula must be available for the target algebraic invariant
    (here, Dirichlet's class number formula for Q(√-p))
  failure_modes:
  - For composite modulus, the class number formula does not directly apply and the
    permutation structure is more complex (involves Jacobi symbols and factorization)
  - If no analytic formula exists for the relevant algebraic invariant, the product
    cannot be evaluated in closed form
  - The method is specific to the quadratic map; higher-power maps k→k^m require different
    analytic tools and may not admit a class-number bridge
sources:
- id: ARXIV-1809.07766
  title: Quadratic residues and related permutations and identities
  url: https://arxiv.org/abs/1809.07766
solves:
- P-quadratic-residues-and-related-permutations-and-identiti
uses:
- trigonometric-product-to-sign-bridge
- class-number-formula-evaluation
- galois-theoretic-congruence-counting
breaks_obstacle:
- nonlinear-map-sign-determination
- discrete-inversion-to-algebraic-invariant-gap
depends_on: []
combines_with:
- ARXIV-1809.07881
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 50.61
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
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
    exec_on: eng-07
    box: BoxB
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** For an odd prime $p$, if $a_1 < \dots < a_{(p-1)/2}$ are the quadratic residues among $1, \dots, p-1$, then the sign of the permutation sending $k \mapsto \{k^2\}_p$ on that list is $1$ when $p \equiv 3 \pmod 8$ and $(-1)^{(h(-p)+1)/2}$ when $p \equiv 7 \pmod 8$, where $h(-p)$ is the class number of $\mathbb{Q}(\sqrt{-p})$ [s:001].
- **The Trick:** Evaluate the product $\prod_{1 \le j < k \le (p-1)/2} (\cot \frac{\pi j^2}{p} - \cot \frac{\pi k^2}{p})$ via Dirichlet's class number formula and Galois theory, which pins down the sign [s:001].
- **Counterfactual:** Without this analytic evaluation, the sign would remain an unexplained parity, since $h(-p)$ is known only to satisfy $2 \nmid h(-p)$ for $p \equiv 3 \pmod 4$ and has no elementary closed form [s:011].

## 1. What Was the Problem?
Let $p$ be an odd prime and let $a_1 < \dots < a_{(p-1)/2}$ be all the quadratic residues modulo $p$ among $1, \dots, p-1$ in ascending order [s:001]. The list $\{1^2\}_p, \dots, \{((p-1)/2)^2\}_p$ is a permutation of $a_1, \dots, a_{(p-1)/2}$, and the goal is to determine the sign of this permutation [s:001]. The sign of a permutation $\sigma$ on $\{1, \dots, n\}$ is $(-1)^{\mathrm{Inv}(\sigma)}$, where $\mathrm{Inv}(\sigma) = |\{(i,j) : 1 \le i < j \le n,\ \sigma(i) > \sigma(j)\}|$ [s:002]. The paper also treats related permutations, congruences, and identities, including $\sigma_m$ (inverses mod $m$) and $\tau_m$ (the $\pm 1$ inverse pairing) [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Zolotarev's lemma gives $\mathrm{sign}(\pi_a) = \left(\frac{a}{p}\right)$ for $\pi_a(k) = \{ak\}_p$, and Frobenius extended this to Jacobi symbols for $\pi_a(k) = \{ak\}_n$ on $\{0, \dots, n-1\}$ [s:003]. Pan showed the sign of $\pi_{a*}$ on $\{1, \dots, (n-1)/2\}$, where $ak \equiv \pm r \pmod n$, is given by an explicit formula [s:003]. These results cover linear maps $k \mapsto ak$, not the squaring map $k \mapsto k^2$ restricted to residues [s:005]. For the squaring permutation, the sign is the sign of a product that is easy to determine modulo $p$ but hard to determine as an integer sign [s:006]. The obstruction is that the answer involves $h(-p)$, an invariant of $\mathbb{Q}(\sqrt{-p})$ that does not appear in these elementary permutation arguments [s:011].

## 3. What Solution Worked
The paper evaluates the product $\prod_{1 \le j < k \le (p-1)/2} (\cot \frac{\pi j^2}{p} - \cot \frac{\pi k^2}{p})$ using Dirichlet's class number formula and Galois theory [s:001]. The sign of the permutation is written as $(-1)^{s(p)}$, where $s(p) = |\{(j,k) : 1 \le j < k \le \frac{p-1}{2}\}|$ [s:012]. Theorem 1.3 evaluates the relevant trigonometric products: for $p \equiv 1 \pmod 4$ the value involves $\varepsilon_p$ and $h(p)$, the fundamental unit and class number of $\mathbb{Q}(\sqrt{p})$, while for $p \equiv 3 \pmod 4$ it involves $h(-p)$ [s:010]. Theorem 1.4 then converts this into $\mathrm{sign}(S_p) = (-1)^{s(p)} = (-1)^{t(p)} = (-1)^{(h(-p)+1)/2}$ [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  Fix $p$ odd and list $a_1 < \dots < a_n$ ($n = (p-1)/2$) as the quadratic residues among $1, \dots, p-1$; the list $\{1^2\}_p, \dots, \{n^2\}_p$ permutes them, and its sign is the sign of a product [s:005].
2.  Define $s(p)$ as the number of pairs $1 \le j < k \le \frac{p-1}{2}$ with $\{j^2\}_p > \{k^2\}_p$, so that $\mathrm{sign}(S_p) = (-1)^{s(p)}$ [s:012].
3.  Prove Lemma 2.3: with $r(n) = |\{(j,k) : 1 \le j < k \le \frac{p-1}{2},\ j^2 + k^2 \equiv n \pmod p\}|$, one has $r(0) = (p-1)/4$ if $p \equiv 1 \pmod 4$ and $r(0) = 0$ if $p \equiv 3 \pmod 4$, and $r(n) = \frac{p+1}{2} - \frac{1 + \left(\frac{2}{p}\right)}{2} \cdot \frac{1 + \left(\frac{n}{p}\right)}{2}$ for $n \not\equiv 0$ [s:026].
4.  Use Lemma 2.4 to count pairs $1 \le j < k \le p-1$ with $aj^2 + bjk + ck^2 \equiv n \pmod p$, via the identity $4a(ai^2+bij+cj^2) = (2ai+bj)^2 - \Delta j^2$ with $\Delta = b^2 - 4ac$ [s:029].
5.  Apply Dirichlet's class number formula and Galois theory in Theorem 1.3 to evaluate the trigonometric product, obtaining $h(-p)$ for $p \equiv 3 \pmod 4$ [s:009].
6.  Conclude Theorem 1.4: $\mathrm{sign}(S_p) = (-1)^{s(p)} = (-1)^{t(p)} = (-1)^{(h(-p)+1)/2}$, giving sign $1$ for $p \equiv 3 \pmod 8$ and $(-1)^{(h(-p)+1)/2}$ for $p \equiv 7 \pmod 8$ [s:001].

## 5. Concrete Walkthrough / Core Equation
Take $p = 7$, so $n = (p-1)/2 = 3$ and the quadratic residues among $1, \dots, 6$ are $a_1 = 1, a_2 = 2, a_3 = 4$ [d:toy_check]. The list $\{1^2\}_7, \{2^2\}_7, \{3^2\}_7$ equals $1, 4, 2$, which is a permutation of $1, 2, 4$ [d:toy_check]. The only inversion pair is $(4, 2)$, so $\mathrm{Inv} = 1$ and $\mathrm{sign} = (-1)^1 = -1$ [d:toy_check]. Since $7 \equiv 7 \pmod 8$ and $h(-7) = 1$, the formula $(-1)^{(h(-p)+1)/2} = (-1)^{(1+1)/2} = -1$ agrees [d:toy_check]. Now take $p = 11$: residues are $1, 3, 4, 5, 9$ and the squares are $1, 4, 9, 5, 3$, giving inversions $(4,3), (9,5), (9,3), (5,3)$, so $\mathrm{Inv} = 4$ and $\mathrm{sign} = +1$; here $11 \equiv 3 \pmod 8$, so the theorem predicts sign $1$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def inv_and_sign(p):
    n = (p - 1) // 2
    residues = sorted({(i * i) % p for i in range(1, p)})
    seq = [(i * i) % p for i in range(1, n + 1)]
    assert sorted(seq) == residues, "squares must permute the quadratic residues"
    inv = sum(1 for i in range(n) for j in range(i + 1, n) if seq[i] > seq[j])
    return inv, (-1) ** inv

# p = 7: h(-7) = 1, p = 7 mod 8 = 7 -> predicted sign (-1)^((1+1)/2) = -1
inv7, sign7 = inv_and_sign(7)
assert inv7 == 1 and sign7 == -1
assert sign7 == (-1) ** ((1 + 1) // 2)

# p = 11: 11 mod 8 = 3 -> predicted sign is 1
inv11, sign11 = inv_and_sign(11)
assert sign11 == 1

# p = 3: 3 mod 8 = 3 -> predicted sign is 1
inv3, sign3 = inv_and_sign(3)
assert sign3 == 1

# p = 23: 23 mod 8 = 7, h(-23) = 3 -> predicted sign (-1)^((3+1)/2) = -1
inv23, sign23 = inv_and_sign(23)
assert sign23 == (-1) ** ((3 + 1) // 2)
print("p=7 inv:", inv7, "sign:", sign7, "| p=11 inv:", inv11, "sign:", sign11)
```

## 6. Verification & Where It Breaks
The main theorem is stated for odd primes, with the sign split by $p \bmod 8$: sign $1$ for $p \equiv 3 \pmod 8$ and $(-1)^{(h(-p)+1)/2}$ for $p \equiv 7 \pmod 8$ [s:001]. For $p \equiv 1 \pmod 4$ the evaluation instead involves $\varepsilon_p$ and $h(p)$, the fundamental unit and class number of the real quadratic field $\mathbb{Q}(\sqrt{p})$ [s:010]. Mordell proved that $\left(\frac{p-1}{2}\right)! \equiv (-1)^{(h(-p)+1)/2} \pmod p$ for $p > 3$, and it is known that $2 \nmid h(-p)$ for $p \equiv 3 \pmod 4$ [s:011]. The values of $s(p)$ for the first 2500 odd primes are tabulated in [S18, A319311], and a combinatorial proof that $2 \mid s(p)$ for $p \equiv 3 \pmod 8$ is noted as an open possibility [s:014]. For composite odd $m = \prod p_s^{a_s}$, the analogous statements concern $\mathrm{sign}(\sigma_m)$ and $\mathrm{sign}(\tau_m)$, with conditions on $r$ and the $p_s$ [s:004].
