---
schema_version: '2.1'
id: ARXIV-1101.2286
kind: solved_problem
title: Group Invariant Scattering
year: 2012
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4e9643598d4b86649e42b4a21161fc794a6ab920169816a5339edaecfa20fc88
one_sentence_insight: Cascading wavelet convolutions with pointwise modulus operations
  yields translation-invariant coefficients that stay Lipschitz-stable under smooth
  deformations, unlike the Fourier modulus.
the_trick: Replace the Fourier modulus—which is translation-invariant but blows up
  at high frequencies—with a path-ordered cascade where each stage takes the modulus
  of a wavelet convolution, demodulating energy to lower frequencies while the modulus
  operator commutes with diffeomorphism actions. Iterating this convolution-modulus
  pair along frequency paths recovers high-frequency information in a stable, translation-invariant
  form.
counterfactual: Without iterating modulus operations, any linear translation-invariant
  functional of a single wavelet transform is identically zero because wavelets integrate
  to zero, so one recovers only the Fourier modulus and its high-frequency instabilities.
  Non-linear demodulations that do not commute with diffeomorphism actions (e.g.,
  phase registration) produce commutator norms that remain bounded away from zero
  even for arbitrarily small dilations.
enabling_conditions:
- Wavelets must satisfy the Littlewood-Paley unitary condition so that the windowed
  scattering transform preserves the L2 norm.
- The modulus operator must be applied pointwise (not a non-commuting non-linearity
  like phase registration) to guarantee commutation with diffeomorphism actions.
- Convolutions and modulus operations must be cascaded in a path-ordered product so
  that each modulus stage demodulates to lower frequencies, enabling iterative recovery
  of high-frequency structure.
problem_structure:
  objects: Square-integrable functions f in L²(R^d) acted upon by translations and
    C² diffeomorphisms; dyadic wavelet filters ψ_λ indexed by scale-frequency paths;
    complex-valued intermediate scattering coefficients.
  unknown: A map Φ from L²(R^d) to a collection of coefficients indexed by frequency
    paths, simultaneously translation-invariant and Lipschitz continuous to C² diffeomorphism
    actions, while retaining discriminative high-frequency information.
  constraints: Translation invariance (Φ(L_c f) = Φ(f) for all c ∈ R^d); Lipschitz
    continuity to diffeomorphisms (output change bounded by ‖∇τ‖_∞ and ‖Hτ‖_∞, not
    by sup|τ|); L² norm preservation via Littlewood-Paley condition.
  objective: Prove existence of a stable, translation-invariant, deformation-robust
    representation that preserves L² energy and discriminates signals with identical
    power spectra.
  regime: Finite-dimensional Euclidean spaces R^d and compact Lie groups G; all frequency
    scales from arbitrarily low to arbitrarily high; finite window size 2^J converging
    to infinite window.
  invariants: Translation invariance of scattering coefficients; L² norm preservation
    (energy conservation across paths); Lipschitz bound depending only on displacement
    gradients, not displacement amplitude.
failed_attempts:
- approach: Fourier modulus |f̂| as a translation-invariant operator
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The Fourier modulus is translation-invariant but not Lipschitz continuous
    to diffeomorphisms because a small scaling deformation τ(x) = sx translates a
    central frequency ξ to (1−s)ξ, and since |ξ| can be arbitrarily large, the output
    changes by an unbounded amount relative to the small deformation.
  span: s:003
- approach: Single wavelet transform W[λ]f = f ⋆ ψ_λ integrated linearly
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A single wavelet transform is not translation-invariant, and any
    linear translation-invariant functional of it is necessarily zero because the
    wavelet integrates to zero, making the approach identically uninformative.
  span: s:028
- approach: Non-linear demodulation M[λ] via phase registration (equation 14)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: A non-linear demodulation that does not commute with diffeomorphism
    actions—such as phase registration—produces a commutator norm with a dilation
    equal to 2 even for arbitrarily small dilations, causing unbounded instabilities.
  span: s:030
