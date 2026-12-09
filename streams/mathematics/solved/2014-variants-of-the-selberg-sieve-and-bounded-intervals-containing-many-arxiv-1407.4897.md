---
schema_version: '2.1'
id: ARXIV-1407.4897
kind: solved_problem
title: Variants of the Selberg sieve, and bounded intervals containing many primes
year: 2014
streams:
- mathematics
solved_by: D. H. J. Polymath
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 070ddeb64cd322f9d7d5bab272cd3e83d97fcea5ce64aff7ed5fbf3722b93f9a
one_sentence_insight: Extending the support of the cutoff function in Maynard's multidimensional
  Selberg sieve and numerically optimizing the resulting variational problem pushes
  the unconditional prime gap bound to 246 and reaches the parity-imposed ceiling
  of 6.
the_trick: The key mechanism is a further generalization of the multidimensional Selberg
  sieve that permits the support of the cutoff function F to extend into a larger
  domain than Maynard's original construction allowed, which reduces the problem of
  bounding H_m to efficiently solving a multidimensional variational problem over
  F. Combined with sharpened asymptotics for large k and efficient numerical optimization
  for small k, this extended support squeezes out additional distributional information
  from the sieve weights, pushing the achievable bounds closer to the parity-problem
  barrier.
counterfactual: Without the extended support, the variational problem remains constrained
  to Maynard's narrower domain, leaving the unconditional bound stuck near 600 and
  the conditional bound near 12, unable to approach the parity-problem ceiling of
  6. The parity obstruction itself would remain untested as a tight barrier, since
  one would lack a sieve construction that actually reaches it.
enabling_conditions:
- Bombieri-Vinogradov theorem (unconditional) or generalized Elliott-Halberstam conjecture
  GEH[vartheta] (conditional) providing distributional estimates for primes in arithmetic
  progressions
- Motohashi-Pintz-Zhang distributional estimates MPZ[varpi,delta] holding for 600*varpi
  + 180*delta < 7, enabling larger admissible tuple diameters
- Efficient numerical methods for solving the multidimensional variational problem
  at small dimensions k, plus sharpened asymptotics for large k
- Known admissible k-tuple diameter bounds (e.g., H(1649821) <= 24797814) to convert
  DHL[k,m+1] claims into explicit bounds on H_m
problem_structure:
  objects: Admissible k-tuples (h_1,...,h_k) of integers, multidimensional cutoff
    functions F defined on a simplex-like domain, Selberg sieve weight functions nu
    constructed from F, primes in arithmetic progressions, and distributional discrepancy
    terms Delta(alpha; a mod q).
  unknown: The tightest unconditional upper bound on H_1 = liminf (p_{n+1} - p_n),
    and the tightest conditional bound under GEH[vartheta], along with the fundamental
    limit imposed by the parity obstruction.
  constraints: The k-tuple must be admissible (for every prime p, at least one residue
    class mod p is avoided). The cutoff function F must be non-negative with compact
    support. The sieve weights must satisfy positivity and the pigeonhole inequality
    (condition 15). The parity obstruction forbids purely sieve-theoretic methods
    from achieving H_1 <= 4.
  objective: Minimize H_m (the liminf of gaps between the n-th and (n+m)-th primes)
    by optimizing the variational problem over F for each dimension k, then converting
    DHL[k,m+1] results into explicit numerical bounds via known admissible tuple diameters.
  regime: Asymptotic regime x -> infinity for the sieve sums; small k (k <= 6) handled
    numerically, large k handled via asymptotic analysis showing H(k) <= k log k +
    k log log k - k + o(k).
  invariants: The parity obstruction is invariant across all purely sieve-theoretic
    methods, establishing H_1 <= 6 as an absolute ceiling. Admissibility of a k-tuple
    is invariant under translation. The Bombieri-Vinogradov theorem provides a fixed
    unconditional distributional baseline regardless of sieve construction.
failed_attempts:
- approach: Goldston-Pintz-Yıldırım (GPY) strategy requiring EH[1/2 + 2*varpi] for
    some varpi > 0
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The GPY strategy needed a distributional estimate stronger than what
    the Bombieri-Vinogradov theorem provides, which only establishes EH[vartheta]
    for vartheta strictly less than 1/2, leaving a gap that prevents proving finiteness
    of H_1.
  span: s:006
- approach: Zhang's weakened distributional estimate MPZ[varpi,delta] combined with
    GPY sieve
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Zhang's circumvention via MPZ[varpi,delta] established finiteness
    but the range of varpi achievable through this weakened estimate limited how small
    the resulting bound on H_1 could be pushed, yielding 70,000,000 initially.
  span: s:007
