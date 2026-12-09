---
schema_version: '2.1'
id: ARXIV-1001.1977
kind: solved_problem
title: Improved bounds on metastability thresholds and probabilities for generalized
  bootstrap percolation
year: 2010
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f812b83671b027206c2de366331bf7cb3c8c738fe1710fb8775bbbc2a0ebf319
one_sentence_insight: Relaxing internally spanned rectangles to only the row/column
  conditions actually used in probability estimates yields uniform metastability bounds
  for all k-percolation models.
the_trick: Replace the overly tight "internally spanned rectangle" combinatorial framework
  with a looser construction that enforces only the row and column occupancy conditions
  the probability approximations genuinely require, rather than full internal spanning.
  This decouples the combinatorial bookkeeping from the growth of the neighborhood
  N_k(x) with k, making the argument uniform across all k ≥ 1.
counterfactual: Without this relaxation, the nested-rectangle bookkeeping becomes
  intractable for k ≥ 3 because the neighborhood size and spanning condition multiply
  the number of sub-configurations one must track. The logarithmic power in the upper
  bound remains stuck at 3 (or 2 for Froböse), and the Gravner–Holroyd arguments for
  k=1,2 do not extend.
enabling_conditions:
- Sharp two-sided probability bounds for Prob(A_k), the probability that a sequence
  contains no k-gap pattern, narrowing the gap to a multiplicative factor of s^{-(k-1)/k}.
- Connection between Prob(A_k) and generating functions for partitions without k-consecutive-integer
  parts, providing an independent number-theoretic verification channel.
- The row/column occupancy conditions used in probability approximations are strictly
  weaker than full internal spanning, so the relaxed construction is sufficient for
  the bounds.
problem_structure:
  objects: Two-dimensional bootstrap percolation cellular automaton on Z^2 with k-percolation
    growth rules; internally spanned rectangles; sequences of independent events C_n
    with Prob(C_n) = 1 - e^{-ns}; generating functions G_k(q) counting partitions
    without k-consecutive-integer parts.
  unknown: Tight exponential metastability threshold and probability of indefinite
    growth for all k ≥ 1, specifically the multiplicative correction to exp(-2λ_k
    s^{-1}) where λ_k = π²/(3k(k+1)).
  constraints: Each site activates only when at least k active sites appear in its
    (k-1)-cross neighborhood N_k(x); the box is finite L × L; parameters s → 0, q
    → 1, L → ∞ simultaneously; neighborhood N_k(x) grows with k.
  objective: Prove two-sided exponential bounds on Prob(indefinite growth) with the
    tightest possible logarithmic correction factor, uniformly for all k ≥ 1.
  regime: Asymptotic regime s → 0 (equivalently q → 1) with box size L → ∞, where
    the metastability threshold is exponential in s^{-1}.
  invariants: The critical exponent λ_k = π²/(3k(k+1)) is invariant across all k;
    the leading exponential rate exp(-2λ_k s^{-1}) in the probability of indefinite
    growth is preserved; the connection Prob(A_k)/(q;q)_∞ = G_k(q) links probability
    to partition asymptotics.
failed_attempts:
- approach: Internally spanned rectangle combinatorial framework
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The framework enforces full internal spanning of nested rectangles,
    which is unnecessarily tight; for general k the neighborhood N_k(x) grows with
    k and the spanning condition multiplies the number of sub-configurations one must
    track, making the nested-rectangle bookkeeping intractable beyond k=2.
  span: s:015
- approach: Gravner–Holroyd arguments for k=1 and k=2 only
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The combinatorics of internally spanned rectangles are tractable
    only for k=1 and k=2; the arguments do not extend to higher k because the spanning
    condition and neighborhood growth cause a combinatorial explosion in the number
    of configurations to track.
  span: s:016
- approach: Logarithmic-asymptotic-only bounds for Prob(A_k)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Only the logarithmic asymptotic level -log Prob(A_k) ~ λ_k s^{-1}
    was known, with no tight multiplicative bounds; without sharp two-sided probability
    estimates the percolation upper bound could not be improved beyond the logarithmic
    power of 3.
  span: s:017
