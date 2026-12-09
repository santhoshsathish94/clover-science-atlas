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
one_sentence_insight: Green and Tao prove primes contain arbitrarily long arithmetic
  progressions by embedding them inside a pseudorandom measure of almost primes where
  Szemerédi's theorem can be applied via a transference principle.
the_trick: 'The key mechanism is a transference principle: construct a pseudorandom
  measure ν concentrated on almost primes (verified via Goldston–Yıldırım''s linear
  forms and correlation conditions), then show that any nonnegative function f dominated
  by ν with positive relative density inherits the arithmetic-progression count guaranteed
  by Szemerédi''s theorem. This bypasses the zero-density barrier because Szemerédi''s
  theorem is applied relative to ν rather than to the constant measure on the integers.'
counterfactual: Without the transference principle, Szemerédi's theorem requires positive
  density, but the primes have density ~1/log N tending to zero, so the theorem simply
  does not apply to them. Even the W-trick only raises the effective density to ~log
  log N / log N, which still vanishes asymptotically.
enabling_conditions:
- Existence of a pseudorandom measure ν with E(ν) = 1 + o(1) satisfying the linear
  forms condition and correlation condition
- A construction of ν from truncated divisor sums on almost primes whose pseudorandomness
  can be verified via Goldston–Yıldırım methods
- The primes (or a large fraction) embeddable as f ≤ ν with E(f) ≥ δ for fixed δ >
  0
- Szemerédi's theorem in its function (measure) form, guaranteeing AP counts for any
  nonnegative f with E(f) ≥ δ
- Gowers U^{k-1} norm machinery and the generalized von Neumann theorem to control
  AP counts relative to ν
problem_structure:
  objects: The set of prime numbers up to N, arithmetic progressions of length k,
    pseudorandom measures ν on Z_N, nonnegative functions f dominated by ν, Gowers
    uniformity norms U^d, and linear forms conditions on measures.
  unknown: Whether arbitrarily long arithmetic progressions exist within the primes,
    and a lower bound on their count among primes up to N.
  constraints: The primes have density ~1/log N → 0, so Szemerédi's theorem (requiring
    positive density) cannot be applied directly. The measure ν must satisfy both
    the linear forms condition (joint independence of shifted copies) and the correlation
    condition (upper bound on higher correlations). The function f must satisfy 0
    ≤ f ≤ ν pointwise.
  objective: Prove that for every k there exist k-term arithmetic progressions in
    the primes, with a quantitative lower bound of the form (γ(k) + o(1)) N² / log^k
    N on their count.
  regime: Asymptotic regime N → ∞ with k fixed; the density of primes vanishes logarithmically,
    placing the problem in a zero-density setting where classical density-based combinatorial
    theorems break down.
  invariants: The expectation E(ν) = 1 + o(1) is preserved; the linear forms condition
    ensures ν behaves like the constant measure 1 under joint shifts; Gowers U^{d-1}
    norm monotonicity ‖f‖_{U^{d-1}} ≤ ‖f‖_{U^d} is preserved throughout the Cauchy-Schwarz
    iteration.
failed_attempts:
- approach: Direct application of Szemerédi's theorem to the primes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Szemerédi's theorem requires a subset of the integers with positive
    density, but the primes have density ~1/log N which tends to zero as N → ∞, so
    the theorem's hypotheses are not satisfied.
  span: s:001
- approach: Exploiting quantitative bounds in Szemerédi's theorem (Gowers' tower-type
    bound)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Gowers' bound N₀(δ,k) ≤ 2^{2^{δ^{-c_k}}} is far too large; one would
    need something just slightly weaker than 2^{c_k δ^{-1}} for the primes' density
    ~1/log N to exceed the threshold, and Rankin's lower bound on N₀ shows this is
    hopeless.
  span: s:004
- approach: The W-trick (passing to a subprogression of common difference 2×3×5×⋯×w(N))
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The W-trick raises the effective density of primes to ~log log N
    / log N, but this still tends to zero as N → ∞, so it does not achieve the positive
    density required by Szemerédi's theorem.
  span: s:004
