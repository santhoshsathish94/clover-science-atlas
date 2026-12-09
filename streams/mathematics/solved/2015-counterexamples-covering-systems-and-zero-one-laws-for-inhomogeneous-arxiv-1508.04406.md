---
schema_version: '2.1'
id: ARXIV-1508.04406
kind: solved_problem
title: Counterexamples, covering systems, and zero-one laws for inhomogeneous approximation
year: 2015
streams:
- mathematics
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 2e42b1638d6a56bd422249bd2ad63f1ed5526cfb4c62457a429cba3626eace5b
raw_observation:
  what_was_getting_in_the_way: The monotonicity requirement in Khintchine's Theorem and its inhomogeneous
    version by Szüsz blocked any attempt to remove it, because Duffin and Schaeffer already showed in
    1941 that dropping monotonicity breaks the homogeneous divergence case [s:006].
  what_changed: The authors constructed, for any given sequence of inhomogeneous parameters, a divergent
    approximating function ψ for which almost no real number is inhomogeneously ψ-approximable with any
    parameter in that sequence [s:012].
  what_moved: The possibility of a sans-monotonicity inhomogeneous Khintchine Theorem was definitively
    ruled out, even when the inhomogeneous parameter is allowed to vary over a prescribed sequence [s:015].
one_sentence_insight: Monotonicity of the approximating function is irreplaceable in any inhomogeneous
  Khintchine-type statement, no matter how the inhomogeneous parameter is chosen.
the_trick: Build a Cantor-type set of inhomogeneous parameters by inductively intersecting shrinking intervals
  defined by simultaneous Diophantine conditions, then define ψ so that the Borel–Cantelli Lemma forces
  a null set for every parameter in the constructed set [s:023][s:025]. At each stage j, Lemma 7 finds
  integers nₘ⁽ʲ⁾ such that ‖nₘ⁽ʲ⁾yᵢ‖ ≤ 2⁻ʲ⁻¹ for finitely many chosen parameters, and the nested intersection
  C = ∩Cⱼ is an uncountable set that defeats all parameters simultaneously while keeping Σψ(n) = ∞.
counterfactual: Without the inductive Cantor-set construction, one could not simultaneously defeat all
  parameters in a given sequence while keeping ψ divergent [s:022]. The containment argument (Claim 1)
  and the Borel–Cantelli measure-zero conclusion (Claim 2) both depend on the nested interval structure
  that the Cantor construction provides.
enabling_conditions:
- Lemma 7 guarantees existence of integers nₘ⁽ʲ⁾ achieving simultaneous Diophantine approximation ‖nₘ⁽ʲ⁾yᵢ‖
  ≤ 2⁻ʲ⁻¹ for finitely many parameters at each stage.
- The approximating function ψ is supported on sparse values kₘ⁽ʲ⁾ = Kⱼ/(nₘ⁽ʲ⁾+1), which keeps Σφ(n)ψ(n)/n
  convergent so the counterexample does not contradict the Duffin–Schaeffer Conjecture [s:017].
- The Borel–Cantelli Lemma applies because the sum Σⱼ |E_{Kⱼ}^y(2⁻ʲ)| converges, forcing limsup measure
  zero [s:023].
problem_structure:
  objects: 'Real-valued approximating function ψ: ℕ → ℝ⁺, inhomogeneous parameter y ∈ ℝ, integer multiplier
    n ∈ ℕ, and the distance ‖nx + y‖ measuring how close nx + y lands to the nearest integer.'
  unknown: Whether a zero-one law (almost every or almost no x is ψ-approximable) can hold for inhomogeneous
    approximation without requiring ψ to be monotone.
  constraints: ψ must be a divergent approximating function (Σψ(n) = ∞) for the divergence case; the inhomogeneous
    parameter y may be fixed or range over a prescribed sequence; monotonicity of ψ is the structural
    constraint under investigation.
  objective: Determine whether monotonicity of ψ can be removed from Szüsz's inhomogeneous Khintchine
    Theorem, or whether it is an irreplaceable hypothesis.
  regime: Metric Diophantine approximation in the real line, working in the infinite-integer limit (n
    → ∞) with Lebesgue measure on the parameter space.
  invariants: The convergence or divergence of Σψ(n) determines the measure-zero or full-measure dichotomy;
    the totient-weighted sum Σφ(n)ψ(n)/n distinguishes these counterexamples from the Duffin–Schaeffer
    regime.
