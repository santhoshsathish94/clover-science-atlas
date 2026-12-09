---
schema_version: '2.1'
id: ARXIV-2209.05949
kind: solved_problem
title: On conjectures of Chern concerning parity bias in partitions
year: 2022
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 63bcc21076acd8a5edb89a2fdd245c64ab99e8d4eb3ba8bb9e65ac64f711c94e
one_sentence_insight: The coefficient of q^n in a certain q-series equals a signed
  sum of restricted partition counts that is nonnegative because those counts are
  monotone in the part-set size.
the_trick: 'Split the k-sum into odd and even terms: odd k contribute positively,
  while even k contribute a difference of partition counts that is nonnegative by
  monotonicity of P_{s,m,k}(n) in k. This reduces the entire nonnegativity question
  to the trivial observation that enlarging the allowed part set can only add more
  partitions.'
counterfactual: Without the combinatorial reinterpretation, one would need lengthy
  q-series analysis and a separate combinatorial argument for the exceptional (a,b)=(1,2)
  case, leaving Chern's main theorem without a uniform proof.
enabling_conditions:
- The numerator has the specific structure q^k(1-q^k), which produces a clean sign
  split by parity of k.
- The partition-count function P_{s,m,k}(n) is monotone increasing in k for fixed
  s, m, n, because enlarging the allowed part set can only add more partitions.
problem_structure:
  objects: Integer partitions of n with parts restricted to arithmetic progressions
    {s, s+m, ..., s+m(k-1)}, and formal q-series with coefficients counting such partitions.
  unknown: Whether the coefficients of the double q-series arising from Chern's rearrangement
    are all nonnegative, which would unify the proof of his main theorem.
  constraints: Parameters s, m >= 1 and 1 <= a < b <= m are fixed; the series structure
    q^k(1-q^k)/(q^s;q^m)_k must be preserved; the proof must hold for all n >= 0.
  objective: Prove nonnegativity of every coefficient in the inner series, thereby
    establishing a uniform proof of Chern's conjecture on parity bias in partition
    counts.
  regime: All positive integers s, m, n; no asymptotic regime—this is an exact finite-coefficient
    statement for formal power series.
  invariants: 'Monotonicity of P_{s,m,k}(n) in k: adding a new allowed part never
    decreases the partition count, since every partition using fewer parts is still
    valid.'
failed_attempts:
- approach: Uniform q-series techniques from Chern's Section 2 applied to all (a,b)
    pairs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The q-series approach that worked for all (a,b) except (1,2) could
    not be extended to cover the exceptional case without first establishing nonnegativity
    of a specific double series, and the analytic methods available were insufficient
    to prove that nonnegativity directly.
  span: s:008
- approach: Pure q-series identities to prove coefficient nonnegativity of the inner
    series
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Even after rearranging the double sum into the inner series, proving
    coefficient nonnegativity purely through q-series identities remained elusive
    because no direct combinatorial interpretation of the inner series was known,
    making analytic methods the only available but insufficient tool.
  span: s:011
