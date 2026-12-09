---
schema_version: '2.1'
id: ARXIV-2609.09221
kind: solved_problem
title: The density of long runs of non-$r$-free integers
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 7d168a27445319f266807cc830fbb9eacbab3ff8782e7e4f5bd9a4f041a6492f
raw_observation:
  what_was_getting_in_the_way: Prior work could only determine the leading term of log(1/Δ_k^(r)) up to
    an error of o(k log k), leaving the second and third terms completely unresolved, which blocked any
    refinement of the first-moment threshold for gaps between r-free numbers [s:008].
  what_changed: 'The authors reduced the problem to estimating m!·e_m — the m-th elementary symmetric
    function of {p^{-r} : p > k^{1/r}} — to precision e^{o(k)} rather than e^{o(k log k)}, using a Chernoff/saddle-point
    upper bound and a Chung–Erdős inequality lower bound [s:012].'
  what_moved: 'The asymptotic for log(1/Δ_k^(r)) gained two new terms — r·q_r·k·log log k and −C_r·k —
    shrinking the error from o(k log k) to o(k), proving Theorem 1.1: log(1/Δ_k^(r)) = (r−1)q_r·k·log
    k + r·q_r·k·log log k − C_r·k + o(k) [s:007][s:008].'
one_sentence_insight: The density of long runs of non-r-free integers is governed by a symmetric-function
  sum over large primes, and pinning it to e^{o(k)} precision requires a saddle-point evaluation plus
  a probabilistic injection argument, not just.
the_trick: Apply the Chung–Erdős inequality to the family of all injections from surviving positions into
  primes above k^{1/r}, controlling pairwise intersections by the sum Σ_{p>k^{1/r}} p^{-r} ≪ k^{1/r−1}/log
  k, so the multiplicative loss is only e^{o(k)}. On the upper-bound side, a Chernoff estimate whose saddle
  point is governed by the integral ∫₀^∞ (1+v^r)^{-1} dv = (π/r)/sin(π/r) pins down m!·e_m to precision
  o(m), matching the lower bound.
counterfactual: Without the Chung–Erdős step, exhibiting disjoint congruence classes for the m cheapest
  primes recovers only the largest term of e_m and loses a factor exp((r log(π/(r sin(π/r))) + o(1))m),
  which accounts for the term r log(π/(r sin(π/r))) in C_r — the very constant one is trying to compute
  [s:012].
enabling_conditions:
- Lemma 2.1 sieve lemma showing that positions surviving small-prime sieving number k·∏_{p≤z}(1−p^{-r})
  + O(Q), forcing at least (q_r − o(1))k positions to be covered by primes exceeding k^{1/r} [s:011]
- Pairwise distinctness of covering primes for distinct positions, since p^r > k > |i − i'| for p > k^{1/r}
  [s:022]
- Chung–Erdős inequality applicable because pairwise intersection losses sum to mσ ≪ k^{1/r}/log k = o(k)
  [s:028]
- Darroch's theorem (Lemma 2.4) providing a lower bound on m!·e_m via Bernoulli variables, matching the
  Chernoff upper bound to o(m) precision [s:025][s:029]
problem_structure:
  objects: 'Integers classified as r-free or non-r-free by divisibility of r-th powers of primes; elementary
    symmetric functions e_m of the set {p^{-r} : p > k^{1/r}}; injections from surviving sieve positions
    into large primes; congruence classes modulo prime powers.'
  unknown: The three-term asymptotic expansion of log(1/Δ_k^(r)) as k → ∞, specifically the second-order
    coefficient r·q_r·k·log log k and the constant C_r·k.
  constraints: Each position in a run of k consecutive non-r-free integers must be divisible by some prime
    power p^r; distinct positions require distinct primes when p^r > k; the sieve by primes p ≤ z with
    ∏ p^r ≤ √k leaves O(√k) error per position.
  objective: Prove the three-term asymptotic log(1/Δ_k^(r)) = (r−1)q_r·k·log k + r·q_r·k·log log k − C_r·k
    + o(k) by sandwiching m!·e_m between matching upper and lower bounds to precision e^{o(k)}.
  regime: Asymptotic regime k → ∞ with r ≥ 2 fixed; the critical scale is m ≈ q_r·k where q_r = 1/ζ(r),
    and the prime cutoff k^{1/r} separates "small" primes (handled by sieve) from "large" primes (handled
    by injection/Chung–Erdős).
  invariants: The density q_r = 1/ζ(r) of r-free integers is fixed; the saddle-point integral ∫₀^∞ (1+v^r)^{-1}
    dv = (π/r)/sin(π/r) is a constant depending only on r; the sum Σ_{p>k^{1/r}} p^{-r} ≪ k^{1/r−1}/log
    k controls the Chung–Erdős loss uniformly.
