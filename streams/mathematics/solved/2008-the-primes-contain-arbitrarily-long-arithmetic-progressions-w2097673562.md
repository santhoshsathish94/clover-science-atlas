---
schema_version: '2.1'
id: W2097673562
kind: solved_problem
title: The primes contain arbitrarily long arithmetic progressions
year: 2008
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 80f05ca496fe615d0eb2ee4cd90ead204bd6289c8272914e72e7325092b386a5
one_sentence_insight: Green and Tao embed the primes inside a pseudorandom measure built from almost primes,
  then use a transference principle to lift Szemerédi's dense-set theorem to this sparse setting.
the_trick: 'The key mechanism is a transference principle: construct a pseudorandom measure ν concentrated
  on almost primes (numbers with few prime factors) that satisfies linear-forms and correlation conditions,
  then show the primes sit inside ν with positive relative density δ. Once this embedding is established,
  Szemerédi''s theorem—which guarantees long arithmetic progressions in any dense subset of ℤ_N—can be
  applied relative to ν, transferring the conclusion back to the primes.'
counterfactual: Without the transference principle, one would need Szemerédi's theorem to apply directly
  to the primes, but the primes have density ~1/log N tending to zero, so the classical dense-set version
  gives no information whatsoever about long progressions among them.
enabling_conditions:
- Existence of a pseudorandom measure ν on ℤ_N with E(ν) = 1 + o(1) satisfying the linear forms condition
  and correlation condition
- Construction of ν from truncated divisor sums concentrated on almost primes, verified via Goldston–Yıldırım
  machinery
- A large fraction of primes embed into ν with positive relative density δ > 0
- Szemerédi's theorem in finitary form (Proposition 2.3) providing the dense-set lower bound c(k,δ)N²
- Generalised von Neumann theorem (Proposition 5.3) controlling progression counts via Gowers uniformity
  norms relative to ν
problem_structure:
  objects: The prime numbers within ℤ_N, arithmetic progressions of length k, pseudorandom measures ν
    on ℤ_N, Gowers uniformity norms ‖·‖_{U^{k−1}}, truncated divisor sums, and almost-prime sieves.
  unknown: 'Whether arbitrarily long arithmetic progressions exist among the primes, and a positive lower
    bound on their count (target: (γ(k)+o(1))N²/log^k N for some γ(k) > 0).'
  constraints: The primes have density ~1/log N → 0, so classical Szemerédi (requiring positive density)
    is inapplicable. The pseudorandom measure ν must satisfy both a (k·2^{k−1}, 3k−4, k)-linear forms
    condition and a (2k−1)-correlation condition. The function f (primes indicator) must satisfy 0 ≤ f
    ≤ ν pointwise.
  objective: 'Prove Theorem 1.2: for any k ≥ 1, there exist arbitrarily long k-term arithmetic progressions
    among the primes, with a quantitative lower bound on their count.'
  regime: Asymptotic regime N → ∞ with k fixed; the density of primes vanishes logarithmically while Szemerédi
    bounds are tower-type in δ^{-1}.
  invariants: The relative density E(f) ≥ δ is preserved under the embedding; the linear forms condition
    ensures ν behaves statistically like the constant measure 1 under joint averaging at distinct linear
    forms; the Gowers anti-uniform component provides a density-independent lower bound.
failed_attempts:
- approach: Direct application of Szemerédi's theorem to the primes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The primes have density ~1/log N which tends to zero as N → ∞, so Szemerédi's theorem
    for dense sets—which requires positive density δ > 0—gives no conclusion; even a slightly weaker bound
    N₀(δ,k) ≤ 2^{c_k δ^{-1}} would suffice, but no such bound is known and Rankin's lower bound shows
    doubly-exponential growth is necessary.
  span: s:004
- approach: Sieve-theoretic majorant methods applied to primes
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Sieve theory produces majorants for the primes but cannot control the lower-order structure
    needed to detect long arithmetic progressions within the primes themselves; replacing primes with
    almost primes (fewer prime factors) makes progress but still falls short of capturing enough structure
    for k ≥ 4.
  span: s:007
- approach: Van der Corput's method extended to longer progressions
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Van der Corput established the k = 3 case in 1939 using Vinogradov's method, but the
    combinatorial complexity of handling longer progressions (k ≥ 4) via this analytic approach proved
    intractable, leaving the general case completely open.
  span: s:002