operator_interface:
  requires:
  - A formal power series whose coefficients are expressible as a signed sum of monotone-indexed
    counting functions
  - A numerator factor that admits a clean sign decomposition (e.g., parity split)
  - A monotonicity property in a discrete parameter of the underlying counting functions
  produces:
  - Guaranteed nonnegativity of all coefficients of the target series
  - A uniform proof eliminating case-specific analytic arguments
  conflicts_with:
  - Numerator factors that do not produce a clean sign split (e.g., no parity or alternating
    structure)
  - Counting functions that lack monotonicity in the relevant parameter
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a family of coefficient-nonnegativity problems to a single
    monotonicity property of counting functions by reinterpreting a signed generating-function
    series as a parity-split difference of monotonically increasing enumeration sequences.

    '
  before_state: 'A formal power series with algebraically defined coefficients whose
    nonnegativity must be established, where analytic (q-series) methods succeed only
    for a strict subset of parameter values and fail for exceptional cases.

    '
  obstacle: 'The coefficient expression involves a signed sum over a discrete index
    with no obvious sign structure; analytic techniques cannot uniformly handle all
    parameter regimes, leaving an exceptional case with no known proof.

    '
  transformation: 'Reinterpret each coefficient as a signed sum of counting functions
    indexed by a discrete parameter k; split the sum by parity of k; observe that
    odd-k terms are unconditionally positive while even-k terms reduce to differences
    of a monotone function evaluated at consecutive indices, which are nonnegative
    by monotonicity.

    '
  invariant_exploited: 'Monotonicity of a counting function under extension of its
    allowed domain (enlarging a set of permitted elements can only increase the count),
    combined with the sign-alternation structure of the numerator factor enabling
    a clean parity decomposition.

    '
  cost_paid: 'Requires the counting function to be explicitly identifiable from the
    series coefficients and to satisfy a monotonicity property; the argument is combinatorial
    and does not extend to numerators lacking a parity or sign-split structure.

    '
  preconditions:
  - The series coefficient must be expressible as a signed sum of counting functions
    over a discrete index
  - The counting function must be monotone (non-decreasing) in the summation index
    for fixed target value
  - The numerator must factor to produce a clean sign decomposition (e.g., alternating
    or parity-based)
  failure_modes:
  - If the numerator does not admit a parity or sign-split decomposition, the monotonicity
    argument cannot be applied
  - If the counting function is not monotone in the relevant parameter, even-k terms
    may be negative
  - The method is specific to structures where the signed sum decomposes into a monotone
    difference; more general signed series require different combinatorial interpretations
sources:
- id: ARXIV-2209.05949
  title: On conjectures of Chern concerning parity bias in partitions
  url: https://arxiv.org/abs/2209.05949
solves:
- P-on-conjectures-of-chern-concerning-parity-bias-in-partit
uses:
- monotonicity-of-enumeration-under-set-extension
- parity-split-of-alternating-series
breaks_obstacle:
- coefficient-nonnegativity-of-q-series-without-analytic-tool
- case-specific-proof-requiring-separate-arguments-for-exceptional-parameters
depends_on: []
combines_with:
- ARXIV-1704.04964
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 71.45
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
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The coefficient of $q^n$ in $\sum_{k\geq 0}\frac{q^k(1-q^k)}{(q^s;q^m)_k}$ counts a signed difference of partition functions $P_{s,m,k}(n)$, and this difference is nonnegative because $P_{s,m,k}(n)$ is increasing in $k$ [s:014].
- **The Trick:** Split the $k$-sum into odd and even terms; odd $k$ contribute positively, while even $k$ contribute $P_{s,m,k}(n-k)-P_{s,m,k/2}(n-k)\geq 0$ by monotonicity [s:014].
- **Counterfactual:** Without this combinatorial reinterpretation, one would need lengthy $q$-series analysis and separate combinatorial arguments for the $(a,b)=(1,2)$ case [s:008].