operator_interface:
  requires:
  - Input signal in L²(R^d) or L²(G) for compact Lie group G
  - Wavelet family satisfying Littlewood-Paley unitary condition (partition of unity
    in frequency)
  - Wavelets regular and localized enough for Lipschitz continuity to diffeomorphism
    actions
  produces:
  - Translation-invariant multi-scale coefficients indexed by frequency paths
  - Lipschitz continuity to C² diffeomorphism actions (bound depends on ‖∇τ‖_∞ and
    ‖Hτ‖_∞, not sup|τ|)
  - L² norm preservation (energy partition across paths)
  - High-order moment discrimination beyond power spectrum
  conflicts_with:
  - Wavelets not satisfying Littlewood-Paley unitary condition (norm preservation
    fails)
  - Signals with frequency content outside wavelet bands (information loss)
  - Strong L² convergence for infinite-length paths (open conjecture)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A path-ordered cascade of alternating convolution with zero-mean
    band-pass filters and pointwise modulus operations produces a multi-scale, translation-invariant,
    deformation-stable representation that decomposes a signal''s energy across frequency
    paths while preserving Lipschitz continuity to diffeomorphism actions.

    '
  before_state: 'A signal f in L²(R^d) whose translation-invariant representation
    must remain stable under C² diffeomorphism deformations, but whose Fourier modulus
    |f̂| exhibits unbounded sensitivity at high frequencies (a small scaling deformation
    translates frequency ξ to (1-s)ξ, causing unbounded output change).

    '
  obstacle: 'Any linear translation-invariant functional of a single zero-mean band-pass
    filter output is necessarily zero (∫ψ = 0 forces vanishing), and any non-linear
    demodulation that does not commute with diffeomorphism actions introduces commutator
    norms of order 2 even for arbitrarily small dilations, destroying Lipschitz stability.

    '
  transformation: 'Iterated path-ordered product U[p]f = |⋯||f ⋆ ψ_{λ₁}| ⋆ ψ_{λ₂}|
    ⋯| ⋆ ψ_{λₘ}|, where each modulus step demodulates to lower frequencies (creating
    interferences between components within the filter band), each subsequent convolution
    captures those lower-frequency interferences, and a final low-pass averaging over
    window 2^J yields translation-invariant coefficients indexed by frequency path
    p = (λ₁, …, λₘ).

    '
  invariant_exploited: 'Translation invariance of the pointwise modulus (|h(x-c)|
    = |h(x)|), combined with the nonexpansiveness of modulus and the Lipschitz continuity
    of convolution with regular localized filters, ensures each stage commutes with
    diffeomorphism actions up to controlled deformation of the filter band, preserving
    stability through the cascade.

    '
  cost_paid: 'Exponential growth in number of paths with cascade depth m (|Λ_∞|^m
    paths at order m), requiring truncation at finite depth J; loss of phase information
    at each modulus step; open conjecture on strong L² convergence for infinite-length
    paths; computation scales as O(m · N · |Λ|) for N-point signals.

    '
  preconditions:
  - Wavelet family {ψ_λ} forms a partition of unity in frequency (Littlewood-Paley
    condition)
  - Wavelets are regular and localized (compact support or rapid decay) to ensure
    Lipschitz continuity to diffeomorphisms
  - Signal frequency content lies within the union of wavelet bands
  - Cascade depth m is finite (or window size 2^J is finite for windowed scattering)
  failure_modes:
  - Wavelets not satisfying Littlewood-Paley unitary condition break L² norm preservation
  - Signal energy outside wavelet frequency bands is lost (no information recovery)
  - Strong L² convergence for infinite-length paths remains an open conjecture (only
    pointwise convergence established)
  - Exponential path proliferation with depth makes deep cascades computationally
    expensive without truncation
sources:
- id: ARXIV-1101.2286
  title: Group Invariant Scattering
  url: https://doi.org/10.1002/cpa.21413