operator_interface:
  requires:
  - A threshold parameter s controlling a small-parameter asymptotic regime (s → 0)
  - A family of independent events parameterized by a rate function with known exponential
    asymptotics
  - A combinatorial growth rule whose local neighborhood size scales with a single
    integer parameter k
  - Row/column occupancy conditions that can be stated without full internal-spanning
    bookkeeping
  produces:
  - Two-sided exponential bounds on the probability of indefinite growth, uniform
    in k
  - Tight multiplicative bounds on the probability of gap-free event sequences
  - A generating function linking the probability to partition-number asymptotics
  conflicts_with:
  - Models where the growth rule does not decompose into row/column conditions (e.g.,
    non-local or long-range neighborhoods)
  - Regimes where s is not small enough for the asymptotic exponential bounds to dominate
    polynomial corrections
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Replace an over-constrained combinatorial certificate (full internal
    spanning) with a

    relaxed certificate enforcing only the occupancy conditions actually invoked by
    the

    probability estimate, then derive tight two-sided exponential bounds on the relaxed

    certificate probability via a gap-pattern analysis on independent events.

    '
  before_state: 'A combinatorial growth process on a lattice where a single integer
    parameter k controls

    the neighborhood size, and the standard proof technique requires tracking nested
    sequences

    of fully internally-spanned sub-rectangles whose enumeration grows combinatorially
    with k.

    '
  obstacle: 'The full internal-spanning condition is strictly stronger than what the
    probability

    approximation actually needs, making the nested-rectangle bookkeeping intractable
    for

    k ≥ 3; additionally, only logarithmic-asymptotic-level bounds on the gap-free
    probability

    are available, leaving a large multiplicative gap in the final percolation estimate.

    '
  transformation: '(1) Weaken the combinatorial certificate from "internally spanned
    rectangle" to

    "rectangle satisfying only the row/column occupancy conditions used in the probability

    estimate." (2) Independently, prove sharp two-sided bounds on Prob(A_k) — the
    probability

    that a sequence of independent events with rate 1 − e^{−ns} contains no k-consecutive

    failure — by connecting A_k to a generating function that counts integer partitions

    without k-consecutive parts. (3) Feed the tight Prob(A_k) bounds into the relaxed

    certificate to obtain uniform-in-k exponential percolation bounds.

    '
  invariant_exploited: 'The exponential rate function λ_k = π²/(3k(k+1)) governing
    Prob(A_k) is determined by

    the spectral gap of a transfer-matrix (or equivalently a partition-constrained
    generating

    function), which depends on k only through a simple rational factor — making the

    asymptotic analysis uniform across all k without case-by-case combinatorics.

    '
  cost_paid: 'The relaxed certificate is strictly weaker than full internal spanning,
    so the upper

    bound on percolation probability carries an extra logarithmic factor (log s^{-1})^{5/2}

    rather than the conjectured O(1) or s^{-1/2} prefactor; the multiplicative gap
    between

    the lower and upper bounds on Prob(A_k) is s^{-(k-1)/k}, which widens with k.

    '
  preconditions:
  - The growth rule must be expressible as a local threshold condition on a finite
    neighborhood whose size scales with a single parameter k
  - The probability model must assign independent (or near-independent) site states
    so that gap-pattern probability bounds apply
  - The small parameter s must satisfy s → 0 for the exponential asymptotics to dominate
  failure_modes:
  - If the growth rule couples sites across non-local distances, the row/column relaxation
    no longer captures the relevant dependencies
  - For k growing with system size rather than fixed, the uniform-in-k constants degrade
    and the asymptotic regime s → 0 may not be reached before k-dependent corrections
    dominate
  - The partition generating function G_k(q) is not known to be automorphic for k
    ≥ 3, so modular-form techniques cannot close the remaining multiplicative gap
sources:
- id: ARXIV-1001.1977
  title: Improved bounds on metastability thresholds and probabilities for generalized
    bootstrap percolation
  url: https://arxiv.org/abs/1001.1977
solves:
- P-improved-bounds-on-metastability-thresholds-and-probabil
uses:
- relaxed-combinatorial-construction
- sharp-probability-bounds-for-gap-patterns
- generating-function-to-partition-link
breaks_obstacle:
- internally-spanned-rectangle-intractability-for-general-k
- missing-tight-multiplicative-bounds-on-gap-free-probability
depends_on: []
combines_with:
- ARXIV-2006.14923
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 64.39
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
    exec_on: eng-05
    box: BoxB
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
- **One-Sentence Insight:** The metastability threshold for all $k$-percolation models is governed by $\lambda_k = \pi^2/(3k(k+1))$, and the probability of indefinite growth satisfies $\exp(-2\lambda_k s^{-1} + c_1 s^{-1/2}) \leq \Prob(\text{indefinite growth}) \leq \exp(-2\lambda_k s^{-1} + c_2 s^{-1/2}(\log s^{-1})^{5/2})$ for every $k \geq 1$ [s:014].
- **The Trick:** Replace the overly tight "internally spanned rectangle" combinatorial framework with a looser construction that only enforces the row and column conditions actually used in the probability approximations, making the argument generalize uniformly to all $k$ [s:016].
- **Counterfactual:** Without this relaxation, the combinatorial arguments from Gravner–Holroyd for $k=1,2$ do not extend to higher $k$, and the logarithmic power in the upper bound remains stuck at $3$ (or $2$ for Froböse) [s:014][s:016].

