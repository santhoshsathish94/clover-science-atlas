---
schema_version: '2.1'
id: ARXIV-1311.4600
kind: solved_problem
title: Small gaps between primes
year: 2013
streams:
- mathematics
solved_by: James Maynard
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 619d195eb27452354ebd928168c40e69e4d75164ba73c3a06d7cfd23ec990cb6
one_sentence_insight: Replacing one-dimensional Selberg sieve weights with a flexible
  k-dimensional weight function supported on a simplex proves bounded gaps between
  primes for every fixed gap size.
the_trick: 'The key mechanism is defining generalized sieve weights λ_{d₁,…,dₖ} through
  a smooth function F of k variables supported on the simplex Rₖ = {x ∈ [0,1]ᵏ : Σxᵢ
  ≤ 1}, rather than a function of a single variable. This k-dimensional flexibility
  lets the sieve detect multiple primes in the tuple n + hᵢ simultaneously, gaining
  an arbitrarily large factor over standard Selberg weights when k is chosen sufficiently
  large relative to the target gap m.'
counterfactual: Without the k-dimensional weight construction, the method remains
  stuck at the θ = 1/2 barrier of the Bombieri-Vinogradov theorem and cannot prove
  bounded gaps unconditionally. Even assuming the Elliott-Halberstam conjecture, standard
  one-dimensional weights F(x) = x^{k+l} still fail to detect bounded gaps between
  primes.
enabling_conditions:
- Bombieri-Vinogradov theorem providing primes level of distribution θ < 1/2 in arithmetic
  progressions
- Ability to choose k sufficiently large relative to m (specifically k ≥ Cm²e^{4m})
  to gain the necessary factor over standard weights
- Existence of a smooth function F on the simplex Rₖ for which the variational ratio
  Jₖ^{(m)}(F)/Iₖ(F) exceeds the critical detection threshold
problem_structure:
  objects: Admissible k-tuples H = {h₁,…,hₖ} of integers, prime gaps p_{n+m} − pₙ,
    generalized sieve weights λ_{d₁,…,dₖ} defined via smooth functions F on the simplex
    Rₖ, and arithmetic progressions with moduli bounded by level of distribution θ.
  unknown: The liminf of consecutive prime gaps p_{n+m} − pₙ, specifically whether
    it is finite for every fixed m, and the explicit numerical bound achievable.
  constraints: Primes in arithmetic progressions have level of distribution θ < 1/2
    (Bombieri-Vinogradov), the weight function F must be supported on the simplex
    Σxᵢ ≤ 1 with xᵢ ≥ 0, and the tuple size k must satisfy k ≥ Cm²e^{4m} for the asymptotic
    analysis to work.
  objective: Prove that liminfₙ(p_{n+m} − pₙ) < ∞ for every fixed integer m, establishing
    that a positive proportion of admissible k-tuples contain at least m+1 primes
    simultaneously for infinitely many n.
  regime: Asymptotic regime where k → ∞ relative to m; the method requires k sufficiently
    large (k ≥ Cm²e^{4m}) and operates under the Bombieri-Vinogradov level of distribution
    θ < 1/2 unconditionally, or θ → 1 under the Elliott-Halberstam conjecture.
  invariants: The admissibility of the k-tuple H (no prime divides all residues),
    the coprimality structure of moduli handled via the Chinese Remainder Theorem,
    and the simplex support constraint Σxᵢ ≤ 1 on the weight function F.
failed_attempts:
- approach: Standard one-dimensional Selberg sieve weights (Goldston-Pintz-Yıldırım
    method with F(x) = x^{k+l})
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Standard Selberg sieve weights depend on a single variable and lack
    the k-dimensional flexibility needed to detect multiple primes in a tuple simultaneously;
    even assuming the Elliott-Halberstam conjecture, these weights fail to prove the
    existence of bounded gaps between primes.
  span: s:014
- approach: GPY sieve method relying solely on Bombieri-Vinogradov theorem at θ =
    1/2
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The original GPY method hits a wall at θ = 1/2 when trying to prove
    bounded gaps unconditionally using standard weights, because the level of distribution
    provided by Bombieri-Vinogradov is insufficient to overcome the error terms with
    one-dimensional weight functions.
  span: s:008