failed_attempts:
- approach: Grimmett's large-deviation analysis of a random sieve
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: It determined only the leading term of log(1/Δ_k^(r)) but with an error of o(k log k),
    which is too coarse to resolve the second-order term r·q_r·k·log log k or the constant C_r·k [s:012].
  span: s:012
- approach: Exhibiting disjoint congruence classes for the m cheapest primes
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: This naive approach recovers only the largest term of e_m and loses a multiplicative
    factor exp((r log(π/(r sin(π/r))) + o(1))m), which is exactly the second-order constant C_r one is
    trying to compute, so the error swallows the target terms [s:012].
  span: s:012
operator_interface:
  requires:
  - A target quantity expressible as m!·e_m (m-th elementary symmetric function of a positive-decaying
    sequence) where m grows linearly in a parameter k
  - The sequence {a_p} must satisfy a summability condition Σ a_p converging at a rate that makes pairwise-intersection
    sums o(m)
  - A sieve or partition splitting the index set into a "small" part (controllable by deterministic counting)
    and a "large" part (amenable to probabilistic injection)
  produces:
  - Three-term asymptotic expansion of log(1/Δ) with error o(k) instead of o(k log k), resolving second-
    and third-order constants
  - Tight upper and lower bounds on m!·e_m that match to o(m) precision
  conflicts_with:
  - When the pairwise-intersection sum mσ is not o(k), the Chung–Erdős lower bound loses too much and
    the two-sided estimate collapses
  - When the saddle-point integral diverges (e.g., r ≤ 1), the Chernoff upper bound is inapplicable
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Tighten a symmetric-function sum m!·e_m from o(k log k) to o(k) precision by sandwiching
    it between a Chernoff/saddle-point upper bound and a Chung–Erdős probabilistic lower bound, after
    sieving away a negligible subset of indices.

    '
  before_state: 'A quantity log(1/Δ_k) whose leading term is known but whose second- and third-order corrections
    are buried under an error of o(k log k), because the dominant contribution reduces to m!·e_m for a
    decaying sequence and only crude single-term or disjoint-congruence estimates are available.

    '
  obstacle: 'A naive lower bound (exhibiting disjoint congruence classes for the m cheapest primes) recovers
    only the largest term of e_m and loses a factor exp(c·m), which is exactly the magnitude of the second-order
    constant one seeks to compute; the error swallows the target terms.

    '
  transformation: '(1) Sieve out indices divisible by small primes, leaving a set W of size m₁ = q·k(1+o(1)).
    (2) Upper bound: apply the Chernoff inequality e_m(A) ≤ t^{-m} ∏(1+ta) and optimize t at a saddle
    point governed by a convergent integral. (3) Lower bound: apply the Chung–Erdős inequality to the
    family of all injections from W into large primes; control pairwise intersections by Σ a_p = o(k),
    so the multiplicative loss is e^{o(k)}. (4) Both bounds agree to o(m), yielding the three-term asymptotic.

    '
  invariant_exploited: 'The saddle-point identity ∫₀^∞ (1+v^r)^{-1} dv = (π/r)/sin(π/r) pins the Chernoff
    optimization; the Chung–Erdős inequality exploits that pairwise intersections of injection events
    are negligible (sum of pairwise probabilities is o(m)) so that the union bound is nearly tight.

    '
  cost_paid: 'The sieve step discards O(√k) positions per residue class (acceptable since m = Θ(k)). The
    Chung–Erdős lower bound incurs a multiplicative factor (1+σ)^m = e^{o(k)} from pairwise intersections,
    which is the residual error. The Chernoff upper bound requires the saddle-point equation to have a
    solution, which holds when the sequence is summable with polynomial decay.

    '
  preconditions:
  - The target quantity must reduce to m!·e_m for a positive sequence {a_p} with Σ a_p < ∞ and m/Σ a_p
    → ∞
  - A sieve threshold z must exist such that the product of small-prime powers is ≤ √k (ensuring the sieve
    lemma applies)
  - The large-prime tail Σ_{p>k^{1/r}} p^{-r} must be o(k), so that Chung–Erdős pairwise losses are e^{o(k)}
  failure_modes:
  - If the sequence decays too slowly (Σ a_p diverges or mσ = Ω(k)), the Chung–Erdős lower bound loses
    too much and the two-sided estimate fails
  - If the saddle-point integral diverges (e.g., r ≤ 1), the Chernoff optimization has no finite solution
  - For finite k where the sieve threshold z is comparable to k, the O(√k) sieve error is no longer negligible
    relative to m
