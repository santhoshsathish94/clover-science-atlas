---
schema_version: '2.1'
id: ARXIV-1901.08423
kind: solved_problem
title: Sharp upper bounds for fractional moments of the Riemann zeta function
year: 2019
streams:
- mathematics
solved_by: Winston Heap, Maksym Radziwill, Kannan Soundararajan
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: d66da397b22ffb820fcf529e69b33c335ff7356b493df1bb1c6256d3e3b8e711
one_sentence_insight: Sharp upper bounds for all fractional moments of the Riemann
  zeta function up to the fourth power follow from a single known asymptotic via a
  propagation principle.
the_trick: 'The proof exploits a propagation principle: if an asymptotic formula for
  a particular moment can be established with a little room to spare, then sharp upper
  bounds automatically follow for all smaller moments. This is combined with the known
  twisted fourth moment asymptotic of ζ(s) (from Hughes-Young and Bettin-Bui-Li-Radziwiłł)
  and a sequence of Dirichlet polynomial approximants that replace ζ(1/2+it)^α for
  most t, reducing fractional-moment computations to tractable short Dirichlet polynomial
  arithmetic. Young''s inequality with conjugate exponents p = 4/(2k) and q = 4/(4-2k)
  then splits each fractional moment into a product of integer moments that can be
  bounded.'
counterfactual: Without the twisted fourth moment asymptotic, the method lacks the
  precise integer-moment input needed to close the bound for all k in [0,2] simultaneously,
  leaving the continuous range between the discrete points k = 1/n and k = 1+1/n unresolved.
  The propagation principle alone is insufficient without a sharp enough asymptotic
  at the top of the range to anchor the downward interpolation.
enabling_conditions:
- An asymptotic formula for the fourth moment of ζ(s) twisted by short Dirichlet polynomials
  (Hughes-Young, Bettin-Bui-Li-Radziwiłł) providing the anchor moment with room to
  spare.
- A Dirichlet polynomial approximation scheme N_j(s;α) that replaces ζ(1/2+it)^α for
  most t with error bounded by e^{-250P_j}, reducing fractional powers to computable
  short polynomials of length ≤ T^{1/10}.
- Young's inequality with conjugate exponents p = 4/(2k), q = 4/(4-2k) to decompose
  fractional moments into products of integer moments for k in [0,2].
- Tight control of the exceptional set where |P_v(s)| > 50P_v, handled by summing
  over all such v and applying Young's inequality with a supporting lemma.
problem_structure:
  objects: The Riemann zeta function ζ(s) evaluated on the critical line s = 1/2 +
    it, its fractional powers ζ(1/2+it)^α for real α, Dirichlet polynomial approximants
    N_j(s;α), and the twisted fourth moment involving coefficients a(n) and a smooth
    test function Φ.
  unknown: Sharp upper bounds of the form I_k(T) ≪_k T(log T)^{k²} for all real k
    in [0,2], matching the known lower bounds.
  constraints: Asymptotic formulae for I_k(T) are known only at k = 1 and k = 2; prior
    upper bounds exist only at isolated points k = 1/n and k = 1+1/n; the conjugate
    exponent q = 4/(4-2k) must remain positive, restricting k < 2; Dirichlet polynomial
    approximants are valid only for most t (outside a controlled exceptional set).
  objective: Prove that I_k(T) ≪_k T(log T)^{k²} for all real 0 ≤ k ≤ 2 and T ≥ 10,
    closing the gap between previously known discrete upper bounds.
  regime: Asymptotic regime T → ∞ with k fixed in [0,2]; the problem is purely analytic
    and lives on the critical line of the zeta function.
  invariants: The lower bound I_k(T) ≫_k T(log T)^{k²} holds for all k ≥ 1 unconditionally
    (and k ≥ 0 under RH), so the exponent k² in the log-power is the correct invariant
    target; the twisted fourth moment asymptotic provides a fixed anchor whose growth
    rate does not change with k.
failed_attempts:
- approach: Direct computation of moments at non-integer k using classical moment
    methods
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Direct moment computations become intractable for non-integer k because
    the standard tools for computing moments of ζ(s) rely on integer-power expansions
    and multiplicative structure that does not extend smoothly to fractional exponents,
    leaving no method to fill in the continuous range between known discrete values.
  span: s:002