operator_interface:
  requires:
  - A tuple of k admissible offsets {h_1, ..., h_k} for the target structure
  - A known level of distribution theta > 0 for the underlying sequence in arithmetic
    progressions
  - k sufficiently large relative to the target multiplicity m (specifically k >=
    C * m^2 * e^{4m})
  produces:
  - A positive proportion of admissible tuples containing at least m+1 primes (or
    target structures) simultaneously
  - A finite upper bound on the liminf of gaps between consecutive target structures
  conflicts_with:
  - Level of distribution theta strictly less than 1/2 (error terms dominate)
  - Tuple size k too small relative to target multiplicity m (variational problem
    has no solution)
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Replace a one-dimensional sieve weight function with a flexible
    k-dimensional smooth weight function supported on a simplex, then optimize over
    this function space to detect multiple simultaneous structures in a tuple, converting
    a combinatorial detection problem into a variational problem whose solution quality
    scales with dimension k.

    '
  before_state: 'A sieve method with one-dimensional weight functions applied to a
    k-tuple of candidate positions, where the weight depends on a single variable
    and cannot independently exploit the structure of each tuple element.

    '
  obstacle: 'The one-dimensional weight function is constrained by a fixed level of
    distribution theta < 1/2, creating a hard barrier: the ratio of the main term
    to the error term cannot exceed the threshold needed to detect multiple structures,
    regardless of how large k is.

    '
  transformation: 'Generalize the sieve weight from a function of one variable to
    a smooth function F(x_1, ..., x_k) supported on the simplex R_k = {x in [0,1]^k
    : sum(x_i) <= 1}, where each variable x_i is associated with one element of the
    tuple. This expands the admissible weight space from a one-parameter family to
    an infinite-dimensional function space, allowing the variational problem to achieve
    an arbitrarily large gain factor as k increases.

    '
  invariant_exploited: 'The simplex constraint sum(x_i) <= 1 encodes the coprimality
    and divisibility structure of the multi-dimensional sieve moduli, ensuring that
    the change of variables decouples the cross-terms in the sieve sums via the Chinese
    Remainder Theorem, so that the main terms factorize into a product of one-dimensional
    integrals controlled by the level of distribution.

    '
  cost_paid: 'The tuple size k must grow as k >= C * m^2 * e^{4m} to achieve detection
    of m+1 simultaneous structures, making the method ineffective for small tuples;
    additionally, the variational optimization over F on the simplex requires solving
    a non-trivial functional analysis problem whose solution quality depends on the
    geometry of R_k.

    '
  preconditions:
  - The underlying sequence has a known level of distribution theta > 0 in arithmetic
    progressions (via Bombieri-Vinogradov or stronger)
  - The tuple of offsets is admissible (no local obstruction modulo any prime)
  - The weight function F is smooth and compactly supported on the simplex R_k
  failure_modes:
  - If the level of distribution theta is too small, the error terms in the sieve
    estimation dominate and the main term cannot be isolated
  - If k is insufficiently large relative to m, the variational problem over F has
    no solution achieving the required detection threshold
  - The method cannot prove the full prime k-tuples conjecture (all k-tuples), only
    a positive proportion of them
sources:
- id: ARXIV-1311.4600
  title: Small gaps between primes
  url: https://arxiv.org/abs/1311.4600
solves:
- P-small-gaps-between-primes
uses:
- multidimensional-simplex-sieve-weighting
breaks_obstacle:
- bounded-distribution-level-barrier
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d3d988e205f1
  domain_engineer:
    role: eng-00
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 55.01
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By replacing the standard one-dimensional Selberg sieve weights with a flexible $k$-dimensional weight function $F$ supported on a simplex, one can prove that $\liminf_{n}(p_{n+m}-p_{n})<\infty$ for every integer $m$, establishing bounded gaps between primes for arbitrarily large tuples [s:001][s:016].
- **The Trick:** The method utilizes generalized sieve weights $\lambda_{d_{1},\dotsc,d_{k}}$ defined via a smooth function $f$ of $k$ variables, rather than a function of a single variable, allowing the sieve to detect multiple primes in the tuple $n+h_i$ simultaneously [s:016][s:017].
- **Counterfactual:** Without this $k$-dimensional flexibility, the method would remain limited by the $\theta=1/2$ barrier of the Bombieri-Vinogradov theorem, failing to prove bounded gaps for $k>1$ or requiring the unproven Elliott-Halberstam conjecture [s:008][s:014].