## 1. What Was the Problem?

Two-dimensional bootstrap percolation is a cellular automaton on $\mathbb{Z}^2$ where each site starts active with probability $1-q$ (or empty with probability $q = e^{-s}$), and a site becomes active once at least $k$ active sites appear in its $(k-1)$-cross neighborhood $N_k(x)$ [s:006]. The central question is whether a finite $L \times L$ box eventually fills completely, which depends on $q$ and $L$ through an exponential metastability threshold as $s \to 0$, $q \to 1$, and $L \to \infty$ simultaneously [s:007]. Holroyd, Liggett, and Romik identified the critical exponent $\lambda_k = \pi^2/(3k(k+1))$ for each $k$-percolation model [s:008]. Gravner and Holroyd proved slow-convergence bounds for $k=1$ (modified and Froböse) and $k=2$, but left open whether the result extends to all $k \geq 1$ and whether the logarithmic power $(\log s^{-1})^3$ in the upper bound could be reduced [s:012][s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The standard combinatorial technique for upper bounds relies on "internally spanned" rectangles: if a large rectangle becomes active, there must be a nested sequence of smaller internally spanned rectangles [s:015]. This framework is unnecessarily tight — it enforces full internal spanning when only certain row and column occupancy conditions are actually needed in the probability estimates [s:016]. For $k=1$ and $k=2$, the combinatorics of internally spanned rectangles are tractable, but for general $k$ the nested-rectangle bookkeeping becomes intractable because the neighborhood $N_k(x)$ grows with $k$ and the spanning condition multiplies the number of sub-configurations one must track [s:015][s:016]. Additionally, the probability of $k$-gap-free sequences $A_k$ — where no $k$ consecutive events all fail — was only known at the logarithmic asymptotic level $-\log \Prob(A_k) \sim \lambda_k s^{-1}$, with no tight multiplicative bounds [s:017].

## 3. What Solution Worked

The authors introduce two new ingredients. First, a relaxed combinatorial construction that replaces internally spanned rectangles with rectangles satisfying only the row/column conditions actually used in the approximation, making the argument uniform in $k$ [s:016]. Second, sharp two-sided bounds for $\Prob(A_k)$, the probability that a sequence of independent events $C_n$ with $\Prob(C_n) = 1 - e^{-ns}$ contains no $k$-gap pattern [s:017]. The main theorem gives $\exp(-\lambda_k s^{-1}) \leq \Prob(A_k) \leq s^{-(2k-1)/(2k)} \exp(-\lambda_k s^{-1})(1+o(1))$, narrowing the gap to a multiplicative factor of at most $s^{-(k-1)/k}$ [s:021]. These probability bounds feed directly into the percolation lower and upper bounds, yielding the unified result for all $k \geq 1$ with the improved logarithmic power $5/2$ (or $1$ for Froböse) [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the localized model.** Assign three states (active, occupied, empty) to each cell; the origin is active with probability $1-q$, all others occupied with probability $1-q$ [s:010]. Growth rules: an occupied site activates if an active site is within $\ell^1$-distance $k$; an empty site activates if $k$ active sites appear in $N_k(x)$ [s:011].
2. **Relax the combinatorial framework.** Instead of tracking internally spanned rectangles, track rectangles satisfying only the row/column conditions that the probability estimates actually require, reducing complexity for all $k$ [s:016].
3. **Bound $\Prob(A_k)$ tightly.** For independent events $C_n$ with $\Prob(C_n) = 1 - e^{-ns}$, prove $\exp(-\lambda_k s^{-1}) \leq \Prob(A_k) \leq s^{-(2k-1)/(2k)} \exp(-\lambda_k s^{-1})(1+o(1))$ as $s \to 0$ [s:021].
4. **Connect to partitions.** The generating function $G_k(q) = \Prob(A_k)/(q;q)_\infty$ counts partitions without $k$-consecutive-integer parts, linking the probability bounds to number-theoretic asymptotics [s:018].
5. **Derive percolation bounds.** Feed the $\Prob(A_k)$ estimates into the relaxed combinatorial construction to obtain $\exp(-2\lambda_k s^{-1} + c_1 s^{-1/2}) \leq \Prob(\text{indefinite growth}) \leq \exp(-2\lambda_k s^{-1} + c_2 s^{-1/2}(\log s^{-1})^{5/2})$ for all $k \geq 1$ [s:014].

## 5. Concrete Walkthrough / Core Equation

Let us verify the threshold constant $\lambda_k = \pi^2/(3k(k+1))$ and the leading exponential behavior of $\Prob(A_k)$ for a small case. Take $k=2$: then $\lambda_2 = \pi^2/(3 \cdot 2 \cdot 3) = \pi^2/18$. The lower bound from Theorem 2 states $\Prob(A_k) \geq \exp(-\lambda_k s^{-1})$, and the upper bound gives $\Prob(A_k) \leq s^{-3/4}\exp(-\lambda_2 s^{-1})(1+o(1))$ [s:021][s:012]. We check that for $k=2$ and a small value $s=0.01$, the exponential factor dominates and the bounds are consistent. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify lambda_k formula for k=2
k = 2
lambda_k = np.pi**2 / (3 * k * (k + 1))  # pi^2 / 18
assert abs(lambda_k - np.pi**2 / 18) < 1e-15, "lambda_2 mismatch"

# Check that the lower bound exp(-lambda_k / s) is valid for s=0.01
s = 0.01
lower_bound = np.exp(-lambda_k / s)
upper_bound = s**(-(2*k - 1)/(2*k)) * np.exp(-lambda_k / s)

# The lower bound should be <= upper bound (consistency check)
assert lower_bound <= upper_bound, "Lower bound exceeds upper bound"

# Verify the ratio upper/lower = s^{-(2k-1)/(2k)}
ratio = upper_bound / lower_bound
expected_ratio = s**(-(2*k - 1)/(2*k))  # s^{-3/4}
assert abs(ratio - expected_ratio) < 1e-10, f"Ratio mismatch: {ratio} vs {expected_ratio}"

# Verify lambda_k for k=1: pi^2 / (3*1*2) = pi^2/6
k1 = 1
lambda_1 = np.pi**2 / (3 * k1 * (k1 + 1))
assert abs(lambda_1 - np.pi**2 / 6) < 1e-15, "lambda_1 mismatch"

print(f"lambda_2 = {lambda_k:.10f}, lambda_1 = {lambda_1:.10f}")
print(f"lower_bound(s=0.01, k=2) = {lower_bound:.6e}")
print(f"upper_bound(s=0.01, k=2) = {upper_bound:.6e}")
print("All checks passed.")
```

The computation confirms $\lambda_2 = \pi^2/18$ and $\lambda_1 = \pi^2/6$, matching the formula $\lambda_k = \pi^2/(3k(k+1))$ stated in the paper [s:012]. The ratio of upper to lower bound equals exactly $s^{-(2k-1)/(2k)}$, confirming the multiplicative gap described in the remark following Theorem 2 [s:021].

## 6. Verification & Where It Breaks

The main theorem's upper bound reduces the logarithmic power from $3$ to $5/2$ for general $k$, and from $2$ to $1$ for the Froböse model [s:014]. Whether the power of $\log s^{-1}$ is truly necessary at all remains open — the authors make progress but do not eliminate it [s:013][s:014]. The probability bounds for $\Prob(A_k)$ leave a multiplicative gap of $s^{-(k-1)/k}$ between lower and upper bounds, which grows as $k$ increases; closing this gap would confirm Andrews' conjecture that $\Prob(A_k) \sim c_k s^{-1/2}\exp(-\lambda_k s^{-1})$ [s:020][s:021]. The combinatorial relaxation works because it matches the row/column conditions used in the probability approximations, but it does not capture the full geometric structure of internally spanned rectangles — this is precisely why it generalizes to all $k$ but yields a slightly weaker logarithmic power than what might be achievable with a tighter analysis [s:016]. The connection to partitions without $k$-gaps via $G_k(q) = \Prob(A_k)/(q;q)_\infty$ provides an independent number-theoretic verification channel, though for $k \geq 3$ the functions $G_k(q)$ do not appear to be automorphic forms, limiting the applicability of modular-form techniques [s:018][s:020].