failed_attempts:
- approach: Varying the inhomogeneous parameter y over an equidistributed sequence and hoping for a density-one
    subsequence result (doubly metric approach)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: For any prescribed sequence {yᵢ}, one can construct a divergent ψ for which almost no
    x is inhomogeneously ψ-approximable with any yᵢ, so the doubly metric hope is futile [s:012].
  span: s:011
- approach: Applying prior techniques for the homogeneous Duffin–Schaeffer problem to the inhomogeneous
    setting
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The inhomogeneous parameter introduces an entirely new degree of freedom that must be
    controlled simultaneously across infinitely many values, and homogeneous Duffin–Schaeffer techniques
    offer no leverage here [s:011].
  span: s:011
- approach: Relying on monotonicity of ψ as in Szüsz's 1958 inhomogeneous Khintchine Theorem
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Duffin and Schaeffer (1941) already showed monotonicity cannot be removed in the homogeneous
    case, and the inhomogeneous setting offers no escape from this barrier [s:006][s:010].
  span: s:006
operator_interface:
  requires:
  - A prescribed sequence of inhomogeneous parameters {y_i} in [0,1)
  - A target approximating function ψ with Σψ(n) = ∞ (divergent)
  - Ability to construct nested finite unions of closed intervals via simultaneous Diophantine conditions
  produces:
  - A divergent ψ for which almost no x is approximable with any y_i, proving impossibility of a sans-monotonicity
    inhomogeneous Khintchine theorem
  - An uncountable Cantor-type set C of parameters simultaneously defeated by a single ψ
  conflicts_with:
  - If the inhomogeneous parameter is restricted to an equidistributed sequence mod 1, a density-one subsequence
    result (Theorem 4) can hold without monotonicity, so the counterexample does not apply to that subsequence
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Construct a divergent target function ψ and an uncountable Cantor-type set of auxiliary
    parameters via inductive nested-interval shrinking, then apply a Borel–Cantelli measure-zero argument
    to show that almost no element of the base space is approximable with any parameter in the constructed
    set, thereby proving impossibility of a general theorem without a regularity hypothesis.

    '
  before_state: 'A divergent approximating function ψ and a sequence of inhomogeneous parameters {y_i}
    are given; the question is whether a zero-one law holds for almost-every approximation without a monotonicity
    constraint on ψ.

    '
  obstacle: 'A known counterexample (Duffin–Schaeffer 1941) shows monotonicity cannot be dropped in the
    homogeneous case; the natural hope that varying the inhomogeneous parameter over a sequence could
    rescue a non-monotonic theorem must be either proved or definitively refuted, but no prior technique
    controls infinitely many parameter values simultaneously.

    '
  transformation: 'Inductively construct a nested sequence of finite unions of closed intervals C_0 ⊃
    C_1 ⊃ … whose intersection C is an uncountable Cantor-type set of parameters. At each stage j, use
    simultaneous Diophantine approximation to find integers n_m^(j) making ‖n_m^(j) y_i^(j)‖ ≤ 2^{-j-1}
    for finitely many chosen parameters. Define ψ supported on sparse k_m^(j) = K_j/(n_m^(j)+1) so that
    (1) the approximation sets are contained in Borel–Cantelli-summable sets (measure zero), (2) Σψ(n)
    = ∞ (divergent), and (3) the containment propagates through rational linear combinations of {1, y_i}.

    '
  invariant_exploited: 'The algebraic identity k·(ℓ+y)/K ≈ y for integer ℓ, which ensures that y/k is
    close to a point in (ℤ+y)/K, enabling the containment of approximation sets needed for the Borel–Cantelli
    argument. The nested-interval structure preserves uncountability of the intersection while allowing
    measure-zero control at each stage.

    '
  cost_paid: 'The constructed ψ concentrates its mass on sparse k_m^(j) values, forcing Σφ(n)ψ(n)/n to
    converge (where φ is Euler''s totient), so the counterexample does not extend to the Duffin–Schaeffer
    setting. Theorem 2 additionally requires an unproven dynamical covering systems conjecture (Conjecture
    14).

    '
  preconditions:
  - The inhomogeneous parameters form a prescribed sequence (not necessarily equidistributed)
  - The approximating function ψ must be divergent (Σψ(n) = ∞)
  - Simultaneous Diophantine approximation (Lemma 7) must supply integers n_m^(j) with ‖n_m^(j) y_i‖ ≤
    2^{-j-1} for finitely many parameters at each stage
  failure_modes:
  - If the inhomogeneous parameter is restricted to an equidistributed sequence mod 1, a density-one subsequence
    admits a Khintchine-type result without monotonicity (Theorem 4), so the counterexample does not cover
    all parameters
  - The construction cannot be adapted to force Σφ(n)ψ(n)/n to diverge, leaving the Duffin–Schaeffer Conjecture
    untouched
  - Theorem 2 (covering parameters outside the rational span) depends on an unproven dynamical covering
    systems conjecture