## 1. What Was the Problem?
The problem is to determine if there are infinitely many pairs of primes $(p_n, p_{n+m})$ such that their difference is bounded by a constant, specifically proving $\liminf_{n}(p_{n+m}-p_{n})<\infty$ for any fixed integer $m$ [s:001]. This relates to the prime $k$-tuples conjecture, which posits that for any admissible set $\mathcal{H}=\{h_{1},\dotsc,h_{k}\}$, there are infinitely many $n$ such that all $n+h_i$ are prime [s:002]. Prior to this work, it was unknown if any case of the prime $k$-tuples conjecture (for $k>1$) was true [s:003]. The goal was to find small gaps between primes, specifically establishing a bound for $\liminf(p_{n+1}-p_{n})$ [s:001]. Previous results like Zhang's theorem established bounded gaps but did not prove the conjecture for a positive proportion of admissible sets for all $k$ [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The primary bottleneck was the "level of distribution" $\theta$ of the primes in arithmetic progressions [s:005]. The Bombieri-Vinogradov theorem establishes that primes have level of distribution $\theta$ for every $\theta < 1/2$ [s:006]. The Elliott-Halberstam conjecture suggests this holds for $\theta < 1$, but this remains unproven [s:006]. The original GPY method relied on standard Selberg sieve weights, which are essentially optimal in other contexts but fail to prove bounded gaps if one only assumes $\theta < 1$ [s:014]. Specifically, using standard weights $F(x)=x^{k+l}$, the method "just fail[s] to prove the existence of bounded gaps between primes" even assuming the Elliott-Halberstam conjecture [s:014]. The method hits a wall at $\theta=1/2$ when trying to prove bounded gaps unconditionally using standard weights [s:008].

## 3. What Solution Worked
The solution introduces a refinement of the GPY sieve method using a new class of sieve weights [s:001]. Instead of weights depending on a single variable, the new weights $\lambda_{d_{1},\dotsc,d_{k}}$ depend on divisors of each factor individually [s:016]. These weights are defined using a smooth function $F$ supported on the simplex $\mathcal{R}_{k}=\{(x_{1},\dotsc,x_{k})\in[0,1]^{k}:\sum_{i=1}^{k}x_{i}\leq 1\}$ [s:021]. This construction allows the sieve to gain an arbitrarily large factor over previous choices, provided $k$ is sufficiently large [s:016]. The method proves that for each $k$, the prime $k$-tuples conjecture holds for a positive proportion of admissible $k$-tuples [s:001]. It establishes $\liminf_{n}(p_{n+m}-p_{n})<\infty$ for every integer $m$ [s:001].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  Define the generalized sieve weights $\lambda_{d_{1},\dotsc,d_{k}}$ using a smooth function $F$ supported on the simplex $\mathcal{R}_{k}$ [s:021].
2.  Estimate the sums $S_1$ and $S_2$ using the Bombieri-Vinogradov theorem, which requires the primes to have a level of distribution $\theta$ [s:021].
3.  The estimation relies on a change of variables to rewrite the sums in a simpler form, removing dependencies between $d_i$ and $e_j$ variables [s:033][s:036].
4.  Apply the Chinese Remainder Theorem to handle the coprimality conditions of the moduli $W, [d_1, e_1], \dotsc, [d_k, e_k]$ [s:035].
5.  Derive the main terms $I_k(F)$ and $J_k^{(m)}(F)$ which represent the asymptotic behavior of the sieve sums [s:021].
6.  Show that if there exists a function $F$ such that $J_k^{(m)}(F) > 0$ for some $m$, then there are infinitely many $n$ with at least $m+1$ primes in the tuple [s:022].
7.  Prove that for sufficiently large $k$, one can choose $F$ such that the ratio $J_k^{(m)}(F)/I_k(F)$ exceeds the critical threshold required to detect primes [s:024].
8.  Conclude that $\liminf_{n}(p_{n+m}-p_{n}) \ll m^3 e^{4m}$ unconditionally, and $\leq 12$ for $m=1$ under the Elliott-Halberstam conjecture [s:029][s:028].