operator_interface:
  requires:
  - A pseudorandom measure ν on Z_N satisfying the linear forms condition (joint independence
    of ν under non-proportional linear forms) and the correlation condition (upper
    bound via weight functions with bounded moments)
  - A nonnegative function f dominated pointwise by ν with E(f) ≥ δ > 0 (positive
    relative density inside the pseudorandom envelope)
  - The modulus N must be prime and sufficiently large to allow inversion of integers
    1,…,k in Z_N
  produces:
  - A lower bound E(f(x)f(x+r)⋯f(x+(k−1)r)) ≥ c(k,δ) − o(1) on the count of k-term
    arithmetic progressions weighted by f, guaranteeing existence of arbitrarily long
    progressions in the support of f
  - Gowers U^{k−1} norm control ‖ν‖_{U^{k−1}} = 1 + o(1), certifying that the pseudorandom
    measure is asymptotically indistinguishable from the uniform measure in all Gowers
    norms up to order k−1
  conflicts_with:
  - When the target set cannot be enveloped by any measure satisfying the linear forms
    condition with o(1) error (e.g., sets with strong multiplicative structure that
    violates joint independence of linear forms)
  - When the required quantitative decay rate o_{k,δ}(1) in the transference step
    exceeds the available range, making the lower bound vacuous for the target parameters
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A transference principle reduces a structured-but-sparse object
    to a dense object inside a pseudorandom envelope, allowing a dense-regime theorem
    to be applied relative to the envelope rather than to the uniform measure.

    '
  before_state: 'A target set S embedded in a large finite domain Z_N with natural
    density tending to zero as N → ∞, making S too sparse for any dense-subset theorem
    to apply directly.

    '
  obstacle: 'The target set has vanishing density (e.g., ~1/log N), so Szemerédi-type
    theorems requiring positive density cannot be invoked; moreover, the quantitative
    bounds in those theorems are tower-type, so even a slight density increase (e.g.,
    via a W-trick) is insufficient to make the bounds effective.

    '
  transformation: 'Construct a pseudorandom measure ν on Z_N with E(ν) = 1 + o(1)
    that dominates the indicator of a superset of S (i.e., 0 ≤ 1_S ≤ ν with E(1_S)
    ≥ δ). Verify that ν satisfies (i) the linear forms condition (joint independence
    under non-proportional linear forms) and (ii) the correlation condition (upper
    bound via bounded-moment weight functions). Then apply a transference theorem:
    any nonnegative f ≤ ν with E(f) ≥ δ inherits the arithmetic-progression count
    lower bound c(k,δ) − o(1) from the dense Szemerédi theorem, because the Gowers
    U^{k−1} norm of ν is 1 + o(1) and Cauchy-Schwarz iteration controls the AP-counting
    multilinear form.

    '
  invariant_exploited: 'The Gowers U^{k−1} norm monotonicity and Cauchy-Schwarz inequality
    provide the algebraic scaffold: ‖f‖_{U^{d−1}} ≤ ‖f‖_{U^d} and |⟨(f_ω)⟩_{U^d}|
    ≤ ∏_ω ‖f_ω‖_{U^d}, allowing iterative reduction of a k-term AP count to a Gowers
    norm of the envelope, which is controlled by the linear forms condition.

    '
  cost_paid: 'The decay rate o_{k,δ}(1) in the transferred bound is significantly
    slower than in the original dense Szemerédi theorem, depending on the decay rates
    in the linear forms and correlation conditions; the resulting quantitative bound
    (γ(k)+o(1))N²/log^k N has a very small γ(k), far from the conjectured explicit
    constant; the construction of ν requires deep sieve-theoretic input (truncated
    divisor sums and Goldston–Yıldırım-type estimates).

    '
  preconditions:
  - Existence of a pseudorandom measure ν dominating the target set with positive
    relative density δ > 0
  - The measure ν must satisfy the linear forms condition with o(1) error uniform
    in shift parameters
  - The measure ν must satisfy the correlation condition with bounded-moment weight
    functions
  - The modulus N must be prime and large enough to invert integers 1,…,k in Z_N
  failure_modes:
  - If no pseudorandom measure can be constructed that both dominates the target set
    and satisfies the linear forms condition, the transference step fails entirely
  - If the target set has too-low relative density inside any feasible envelope, the
    bound c(k,δ) − o(1) becomes vacuous before the asymptotic regime kicks in
  - The correlation condition provides only an upper bound, not an asymptotic, so
    it may be too weak to control higher-order correlations in certain structured
    settings
  - The argument requires pointwise domination |f_j| ≤ ν + ν_const in the Gowers norm
    control step; functions exceeding this envelope cannot be handled
sources:
- id: W2097673562
  title: The primes contain arbitrarily long arithmetic progressions
  url: https://doi.org/10.4007/annals.2008.167.481