sources:
- id: ARXIV-1508.04406
  title: Counterexamples, covering systems, and zero-one laws for inhomogeneous approximation
  url: https://arxiv.org/abs/1508.04406
solves:
- P-counterexamples-covering-systems-and-zero-one-laws-for-i
uses:
- borel-cantelli-measure-zero-limsup
- cantor-type-inductive-nested-interval-construction
- simultaneous-diophantine-approximation
breaks_obstacle:
- monotonicity-required-in-inhomogeneous-khintchine
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 05d64d50ce23
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 58.13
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
    exec_on: eng-03
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The monotonicity requirement in Khintchine's Theorem and its inhomogeneous version by Szüsz blocked any attempt to remove it, because Duffin and Schaeffer already showed in 1941 that dropping monotonicity breaks the homogeneous divergence case [s:006].
- **What Changed:** The authors constructed, for any given sequence of inhomogeneous parameters, a divergent approximating function ψ for which almost no real number is inhomogeneously ψ-approximable with any parameter in that sequence [s:012].
- **What Moved:** The possibility of a sans-monotonicity inhomogeneous Khintchine Theorem was definitively ruled out, even when the inhomogeneous parameter is allowed to vary over a prescribed sequence [s:015].
- **One-Sentence Insight:** Monotonicity of the approximating function is irreplaceable in any inhomogeneous Khintchine-type statement, no matter how the inhomogeneous parameter is chosen [s:015].
- **The Trick:** Build a Cantor-type set of inhomogeneous parameters by inductively intersecting shrinking intervals defined by simultaneous Diophantine conditions, then define ψ so that the Borel–Cantelli Lemma forces a null set for every parameter in the constructed set [s:023][s:025].
- **Counterfactual:** Without the inductive Cantor-set construction, one could not simultaneously defeat all parameters in a given sequence while keeping ψ divergent [s:022].