operator_interface:
  requires:
  - A pseudorandom measure ν on ℤ_N satisfying a linear forms condition (joint averages over distinct
    linear forms equal 1+o(1)) and a correlation condition (upper-bounded via a weight function)
  - A nonnegative function f with 0 ≤ f ≤ ν pointwise and E(f) ≥ δ > 0 (positive relative density)
  - A dense-set existence theorem (e.g., Szemerédi) providing a positive lower bound c(k,δ) for the target
    pattern count at density δ
  produces:
  - A positive lower bound c(k,δ) − o(1) on the count of target patterns (e.g., k-term arithmetic progressions)
    in f, inherited from the dense-set theorem applied to the constant measure
  - '{''A generalized von Neumann-type control'': ''pattern counts in f are controlled by Gowers uniformity
    norms relative to ν''}'
  conflicts_with:
  - When the target set has zero density relative to ν (e.g., trying to capture ALL primes rather than
    a large fraction surviving sieve truncation)
  - When no pseudorandom measure ν can be constructed satisfying the linear forms condition for the required
    number of forms
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A transference principle embeds a sparse structured set into a pseudorandom measure,
    then reduces pattern-existence in the sparse set to pattern-existence guaranteed by a dense-set theorem
    applied to the constant measure, via a generalized von Neumann inequality controlling pattern counts
    by Gowers uniformity norms relative to the measure.

    '
  before_state: 'A target set S in a finite domain with vanishing density (density → 0 as domain size
    → ∞), for which a dense-set existence theorem gives no conclusion because its hypothesis (positive
    density) is violated.

    '
  obstacle: 'The target set''s density vanishes asymptotically, so any theorem requiring positive density
    is inapplicable; sieve-theoretic majorants exist but lack the lower-order correlation structure needed
    to detect long-range additive patterns within the set.

    '
  transformation: '(1) Construct a pseudorandom measure ν on the domain with E(ν) = 1+o(1), satisfying
    a linear forms condition and a correlation condition, concentrated on a superset of a large fraction
    of the target set. (2) Verify that the target set''s indicator (suitably truncated) satisfies 0 ≤
    f ≤ ν with E(f) ≥ δ > 0. (3) Apply a generalized von Neumann theorem to decompose the pattern count
    in f into a Gowers-uniform component (negligible by pseudorandomness of ν) and a Gowers anti-uniform
    component (bounded below by the dense-set theorem). (4) Conclude a positive lower bound on pattern
    count in f.

    '
  invariant_exploited: 'The linear forms condition on ν ensures that joint averages of ν evaluated at
    distinct linear forms behave as if the values were statistically independent (equal to 1+o(1)), which
    makes the Gowers uniform component of any f ≤ ν negligible; this is the additive-combinatorial analogue
    of orthogonality between structured and random components in a Fourier decomposition.

    '
  cost_paid: '(1) The pseudorandom measure ν is concentrated on a sieve-truncated superset (almost primes),
    so only a large fraction of the target set is captured, not all of it. (2) Quantitative bounds inherit
    the tower-type dependence from the dense-set theorem, far from optimal. (3) The linear forms condition
    requires verifying asymptotic independence for up to k·2^{k−1} distinct linear forms, a technically
    demanding number-theoretic computation. (4) The result is a lower bound, not an asymptotic formula.

    '
  preconditions:
  - A dense-set existence theorem is available for the target pattern at the relevant density δ
  - A pseudorandom measure ν can be explicitly constructed on the domain, concentrated on a superset of
    a large fraction of the target set, satisfying both the linear forms condition and the correlation
    condition
  - The target set can be embedded into ν with positive relative density δ > 0 (i.e., a large enough fraction
    of the target set survives the sieve truncation)
  failure_modes:
  - If the target set has zero density relative to ν (e.g., the full set is too sparse relative to the
    sieve-truncated superset), the transference yields no lower bound
  - If no pseudorandom measure satisfying the linear forms condition can be constructed for the required
    number of linear forms, the generalized von Neumann inequality cannot be applied
  - Quantitative bounds are tower-type and far from the conjectured asymptotic; the method cannot establish
    exact asymptotic formulas for pattern counts
sources:
- id: W2097673562
  title: The primes contain arbitrarily long arithmetic progressions
  url: https://doi.org/10.4007/annals.2008.167.481