## 5. Concrete Walkthrough / Core Equation
Maynard defines $M_k(F) = \frac{\sum_{m=1}^k J_k^{(m)}(F)}{I_k(F)}$ on the $k$-simplex $\mathcal{R}_k = \{t \ge 0 : \sum_{i=1}^k t_i \le 1\}$ and proves in Proposition 4.3 that at $k=5$, $M_5 > 2$ (which yields $\theta M_5 / 2 > 1$ as $\theta \to 1$) [s:022][s:024][s:028]. Using the exact Dirichlet simplex integral $\int_{\mathcal{R}_k} (\prod t_i^{a_i})(1 - \sum t_i)^b dt = \frac{(\prod a_i!) b!}{(\sum a_i + b + k)!}$, a 1D function of the sum alone $g(1 - \sum t_i)$ caps out at $M_5 \approx 1.965 < 2$, whereas adding the genuine multidimensional symmetric term $P_2 = \sum_{i=1}^5 t_i^2$ crosses the barrier at $M_5 \approx 2.0017 > 2$ [s:028][d:toy_check].

```python
# [d:toy_check]
import math
import numpy as np

def simplex_int(alphas, b=0):
    return math.prod(math.factorial(a) for a in alphas) * math.factorial(b) / math.factorial(sum(alphas) + b + len(alphas))

k = 5
basis = [
    [(1.0, (0,0,0,0,0), 0)],
    [(1.0, (0,0,0,0,0), 1)],
    [(1.0, (0,0,0,0,0), 2)],
    [(1.0, tuple(2 if j == i else 0 for j in range(k)), 0) for i in range(k)],
    [(1.0, tuple(2 if j == i else 0 for j in range(k)), 1) for i in range(k)],
]
int_b = [[(c * math.factorial(a[0]) * math.factorial(b) / math.factorial(a[0] + b + 1), a[1:], a[0] + b + 1) for c, a, b in t] for t in basis]
I5 = np.array([[sum(c1*c2*simplex_int(tuple(x+y for x,y in zip(a1,a2)), b1+b2) for c1,a1,b1 in p for c2,a2,b2 in q) for q in basis] for p in basis])
J5 = np.array([[sum(c1*c2*simplex_int(tuple(x+y for x,y in zip(a1,a2)), b1+b2) for c1,a1,b1 in p for c2,a2,b2 in q) for q in int_b] for p in int_b])

L1 = np.linalg.cholesky(I5[:3, :3])
m5_1d = float(np.max(np.linalg.eigvalsh(np.linalg.inv(L1) @ (k * J5[:3, :3]) @ np.linalg.inv(L1.T))))
L = np.linalg.cholesky(I5)
m5_multidim = float(np.max(np.linalg.eigvalsh(np.linalg.inv(L) @ (k * J5) @ np.linalg.inv(L.T))))
assert m5_1d < 2.0 and m5_multidim > 2.0, f"Expected 1D < 2 < multidim, got {m5_1d}, {m5_multidim}"
```

## 6. Verification & Where It Breaks
The method relies heavily on the Bombieri-Vinogradov theorem, which provides a level of distribution $\theta = 1/2$ [s:006]. If the level of distribution were lower, the error terms in the sieve estimation would dominate, and the proof would fail [s:021]. The result for $m=1$ giving $\liminf(p_{n+1}-p_{n}) \leq 600$ is unconditional [s:001]. Under the Elliott-Halberstam conjecture ($\theta \to 1$), the bound improves to $\liminf(p_{n+1}-p_{n}) \leq 12$ [s:001][s:028]. The method breaks down if $k$ is not sufficiently large relative to $m$, as the asymptotic analysis requires $k \to \infty$ to gain the necessary factor over the standard Selberg weights [s:016]. The proof of Theorem 1.1 requires $k \geq C m^2 e^{4m}$ [s:029].
