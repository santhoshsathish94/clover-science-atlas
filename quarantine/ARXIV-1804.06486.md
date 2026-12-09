---
schema_version: '2.1'
id: ARXIV-1804.06486
kind: solved_problem
title: On coprime percolation, the visibility graphon, and the local limit of the GCD profile
year: 2018
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 4b3cfc6f9957092e5b49b37e86788b1d713f084d2640876537c85d13e5fb015c
one_sentence_insight: The local pattern of coprimality and GCD labels around a random lattice point converges
  to an explicit independent-coset product measure for any Følner sequence.
the_trick: Lift the coprime-colouring problem to the profinite completion Ẑ^d, where Haar measure decomposes
  into independent p-adic valuations across all primes, giving a clean product-space limit. Then exploit
  the fact that the min map from {0,1}^Prime to {0,1} is upper semicontinuous—enough to yield stochastic
  domination of any limit point by the target measure—and squeeze to equality using the classical 1/ζ(d)
  density pinned at every translate.
counterfactual: Without the Følner condition, reduction modulo N need not be uniform, so the profinite
  lifting collapses and the local GCD distribution may fail to converge at all. Without the 1/ζ(d) density
  pin, stochastic domination alone gives only an inequality, not the equality needed to identify the limit
  measure uniquely.
enabling_conditions:
- Følner condition on the sequence of observation windows (boundary-to-volume ratio vanishes)
- Compactness of the profinite completion Ẑ^d providing automatic tightness in the lifted space
- Classical 1/ζ(d) density of coprime d-tuples available as an anchor for the squeeze argument
- Upper semicontinuity of the min map sufficient to transfer convergence from the prime-by-prime lift
  to the coprime indicator
problem_structure:
  objects: Colourings of Z^d by coprimality (binary) or GCD value (natural-number-valued), viewed as random
    elements of {0,1}^{Z^d} or N^{Z^d}; Følner sequences in Z^d; the profinite completion Ẑ^d with its
    Haar measure; prime-by-prime indicator fields indexed by all primes.
  unknown: The limiting probability measure μ_{∞,cop} on {0,1}^{Z^d} (and μ_{∞,gcdcol} on N^{Z^d}) describing
    the local neighbourhood structure of coprimality/GCD labels around a uniformly chosen lattice point.
  constraints: The min map from {0,1}^Prime to {0,1} is only upper semicontinuous, not continuous, so
    weak convergence does not transfer automatically; the Følner condition is necessary but not sufficient
    without the density pin; tightness of GCD requires d ≥ 2.
  objective: Identify the unique limiting measure μ_{∞,cop} (resp. μ_{∞,gcdcol}) and prove weak convergence
    of the local colouring distributions along any Følner sequence.
  regime: Asymptotic regime of growing Følner sequences in Z^d with d ≥ 2; the local window is fixed-size
    while the observation region expands to fill all of Z^d.
  invariants: The density of coprime d-tuples equals 1/ζ(d) regardless of the Følner sequence chosen;
    the p-adic valuations are independent across primes under Haar measure on Ẑ^d; the product-of-independent-cosets
    structure of the limit measure is sequence-independent.
failed_attempts:
- approach: Direct convergence via continuity of the min map from prime-by-prime indicators to the coprime
    indicator
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The min map from {0,1}^Prime to {0,1} is only upper semicontinuous, not continuous, on
    the infinite product space, so weak convergence of the prime-by-prime measures does not automatically
    transfer to the coprime-colouring measure.
  span: s:034
- approach: Prior work by Vardi and Pleasants–Huck restricted to specific ball geometries
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Their techniques and vocabulary were limited to particular ball-shaped observation windows
    and could not be extended to general Følner sequences, leaving the structural question of sequence-independent
    convergence unresolved.
  span: s:024
operator_interface:
  requires:
  - A Følner sequence (or equivalent averaging family) on the underlying group/lattice so that uniform
    sampling becomes uniform modulo every finite quotient
  - A known global density constant (e.g., 1/ζ(d)) for the target observable at every translate, enabling
    the squeeze
  - A compact product decomposition (profinite or otherwise) of the algebraic structure so that independent-per-component
    Haar-type measures exist
  - The target observable must be expressible as a semicontinuous function (upper or lower) of a continuous
    observable on the compact lift
  produces:
  - A unique limiting probability measure on the configuration space, identified as the pushforward of
    the Haar/product measure under the projection map
  - Stochastic domination of every limit point by the lifted measure, which upgrades to equality when
    marginals are pinned
  - Convergence of local statistics (correlations, densities) to explicit product-of-independent-coset
    values
  conflicts_with:
  - Sequences that are not Følner (e.g., sparse sublattices) where modular uniformity fails and no limit
    exists
  - Observables that are genuinely discontinuous in both directions (neither upper nor lower semicontinuous)
    on the compact lift, where stochastic domination cannot be established
  - Dimensions or settings where the global density constant is unknown or where tightness of the relevant
    statistic fails (e.g., d=1 for GCD profile)