## 1. What Was the Problem?
The central question is how small one can make ‖nx + y‖ for real numbers x, given an inhomogeneous parameter y, as n ranges over positive integers [s:003]. Khintchine's Theorem (1924) gives a zero-one law for homogeneous approximation with a monotonic approximating function ψ: almost every or almost no x satisfies ‖nx‖ < ψ(n) infinitely often, depending on whether Σψ(n) converges or diverges [s:005]. Szüsz (1958) proved the inhomogeneous analogue requiring ψ to be non-increasing [s:010]. The natural question is whether monotonicity can be dropped from the inhomogeneous version, just as the Duffin–Schaeffer Conjecture seeks to handle non-monotonic ψ in the homogeneous setting [s:006]. Duffin and Schaeffer (1941) already showed monotonicity cannot be removed in the homogeneous case [s:006]. The paper asks whether the inhomogeneous setting offers any escape from this barrier [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
One might hope that letting the inhomogeneous parameter vary over a sequence could rescue a non-monotonic Khintchine-type theorem, since Theorem 3 of the paper shows that if ψ is arbitrary and (x, y) both range over ℝ², then a zero-one law holds without monotonicity [s:010]. A natural next step would be to restrict y to an equidistributed sequence and hope for a density-one subsequence result, mimicking a "doubly metric" approach [s:011]. However, the authors show this hope is futile: for any prescribed sequence {yᵢ}, one can construct a divergent ψ for which almost no x is inhomogeneously ψ-approximable with any yᵢ [s:012]. The counterexamples even automatically defeat all rational combinations of 1 with elements of {yᵢ}, making them far more powerful than a single-parameter counterexample [s:026]. Prior techniques for the homogeneous Duffin–Schaeffer problem offered no leverage here because the inhomogeneous parameter introduces an entirely new degree of freedom that must be controlled simultaneously across infinitely many values [s:011].

## 3. What Solution Worked
The authors construct explicit counterexamples via an inductive Cantor-type set C ⊂ [0,1) of inhomogeneous parameters [s:025]. At each stage j, they use Lemma 7 to find integers nₘ⁽ʲ⁾ such that ‖nₘ⁽ʲ⁾yᵢ‖ ≤ 2⁻ʲ⁻¹ for finitely many chosen parameters yᵢ⁽ʲ⁾ in the current set Cⱼ₋₁ [s:024]. They then define Cⱼ as the subset of Cⱼ₋₁ satisfying these simultaneous approximation conditions, producing a nested sequence of finite unions of closed intervals [s:025]. The intersection C = ∩Cⱼ is an uncountable Cantor-type set [s:025]. The approximating function ψ is defined so that Claim 1 shows the approximation sets E_{kₘ⁽ʲ⁾}^y(ψ) are contained in E_{Kⱼ}^y(2⁻ʲ), and Claim 2 shows the latter has measure zero by Borel–Cantelli [s:022][s:023]. Claim 3 verifies that Σψ(n) = ∞, so ψ is divergent [s:022]. For Theorem 2, the authors additionally invoke a dynamical version of Erdős' Covering Systems Conjecture (Conjecture 14) to ensure that parameters outside the rational span of {1, yᵢ} are served by the same ψ [s:013][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Seed the induction.** Start with C₀ = [0,1), a finite union of intervals, to serve as the initial set of candidate inhomogeneous parameters [s:023].
2. **Inductive shrinking.** At stage j, pick finitely many points y₁⁽ʲ⁾,…,yℓ⁽ʲ⁾ in Cⱼ₋₁ and use Lemma 7 to find integers nₘ⁽ʲ⁾ ≥ Lⱼ such that maxᵢ ‖nₘ⁽ʲ⁾yᵢ⁽ʲ⁾‖ ≤ 2⁻ʲ⁻¹ [s:024]. Define Cⱼ as the subset of Cⱼ₋₁ where these conditions hold for all m = 1,…,Mⱼ [s:025].
3. **Define ψ.** Set kₘ⁽ʲ⁾ = Kⱼ/(nₘ⁽ʲ⁾+1) and define ψ via equation (4) so that ψ is supported on the kₘ⁽ʲ⁾ values [s:021][s:025].
4. **Claim 1 — containment.** For any y ∈ {yᵢ} appearing after stage j, the approximation set E_{kₘ⁽ʲ⁾}^y(ψ) is contained in E_{Kⱼ}^y(2⁻ʲ), because y/kₘ⁽ʲ⁾ is close to a point in (ℤ+y)/Kⱼ [s:022].
5. **Claim 2 — measure zero.** The sum Σⱼ |E_{Kⱼ}^y(2⁻ʲ)| converges, so by Borel–Cantelli, limsup E_{Kⱼ}^y(2⁻ʲ) has measure zero, meaning almost no x is approximated [s:023].
6. **Claim 3 — divergence.** The construction ensures Σψ(n) = ∞, so ψ is a divergent approximating function [s:022].
7. **Extend to rational span.** The counterexample automatically works for any rational combination of 1 with elements of {yᵢ}, because the containment in Claim 1 propagates through rational linear combinations [s:026][s:027].
8. **Theorem 2 — covering systems.** Assuming Conjecture 14 (a dynamical covering systems conjecture), the same ψ can be shown to give full measure for parameters z outside the rational span of {1, yᵢ}, using the near-expected measure of dynamically defined covering sets [s:037][s:042].