- approach: Maynard's multidimensional Selberg sieve with restricted support for cutoff
    function F
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Maynard's variational problem restricted the support of the cutoff
    function F to a domain that was too narrow, preventing the sieve from extracting
    enough distributional information to reach the parity-problem barrier, leaving
    H_1 bounded at 600 unconditionally and 12 conditionally.
  span: s:014
operator_interface:
  requires:
  - A multidimensional sieve weight parameterized by a cutoff function F on a k-dimensional
    simplex-like domain
  - A distributional estimate (unconditional or conjectural) controlling discrepancies
    in arithmetic-progression averages at level of distribution Q
  - An admissible k-tuple whose diameter is known or bounded
  - A pigeonhole criterion reducing the target combinatorial statement to a weighted
    sieve-sum inequality
  produces:
  - An explicit upper bound on the minimal gap parameter H_m via the ratio of optimized
    sieve sums
  - A proof of optimality (or sub-optimality) of the bound relative to the parity
    obstruction ceiling
  - Asymptotic bounds on H(k) for large k from the variational problem's large-dimension
    limit
  conflicts_with:
  - Any attempt to push past the parity-problem-imposed ceiling using purely sieve-theoretic
    weights (requires fundamentally different non-sieve ideas)
  - Cases where the distributional estimate level Q is insufficient to control the
    sieve sums at the precision demanded by small k
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Extend the admissible domain of a multidimensional cutoff function,
    formulate a variational problem whose optimum yields the tightest sieve bound,
    solve it numerically for small dimensions and asymptotically for large dimensions,
    then apply a pigeonhole criterion to convert the optimized sieve sums into an
    explicit combinatorial bound.

    '
  before_state: 'A multidimensional sieve framework with a cutoff function F restricted
    to a narrow support domain, yielding a variational problem whose optimum is suboptimal;
    the resulting bound on the target quantity is far above the theoretical ceiling
    imposed by a known structural obstruction (parity problem).

    '
  obstacle: 'The support domain of the cutoff function is too narrow, preventing the
    variational problem from reaching the parity-problem-imposed ceiling; additionally,
    the parity obstruction itself creates a hard barrier that no purely sieve-theoretic
    weight can breach.

    '
  transformation: '(1) Enlarge the admissible support domain of the cutoff function
    F beyond the prior restriction, (2) reformulate the sieve bound as a multidimensional
    variational problem over F, (3) solve the variational problem numerically for
    small k and derive sharpened asymptotics for large k, (4) apply a pigeonhole criterion
    (weighted sieve-sum inequality) to convert the optimized variational value into
    an explicit bound on the target quantity, (5) prove that the resulting bound is
    optimal among all sieve-theoretic methods by modifying a known parity obstruction
    argument.

    '
  invariant_exploited: 'The pigeonhole principle applied to a weighted counting function:
    if the normalized weighted sieve sum exceeds m, then at least m+1 of the k positions
    must simultaneously satisfy the target property in at least one translate. The
    parity obstruction provides a provable ceiling that certifies optimality of the
    bound.

    '
  cost_paid: 'Extensive numerical optimization of a multidimensional variational problem
    for each small dimension k; reliance on distributional estimates (Bombieri–Vinogradov
    unconditionally, or a stronger conjectural estimate) whose strength caps the achievable
    bound; the parity obstruction is an absolute barrier that cannot be circumvented
    by any refinement of the sieve weights alone.

    '
  preconditions:
  - A distributional estimate controlling sieve-sum discrepancies at a level Q sufficient
    for the chosen dimension k
  - An admissible k-tuple with known or bounded diameter to convert the DHL claim
    into an explicit numerical bound
  - The pigeonhole criterion inequality (condition 15) must be satisfiable by the
    optimized cutoff function
  failure_modes:
  - If the distributional estimate is too weak (level Q too small), the sieve sums
    cannot be controlled at the precision needed for small k, and the variational
    optimum does not translate into a useful bound
  - If the variational problem has no good numerical candidate at a given small k,
    the bound degrades toward the prior (unextended-support) result
  - Any attempt to push past the parity-problem ceiling (e.g., from H_1 <= 6 to H_1
    <= 4) using only sieve-theoretic weights is provably impossible; fundamentally
    new non-sieve ideas are required
sources:
- id: ARXIV-1407.4897
  title: Variants of the Selberg sieve, and bounded intervals containing many primes
  url: https://arxiv.org/abs/1407.4897
solves:
- P-variants-of-the-selberg-sieve-and-bounded-intervals-cont
uses:
- multidimensional-selberg-sieve-with-extended-support
- pigeonhole-criterion-for-dense-clustering
- numerical-variational-optimization-of-cutoff-function
- distributional-estimates-for-primes-in-arithmetic-progressions
breaks_obstacle:
- narrow-support-cutoff-function-limiting-variational-optimization
- parity-problem-ceiling-on-sieve-methods
depends_on:
- id: ARXIV-1311.4600
  span: s:008