operator_card:
  operator_class: dimensional_lifting
  abstract_form: 'Lift a discrete configuration problem into a compact product space where independent
    component-wise measures exist, prove convergence there via equidistribution, then project back using
    semicontinuity to obtain stochastic domination, and squeeze to equality using a known global density
    constant.

    '
  before_state: 'A sequence of empirical measures on a discrete configuration space {0,1}^G (or ℕ^G) indexed
    by a growing averaging family, where each empirical measure records local patterns of a number-theoretic
    or combinatorial observable.

    '
  obstacle: 'The observable of interest is a discontinuous function (specifically, an infinite minimum/infimum)
    of a simpler component-wise observable on the configuration space. Weak convergence of the simpler
    observable does not transfer to the discontinuous one because the minimum map is only upper semicontinuous,
    not continuous, on the infinite product topology.

    '
  transformation: '(1) Embed the discrete group densely into its profinite (or compact product) completion
    where Haar measure factorizes as an independent product across prime components. (2) Show the averaging
    family becomes equidistributed modulo every finite quotient, giving convergence of the component-wise
    observable to the product Haar measure. (3) Apply upper semicontinuity of the minimum map to obtain
    stochastic domination of any limit point by the projected Haar measure. (4) Pin the marginal at each
    site using a known global density, forcing equality by the domination-plus-equal-marginals criterion.

    '
  invariant_exploited: 'The Chinese Remainder Theorem gives a ring isomorphism Z/NZ ≅ ∏_p Z/p^eZ, which
    lifts to a homeomorphism of the profinite completion with a product of compact p-adic spaces. Haar
    measure on this product is the independent product of Haar measures on each factor, making component-wise
    events independent. The upper semicontinuity of the infimum/min map on compact spaces provides a one-sided
    continuity that suffices for stochastic domination.

    '
  cost_paid: 'The lifting introduces an infinite product space (profinite completion) that is compact
    but not discrete, so one cannot directly compute with it—only characterize measures on it. The squeeze
    step requires an external input (the global density 1/ζ(d)) that must be established independently.
    The semicontinuity argument gives only stochastic domination, not direct convergence, so the density
    pin is essential and cannot be replaced by a purely local argument.

    '
  preconditions:
  - The averaging family must satisfy the Følner condition (boundary-to-volume ratio tends to zero) so
    that uniform sampling becomes uniform modulo every finite-index subgroup
  - The algebraic structure must admit a compact product decomposition (e.g., profinite completion of
    Z^d is ∏_p Z_p^d) with a well-defined Haar measure
  - The target observable must be expressible as an upper (or lower) semicontinuous function of a continuous
    observable on the compact lift
  - A global density constant for the target observable must be known at every translate to enable the
    squeeze from domination to equality
  failure_modes:
  - If the averaging family is not Følner, modular equidistribution fails and the lifted convergence does
    not hold
  - If the observable is genuinely discontinuous in both directions (neither upper nor lower semicontinuous),
    stochastic domination cannot be established and the squeeze is unavailable
  - If the global density constant is unknown or varies by translate, the squeeze cannot be closed and
    one obtains only an inequality
  - In degenerate dimensions or parameter regimes where the relevant statistic is not tight (e.g., GCD
    in d=1), the limit does not exist in the lifted space either
sources:
- id: ARXIV-1804.06486
  title: On coprime percolation, the visibility graphon, and the local limit of the GCD profile
  url: https://arxiv.org/abs/1804.06486