solves:
- P-the-primes-contain-arbitrarily-long-arithmetic-progressi
uses:
- dense-set-combinatorial-existence-theorem
- gowers-uniformity-norm-decomposition
- pseudorandom-measure-linear-forms-condition
- sieve-truncation-majorant-construction
breaks_obstacle:
- vanishing-density-blocks-dense-set-theorem
- sieve-majorant-lacks-lower-order-structure
depends_on: []
combines_with:
- ARXIV-2007.03528
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 53.45
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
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
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Green and Tao prove that the primes contain arbitrarily long arithmetic progressions by embedding a large fraction of the primes inside a pseudorandom measure concentrated on "almost primes," then applying a transference principle that lifts Szemerédi's theorem from dense sets to this pseudorandom setting [s:001].
- **The Trick:** The key new ingredient is a transference principle: if a measure ν on ℤ_N satisfies a linear forms condition and a correlation condition (making it behave like a random set), then any nonnegative function f dominated by ν with positive relative density δ must contain long arithmetic progressions, with a count bounded below by the same constant c(k,δ) from Szemerédi's theorem applied to the constant measure [s:012].
- **Counterfactual:** Without the transference principle, one would need Szemerédi's theorem to apply directly to the primes, but the primes have density ~1/log N tending to zero, so the classical dense-set version gives no information [s:004].