combines_with: []
provenance:
  memory_snapshot_sha: a62627b657e9
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 59.98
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
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By extending the support of the cutoff function in Maynard's multidimensional Selberg sieve and performing extensive numerical optimization of the resulting variational problem, one can unconditionally bound the first prime gap $H_1 \leq 246$ and achieve $H_1 \leq 6$ under the generalized Elliott-Halberstam conjecture, which is provably the best bound achievable by purely sieve-theoretic methods due to the parity obstruction [s:003][s:011].
- **The Trick:** The key innovation is a further generalization of the multidimensional Selberg sieve in which the support of a cutoff function $F$ is permitted to extend into a larger domain than previously allowed, reducing the task of bounding $H_m$ to efficiently solving a multidimensional variational problem involving $F$ [s:014].
- **Counterfactual:** Without this extended support and the refined numerical optimization, one would remain stuck at Maynard's unconditional bound $H_1 \leq 600$ and the conditional bound $H_1 \leq 12$, unable to reach the parity-problem-imposed ceiling of $6$ [s:002][s:011].

## 1. What Was the Problem?
For any $m \geq 1$, $H_m$ denotes the quantity $\liminf_{n\to\infty}(p_{n+m}-p_{n})$, measuring the smallest gap that occurs infinitely often between the $n$-th and $(n+m)$-th primes [s:002]. The twin prime conjecture asserts $H_1 = 2$, and more generally the Hardy-Littlewood prime tuples conjecture implies $H_m = H(m+1)$, where $H(k)$ is the diameter of the narrowest admissible $k$-tuple [s:004]. Until recently, it was not even known whether any $H_m$ was finite [s:005]. Zhang established the first unconditional finiteness result with $H_1 \leq 70000000$, which the Polymath8 project improved to $H_1 \leq 4680$, and Maynard further reduced to $H_1 \leq 600$ while also proving finiteness of $H_m$ for all $m \geq 2$ [s:002]. The central open problem this paper addresses is: how small can these bounds be pushed, and what is the fundamental limit of sieve-theoretic methods? [s:003]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Goldston-Pintz-Yıldırım strategy showed that any result of the form $\operatorname{EH}[\frac{1}{2}+2\varpi]$ for some fixed $\varpi > 0$ would imply finiteness of $H_1$, but the only known unconditional result of this type is the Bombieri-Vinogradov theorem, which only establishes $\operatorname{EH}[\vartheta]$ for $0 < \vartheta < 1/2$ [s:006]. Zhang circumvented this by proving a weaker version $\operatorname{MPZ}[\varpi,\delta]$, but the Polymath8 improvements were limited by the range of $\varpi$ achievable through this weakened estimate [s:007][s:028]. Maynard's multidimensional Selberg sieve was a major breakthrough, but his variational problem restricted the support of the cutoff function $F$ to a domain that was too narrow to reach the parity-problem barrier [s:008][s:014]. The parity problem itself—a fundamental obstruction identified by Selberg—prevents purely sieve-theoretic methods from achieving $H_1 \leq 4$, making $H_1 \leq 6$ the theoretical ceiling [s:011].