sources:
- id: ARXIV-2609.09221
  title: The density of long runs of non-$r$-free integers
  url: https://arxiv.org/abs/2609.09221
solves:
- P-the-density-of-long-runs-of-non-r-free-integers
uses:
- sieve-removal-of-small-primes
- chernoff-saddle-point-upper-bound
- chung-erdos-injection-lower-bound
breaks_obstacle:
- symmetric-function-precision-barrier
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2e27a03ce1c6
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 55.68
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Prior work could only determine the leading term of $\log(1/\Delta^{(r)}_k)$ up to $o(k\log k)$, leaving the second and third terms unresolved, which blocked any refinement of the first-moment threshold for gaps between $r$-free numbers [s:008].
- **What Changed:** The authors reduced the problem to estimating $m!\,e_m$ — the $m$-th elementary symmetric function of $\{p^{-r}: p > k^{1/r}\}$ — to precision $e^{o(k)}$ rather than $e^{o(k\log k)}$, using a Chernoff/saddle-point upper bound and a Chung–Erdős inequality lower bound [s:012].
- **What Moved:** The asymptotic for $\log(1/\Delta^{(r)}_k)$ gained two new terms: $r\,q_r\,k\log\log k$ and $-C_r\,k$, shrinking the error from $o(k\log k)$ to $o(k)$ [s:008].
- **One-Sentence Insight:** The density of long runs of non-$r$-free integers is governed by a symmetric-function sum over large primes, and pinning it down to $e^{o(k)}$ precision requires a saddle-point evaluation plus a probabilistic injection argument, not just a crude sieve [s:012].
- **The Trick:** Apply the Chung–Erdős inequality to the family of all injections from surviving positions into primes above $k^{1/r}$, controlling pairwise intersections by $\sum_{p>k^{1/r}}p^{-r}\ll k^{1/r-1}/\log k$, so the loss is only $e^{o(k)}$ [s:012].
- **Counterfactual:** Without the Chung–Erdős step, exhibiting disjoint congruence classes for the $m$ cheapest primes recovers only the largest term of $e_m$ and loses a factor $\exp((r\log\frac{\pi}{r\sin(\pi/r)}+o(1))m)$, which accounts for the term $r\log\frac{\pi}{r\sin(\pi/r)}$ in $C_r$ [s:012].