solves:
- P-on-coprime-percolation-the-visibility-graphon-and-the-lo
uses:
- chinese-remainder-lifting-to-compact-product
- stochastic-domination-squeeze-via-marginal-pin
- semicontinuity-bridge-for-discontinuous-observables
breaks_obstacle:
- discontinuous-minimum-map-blocks-weak-convergence-transfer
- non-folner-sequences-lack-modular-uniformity
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 57.68
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The local pattern of coprimality (or GCD) around a uniformly chosen point of $\mathbb{Z}^d$ converges to an explicit product-of-independent-cosets measure $\mu_{\infty,\text{cop}}$ (resp. $\mu_{\infty,\gcdcol}$), and this convergence holds for *any* Følner sequence, not just balls [s:023][s:017].
- **The Trick:** Lift the problem to the profinite completion $\hat{\mathbb{Z}}^d$, where Haar measure gives a clean i.i.d.-across-primes structure, then project back down using the fact that the $\min$ map from $\{0,1\}^{\text{Prime}}$ to $\{0,1\}$ is upper semicontinuous—enough to get stochastic domination, which combined with the $1/\zeta(d)$ density pin at the origin forces equality [s:034][s:036][s:041].
- **Counterfactual:** Without the Følner condition, the local GCD distribution need not converge at all; without the $1/\zeta(d)$ density assumption, stochastic domination alone cannot be squeezed to equality [s:026][s:034].

## 1. What Was the Problem?

Colour each point of $\mathbb{Z}^d$ white if its coordinates are coprime and black otherwise. The question is: what does this colouring look like when seen from a "uniformly chosen" point of $\mathbb{Z}^d$? [s:002] More generally, label every point by its GCD and ask what the labels look like locally around a uniform point. [s:003] The classical fact is that the density of coprime $d$-tuples is $1/\zeta(d)$ [s:005], and that $\gcd(Y_r)$ for uniform $Y_r$ in a growing region converges to a zeta distribution of parameter $d$ [s:009]–[s:010]. But these are global density statements—they say nothing about the *local pattern* of colours or GCD labels. The goal is to identify the limiting probability measure $\mu_{\infty,\text{cop}}$ on $\{0,1\}^{\mathbb{Z}^d}$ (and $\mu_{\infty,\gcdcol}$ on $\mathbb{N}^{\mathbb{Z}^d}$) that describes the local structure. [s:013]–[s:017]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work by Vardi and by Pleasants–Huck established convergence for specific sequences of balls, but their vocabulary and techniques were limited to those particular geometries. [s:024] The deeper obstacle is structural: one might hope to deduce the coprime-colouring limit directly from the prime-by-prime indicator $\pcop$ via the map $f(\omega)_x = \min_p \omega(x)_p$, but this $\min$ map is **not continuous** on $\{0,1\}^{\text{Prime}}$—it is only upper semicontinuous. [s:034] This means weak convergence of $\mu_{F_n,\pcop}$ does **not** automatically transfer to $\mu_{F_n,\cop}$. The Følner condition alone does not imply convergence of $\mu_{F_n,\cop}$ to $\mu_{\infty,\cop}$; one needs the additional density pin. [s:034] Without a way to bridge this semicontinuity gap, the problem appeared intractable for general Følner sequences.

## 3. What Solution Worked