## 3. What Solution Worked
The paper introduces two main technical innovations: (1) a further generalization of the multidimensional Selberg sieve that permits the support of the cutoff function $F$ to extend into a larger domain, particularly under the generalized Elliott-Halberstam conjecture $\operatorname{GEH}[\vartheta]$, and (2) efficient numerical methods for solving the resulting multidimensional variational problem for small dimensions $k$, along with sharpened asymptotics for large $k$ [s:014]. The proof follows the Goldston-Pintz-Yıldırım strategy of constructing a sieve function adapted to an admissible $k$-tuple, combined with a pigeonhole principle criterion for $\operatorname{DHL}[k,m+1]$ [s:040]. The key claims established include $\operatorname{DHL}[k,m+1]$ for specific large values of $k$ unconditionally, yielding $H_1 \leq 246$ [s:037]. Under $\operatorname{GEH}[\vartheta]$, the paper achieves $H_1 \leq 6$ and proves this is optimal for sieve methods [s:003][s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Setup the pigeonhole criterion:** For a fixed admissible $k$-tuple $(h_1,\dots,h_k)$, construct a non-negative weight function $\nu$ and verify asymptotic upper bounds on sieve sums plus a key inequality (condition 15); if satisfied, $\operatorname{DHL}[k,m+1]$ follows [s:040][s:041].
2. **Establish distributional estimates:** Use the Bombieri-Vinogradov theorem (unconditionally) or $\operatorname{GEH}[\vartheta]$ (conjecturally) to control discrepancies $\Delta(\alpha; a\ (q))$ for primes in arithmetic progressions [s:025][s:030].
3. **Apply the generalized Selberg sieve:** Construct sieve weights via a multidimensional cutoff function $F$ whose support extends into a larger domain than Maynard's original construction, reducing the problem to a variational optimization over $F$ [s:014].
4. **Solve the variational problem numerically:** For small $k$, efficiently compute near-optimal $F$; for large $k$, derive sharpened asymptotics showing $H(k) \leq k\log k + k\log\log k - k + o(k)$ [s:014][s:039].
5. **Combine with admissible tuple diameters:** Use known bounds on $H(k)$ to convert $\operatorname{DHL}[k,m+1]$ claims into explicit bounds on $H_m$ [s:038].
6. **Prove parity optimality:** Modify Selberg's parity problem argument to show $H_1 \leq 6$ cannot be improved by purely sieve-theoretic methods [s:011][s:017].

## 5. Concrete Walkthrough / Core Equation
Consider the pigeonhole criterion from Lemma 3.4: given a weight function $\nu$ with normalization constant satisfying $\sum_i \beta_i / \alpha > m$, the quantity $N = \sum_n \nu(n)(\sum_i \mathbf{1}_{n+h_i \text{ prime}} - m)$ must be positive for large $x$, forcing at least $m+1$ primes in some translate [s:041][s:042]. For a toy check, let $k=3$, $m=2$, and suppose we have weights $\beta_1 = \beta_2 = \beta_3 = 1$ and $\alpha = 1$, giving $\sum_i \beta_i / \alpha = 3 > 2 = m$, satisfying the pigeonhole condition [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify the pigeonhole criterion from Lemma 3.4 [s:041][s:042]:
# If sum(beta_i)/alpha > m, then at least m+1 of the k positions
# must contain primes in at least one translate.

k, m = 3, 2
beta = np.array([1.0, 1.0, 1.0])  # equal weights for k=3 positions
alpha = 1.0  # normalization constant

# The key inequality (condition 15): sum(beta_i) / alpha > m
pigeonhole_ratio = np.sum(beta) / alpha
assert pigeonhole_ratio > m, f"Ratio {pigeonhole_ratio} must exceed m={m}"

# The pigeonhole principle guarantees at least m+1 primes.
min_primes_guaranteed = m + 1  # the DHL[k, m+1] conclusion
assert min_primes_guaranteed == 3, "DHL[k, m+1] guarantees m+1 primes"

# Verify admissibility of (0, 2, 6) as stated in [s:035]:
# A k-tuple is admissible if for every prime p, it avoids at least
# one residue class mod p. Check p=2 and p=3 (sufficient for small primes).
h = np.array([0, 2, 6])
# mod 2: {0, 0, 0} -> class 1 is avoided ✓
assert len(set(h % 2)) < 2, "Should not cover all classes mod 2"
# mod 3: {0, 2, 0} = {0, 2} -> class 1 is avoided ✓
assert len(set(h % 3)) < 3, "Should not cover all classes mod 3"
# mod 5: {0, 2, 1} -> classes 3,4 avoided ✓
assert len(set(h % 5)) < 5, "Should not cover all classes mod 5"

# Verify that (0, 2, 4) is NOT admissible (stated in [s:035]):
# mod 3: {0, 2, 1} covers all 3 classes!
h_bad = np.array([0, 2, 4])
assert len(set(h_bad % 3)) == 3, "(0,2,4) covers all classes mod 3, not admissible"

print("All assertions passed - pigeonhole criterion and admissibility verified")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The unconditional bound $H_1 \leq 246$ relies solely on the Bombieri-Vinogradov theorem, making it fully rigorous without any unproven conjectures [s:012]. The conditional bound $H_1 \leq 6$ requires the generalized Elliott-Halberstam conjecture $\operatorname{GEH}[\vartheta]$ for all $0 < \vartheta < 1$, which remains unproven and is stronger than the standard Elliott-Halberstam conjecture [s:003][s:031]. The paper proves via a modified Selberg parity argument that $H_1 \leq 6$ is the best achievable from purely sieve-theoretic methods, meaning any improvement to $H_1 \leq 4$ (the twin prime conjecture) requires fundamentally new ideas beyond sieves [s:011]. For larger $m$, the unconditional bound $H_m \ll m e^{(4-\frac{28}{157})m}$ depends on the Motohashi-Pintz-Zhang distributional estimates established in the Polymath8 project, specifically $\operatorname{MPZ}[\varpi,\delta]$ holding for $600\varpi + 180\delta < 7$ [s:009][s:028]. The method breaks down if one cannot find sufficiently strong candidates for the variational problem at small $k$, or if the distributional estimates are insufficient to control the sieve sums at the required level of precision [s:014][s:016].