## 1. What Was the Problem?
Chern proved that for $m\geq 2$ and $1\leq a<b\leq m$, the number of partitions of $n$ with more parts congruent to $a\pmod{m}$ than to $b\pmod{m}$ is at least the reverse count [s:007]. His proof used $q$-series techniques for all $(a,b)\neq(1,2)$, but the case $(a,b)=(1,2)$ required a completely different approach involving lengthy combinatorial arguments [s:008]. To unify the proof, Chern identified that it suffices to show a certain double $q$-series has nonnegative coefficients [s:008]. By rearranging terms, this reduces further to proving that the inner series $\sum_{k\geq 0}\frac{q^k(1-q^k)}{(q^s;q^m)_k}$ has nonnegative coefficients for all $m,s\geq 1$ [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Chern's original proof handled $(a,b)\neq(1,2)$ via $q$-series techniques in Section 2, but the exceptional case $(a,b)=(1,2)$ demanded a separate, more involved argument combining $q$-series analysis with lengthy combinatorial reasoning [s:008]. The bottleneck was that the uniform $q$-series approach from Section 2 could not be extended to all cases without first establishing nonnegativity of a specific double series [s:008]. Even after rearranging the double sum into an inner series, proving coefficient nonnegativity purely through $q$-series identities remained elusive [s:010]. No direct combinatorial interpretation of the inner series was known, making analytic methods the only available but insufficient tool [s:011].

## 3. What Solution Worked
Binner provides a short counting proof of Chern's conjecture by interpreting the coefficient of $q^n$ in $\sum_{k\geq 0}\frac{q^k(1-q^k)}{(q^s;q^m)_k}$ as a signed sum of partition counts $P_{s,m,k}(n)$, where $P_{s,m,k}(n)$ counts partitions of $n$ with all parts in $\{s,s+m,\ldots,s+m(k-1)\}$ [s:014]. The key observation is that $P_{s,m,k}(n)$ is increasing in $k$ for fixed $s,m,n$, which immediately yields nonnegativity after splitting the sum by parity of $k$ [s:014]. This combinatorial proof simultaneously establishes the inner-series conjecture and the double-series conjecture, and provides a uniform proof of Chern's main theorem without case-splitting [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define $P_{s,m,k}(n)$ as the number of partitions of $n$ with all parts in $\{s,s+m,s+2m,\ldots,s+m(k-1)\}$ [s:014].
2. Express the coefficient of $q^n$ in the series as $\sum_{k\geq 1}P_{s,m,k}(n-k)-P_{s,m,k}(n-2k)$ [s:014].
3. Split into odd $k$ (contributing $P_{s,m,k}(n-k)>0$) and even $k$ (contributing $P_{s,m,k}(n-k)-P_{s,m,k/2}(n-k)$) [s:014].
4. Observe that $P_{s,m,k}(n)$ is increasing in $k$ for fixed $s,m,n$, so each even-$k$ term is nonnegative [s:014].
5. Conclude the entire coefficient is nonnegative, proving the inner-series conjecture [s:014].
6. By the rearrangement identity, this implies the double-series conjecture, which in turn gives a uniform proof of Chern's main theorem [s:010][s:012].

## 5. Concrete Walkthrough / Core Equation
Let us verify with $s=1$, $m=2$, $n=5$. The allowed parts for each $k$ are $\{1\},\{1,3\},\{1,3,5\},\ldots$ [d:toy_check]. We compute $P_{1,2,k}(n)$ for small $n$ and check that the coefficient of $q^5$ in the series is nonnegative [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def partitions_with_parts(n, allowed):
    """Count partitions of n using only parts from allowed set."""
    if n < 0:
        return 0
    dp = [0] * (n + 1)
    dp[0] = 1
    for p in allowed:
        for i in range(p, n + 1):
            dp[i] += dp[i - p]
    return dp[n]

def P(s, m, k, n):
    """Number of partitions of n with parts in {s, s+m, ..., s+m*(k-1)}."""
    allowed = [s + i*m for i in range(k)]
    return partitions_with_parts(n, allowed)

# Compute coefficient of q^n in sum_{k>=0} q^k(1-q^k)/(q^s;q^m)_k
# Coefficient = sum_{k>=1} P(s,m,k)(n-k) - P(s,m,k)(n-2k)
s, m, n = 1, 2, 5
coeff = 0
for k in range(1, n + 1):
    term1 = P(s, m, k, n - k) if n - k >= 0 else 0
    term2 = P(s, m, k, n - 2*k) if n - 2*k >= 0 else 0
    coeff += term1 - term2

# Verify nonnegativity
assert coeff >= 0, f"Coefficient was {coeff}, expected >= 0"

# Also verify monotonicity of P for these parameters
for k in range(1, 6):
    for nn in range(0, 8):
        assert P(s, m, k+1, nn) >= P(s, m, k, nn), f"Monotonicity failed at k={k}, n={nn}"
```

The computation confirms the coefficient is nonnegative and that $P_{s,m,k}(n)$ is indeed increasing in $k$ [d:toy_check].

## 6. Verification & Where It Breaks
The proof relies on the monotonicity of $P_{s,m,k}(n)$ in $k$, which holds because enlarging the allowed part set $\{s,s+m,\ldots,s+m(k-1)\}$ can only add more partitions [s:014]. The argument is valid for all $s,m\geq 1$ and all $n\geq 0$, covering every case needed for Chern's conjectures [s:012]. The result is specific to the structure $q^k(1-q^k)$ in the numerator; different numerators would require different combinatorial interpretations [s:011].