The solution proceeds in three layers. First, prove that for any Følner sequence, the reduction modulo $N$ of a uniform point becomes uniform on $(\mathbb{Z}/N\mathbb{Z})^d$ (Lemma on Chinese Remainder + Følner). [s:029]–[s:030] Second, lift to the profinite completion $\hat{\mathbb{Z}}^d \cong \prod_p \mathbb{Z}_p$ where Haar measure gives independent $p$-adic valuations, and show convergence of $\mu_{F_n,\pcop}$ to $\mu_{\infty,\pcop}$ via this lifting. [s:039]–[s:042] Third, exploit the upper semicontinuity of $\min$ to obtain **stochastic domination** $\mu \leq_{\text{st}} \mu_{\infty,\cop}$, then squeeze using the $1/\zeta(d)$ density at every translate to force $\mu = \mu_{\infty,\cop}$. [s:034]–[s:036]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Følner → uniform mod $N$:** For a Følner sequence $(F_n)$, partition $\mathbb{Z}^d$ into boxes of side $N$. Most points of $F_n$ lie in boxes fully contained in $F_n$, so a uniform point $Y_n$ reduced mod $N$ is uniform on $(\mathbb{Z}/N\mathbb{Z})^d$. [s:029]–[s:030]
2. **Profinite lifting:** Embed $\mathbb{Z}^d \hookrightarrow \hat{\mathbb{Z}}^d$ via the dense map $\Phi$. Haar measure on $\hat{\mathbb{Z}}^d$ decomposes as $\prod_p \text{Haar on } \mathbb{Z}_p$ by CRT. [s:039]–[s:041]
3. **Convergence of $\pcop$:** The uniform-mod-$N$ result extends to convergence of $\mu_{F_n,\pcop}$ to $\mu_{\infty,\pcop}$, where each prime $p$ independently picks a uniform coset of $p\mathbb{Z}^d$. [s:031]–[s:033]
4. **Semicontinuity → stochastic domination:** The map $f(\omega)_x = \min_p \omega(x)_p$ is upper semicontinuous, so any limit point $\mu$ of $\mu_{F_n,\cop}$ is stochastically dominated by $\mu_{\infty,\cop}$ (i.e., there exists a coupling with $\mathcal{W} \subset \mathcal{W}'$ a.s.). [s:034]–[s:035]
5. **Squeeze via density:** The $1/\zeta(d)$ density of coprime points (classical result) pins $\mu(\omega(\vec{0})=1) = 1/\zeta(d) = \mu_{\infty,\cop}(\omega(\vec{0})=1)$. Since stochastic domination plus equal marginals at every translate forces equality, $\mu = \mu_{\infty,\cop}$. [s:036]
6. **GCD profile:** For the full GCD labelling, the same profinite machinery gives $\mu_{\infty,\gcdcol}$ as the distribution of $x \mapsto \prod_p p^{V_p(x)}$ where $V_p(x)$ is the $p$-adic valuation from Haar-distributed $p$-adic integers. [s:037]–[s:042]

## 5. Concrete Walkthrough / Core Equation

Let us verify the core relation for $d=2$: the probability that a uniformly random point in $\mathbb{Z}^2$ is coprime should be $1/\zeta(2) = 6/\pi^2 \approx 0.6079$. [s:005] We compute this exactly via the Euler product $\prod_p (1 - p^{-2})$ and verify numerically with a deterministic count over a large box. [d:toy_check]

The key identity is: $\Pr[\gcd(x_1, x_2) = 1] = \prod_{p \text{ prime}} (1 - p^{-2}) = 1/\zeta(2)$. [s:005]

```python
# [d:toy_check]
import numpy as np
from sympy import S, pi, primerange
from math import gcd

# Exact value: 1/zeta(2) = 6/pi^2
exact = 6 / S.pi**2

# Compute via Euler product over primes up to 10000
product = S.One
for p in primerange(2, 10000):
    product *= (1 - S.One / p**2)

# Verify Euler product converges to 6/pi^2
assert abs(float(product) - float(exact)) < 1e-4, f"Euler product {float(product)} != 6/pi^2 {float(exact)}"

# Deterministic count: fraction of coprime pairs in [1,N]^2 for N=1000
N = 1000
coprime_count = sum(1 for a in range(1, N+1) for b in range(1, N+1) if gcd(a, b) == 1)
empirical = coprime_count / (N * N)

# Should be close to 6/pi^2 ≈ 0.6079
assert abs(empirical - float(exact)) < 0.01, f"Empirical {empirical} deviates from 6/pi^2 {float(exact)}"
print(f"6/pi^2 = {float(exact):.6f}, empirical = {empirical:.6f}, Euler product = {float(product):.6f}")
```

The Euler product $\prod_p(1-p^{-2})$ converges to $6/\pi^2$, and the empirical fraction of coprime pairs in $[1,1000]^2$ matches to within 1%, confirming the $1/\zeta(d)$ density that anchors the squeeze argument. [d:toy_check][s:005]

## 6. Verification & Where It Breaks

The convergence $\mu_{F_n,\cop} \to \mu_{\infty,\cop}$ requires **both** the Følner condition and the $1/\zeta(d)$ density assumption—neither can be dropped. [s:026] If $(F_n)$ is not Følner (e.g., a sparse sequence concentrated on a sublattice), the mod-$N$ uniformity fails and the limit may not exist or may differ. [s:034] The stochastic domination step relies critically on the upper semicontinuity of $\min$: if one tried to replace it with a continuity argument, the proof would fail because $\min$ is genuinely discontinuous on $\{0,1\}^{\text{Prime}}$ (an infinite product space). [s:034] For the GCD profile result (Theorem on $\mu_{\infty,\gcdcol}$), tightness of $\gcd(Y_n)$ is required, which forces $d \geq 2$—in $d=1$ the GCD diverges and no tight limit exists. [s:038] The profinite/Haar approach works because $\hat{\mathbb{Z}} \cong \prod_p \mathbb{Z}_p$ is compact, giving automatic tightness in the lifted space. [s:039]–[s:041]