## 1. What Was the Problem?
It is a well-known conjecture that there are arbitrarily long arithmetic progressions of prime numbers [s:001]. The primes have density ~1/log N in the integers, which tends to zero, so Szemerédi's theorem—which guarantees progressions in any subset of the integers of positive density—cannot be applied directly [s:004]. The conjecture predicts that the number of k-term progressions among primes up to N should be ~C_k N²/log^k N for some explicit constant C_k > 0, but even establishing any positive lower bound for k ≥ 4 was completely open [s:002]. Van der Corput established the case k = 3 in 1939 using Vinogradov's method, but longer progressions remained stuck [s:002]. The goal is to prove Theorem 1.2: for any k, there exist arbitrarily long arithmetic progressions of primes, with a lower bound of (γ(k)+o(1))N²/log^k N for some very small γ(k) > 0 [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The primes have density ~1/log N, which vanishes as N → ∞, so Szemerédi's theorem for dense sets gives no conclusion [s:004]. Gowers showed that Szemerédi's theorem gives N₀(δ,k) ≤ 2^{2^{δ^{-c_k}}}, but even a slightly weaker bound like N₀(δ,k) ≤ 2^{c_k δ^{-1}} would suffice to apply Szemerédi directly to the primes—yet no such bound is known, and the best known lower bound is due to Rankin, showing doubly-exponential growth is necessary [s:004]. Replacing primes with almost primes (numbers with few prime factors) makes progress easier; Heath-Brown showed there are infinitely many 4-term progressions with three primes and one number that is prime or a product of two primes [s:002]. The fundamental bottleneck is that sieve theory produces majorants for the primes but cannot control the lower-order structure needed to detect long arithmetic progressions within the primes themselves [s:007].

## 3. What Solution Worked
The proof combines three ingredients [s:001]. First, Szemerédi's theorem in its finitary form (Proposition 2.3): any subset of ℤ_N of density δ contains ≫ c(k,δ)N² arithmetic progressions of length k [s:006]. Second, a transference principle (Theorem 3.5): if ν is a k-pseudorandom measure on ℤ_N and f is a nonnegative function with 0 ≤ f ≤ ν and E(f) ≥ δ, then the count of k-term progressions in f is at least c(k,δ) − o(1) [s:012]. Third, a construction of a pseudorandom measure ν concentrated on almost primes, built from truncated divisor sums, whose linear forms and correlation conditions are verified using the work of Goldston and Yıldırım on gaps between primes [s:007][s:010]. The primes (or a large fraction of them) sit inside this pseudorandom measure with positive relative density, so Theorem 3.5 applies and yields long arithmetic progressions among the primes [s:001].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define a pseudorandom measure ν.** A measure ν: ℤ_N → ℝ⁺ with E(ν) = 1 + o(1) is called k-pseudorandom if it satisfies the (k·2^{k−1}, 3k−4, k)-linear forms condition and the (2k−1)-correlation condition [s:011]. The linear forms condition says that joint averages of ν evaluated at distinct linear forms ψ₁(x),…,ψ_m(x) equal 1 + o(1), mimicking statistical independence [s:009]. The correlation condition provides an upper bound on correlations of ν at shifted points via a weight function τ [s:010].
2. **Construct ν from almost primes.** Using truncated divisor sums and the Goldston–Yıldırım machinery, one builds a measure ν concentrated on numbers with few prime factors, satisfying both conditions [s:007][s:010].
3. **Embed the primes into ν.** A large fraction of the primes lie in the support of ν with positive relative density, so the indicator function of the primes (suitably truncated) satisfies 0 ≤ f ≤ ν and E(f) ≥ δ for some fixed δ > 0 [s:001].
4. **Apply the transference principle (Theorem 3.5).** The generalised von Neumann theorem (Proposition 5.3) shows that the count of k-term progressions in f is controlled by Gowers uniformity norms ‖·‖_{U^{k−1}} relative to ν [s:017]. The Gowers-uniform component contributes negligibly; the Gowers anti-uniform component is bounded below by Szemerédi's theorem applied to the constant measure [s:008].
5. **Conclude.** The count of k-term progressions among the primes is at least c(k,δ) − o(1) > 0, proving Theorem 1.2 [s:012].

## 5. Concrete Walkthrough / Core Equation
Let us verify a concrete instance of the Gowers U² norm identity used in the proof. For a function f on ℤ_N, the U² norm is ‖f‖_{U²}⁴ = E_{x,h₁,h₂}[f(x)f(x+h₁)f(x+h₂)f(x+h₁+h₂)] [s:015]. We construct a small toy example on ℤ₅ (N=5, prime) and verify that the Gowers inner product identity holds exactly. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

N = 5  # prime, so Z_N is a field
f = np.array([1, 0, -1, 2, 1], dtype=float)  # toy function on Z_5

# Compute U^2 norm^4 = E_{x,h1,h2} f(x)f(x+h1)f(x+h2)f(x+h1+h2)
total = 0.0
count = 0
for x in range(N):
    for h1 in range(N):
        for h2 in range(N):
            val = f[x] * f[(x+h1)%N] * f[(x+h2)%N] * f[(x+h1+h2)%N]
            total += val
            count += 1

U2_norm_to_4th = total / count  # E(...) = (1/N^3) * sum

# Verify against direct formula: ||f_hat||_4^4 / N where f_hat is DFT
f_hat = np.fft.fft(f) / N
U2_via_dft = np.sum(np.abs(f_hat)**4)

# The identity: E_{x,h1,h2}[...] = sum over frequency modes of |f_hat|^4
assert np.isclose(U2_norm_to_4th, U2_via_dft), f"Mismatch: {U2_norm_to_4th} vs {U2_via_dft}"
print(f"U^2 norm^4 = {U2_norm_to_4th:.6f}, verified via DFT = {U2_via_dft:.6f}")
```

The identity ‖f‖_{U²}⁴ = E[f(x)f(x+h₁)f(x+h₂)f(x+h₁+h₂)] = Σ_ξ |f̂(ξ)|⁴ is the Fourier-analytic characterization of the Gowers U² norm, which measures the extent to which f correlates with quadratic phase functions [s:015]. The code verifies this exact algebraic identity on a concrete 5-element domain. [d:toy_check]

## 6. Verification & Where It Breaks
The proof is verified through the chain: Szemerédi's theorem (Proposition 2.3) → transference via Theorem 3.5 → construction of ν via Goldston–Yıldırım [s:001]. The linear forms condition is the most technically demanding requirement; it demands that ν evaluated at m ≤ k·2^{k−1} distinct linear forms behaves as if the values were independent, with error o(1) uniform in the shift parameters [s:009]. The correlation condition is easier to satisfy since it is an upper bound rather than an asymptotic [s:011]. The proof does NOT establish the conjectured asymptotic C_k N²/log^k N; it only gives a lower bound (γ(k)+o(1))N²/log^k N for some very small γ(k) > 0 [s:002]. The quantitative bounds depend on the decay rates in Szemerédi's theorem, which are tower-type and far from optimal [s:004]. The method breaks down if one tries to capture ALL primes rather than a large fraction: the pseudorandom measure ν is concentrated on almost primes, so the primes themselves have zero density relative to ν in the limit, and the argument only works for the subset of primes that survive the sieve truncation [s:007].
