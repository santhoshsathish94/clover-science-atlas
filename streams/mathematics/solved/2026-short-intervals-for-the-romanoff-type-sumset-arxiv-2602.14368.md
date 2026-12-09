---
schema_version: '2.1'
id: ARXIV-2602.14368
kind: solved_problem
title: Short intervals for the Romanoff-type sumset
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 831de875818e33294fa3eec5ca02b50489760ca946f864abfb1156f692719da8
raw_observation:
  what_was_getting_in_the_way: Controlling the second moment Q(x) uniformly inside short intervals was
    blocked by the lacunary structure of the set and the parity obstruction in prime-pair sieve estimates,
    which made the singular series potentially blow up [s:008].
  what_changed: The authors restricted the first-moment sum to a ≤ h/2, applied Guth–Maynard's almost-all
    short-interval prime asymptotic, and then controlled the off-diagonal second moment by averaging the
    prime-pair singular series over differences, exploiting a bound on small prime factors of such differences
    [s:008][s:019].
  what_moved: The short-interval count S(x) was shown to satisfy S(x) ≍ h for all but a stretched-exponentially
    small exceptional set of x, pushing the exponent threshold down to θ > 2/15 + ε [s:002].
one_sentence_insight: A uniform L² bound obtained by averaging singular series over lacunary differences
  converts an almost-all first-moment lower bound into a distinct-element count via Cauchy–Schwarz.
the_trick: The lacunary set has the property that its differences have few small prime factors, which
  makes the average of the singular series over pairs from the set bounded by a polylogarithmic factor.
  This absorbs the parity obstruction into a manageable error term, allowing the off-diagonal second moment
  to be controlled uniformly.
counterfactual: Without the smooth-number control on differences in the lacunary set, the singular series
  average could blow up, and the Cauchy–Schwarz step would fail to produce a nontrivial lower bound on
  the distinct-element count.
enabling_conditions:
- The lacunary set has few small prime factors in its differences (Chen–Xu/Ding–Zhai smooth-number estimate)
- Guth–Maynard's almost-all short-interval prime asymptotic is available for the required range
- The lacunary set has logarithmic density (size ≍ log X), keeping the union bound over shifts manageable
problem_structure:
  objects: A Romanoff-type sumset S_λ = P + A_λ(X) where P is the primes and A_λ(X) is a lacunary set
    of integers with counting function ≍ log X. The key functions are the representation count R(x), the
    distinct-element count S(x), and the second moment Q(x) over short intervals (x, x+h].
  unknown: A uniform upper bound on the second moment Q(x) ≪ h, which when combined with a first-moment
    lower bound R(x) ≫ h via Cauchy–Schwarz yields S(x) ≍ h for almost all x.
  constraints: The interval length h = X^θ with θ > 2/15 + ε. The lacunary set has size ≍ log X. The parity
    obstruction in prime-pair sieve estimates limits direct application of Selberg's sieve. The exceptional
    set must be stretched-exponentially small.
  objective: Prove that S(x) ≍ h for all but O_ε(X exp(-c_ε (log X)^{1/4})) values of x ∈ [X, 2X], establishing
    a short-interval analogue of Romanoff's positive-density theorem.
  regime: Asymptotic regime X → ∞ with interval length h = X^θ for θ > 2/15 + ε, where the Guth–Maynard
    short-interval prime asymptotic is available.
  invariants: The lacunary set A_λ(X) has counting function ≍ log X regardless of X. Differences a₁ -
    a₂ in the lacunary set have few small prime factors (a structural invariant of lacunary sets). The
    singular series 𝔖₂(Δ) is multiplicative and controlled by the prime factorization of Δ.
failed_attempts:
- approach: Direct uniform bounding of the second moment Q(x) via Selberg's sieve without exploiting lacunary
    structure
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: For a generic dense set, averaging the singular series 𝔖₂(Δ) over all differences Δ would
    be unmanageable because 𝔖₂ can be large when Δ has many small prime factors, causing the off-diagonal
    second moment to blow up and preventing a nontrivial L² bound.
  span: s:019
- approach: Attempting to push the exponent threshold below θ = 2/15 using existing short-interval prime
    asymptotics
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The exponent threshold θ > 2/15 + ε is set by the Guth–Maynard range for short-interval
    prime asymptotics; pushing below 2/15 would require a stronger prime-counting result that does not
    currently exist.
  span: s:006