- approach: Isolated-point upper bounds via Heath-Brown (k = 1/n) and Bettin-Chandee-Radziwiłł
    (k = 1+1/n)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Upper bounds were established only at isolated discrete points k
    = 1/n and k = 1+1/n for natural numbers n, and no method existed to propagate
    these bounds across the full continuous interval [0,2], because the available
    tools for twisted moments were not sharp enough to constrain all intermediate
    values simultaneously.
  span: s:002
- approach: Prior techniques without a propagation principle linking known asymptotics
    to smaller moments
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior techniques could not leverage a known asymptotic at one moment
    to constrain all smaller moments simultaneously, lacking the conceptual framework
    (later supplied by Radziwiłł and Soundararajan) that a sharp asymptotic with room
    to spare at one moment implies sharp upper bounds at all smaller moments.
  span: s:003
operator_interface:
  requires:
  - A known asymptotic (or sharp upper bound) for a single integer-order moment of
    the target quantity, with room to spare
  - A family of short-length polynomial approximants that faithfully represent fractional
    powers of the target on a density-one subset
  - Conjugate exponents p, q satisfying 1/p + 1/q = 1 with p > 1 (i.e., the target
    fractional exponent strictly less than the known integer moment order)
  - An exceptional set whose contribution is negligible under the chosen approximation
    cutoff
  produces:
  - Sharp upper bounds of the form T(log T)^{k^2} for all real fractional moments
    in [0, k_max] where k_max is the order of the known asymptotic
  - A continuous family of bounds parameterized by the fractional exponent, filling
    gaps between previously isolated integer-order results
  conflicts_with:
  - Target fractional exponent >= the order of the available known asymptotic (conjugate
    exponent becomes undefined or negative)
  - No known asymptotic exists at any integer moment order to serve as the propagation
    anchor
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce sharp upper bounds for all fractional-order moments in a
    continuous interval to a single known integer-order moment asymptotic by splitting
    fractional powers via conjugate-exponent Young''s inequality and approximating
    fractional powers of a multiplicative object by short polynomial approximants
    on a density-one subset.

    '
  before_state: 'Sharp upper bounds are known only at isolated discrete values of
    a continuous moment parameter (e.g., k = 1/n and k = 1 + 1/n for natural n), with
    no method to fill the continuous gaps between these values.

    '
  obstacle: 'Direct computation of fractional-order moments is intractable; no existing
    technique propagates a known bound at one moment order to constrain all smaller
    fractional orders simultaneously, leaving a dense set of unresolved parameter
    values.

    '
  transformation: '(1) Construct a sequence of short Dirichlet polynomial approximants
    that replace fractional powers of the target multiplicative function on a density-one
    subset of the domain. (2) Apply Young''s inequality with conjugate exponents p
    = k_max/k and q = k_max/(k_max - k) to split each fractional moment into a product
    of integer-order moments. (3) Use a known asymptotic at the anchor integer moment
    order to bound the resulting expression, propagating sharp upper bounds to all
    fractional orders below the anchor.

    '
  invariant_exploited: 'The arithmetic-geometric mean inequality (Young''s inequality)
    ab ≤ a^p/p + b^q/q for conjugate exponents, which converts a fractional-power
    product into a sum of integer-power terms; combined with the multiplicative structure
    of the target function that permits faithful short-polynomial approximation on
    a density-one set.

    '
  cost_paid: 'An exceptional set where the polynomial approximation fails (controlled
    by a cutoff parameter P_j growing super-exponentially); the approximation error
    on the density-one set is bounded by e^{-250P_j}; the method requires a known
    asymptotic at the anchor integer moment order with room to spare, and the bound
    does not extend beyond that anchor order.

    '
  preconditions:
  - A known asymptotic formula (or sharp upper bound with room to spare) exists for
    at least one integer-order moment in the target family
  - The target quantity admits a multiplicative decomposition enabling short polynomial
    approximation of fractional powers
  - The conjugate exponent pair (p, q) is well-defined, requiring the target fractional
    exponent to be strictly less than the anchor integer moment order
  - The exceptional set (where polynomial approximation fails) has negligible measure
    under the relevant averaging
  failure_modes:
  - Target fractional exponent reaches or exceeds the anchor integer moment order,
    causing the conjugate exponent q to become undefined or negative
  - No known asymptotic exists at any integer moment order to serve as the propagation
    anchor
  - The multiplicative structure is too complex for short polynomial approximants
    to capture fractional powers on a density-one set within the required error tolerance