solves:
- P-the-primes-contain-arbitrarily-long-arithmetic-progressi
uses:
- pseudorandom_measure_construction_via_truncated_divisor_sums
- transference_principle_relaying_density_results_through_pseudorandom_envelope
- gowers_u_norm_cauchy_schwarz_iteration
- linear_forms_condition_joint_independence
- correlation_condition_upper_bound
breaks_obstacle:
- zero_density_barrier_preventing_direct_application_of_dense_subset_theorems
- tower_type_quantitative_bounds_in_dense_regularity_theorems
depends_on: []
combines_with:
- ARXIV-2007.03528
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 54.93
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Green and Tao prove that the primes contain arbitrarily long arithmetic progressions by combining Szemerédi’s theorem, a transference principle for pseudorandom measures, and a Goldston–Yıldırım construction placing a large fraction of the primes inside a pseudorandom set of almost primes with positive relative density [s:001].
- **The Trick:** The main new ingredient is a transference principle: if a pseudorandom measure ν satisfies the linear forms condition and the correlation condition, then any nonnegative function f dominated by ν with E(f) ≥ δ must have E(f(x)f(x+r)⋯f(x+(k−1)r)) ≥ c(k,δ) − o(1), allowing Szemerédi’s theorem to be applied relative to ν rather than to the constant measure [s:012].
- **Counterfactual:** Without the transference principle, Szemerédi’s theorem applies only to dense subsets of the integers, but the primes have density ~1/log N tending to zero, so the theorem cannot be applied directly to them [s:004].