operator_interface:
  requires:
  - A first-moment lower bound R(x) ≫ h holding for almost all x outside a stretched-exponentially small
    exceptional set
  - A structured difference set whose pairwise differences have few small prime factors (or equivalent
    arithmetic regularity), enabling a polylogarithmic average of the singular series
  - A diagonal second-moment bound of size O(h) from a sieve or counting estimate on single-shift contributions
  produces:
  - A uniform second-moment upper bound Q(x) ≪ h, yielding S(x) ≫ h for almost all x via Cauchy–Schwarz
  - An almost-all short-interval density result with exceptional set of size O(X exp(−c(log X)^{1/4}))
  conflicts_with:
  - When the difference set lacks arithmetic structure (e.g., dense or generic), the average singular
    series diverges and the L² bound fails
  - When the first-moment exceptional set is too large (e.g., polynomial rather than stretched-exponentially
    small), the union bound over shifts destroys the lower bound
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: moment_ratio_support_lower_bound
  abstract_form: 'A first-moment lower bound and a uniform second-moment upper bound are combined via
    Cauchy–Schwarz to produce a lower bound on the support size (number of distinct nonzero entries),
    where the second-moment bound is obtained by decomposing into diagonal and off-diagonal parts and
    exploiting arithmetic structure in the difference set to control the off-diagonal average.

    '
  before_state: 'A counting function f(n) on a short interval of length h with a known first-moment lower
    bound R(x) = Σ f(n) ≫ h for almost all x, but no control on the second moment Q(x) = Σ f(n)², leaving
    the support size S(x) = #{n : f(n) ≥ 1} unbounded from below.

    '
  obstacle: 'The off-diagonal second moment involves pairwise correlations whose magnitude is governed
    by a singular series that can blow up when differences in the structured set have many small prime
    factors; without arithmetic control on these differences, no uniform L² bound is available, and Cauchy–Schwarz
    cannot convert the first-moment lower bound into a support lower bound.

    '
  transformation: '(1) Decompose Q(x) into diagonal (a₁ = a₂) and off-diagonal (a₁ ≠ a₂) parts. (2) Bound
    the diagonal by a sieve/counting estimate giving O(h). (3) Bound the off-diagonal by averaging the
    singular series over differences in the structured set, exploiting a smooth-number (few-small-prime-factors)
    property to obtain a polylogarithmic average, yielding O(h). (4) Apply Cauchy–Schwarz: S(x) ≥ R(x)²/Q(x)
    ≫ h²/h = h.

    '
  invariant_exploited: 'The lacunary (or structured) difference set has the arithmetic property that its
    pairwise differences possess few small prime factors, which bounds the average of the multiplicative
    singular series 𝔖₂(Δ) over all pairs by O((log X)²), absorbing what would otherwise be a parity-obstruction
    blow-up into a polylogarithmic error.

    '
  cost_paid: 'The result holds only for almost all x (outside a stretched-exponentially small exceptional
    set inherited from the first-moment input); the exponent threshold θ > 2/15 is set by the available
    short-interval prime asymptotic and cannot be improved without a stronger first-moment input; the
    smooth-number property of the difference set is essential and does not extend to generic dense sets.

    '
  preconditions:
  - The difference set A has cardinality ≍ log X and its pairwise differences have few small prime factors
    (smooth-number control).
  - A first-moment lower bound R(x) ≫ h is available for almost all x via a union bound over O(log X)
    shifts, each with a stretched-exponentially small exceptional set.
  - A sieve upper bound (e.g., Selberg) with singular series 𝔖₂(Δ) is available for the off-diagonal pair
    correlations.
  failure_modes:
  - If the difference set is dense or lacks smooth-number structure, the average singular series diverges
    and Q(x) cannot be bounded by O(h).
  - If the first-moment exceptional set is larger than stretched-exponentially small, the union bound
    over shifts may fail to preserve the lower bound R(x) ≫ h.
  - If the short-interval length h falls below the threshold set by the prime-counting input (θ ≤ 2/15),
    the first-moment lower bound itself becomes unavailable.
sources:
- id: ARXIV-2602.14368
  title: Short intervals for the Romanoff-type sumset
  url: https://arxiv.org/abs/2602.14368