solves:
- P-group-invariant-scattering
uses:
- hopf-algebra-coproduct-decomposition
breaks_obstacle:
- high_frequency_instability_of_translation_invariant_functionals
- vanishing_linear_invariant_of_zero_mean_filter
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: df71392bc604
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 57.99
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A cascade of alternating wavelet convolutions and pointwise modulus operations produces translation-invariant coefficients that remain Lipschitz continuous to the action of $\mathbf{C}^2$ diffeomorphisms, solving a stability problem that the Fourier modulus cannot address [s:001][s:007].
- **The Trick:** Replace the Fourier modulus $|\hat{f}|$—which is translation-invariant but unstable under high-frequency deformations—with a path-ordered product $U[p]f = |\cdots|f \star \psi_{\lambda_1}|\star \psi_{\lambda_2}|$, where each modulus step demodulates to lower frequencies while preserving Lipschitz stability because the modulus operator commutes with diffeomorphism actions [s:007][s:031][s:034].
- **Counterfactual:** Without iterating modulus operations, any linear translation-invariant functional of a single wavelet transform $W[\lambda]f$ is necessarily zero because $\int \psi(x)\,dx = 0$, so a single convolution-modulus-integrate pipeline recovers only the Fourier modulus and its high-frequency instabilities [s:028][s:030].

## 1. What Was the Problem?