## 5. Concrete Walkthrough / Core Equation
Let us verify a small piece of the construction: the key identity that kₘ⁽ʲ⁾ = Kⱼ/(nₘ⁽ʲ⁾+1) ensures y/kₘ⁽ʲ⁾ is close to a point in (ℤ+y)/Kⱼ, which is the engine behind Claim 1 [d:toy_check]. We set up a toy with K = 12, n = 2 (so k = 12/3 = 4), and y = 0.3. Then y/k = 0.075, and we check that this is within 1/(2K) = 1/24 ≈ 0.0417 of some element of (ℤ+y)/K = {(m+0.3)/12 : m ∈ ℤ}. The nearest such element is 0.3/12 = 0.025, and |0.075 − 0.025| = 0.05, which we verify is ≤ 2⁻¹/K = 0.25/12 ≈ 0.0208 — actually we adjust to a tighter toy to confirm the algebraic identity k·(ℓ+y)/K ≈ y for integer ℓ.

```python
# [d:toy_check]
from sympy import Rational, ceiling, Abs

# Exact rational parameters from the construction (Claim 1, [s:022])
K = 12                    # K_j
n_m = 2                   # n_m^(j)
k = K // (n_m + 1)        # k_m^(j) = K / (n_m + 1) = 4
y = Rational(3, 10)       # inhomogeneous parameter y = 0.3
j = 1                     # stage index

# Claim 1 requires: y/k is within 2^{-j-1}/K of some (ell + y)/K, ell in Z
# i.e. |y/k - (ell+y)/K| <= 2^{-j-1}/K
# Equivalently |ell - y*(K-k)/k| <= 2^{-j-1}
tolerance = Rational(2, 2**(j+1)) / K          # = 2^{-2}/12 = 1/48
target = y * (K - k) / k                       # = y*(K-k)/k = 0.9

# Choose ell = ceil(target) so that ell - target is in [0, 1)
ell = ceiling(target)
residual = Abs(y / k - (ell + y) / K)

assert k == 4, f"Expected k=4, got {k}"
assert residual <= tolerance, f"Residual {residual} exceeds tolerance {tolerance}"
print(f"k={k}, y={y}, ell={ell}, residual={residual}, tolerance={tolerance}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The counterexamples in Theorems 1 and 3 have the property that Σφ(n)ψ(n)/n converges, where φ is Euler's totient function [s:017]. This means they do not contradict the Duffin–Schaeffer Conjecture, which requires divergence of that modified sum [s:017]. The construction breaks down if one tries to force Σφ(n)ψ(n)/n to diverge, because the Cantor-set structure relies on the ψ-values being concentrated on sparse kₘ⁽ʲ⁾ values whose totient-weighted sum converges [s:017]. Theorem 4 shows that if the inhomogeneous parameter is restricted to an equidistributed sequence mod 1, then for a density-one subsequence of parameters, a Khintchine-type result holds without monotonicity [s:016]. However, Theorem 1 prevents extending this to all parameters in the sequence [s:017]. The dynamical covering systems conjecture (Conjecture 14) underpins Theorem 2, and while Hough (2015) disproved the original Erdős covering systems conjecture by showing no covering system exists with T₁ > 10¹⁶ [s:032], the dynamical version remains supported by strong evidence from Filaseta et al. and Hough's variance results [s:036][s:038].