solves:
- P-short-intervals-for-the-romanoff-type-sumset
uses:
- almost-all-first-moment-lower-bound
- diagonal-offdiagonal-second-moment-decomposition
- average-singular-series-over-structured-differences
- cauchy-schwarz-first-to-second-moment-conversion
breaks_obstacle:
- lacunary-second-moment-uniformity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f7f77bc1dede
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 59.54
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The Romanoff-type sumset $\mathcal{S}_\lambda = \mathbb{P} + \mathcal{A}_\lambda(X)$ was known to have positive lower density globally, but controlling its distribution inside short intervals $(x, x+h]$ with $h = X^\theta$ for $\theta > 2/15$ required bounding the second moment $Q(x)$ uniformly — a task complicated by the lacunary structure of $\mathcal{A}_\lambda$ and the parity obstruction in prime-pair sieve estimates [s:008].
- **What Changed:** The authors restricted the first-moment sum to $a \leq h/2$ and applied Guth–Maynard's almost-all short-interval prime asymptotic, then controlled the off-diagonal second moment by averaging the prime-pair singular series $\mathfrak{S}_2(\Delta)$ over differences $\Delta = a_1 - a_2 \in \mathcal{A}_\lambda(X)$, exploiting the Chen–Xu/Ding–Zhai bound on small prime factors of such differences [s:008][s:019].
- **What Moved:** The short-interval count $S(x)$ was shown to satisfy $S(x) \asymp_\varepsilon h$ for all but $O_\varepsilon(X \exp(-c_\varepsilon (\log X)^{1/4}))$ values of $x \in [X, 2X]$, pushing the exponent threshold down to $\theta > 2/15 + \varepsilon$ [s:002].
- **One-Sentence Insight:** A uniform $L^2$ bound $Q(x) \ll h$ — obtained by averaging singular series over lacunary differences — converts an almost-all first-moment lower bound into an almost-all distinct-element count via Cauchy–Schwarz [s:023][s:024].
- **The Trick:** The lacunary set $\mathcal{A}_\lambda$ has the property that differences $a_1 - a_2$ have few small prime factors (Lemma 3.3), which makes the average of $\mathfrak{S}_2(a_1 - a_2)$ over $\mathcal{A}_\lambda(X)^2$ bounded by $O((\log X)^2)$, absorbing the parity obstruction into a polylogarithmic error [s:019][s:021].
- **Counterfactual:** Without the Chen–Xu smooth-number control on differences in $\mathcal{A}_\lambda$, the singular series average could blow up, and the Cauchy–Schwarz step would fail to produce a nontrivial lower bound on $S(x)$ [s:019][s:023].

## 1. What Was the Problem?