sources:
- id: ARXIV-1901.08423
  title: Sharp upper bounds for fractional moments of the Riemann zeta function
  url: https://arxiv.org/abs/1901.08423
solves:
- P-sharp-upper-bounds-for-fractional-moments-of-the-riemann
uses:
- youngs_conjugate_exponent_splitting
- dirichlet_polynomial_approximation
- twisted_moment_asymptotic_propagation
breaks_obstacle:
- fractional_moment_interpolation_gap
- non_integer_power_direct_computation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f787da19e36b
  domain_engineer:
    role: eng-00
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 72.32
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-13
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
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Sharp upper bounds for the $2k$-th moment of the Riemann zeta function on the critical line hold for all real $0 \leqslant k \leqslant 2$, improving on earlier work of Ramachandra, Heath-Brown, and Bettin-Chandee-Radziwiłł [s:001].
- **The Trick:** The proof combines the principle that if asymptotics for a particular moment can be established with a little room to spare, then sharp upper bounds may be obtained for all smaller moments, together with knowledge of the fourth moment of $\zeta(s)$ twisted by short Dirichlet polynomials [s:003].
- **Counterfactual:** Without the twisted fourth moment asymptotic (from Hughes-Young and Bettin-Bui-Li-Radziwiłł), the method would lack the precise input needed to close the bound for all $k$ in $[0,2]$ simultaneously, leaving the range between $k=1/n$ and $k=1+1/n$ unresolved [s:002].