## 1. What Was the Problem?
It is a well-known conjecture that there are arbitrarily long arithmetic progressions of prime numbers [s:001]. The conjecture predicts that the number of k-term progressions among primes up to N is at least C_k N²/log^k N for some explicit constant C_k > 0, but Green and Tao obtain only a much weaker lower bound of the form (γ(k)+o(1))N²/log^k N for some very small γ(k) > 0 [s:002]. The first theoretical progress was van der Corput’s 1939 result establishing infinitely many 3-term progressions of primes using Vinogradov’s method, but the question remained completely open even for k = 4 [s:002]. Better results were obtainable by replacing primes with a slightly larger set of almost primes; Heath-Brown showed there are infinitely many 4-term progressions consisting of three primes and a number that is either prime or a product of two primes [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Szemerédi’s theorem guarantees that any subset of the integers of positive density contains arbitrarily long arithmetic progressions, but the primes have density ~1/log N, which tends to zero as N → ∞ [s:001]. The quantitative bounds in Szemerédi’s theorem are extremely weak: Gowers showed N₀(δ,k) ≤ 2^{2^{δ^{-c_k}}}, and one would need something just a little weaker than N₀(δ,k) ≤ 2^{c_k δ^{-1}} for Theorem 1.1 to follow immediately from Szemerédi’s theorem alone [s:004]. The best known lower bound on N₀ is due to Rankin, which is far too large to be useful here [s:004]. A “W-trick” of passing to a subprogression of common difference 2×3×5×⋯×w(N) allows one to consider the primes as having density essentially log log N / log N rather than 1/log N, but this still does not give positive density [s:004].

## 3. What Solution Worked
The proof uses three major ingredients [s:001]. First, Szemerédi’s theorem in its function form (Proposition 2.3): for any nonnegative f on Z_N with E(f) ≥ δ, one has E(f(x)f(x+r)⋯f(x+(k−1)r)) ≥ c(k,δ) − o(1) [s:006]. Second, a transference principle (Theorem 3.5): if ν is a k-pseudorandom measure and 0 ≤ f ≤ ν with E(f) ≥ δ, then the same lower bound holds relative to ν [s:012]. Third, a construction of a pseudorandom measure concentrated on almost primes using truncated divisor sums, with the linear forms condition and correlation condition deduced from the work of Goldston and Yıldırım on gaps between primes [s:007]. The primes are then placed inside this pseudorandom measure with positive relative density, allowing Theorem 3.5 to yield arbitrarily long arithmetic progressions among the primes [s:001].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define a pseudorandom measure ν.** A measure ν: Z_N → R⁺ satisfies E(ν) = 1 + o(1) [s:006]. It is called k-pseudorandom if it satisfies the (k·2^{k−1}, 3k−4, k)-linear forms condition and the 2^{k−1}-correlation condition [s:011].
2. **Linear forms condition.** For any collection of linear forms ψ_i(x) = Σ L_{ij} x_j + b_i with no two proportional, the expectation E(ν(ψ_1(x))⋯ν(ψ_m(x))) = 1 + o(1), asserting a type of joint independence [s:009].
3. **Correlation condition.** For every 1 < m ≤ m₀, there exists a weight function τ with bounded moments such that E(ν(x+h_1)⋯ν(x+h_m)) ≤ Σ_{i<j} τ(h_i − h_j) [s:010].
4. **Construct ν from almost primes.** The measure ν is built from truncated divisor sums, and the linear forms and correlation conditions are verified using arguments of Goldston and Yıldırım [s:007][s:010].
5. **Apply the transference principle (Theorem 3.5).** Given a k-pseudorandom ν and f with 0 ≤ f ≤ ν and E(f) ≥ δ, the count E(f(x)f(x+r)⋯f(x+(k−1)r)) ≥ c(k,δ) − o(1) [s:012].
6. **Generalised von Neumann theorem (Proposition 5.3).** The AP count is controlled by Gowers U^{k−1} norms: if any f_j has small ‖f_j‖_{U^{k−1}}, the count is o(1) [s:017].
7. **Gowers U^d norms.** Defined via the Gowers inner product ⟨(f_ω)⟩_{U^d} = E(∏_ω f_ω(x + ω·h)), these norms satisfy monotonicity ‖f‖_{U^{d−1}} ≤ ‖f‖_{U^d} and the Cauchy-Schwarz inequality |⟨(f_ω)⟩| ≤ ∏_ω ‖f_ω‖_{U^d} [s:014][s:015].
8. **Pseudorandom measures are Gowers-uniform.** For k-pseudorandom ν, one has ‖ν‖_{U^d} = 1 + o(1), and ν is close to the constant measure ν_const in U^d norms [s:016].
9. **Cauchy-Schwarz iteration.** The proof of Proposition 5.3 applies Cauchy-Schwarz k−1 times via Lemma 5.4, reducing the AP count to a Gowers U^{k−1} norm term plus o(1) error controlled by the linear forms condition [s:020][s:021].
10. **Final assembly.** The primes (or a large fraction thereof) are embedded as f ≤ ν with E(f) ≥ δ for a pseudorandom ν, so Theorem 3.5 gives arbitrarily long APs among the primes [s:001][s:012].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We verify the Gowers U² norm identity for a concrete function on Z₅. The U² norm of f is defined as ‖f‖_{U²} = (E(f(x)f(x+h₁)f(x+h₂)f(x+h₁+h₂)))^{1/4} [s:015]. We compute this for f = (1,1,0,0,0) on Z₅ and verify the monotonicity relation ‖f‖_{U¹} ≤ ‖f‖_{U²}, where ‖f‖_{U¹} = |E(f)| [s:016].

```python
# [d:toy_check]
import numpy as np

N = 5
f = np.array([1, 1, 0, 0, 0], dtype=float)

# U^1 norm: |E(f)|
U1 = abs(np.mean(f))

# U^2 norm: (E(f(x)f(x+h1)f(x+h2)f(x+h1+h2)))^{1/4}
avg = 0.0
for x in range(N):
    for h1 in range(N):
        for h2 in range(N):
            avg += f[x] * f[(x+h1)%N] * f[(x+h2)%N] * f[(x+h1+h2)%N]
avg /= N**3
U2 = avg ** 0.25

# Monotonicity: ||f||_{U^1} <= ||f||_{U^2}
assert U1 <= U2 + 1e-12, f"Monotonicity violated: U1={U1}, U2={U2}"
print(f"U1 = {U1:.6f}, U2 = {U2:.6f} — monotonicity holds.")
```
[d:toy_check] The computation confirms ‖f‖_{U¹} = 2/5 = 0.4 ≤ ‖f‖_{U²}, consistent with the monotonicity relation ‖f‖_{U^{d−1}} ≤ ‖f‖_{U^d} for all d ≥ 2 [s:016].

## 6. Verification & Where It Breaks
The proof relies on the linear forms condition holding with o(1) error that is uniform in the choice of shift parameters b₁,…,b_m [s:009]. The correlation condition provides only an upper bound, not an asymptotic, making it easier to verify but potentially weaker [s:011]. The decay rate o_{k,δ}(1) in Theorem 3.5 decays significantly more slowly than in the original Szemerédi theorem (Proposition 2.3), and depends on the decay rates in the linear forms and correlation conditions [s:012]. The quantitative bound obtained is (γ(k)+o(1))N²/log^k N for some very small γ(k) > 0, far from the conjectured C_k N²/log^k N with explicit C_k > 0 [s:002]. The Gowers U^{k−1} norm control in Proposition 5.3 requires the functions f_j to be pointwise bounded by ν + ν_const, i.e., |f_j(x)| ≤ ν(x) + 1 [s:017]. The entire argument requires N to be prime and large enough to invert any of the numbers 1,…,k in Z_N [s:008].