Romanoff proved that $\mathbb{P} + \{2^k : k \geq 0\}$ has positive lower density in $\mathbb{N}$, meaning a positive proportion of all integers are a prime plus a power of 2 [s:003]. Chen and Xu generalized this to lacunary sets $\mathcal{A}_\lambda(X)$ generated by sums of powers of 2 with polynomially growing exponents, where $A_\lambda(x) \asymp \log x$ [s:005]. The natural refinement is to ask whether the sumset $\mathcal{S}_\lambda = \mathbb{P} + \mathcal{A}_\lambda(X)$ meets every short interval $(x, x+h]$ with $h = X^\theta$ for $\theta$ as small as possible, for almost all $x \in [X, 2X]$ [s:002]. The goal is to show $S(x) \asymp h$ — the number of distinct elements of $\mathcal{S}_\lambda$ in $(x, x+h]$ is proportional to $h$ — for all but a stretched-exponentially small exceptional set [s:006]. This is a short-interval analogue of the global positive-density result, and the threshold $\theta > 2/15 + \varepsilon$ is the key quantitative target [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The standard route from a first-moment lower bound on representations $R(x)$ to a lower bound on distinct elements $S(x)$ requires Cauchy–Schwarz: $R(x)^2 \leq S(x) \cdot Q(x)$, where $Q(x)$ is the local second moment counting collisions [s:023]. The bottleneck is bounding $Q(x)$ uniformly. The off-diagonal terms involve prime-pair counts in intervals of length $h$ with shift $\Delta = a_1 - a_2$, and Selberg's sieve gives a bound involving the singular series $\mathfrak{S}_2(\Delta)$, which can be large when $\Delta$ has many small prime factors [s:015][s:019]. For a generic dense set, averaging $\mathfrak{S}_2$ over differences would be unmanageable. The lacunary structure of $\mathcal{A}_\lambda$ is the key: differences $a_1 - a_2$ are constrained to have few small prime factors, a property established by Chen–Xu and Ding–Zhai [s:019]. Without this structural control, the average singular series could not be bounded, and the $L^2$ input to Cauchy–Schwarz would remain out of reach [s:019][s:021].

## 3. What Solution Worked

The proof proceeds in three stages. **Stage 1 (First moment):** Restrict the representation sum $R(x) = \sum_{a \in \mathcal{A}_\lambda(X)} [\pi(x+h-a) - \pi(x-a)]$ to $a \leq h/2$, so each shifted interval $(x-a, x-a+h]$ has length $h$ and center $\asymp X$. Apply Guth–Maynard's almost-all short-interval prime asymptotic (Cor. 1.4 of [11]) to each shift, then take a union bound over $A_h \ll \log X$ values of $a$, yielding $R(x) \gg h$ for all $x$ outside an exceptional set of size $O(X \exp(-c_\varepsilon (\log X)^{1/4}))$ [s:009][s:010][s:012][s:013]. **Stage 2 (Second moment):** Split $Q(x)$ into diagonal ($a_1 = a_2$) and off-diagonal ($a_1 \neq a_2$) parts. The diagonal is $\ll h$ by Brun–Titchmarsh. The off-diagonal is bounded via Selberg's sieve (Lemma 3.2) plus the average singular series bound (Lemma 3.4), which uses the Chen–Xu smooth-number estimate on differences in $\mathcal{A}_\lambda$ to show $\sum_{a_1 \neq a_2} \mathfrak{S}_2(a_1 - a_2) \ll (\log X)^2 \cdot h / (\log h)^2$, giving $Q(x) \ll h$ uniformly [s:014][s:018][s:021][s:022]. **Stage 3 (Cauchy–Schwarz):** Combine $R(x) \gg h$ and $Q(x) \ll h$ in $S(x) \geq R(x)^2 / Q(x) \gg h^2 / h = h$, with the trivial upper bound $S(x) \leq h+1$ completing the proof [s:023][s:024][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the representation function** $f(n) = \sum_{a \in \mathcal{A}_\lambda(X)} \mathbf{1}[n - a \in \mathbb{P}]$ and the window sums $R(x) = \sum_{n \in (x, x+h]} f(n)$, $S(x) = \#\{n \in (x, x+h] : f(n) \geq 1\}$, $Q(x) = \sum_{n \in (x, x+h]} f(n)^2$ [s:006].
2. **First-moment lower bound:** Restrict $R(x)$ to $a \in \mathcal{A}_\lambda(X; h) = \{a \in \mathcal{A}_\lambda(X) : a \leq h/2\}$, which has size $\asymp \log h \asymp \log X$. For each such $a$, apply Guth–Maynard's Cor. 1.4 to get $\pi(t+h) - \pi(t) \gg h / \log X$ for $t = x - a$ outside a stretched-exponentially small exceptional set [s:009][s:010].
3. **Union bound over shifts:** Since $A_h \ll \log X$, the union of exceptional sets $\mathcal{E}_a$ over all $a \in \mathcal{A}_\lambda(X; h)$ still has size $O(X \exp(-c'_\varepsilon (\log X)^{1/4}))$, preserving the lower bound $R(x) \gg h$ off $\mathcal{E}$ [s:012][s:013].
4. **Diagonal second moment:** The $a_1 = a_2$ terms in $Q(x)$ reduce to $\sum_{a} [\pi(x+h-a) - \pi(x-a)] \ll h$ by Brun–Titchmarsh, since $\#\mathcal{A}_\lambda(X) \asymp \log X$ [s:022].
5. **Off-diagonal second moment via sieve:** For $a_1 \neq a_2$, apply Selberg's upper-bound sieve to the linear forms $m, m + \Delta$ with $\Delta = a_1 - a_2$, giving a bound $\frac{h}{(\log h)^2} \mathfrak{S}_2(\Delta) + 1$ per pair [s:015][s:016][s:018].
6. **Average singular series bound:** Use Lemma 3.3 (Chen–Xu/Ding–Zhai) to show that differences in $\mathcal{A}_\lambda(X)$ have few small prime factors, so $\sum_{a_1 \neq a_2} \mathfrak{S}_2(a_1 - a_2) \ll (\log X)^2$, absorbing the $+1$ parity remainder into $O((\log X)^2)$ [s:019][s:020][s:021].
7. **Combine to $Q(x) \ll h$:** The diagonal gives $\ll h$, the off-diagonal gives $\ll h$ (since $(\log X)^2 \cdot h / (\log h)^2 \ll h$ and the $+1$ terms sum to $O((\log X)^2) \ll h$), so $Q(x) \ll h$ uniformly [s:022].
8. **Cauchy–Schwarz conclusion:** $S(x) \geq R(x)^2 / Q(x) \gg h^2 / h = h$ for $x \notin \mathcal{E}$, and $S(x) \leq h + 1 \leq 2h$ trivially, giving $S(x) \asymp h$ [s:023][s:024][s:025].

## 5. Concrete Walkthrough / Core Equation

The core algebraic identity is the Cauchy–Schwarz inequality $S(x) \geq R(x)^2 / Q(x)$, which converts a lower bound on $R(x)$ and an upper bound on $Q(x)$ into a lower bound on $S(x)$. We verify this with a tiny concrete example: suppose in a window of length $h = 10$, we have $f(n)$ values $[3, 0, 2, 0, 0, 1, 0, 0, 0, 2]$ for $n = x+1, \ldots, x+10$. Then $R = \sum f(n) = 6$, $S = \#\{n : f(n) \geq 1\} = 4$, and $Q = \sum f(n)^2 = 9 + 0 + 4 + 0 + 0 + 1 + 0 + 0 + 0 + 4 = 18$. The Cauchy–Schwarz bound gives $S \geq R^2 / Q = 36/18 = 2$, which is indeed $\leq 4$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy representation function values in a window of length h=10
f = np.array([3, 0, 2, 0, 0, 1, 0, 0, 0, 2])

# Compute R (first moment), S (support count), Q (second moment)
R = np.sum(f)          # 3+0+2+0+0+1+0+0+0+2 = 8
S = np.count_nonzero(f) # 4 nonzero entries
Q = np.sum(f**2)        # 9+0+4+0+0+1+0+0+0+4 = 18

# Cauchy-Schwarz: S >= R^2 / Q
assert R == 8, f"R should be 8, got {R}"
assert S == 4, f"S should be 4, got {S}"
assert Q == 18, f"Q should be 18, got {Q}"
assert S >= R**2 / Q, f"Cauchy-Schwarz violated: {S} < {R**2/Q}"
# Verify the bound value
assert R**2 / Q == 64.0 / 18.0, f"R^2/Q should be 64/18, got {R**2/Q}"
print("All checks passed: S >= R^2/Q holds.")
```

## 6. Verification & Where It Breaks

The proof is verified through a clean three-step chain: first-moment lower bound (Section 2), uniform second-moment upper bound (Section 3), and Cauchy–Schwarz assembly (Section 4) [s:009][s:022][s:024]. The exceptional set is stretched-exponentially small: $O(X \exp(-c_\varepsilon (\log X)^{1/4}))$, inherited from Guth–Maynard's prime-counting input [s:002][s:010]. The exponent threshold $\theta > 2/15 + \varepsilon$ is set by the Guth–Maynard range; pushing below $2/15$ would require a stronger short-interval prime asymptotic [s:006]. The second-moment bound $Q(x) \ll h$ relies critically on the Chen–Xu/Ding–Zhai smooth-number estimate for differences in $\mathcal{A}_\lambda$; for a generic dense set without this structure, the singular series average could diverge, breaking the $L^2$ control [s:019][s:021]. The paper also establishes a representation-function direction (Theorem 5.1): for the Romanoff model $f_{\mathrm{Rom}}(n)$, there always exists $n$ in a window of length $\asymp X \exp(-c_1 \sqrt{\log X})$ with $f_{\mathrm{Rom}}(n) \gg \log_2 X$, and for any $\theta \in (0,1)$ a positive proportion of windows of length $h = X^\theta$ contain such a high-multiplicity integer [s:027]. The question of whether every window $(X, X+h]$ with $h = X^\theta$ for $\theta < 1$ contains $n$ with $f_{\mathrm{Rom}}(n) \geq A$ for any fixed $A \geq 2$ remains open, as it would require simultaneous primality conditions closer to prime-constellation problems [s:038].