## 1. What Was the Problem?
The central problem is understanding the behavior of the moments $I_k(T) = \int_T^{2T} |\zeta(\tfrac{1}{2}+it)|^{2k}\,dt$ for real $k > 0$ as $T$ is large [s:002]. Asymptotic formulae are known only for $k=1$ and $k=2$, and these remain the only situations where an asymptotic is known [s:002]. Lacking an asymptotic, much work has focused on obtaining sharp upper and lower bounds of the form $T(\log T)^{k^2}$ [s:002]. Lower bounds $I_k(T) \gg_k T(\log T)^{k^2}$ are established for all $k \geqslant 1$ unconditionally, and for all $k \geqslant 0$ conditionally on the Riemann Hypothesis [s:002]. The goal is to match these lower bounds with sharp upper bounds for all real $0 \leqslant k \leqslant 2$ [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Upper bounds of the form $I_k(T) \ll_k T(\log T)^{k^2}$ were known only at isolated points: when $k = 1/n$ for natural numbers $n$ (due to Heath-Brown) and when $k = 1 + 1/n$ for natural numbers $n$ (by work of Bettin, Chandee, and Radziwiłł) [s:002]. No method existed to fill in the continuous range between these discrete values. The bottleneck was that direct moment computations become intractable for non-integer $k$, and the available tools for twisted moments were not sharp enough to propagate bounds across the full interval $[0,2]$ [s:002]. The key gap was that prior techniques could not leverage a known asymptotic at one moment to constrain all smaller moments simultaneously [s:003].

## 3. What Solution Worked
The proof is based on the method introduced in Radziwiłł and Soundararajan, which enunciates that if in a family of $L$-values, asymptotics for a particular moment can be established with a little room to spare, then sharp upper bounds may be obtained for all smaller moments [s:003]. Theorem 1 combines these ideas together with knowledge of the fourth moment of $\zeta(s)$ twisted by short Dirichlet polynomials, drawing on the work of Hughes and Young, and Bettin, Bui, Li, and Radziwiłł [s:003]. The approach introduces a sequence of Dirichlet polynomial approximations $\mathcal{N}_j(\tfrac{1}{2}+it;\alpha)$ that replace $\zeta(\tfrac{1}{2}+it)^\alpha$ for most $t$, reducing the problem to computations with short Dirichlet polynomials of length $\leqslant T^{1/10}$ [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define a sequence $T_j$ with $T_1 = e^2$ and iterated logarithm thresholds $P_j$, so that $P_\ell \geqslant 10^4$, $P_{\ell-1} \geqslant \exp(10^4)$, and so on [s:004].
2. Define a multiplicative function $g(n)$ on prime powers by $g(p^r) = 1/r!$, and construct Dirichlet polynomial approximants $\mathcal{N}_j(\tfrac{1}{2}+it;\alpha)$ [s:004].
3. For most $t$, replace $\zeta(\tfrac{1}{2}+it)^\alpha$ by $\prod_{j \leqslant \ell} \mathcal{N}_j(\tfrac{1}{2}+it;\alpha)$, which is a short Dirichlet polynomial of length $\leqslant T^{1/10}$, facilitating computations [s:005].
4. When $|\mathcal{P}_j(s)| \leqslant 50P_j$, use a Taylor approximation to show $\exp(\alpha\mathcal{P}_j(s))$ is well-approximated by $\mathcal{N}_j(s;\alpha)$, with error $\leqslant e^{-250P_j}$ [s:007].
5. Apply Young's inequality $ab \leqslant a^p/p + b^q/q$ with $p = 4/2k$ and $q = 4/(4-2k)$ to bound fractional moments by products of integer moments [s:008].
6. Handle the exceptional set where $|\mathcal{P}_v(s)| > 50P_v$ for some $v$ by summing over all such $v$ and applying Young's inequality and Lemma 1 [s:009].
7. Establish Proposition 3 using the twisted fourth moment asymptotic formula, where coefficients $a(n)$ are given by the Dirichlet polynomial construction and $\Phi$ is a smooth non-negative function supported on $[1/2, 4]$ with $\Phi(x) = 1$ on $[1,2]$ [s:010].
8. Bound the resulting multiple contour integral by exploiting the multiplicative structure and showing $|B_{z_1,z_2,z_3,z_4}(n/(n,m))| \ll 3^r$, completing the proof [s:013].

## 5. Concrete Walkthrough / Core Equation
The key algebraic identity used in the proof is Young's inequality: for non-negative reals $a, b$ and conjugate exponents $p, q$ with $1/p + 1/q = 1$, we have $ab \leqslant a^p/p + b^q/q$ [s:008]. In the paper, this is applied with $p = 4/(2k)$ and $q = 4/(4-2k)$ to split a fractional moment into integer moments [s:008]. Below is a deterministic verification of this inequality for a specific choice of $k$ and fixed values of $a, b$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Young's inequality: ab <= a^p/p + b^q/q for 1/p + 1/q = 1
# Using k = 1.5 => p = 4/(2*1.5) = 4/3, q = 4/(4-3) = 4
k = 1.5
p = 4 / (2 * k)   # p = 4/3
q = 4 / (4 - 2*k)  # q = 4

# Verify conjugate exponents
assert abs(1/p + 1/q - 1.0) < 1e-12, "Conjugate exponents must sum to 1"

# Test with fixed values
a, b = 2.0, 3.0
lhs = a * b
rhs = a**p / p + b**q / q
assert lhs <= rhs + 1e-12, f"Young's inequality violated: {lhs} > {rhs}"

# Test another pair
a2, b2 = 0.5, 1.0
lhs2 = a2 * b2
rhs2 = a2**p / p + b2**q / q
assert lhs2 <= rhs2 + 1e-12, f"Young's inequality violated: {lhs2} > {rhs2}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The result holds for all real $0 \leqslant k \leqslant 2$ and $T \geqslant 10$ [s:003]. The proof relies on three propositions (Propositions 1, 2, and 3) which together yield Theorem 1 [s:006]. Proposition 1 uses Young's inequality and the Taylor approximation bound, valid when $|\mathcal{P}_j(s)| \leqslant 50P_j$ [s:007]. Proposition 3 depends critically on the twisted fourth moment asymptotic from Bettin, Bui, Li, and Radziwiłł, which requires coefficients $a(n)$ with $|a(n)| \ll_\varepsilon n^\varepsilon$ and a smooth test function $\Phi$ supported on $[1/2, 4]$ [s:011]. The method breaks down beyond $k = 2$ because the conjugate exponent $q = 4/(4-2k)$ becomes undefined or negative, and the twisted fourth moment input is no longer sufficient to control higher moments [s:008]. The bound also does not extend to conditional results under the Riemann Hypothesis beyond what Harper achieved, as those require separate machinery [s:002].