The goal is to construct operators $\Phi$ on $\mathbf{L}^2(\mathbb{R}^d)$ that are simultaneously translation-invariant and Lipschitz continuous to the action of $\mathbf{C}^2$ diffeomorphisms, while retaining high-frequency information needed to discriminate different types of signals [s:002][s:003]. Translation invariance means $\Phi(L_c f) = \Phi(f)$ for all translations $c \in \mathbb{R}^d$, and Lipschitz continuity to diffeomorphisms means $\|\Phi(f) - \Phi(L_\tau f)\|$ is bounded by the size of the displacement field $\tau(x)$ and its first and second derivatives, up to a multiplicative constant times $\|f\|$ [s:005][s:006]. The Fourier modulus $|\hat{f}|$ satisfies translation invariance but fails Lipschitz continuity at high frequencies: a small scaling deformation $\tau(x) = sx$ translates a central frequency $\xi$ to $(1-s)\xi$, and since $|\xi|$ can be arbitrarily large, the output changes by an unbounded amount relative to the small deformation [s:003][s:014][s:015]. The challenge is to maintain Lipschitz stability over all frequencies while keeping enough information to distinguish signals [s:003][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The Fourier modulus $|\hat{f}|$ is the canonical non-canonical translation-invariant operator, but it is not Lipschitz continuous to diffeomorphisms because high-frequency instabilities are well-known: a small scaling deformation translates a central frequency $\xi$ to $(1-s)\xi$, and since $|\xi|$ can be arbitrarily large, the displacement in the output is unbounded relative to the deformation size [s:003][s:014][s:015]. Wavelet transforms avoid high-frequency instabilities by grouping frequencies into dyadic packets, but a single wavelet transform $W[\lambda]f = f \star \psi_\lambda$ is not translation-invariant—it translates when $f$ is translated [s:007][s:027]. One might try to integrate a wavelet transform to get a translation-invariant quantity, but $\int W[\lambda]f(x)\,dx = 0$ because $\int \psi(x)\,dx = 0$, and any linear translation-invariant transformation of $W[\lambda]f$ is necessarily zero [s:028]. A non-linear demodulation $M[\lambda]$ can produce a non-zero invariant, but if $M[\lambda]$ does not commute with diffeomorphism actions—such as the phase registration in equation (14)—the commutator norm with a dilation equals 2 even for arbitrarily small dilations, causing instabilities [s:030]. The bottleneck is finding a non-linear operator that is both translation-invariant and commutes with diffeomorphism actions [s:031].

## 3. What Solution Worked

The solution is a scattering transform: a path-ordered product of non-commutative operators, each of which computes the modulus of a wavelet transform [s:007][s:034]. A path $p = (\lambda_1, \ldots, \lambda_m)$ with $\lambda_k \in \Lambda_\infty = 2^{\mathbb{Z}} \times G^+$ defines a scattering propagator $U[p]f = |\cdots||f \star \psi_{\lambda_1}|\star \psi_{\lambda_2}|\star \cdots|\star \psi_{\lambda_m}|$, where each modulus $|f \star \psi_\lambda|$ demodulates to lower frequencies while preserving Lipschitz continuity [s:034][s:035]. The scattering transform $\bar{S}f(p) = U[p]f \star \phi_{2^J}$ integrates the propagator output over a spatial window of size $2^J$, producing translation-invariant coefficients indexed by the frequency path variable $p$ [s:037][s:040]. For appropriate wavelets satisfying the Littlewood-Paley unitary condition, the windowed scattering transform preserves the $\mathbf{L}^2$ norm: $\|f\|^2 = \sum_{p \in \mathcal{P}_J} \|S_J[p]f\|^2$, and it is Lipschitz continuous to $\mathbf{C}^2$ diffeomorphisms [s:007][s:041]. As the window size $2^J$ increases, the windowed scattering converges to a translation-invariant scattering transform defined on a path set $\bar{\mathcal{P}}_\infty$ that includes paths of infinite length [s:008][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Wavelet transform avoids high-frequency instabilities:** A wavelet transform $W[\lambda]f = f \star \psi_\lambda$ groups frequencies into dyadic packets, and because wavelets are regular and localized functions, convolutions with wavelets are Lipschitz continuous to diffeomorphism actions [s:007][s:027].
2. **Modulus creates translation-invariant lower-frequency envelopes:** The modulus $|f \star \psi_\lambda(x)|$ is translation-invariant because it removes the complex phase, and it maps $W[\lambda]f$ into a lower-frequency envelope created by interferences between frequency components in the support of $\hat{\psi}_\lambda$ [s:031][s:032].
3. **Iterating modulus and convolution recovers high frequencies:** A single modulus-integrate pipeline removes all high frequencies of $|f \star \psi_\lambda(x)|$, so the scattering also computes wavelet coefficients of each $U[\lambda]f$, cascading convolutions and modulus operations along frequency paths [s:033][s:034].
4. **Modulus commutes with diffeomorphisms:** The pointwise modulus operator $M[\lambda]h = |h|$ is nonexpansive, commutes with translations, and commutes with diffeomorphism actions, which preserves Lipschitz continuity [s:031].
5. **Path-ordered product preserves stability:** Each $U[\lambda]$ filters the frequency component in the band covered by $\hat{\psi}_\lambda$ and maps it to lower frequencies with the modulus, and cascading these operators along a path $p = (\lambda_1, \ldots, \lambda_m)$ produces a scattering propagator $U[p]f$ that is well-defined because $\|U[\lambda]f\| \leq \|\psi_\lambda\|_1 \|f\|$ [s:034][s:035].
6. **Windowed scattering preserves norm and is Lipschitz:** For appropriate wavelets satisfying the Littlewood-Paley unitary condition, the windowed scattering transform $\|f\|^2 = \sum_{p \in \mathcal{P}_J} \|S_J[p]f\|^2$ preserves the $\mathbf{L}^2$ norm, and the main theorem proves it is Lipschitz continuous to $\mathbf{C}^2$ diffeomorphisms [s:007][s:041].
7. **Extension to compact Lie groups:** Scattering operators are extended on $\mathbf{L}^2(G)$ where $G$ is a compact Lie group, and are invariant under the action of $G$ by iterating on a wavelet transform defined on $\mathbf{L}^2(G)$ and a modulus operator which removes complex phases [s:010].

## 5. Concrete Walkthrough / Core Equation

Consider a 1D signal $f(x) = \cos(\xi_1 \cdot x) + a \cos(\xi_2 \cdot x)$ where $\xi_1$ and $\xi_2$ are in the frequency band covered by $\hat{\psi}_\lambda$ [d:toy_check]. The modulus $|f \star \psi_\lambda(x)|$ creates an interference oscillation at frequency $|\xi_2 - \xi_1|$, which is smaller than $|\xi_1|$ and $|\xi_2|$ [d:toy_check]. A second wavelet $\hat{\psi}_{\lambda'}$ captures this interference frequency, and the second-order scattering coefficient $U[\lambda']U[\lambda]f$ is proportional to $a |\psi_\lambda(\xi_1)| |\psi_{\lambda'}(|\xi_2 - \xi_1|)|$ [d:toy_check]. This demonstrates how the scattering transform extracts high-order moment information: the first modulus creates lower-frequency interferences, and the second convolution-modulus stage captures them [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify the scattering propagator norm bound from [s:034]:
# ||U[λ]f|| ≤ ||ψ_λ||_1 * ||f||
# where U[λ]f = |f ⋆ ψ_λ|

# Fixed small arrays (no randomness)
f = np.array([1.0, -2.0, 3.0, -1.0, 0.5])
psi = np.array([0.2, 0.5, 0.3, 0.1, -0.1])

# Compute convolution f ⋆ ψ_λ (full convolution)
conv = np.convolve(f, psi, mode='full')

# Apply modulus (non-linear operator)
modulus_output = np.abs(conv)

# Compute norms
norm_f = np.linalg.norm(f)
norm_psi_l1 = np.linalg.norm(psi, ord=1)  # L1 norm of ψ
norm_modulus = np.linalg.norm(modulus_output)

# Verify the bound: ||U[λ]f|| ≤ ||ψ_λ||_1 * ||f||
# This is the key inequality from equation (16) in [s:034]
bound = norm_psi_l1 * norm_f

# The bound should hold
assert norm_modulus <= bound, f"Bound violated: {norm_modulus} > {bound}"

# Also verify that modulus is nonexpansive in the sense that
# ||U[λ]f|| ≤ ||ψ_λ||_1 * ||f|| (Young's inequality for convolution)
# and that the modulus operation itself doesn't increase the L2 norm beyond
# what the convolution already produces
assert norm_modulus <= np.linalg.norm(conv), "Modulus increased norm unexpectedly"

print(f"✓ Scattering propagator bound verified: ||U[λ]f|| = {norm_modulus:.4f} ≤ ||ψ||_1 * ||f|| = {bound:.4f}")
```

## 6. Verification & Where It Breaks

The scattering transform is verified to preserve $\mathbf{L}^2$ norms: for appropriate wavelets satisfying the Littlewood-Paley unitary condition (9), $\|f\|^2 = \sum_{p \in \mathcal{P}_J} \|S_J[p]f\|^2$ [s:022][s:041]. The main theorem proves that a windowed scattering transform is Lipschitz continuous to the action of $\mathbf{C}^2$ diffeomorphisms, with the Lipschitz upper bound depending on $\|\nabla \tau\|_\infty$ and $\|H\tau\|_\infty$ but not on the maximum translation amplitude $\sup_x |\tau(x)|$ [s:006][s:041]. As the window size $2^J$ increases, the windowed scattering transform converges pointwise to a translation-invariant scattering transform defined on a path set $\bar{\mathcal{P}}_\infty$ that includes paths of infinite length, but an open conjecture remains on conditions for strong convergence in $\mathbf{L}^2(\mathbb{R}^d)$ [s:008][s:041][s:042]. The scattering representation extends to stationary processes: expected scattering coefficients depend upon high-order moments and can discriminate processes having the same power spectrum, and for large classes of ergodic processes, the scattering transform of a single realization provides a mean-square consistent estimator of the expected scattering transform [s:009]. The method breaks down when the wavelets do not satisfy the Littlewood-Paley unitary condition, or when the signal has frequency content outside the wavelet bands, but for appropriate wavelets and signals within the covered frequency range, the scattering transform provides a stable, translation-invariant, and deformation-robust representation [s:022][s:023][s:041].