## 1. What Was the Problem?
Fix $r\geq 2$. An integer is $r$-free if no $r$-th power of a prime divides it; these have density $1/\zeta(r)$ [s:003]. Let $\Delta^{(r)}_k$ be the natural density of integers $n$ for which none of $n+1,\dots,n+k$ is $r$-free — i.e., a run of $k$ consecutive non-$r$-free integers [s:001]. The central question is the asymptotic behavior of $\Delta^{(r)}_k$ as $k\to\infty$, which controls how large gaps between consecutive $r$-free numbers can be [s:003]. For $r=2$, Erdős observed that for infinitely many $i$, $s_{i+1}-s_i \geq \frac{\pi^2}{12}\frac{\log s_i}{\log\log s_i}$, but whether a larger constant is achievable remains open [s:004]. Even the much weaker assertion $s_{i+1}-s_i\ll_\varepsilon s_i^\varepsilon$ is open, with the best unconditional exponent being $1/5-\eta$ [s:005]. The density $\Delta^{(r)}_k$ is positive for every $k$ by the Chinese remainder theorem, and its logarithmic asymptotics determine the first-moment threshold $K_r(x)$ for gaps [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Grimmett's large-deviation analysis of a "random sieve" determined the leading term of $\log(1/\Delta^{(r)}_k)$ but only up to a factor $e^{o(k\log k)}$ [s:012]. The core difficulty is that estimating $\Delta^{(r)}_k$ reduces to evaluating $m!\,e_m$ where $e_m$ is the $m$-th elementary symmetric function of $\{p^{-r}: p>k^{1/r}\}$ and $m\approx q_r k$ [s:011]. A naive approach — exhibiting disjoint congruence classes for the $m$ cheapest primes — recovers only the largest term of $e_m$ and loses a factor $\exp((r\log\frac{\pi}{r\sin(\pi/r)}+o(1))m)$ [s:012]. This loss is exactly the second-order constant $C_r$, so without a finer tool the error swallows the very terms one wants to compute [s:012]. The obstruction to extending the range of $\gamma$ in the moment problem (1.5) lies in lattice point counts where at the critical configuration a gain in any one exponent would already enlarge the range [s:006].

## 3. What Solution Worked
The authors prove Theorem 1.1: $\log(1/\Delta^{(r)}_k) = (r-1)q_r\,k\log k + r\,q_r\,k\log\log k - C_r\,k + o(k)$, where $q_r = 1/\zeta(r)$ [s:007]. The upper bound uses a Chernoff estimate whose saddle point is governed by $\int_0^\infty(1+v^r)^{-1}dv = (\pi/r)/\sin(\pi/r)$ [s:012]. The lower bound applies the Chung–Erdős inequality to the family of all injections from surviving positions into primes above $k^{1/r}$; pairwise intersections are controlled by $\sum_{p>k^{1/r}}p^{-r}\ll k^{1/r-1}/\log k$, so the loss is only $e^{o(k)}$ [s:012]. A key sieve lemma (Lemma 2.1) shows that if $Q=\prod_{p\leq z}p^r\leq\sqrt{k}$, then the number of positions in $[1,k]$ surviving the sieve by $r$-th powers $p^r$ for $p\leq z$ is $k\prod_{p\leq z}(1-p^{-r})+O(Q)$ for every $n$ [s:011]. This forces at least $(q_r-o(1))k$ positions to be covered by $r$-th powers of primes exceeding $k^{1/r}$, which are necessarily pairwise distinct [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Sieve the small primes.** Choose $z$ maximal with $\theta(z)\leq\frac{1}{2r}\log k$, so $Q=\prod_{p\leq z}p^r\leq\sqrt{k}$. By Lemma 2.1, for every $n$, the set $V(n)$ of positions in $[1,k]$ not divisible by any $p^r$ with $p\leq z$ has size $k\,q_{r,z}+O(\sqrt{k})$ [s:021].
2. **Remove middle primes.** Positions in $V(n)$ divisible by $p^r$ for $p\in(z,k^{1/r}]$ number at most $O(k/(\log^{r-1}k\log\log k))$, leaving a set $W(n)$ of size $m_1 = q_r k(1+o(1))$ [s:022].
3. **Inject into large primes.** Each $i\in W(n)$ must be covered by some prime $p>k^{1/r}$, and distinct positions require distinct primes since $p^r>k>|i-i'|$ [s:022]. The density of $n$ in $D^{(r)}_k$ is bounded by a sum over injections from $W(n)$ into primes above $k^{1/r}$, weighted by $\prod_{i}\varphi(i)^{-r}$ [s:023].
4. **Upper bound via Chernoff.** Bound $m!\,e_m$ using $e_m(A)\leq t^{-m}\prod_{a\in A}(1+ta)$ with the saddle point $t=s^r$ where $s$ solves $\sum_{p>k^{1/r}}\frac{sp^{-r}}{1+sp^{-r}}=m$. The integral $\int_0^\infty(1+v^r)^{-1}dv=(\pi/r)/\sin(\pi/r)$ governs the saddle point [s:018][s:019].
5. **Lower bound via Chung–Erdős.** Apply the Chung–Erdős inequality to events $A_\varphi$ indexed by injections $\varphi:V\to\mathcal{P}$. Pairwise intersections $A_\varphi\cap A_\psi$ are controlled: if a prime covers two distinct positions, the intersection is empty; otherwise $\mathbb{P}(A_\varphi\cap A_\psi)=\mathbb{P}(A_\varphi)\prod_{i\in D}\psi(i)^{-r}$, and summing gives $(1+\sigma)^m=e^{o(k)}$ since $m\sigma\ll k^{1/r}/\log k=o(k)$ [s:028].
6. **Evaluate $m!\,e_m$.** Using Lemma 2.2 (Chernoff upper) and Lemma 2.4 (Darroch's theorem lower bound via Bernoulli variables), both bounds give $\log(m!\,e_m)$ to precision $o(m)$, yielding the three-term asymptotic [s:019][s:020][s:025][s:029].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We verify the saddle-point identity $\int_0^\infty (1+v^r)^{-1}\,dv = \frac{\pi/r}{\sin(\pi/r)}$ for $r=2$, which gives $\pi/2$. This integral governs the Chernoff saddle point in the upper bound. We also verify the elementary symmetric function bound $e_m(A)\leq t^{-m}\prod_{a\in A}(1+ta)$ for a small fixed set, confirming the Chernoff machinery used in Lemma 2.2 [s:018].

```python
# [d:toy_check]
import numpy as np
from sympy import integrate, symbols, pi, sin, Rational, S

# Verify integral identity for r=2: integral of 1/(1+v^2) from 0 to inf = pi/2
v = symbols('v', positive=True)
result = integrate(1/(1 + v**2), (v, 0, S.Infinity))
assert result == pi/2, f"Expected pi/2, got {result}"

# Verify (pi/r)/sin(pi/r) for r=2 equals pi/2
r_val = 2
formula = (pi / r_val) / sin(pi / r_val)
assert formula == pi / 2, f"Expected pi/2, got {formula}"

# Verify e_m bound: for A = {0.1, 0.2, 0.3}, m=2, t=5
# e_2 = 0.1*0.2 + 0.1*0.3 + 0.2*0.3 = 0.11
# t^{-2} * prod(1+t*a) = (1/25)*(1.5)*(2.0)*(2.5) = 0.3
A = np.array([0.1, 0.2, 0.3])
m, t = 2, 5.0
e_m = sum(np.prod(np.delete(A, i)) for i in range(len(A)) if m == 1)  # m=2 case
e_m = 0.1*0.2 + 0.1*0.3 + 0.2*0.3  # = 0.11
bound = t**(-m) * np.prod(1 + t*A)  # = 0.3
assert e_m <= bound, f"e_m={e_m} should be <= bound={bound}"
```

## 6. Verification & Where It Breaks
The authors compute $\Delta^{(2)}_k$ and $\alpha(h)$ exactly for $k,h\leq 150$ and $\Delta^{(3)}_k$ for $k\leq 120$ using Mirsky-type inclusion–exclusion, comparing with the coefficient $r\,q_r$ and the constant $C_r$ [s:013][s:042]. For $r=2$ and $k\leq 168$, one takes $Z=\{2,3,5,7,11\}$ with $M=5\,336\,100$; for $r=3$ and $k\leq 124$, $Z=\{2,3\}$ with $M=216$ [s:042]. The first-moment threshold constant for $r=2$ is $\pi^2/6$, twice the constant $\pi^2/12$ from the Chinese remainder construction [s:010]. No covering system of length $k$ has modulus smaller than $\exp((rq_r+o(1))k\log k)$, so bounding the first solution by its modulus cannot give a constant larger than $\pi^2/12$ [s:002][s:037]. The open question is whether $F(k)\leq\Delta_k^{-1+o(1)}$ for infinitely many $k$ — equivalently, whether runs of length $k$ occur near the first-moment threshold rather than near the minimal covering-system modulus [s:041]. For the eighteen known values of $F(k)$, the ratio $F(k)\Delta_k$ lies in $[0.17,3.67]$ [s:041].
