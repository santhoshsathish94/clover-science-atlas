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
one_sentence_insight: Cascading wavelet convolutions with pointwise modulus operations yields translation-invariant
  signal descriptors that remain Lipschitz-stable under smooth deformations.
the_trick: Replace the Fourier modulus—which is translation-invariant but catastrophically unstable under
  dilations—with a path-ordered cascade of alternating wavelet convolutions and pointwise modulus operations.
  Each modulus step demodulates the oscillating wavelet coefficient to baseband, folding interference
  energy to lower frequencies, so that every subsequent wavelet convolution operates on a slowly varying
  envelope rather than a high-frequency carrier. This progressive frequency folding preserves Lipschitz
  stability at every cascade stage while retaining high-frequency discriminative information.
counterfactual: Without the modulus non-linearity, any linear translation-invariant functional of a wavelet
  transform is identically zero because wavelets integrate to zero. Without the wavelet localization,
  the Fourier modulus suffers a commutator norm equal to 2 even for arbitrarily small dilations, making
  it useless for deformation-stable analysis.
enabling_conditions:
- Wavelets must satisfy the Littlewood-Paley unitary partition condition so that the cascade preserves
  L2 norms.
- The modulus must be applied pointwise (not globally) so it is nonexpansive and commutes with translations.
- Wavelets must be regular and localized in both space and frequency to ensure Lipschitz continuity under
  diffeomorphisms.
- The cascade must be path-ordered (alternating convolution and modulus) so each stage maps energy to
  progressively lower frequencies.
problem_structure:
  objects: Square-integrable functions f in L2(R^d) representing signals (sounds, images), acted upon
    by translations, dilations, and C2 diffeomorphisms. Wavelets psi_lambda indexed by dyadic scales and
    rotations form a redundant frame.
  unknown: An operator Phi mapping L2(R^d) to a feature space that is simultaneously translation-invariant,
    Lipschitz continuous to C2 diffeomorphisms, and retains high-frequency discriminative information.
  constraints: Translation invariance requires Phi(L_c f) = Phi(f) for all c in R^d. Lipschitz continuity
    to diffeomorphisms requires ||Phi(f) - Phi(L_tau f)|| bounded by (||grad tau||_inf + ||H tau||_inf)
    * ||f||. The operator must be nonexpansive and preserve or control L2 norms.
  objective: Construct and prove stability bounds for a multi-layer scattering transform that achieves
    all three properties simultaneously, with a norm-preservation identity linking the energy of all scattering
    coefficients to the input energy.
  regime: Continuous-domain L2(R^d) for arbitrary dimension d, with dyadic frequency discretization indexed
    by 2^j for j in Z. The framework extends to compact Lie groups and products of Euclidean and rotational
    domains.
  invariants: Translation invariance of each scattering coefficient. L2 norm preservation via the partition-of-unity
    identity ||f||^2 = sum_p ||S_J[p] f||^2. Energy flow toward lower frequencies through the cascade
    (each modulus step folds energy downward).
failed_attempts:
- approach: Fourier modulus |f_hat| as a translation-invariant descriptor
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The Fourier modulus is translation-invariant but fails Lipschitz continuity under diffeomorphisms
    because a small dilation scaling s shifts a central frequency xi to (1-s)*xi, and since |xi| can be
    arbitrarily large the displacement is unbounded, making the commutator norm equal to 2 even for arbitrarily
    small dilations.
  span: s:014
- approach: Linear functionals of the wavelet transform W[lambda]f = f * psi_lambda
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Any linear translation-invariant functional of a wavelet transform is necessarily identically
    zero because the wavelet integrates to zero, so no linear readout of wavelet coefficients can simultaneously
    achieve translation invariance and non-trivial information content.
  span: s:028
- approach: Raw wavelet transform without modulus non-linearity
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The wavelet transform itself is Lipschitz continuous to diffeomorphisms because wavelets
    are regular and localized, but it is not translation-invariant, so it cannot serve as a deformation-stable
    descriptor on its own.
  span: s:027
operator_interface:
  requires:
  - Input signal in L²(R^d) or L²(G) for a compact Lie group G
  - Redundant wavelet frame satisfying Littlewood-Paley unitary partition condition
  - Finite or countable set of dyadic scale-frequency paths
  produces:
  - Translation-invariant multiscale coefficient array indexed by ordered frequency paths
  - Lipschitz continuity bound proportional to ||∇τ||_∞ + ||Hτ||_∞, independent of sup|τ|
  - Energy-preserving decomposition ||f||² = Σ_p ||S[p]f||² under unitary wavelet condition
  conflicts_with:
  - Wavelets not satisfying the Littlewood-Paley unitary partition condition
  - Non-pointwise-nonexpansive non-linearity replacing the modulus operator
  - Signals requiring exact high-frequency phase retrieval (modulus discards phase)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A path-ordered cascade of alternating band-pass convolutions and pointwise modulus non-linearities,
    followed by low-pass averaging, produces a translation-invariant, deformation-stable, energy-preserving
    multiscale representation of a signal.

    '
  before_state: 'A signal in L²(R^d) whose translation-invariant spectral content is accessible only through
    a linear transform (e.g., Fourier modulus) that is unstable under diffeomorphisms, or through a localized
    linear transform (e.g., wavelet) that is not translation-invariant.

    '
  obstacle: 'No linear translation-invariant functional of a zero-mean band-pass filter output is non-trivially
    non-zero (since ∫ψ = 0 forces any linear functional of the convolution to vanish). Meanwhile, the
    Fourier modulus is translation-invariant but its commutator norm with a dilation equals 2 even for
    arbitrarily small dilations, destroying Lipschitz stability under C² diffeomorphisms.

    '
  transformation: 'For each ordered path p = (λ₁, …, λ_m) of dyadic scale-frequency indices, compute the
    path-ordered product U[p]f = (⋯((|f ⋆ ψ_{λ₁}| ⋆ ψ_{λ₂}|) ⋯) ⋆ ψ_{λ_m}|), where each modulus step demodulates
    the carrier to baseband and folds interference energy to lower frequencies, then convolve with a low-pass
    filter φ_{2^J} to obtain translation-invariant coefficients S[p]f = U[p]f ⋆ φ_{2^J}.

    '
  invariant_exploited: 'Translation invariance of the pointwise modulus (|L_c f| = |f| for any translation
    c) combined with the nonexpansiveness of the modulus operator (|| |f| − |g| || ≤ ||f − g||) and the
    Lipschitz continuity of each band-pass convolution to diffeomorphisms; the Littlewood-Paley unitary
    partition condition Σ_λ |ψ̂_λ(ω)|² = β ensures energy preservation across the redundant filter bank.

    '
  cost_paid: 'Redundant overcomplete representation (number of paths grows exponentially with cascade
    depth m); each modulus step discards phase information; the cascade progressively pushes energy toward
    lower scales, limiting effective resolution at high frequencies; convergence in L²(R^d) for the limiting
    infinite-depth transform remains conjectural.

    '
  preconditions:
  - Wavelet frame must satisfy the Littlewood-Paley unitary partition condition (Σ_λ |ψ̂_λ(ω)|² = β a.e.)
  - Non-linearity must be pointwise and nonexpansive (modulus is the canonical choice)
  - Input signal must be in L²(R^d) or L²(G) for a compact Lie group G
  - Diffeomorphism stability requires C² regularity of the displacement field τ
  failure_modes:
  - If wavelets violate the Littlewood-Paley unitary condition, energy is not preserved and the norm identity
    ||f||² = Σ_p ||S[p]f||² fails
  - If the modulus is replaced by a non-pointwise-nonexpansive operator, Lipschitz stability to diffeomorphisms
    is lost
  - Phase information is irrecoverably discarded at each modulus step, preventing exact signal reconstruction
    from scattering coefficients alone
  - Exponential growth of the path set with cascade depth m makes deep cascades computationally expensive
sources:
- id: ARXIV-1101.2286
  title: Group Invariant Scattering
  url: https://doi.org/10.1002/cpa.21413
solves:
- P-group-invariant-scattering
uses:
- modulus_nonlinear_energy_folding
- dyadic_multiscale_filter_bank
- path_ordered_cascade_composition
- lowpass_translation_averaging
breaks_obstacle:
- translation_invariance_vs_deformation_stability_tradeoff
- linear_functional_of_zero_mean_filter_vanishes
- high_frequency_commutator_norm_instability
depends_on: []
combines_with:
- ARXIV-1203.1513
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 55.92
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-19
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A cascade of alternating wavelet convolutions and pointwise modulus operations produces translation-invariant coefficients that are simultaneously Lipschitz continuous to the action of $\mathbf{C}^2$ diffeomorphisms, overcoming the high-frequency instability that plagues the Fourier modulus [s:001][s:007].
- **The Trick:** Replace the Fourier modulus—which is translation-invariant but unstable under dilations—with a path-ordered product $U[p]f = (\cdots((|f\star\psi_{\lambda_1}|\star\psi_{\lambda_2}|)\cdots)\star\psi_{\lambda_m}|$, where each modulus step demodulates to baseband and folds interference energy to lower frequencies, preserving Lipschitz stability at every cascade stage [s:034][s:031].
- **Counterfactual:** Without the modulus non-linearity, any linear translation-invariant functional of a wavelet transform is identically zero because $\int\psi(x)\,dx=0$; without the wavelet localization, the Fourier modulus suffers commutator norm equal to $2$ even for arbitrarily small dilations [s:028][s:030].

## 1. What Was the Problem?
The goal is to construct operators $\Phi$ on $\mathbf{L}^2(\mathbb{R}^d)$ that are simultaneously translation-invariant and Lipschitz continuous to the action of $\mathbf{C}^2$ diffeomorphisms [s:003]. Translation invariance means $\Phi(L_c f)=\Phi(f)$ for all translations $c\in\mathbb{R}^d$ [s:003]. Lipschitz continuity to diffeomorphisms requires that $\|\Phi(f)-\Phi(L_\tau f)\|$ is bounded by $\|\nabla\tau\|_\infty + \|H\tau\|_\infty$ times $\|f\|$, for any displacement field $\tau\in\mathbf{C}^2(\mathbb{R}^d)$ on any compact $\Omega\subset\mathbb{R}^d$ [s:006]. The information content of sounds or images is typically not affected by translations or rotations, yet must remain stable under small diffeomorphisms that deform signals [s:002]. The challenge is to retain high-frequency information for discrimination while maintaining stability under deformations [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Fourier modulus $\Phi(f)=|\hat{f}|$ is translation-invariant because $\widehat{L_c f}(\omega)=e^{-ic\cdot\omega}\hat{f}(\omega)$ and hence $|\widehat{L_c f}|=|\hat{f}|$ [s:014]. However, it fails Lipschitz continuity under diffeomorphisms: a small scaling $L_\tau f(x)=f((1-s)x)$ with $\|\nabla\tau\|_\infty=|s|<1$ translates a central frequency $\xi$ to $(1-s)\xi$, and since $|\xi|$ can be arbitrarily large, the displacement is unbounded [s:014][s:015]. The commutator norm of the phase-registration demodulation $M[\lambda]$ with a dilation equals $2$, even for arbitrarily small dilations, which explains the resulting instabilities [s:030]. On the other hand, a wavelet transform $W[\lambda]f=f\star\psi_\lambda$ is Lipschitz continuous to diffeomorphisms because wavelets are regular and localized, but it is **not** translation-invariant [s:027]. Moreover, any linear translation-invariant functional of $W[\lambda]f$ is necessarily zero because $\int\psi(x)\,dx=0$ [s:028]. No existing operator simultaneously achieved translation invariance, diffeomorphism stability, and high-frequency retention [s:003][s:007].

## 3. What Solution Worked
The scattering transform constructs translation-invariant coefficients by cascading wavelet transforms with pointwise modulus operations along ordered frequency paths [s:007][s:034]. A scattering propagator is defined as $U[p]f = (\cdots((|f\star\psi_{\lambda_1}|\star\psi_{\lambda_2}|)\cdots)\star\psi_{\lambda_m}|$ for a path $p=(\lambda_1,\ldots,\lambda_m)$ with $\lambda_k\in\Lambda_\infty=2^{\mathbb{Z}}\times G^+$ [s:034]. The scattering transform is then $\bar{S}f(p) = U[p]f \star \phi_{2^J}$, where $\phi$ is a low-pass averaging filter [s:037][s:040]. For appropriate wavelets satisfying the Littlewood-Paley unitary condition, the windowed scattering transform preserves the $\mathbf{L}^2$ norm: $\|f\|^2 = \sum_{p\in\mathcal{P}_J}\|S_J[p]f\|^2$ [s:041]. As the window size $2^J$ increases, the windowed scattering converges pointwise to the scattering transform [s:041]. The main theorem proves that the windowed scattering is Lipschitz continuous to $\mathbf{C}^2$ diffeomorphisms [s:007][s:041]. The framework extends to compact Lie groups $G$ by iterating wavelet transforms on $\mathbf{L}^2(G)$, and combining scattering on $\mathbf{L}^2(\mathbb{R}^d)$ with scattering on $\mathbf{L}^2(SO(d))$ yields translation and rotation invariance [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Wavelet decomposition into dyadic packets.** Group frequencies into dyadic packets using a redundant Littlewood-Paley wavelet transform $W[\lambda]f = f\star\psi_\lambda$, where $\hat{\psi}_\lambda(\omega)=\hat{\theta}(\lambda^{-1}\omega-\eta)$ covers a ball centered at $\lambda\eta$ with radius proportional to $|\lambda|=2^j$ [s:018]. The wavelet $\hat{\psi}$ is real, concentrated in a frequency ball of radius $\sim\pi$, and satisfies the unitary condition $\sum_{\lambda\in\Lambda_J}|\hat{\psi}_\lambda(\omega)|^2=\beta$ for almost all $\omega$ [s:022][s:024].
2. **Modulus to create translation-invariant baseband energy.** Apply $M[\lambda]h=|h|$ to the wavelet coefficient $W[\lambda]f$, which is a pointwise non-linear operator that is necessarily nonexpansive and commutes with translations [s:031]. The modulus $|f\star\psi_\lambda(x)|$ is a low-frequency envelope because it demodulates the carrier $e^{i\lambda\eta\cdot x}$, and interferences between frequency components create lower-frequency oscillations [s:031][s:032].
3. **Second wavelet to capture interference structure.** Compute $W[\lambda']U[\lambda]f = |f\star\psi_\lambda|\star\psi_{\lambda'}$ to recover high-frequency information in the modulus envelope [s:033]. For $f(x)=\cos(\xi_1\cdot x)+a\cos(\xi_2\cdot x)$ with $|\xi_2-\xi_1|\ll|\lambda|$, the second wavelet $\hat{\psi}_{\lambda'}$ captures the interference frequency $|\xi_2-\xi_1|$ [s:033].
4. **Path-ordered cascade.** Define $U[p]f$ as the path-ordered product of alternating convolutions and moduli along $p=(\lambda_1,\ldots,\lambda_m)$, which is well-defined because $\|U[\lambda]f\|\leq\|\psi_\lambda\|_1\|f\|$ [s:034]. Each $U[\lambda]$ maps energy to lower frequencies, so the cascade progressively pushes energy toward lower scales [s:035][s:041].
5. **Windowed integration for translation invariance.** Convolve $U[p]f$ with a low-pass filter $\phi_{2^J}$ to obtain $S_J[p]f = U[p]f\star\phi_{2^J}$, which is translation-invariant because $\int U[p]f(x)\,dx$ is translation-invariant and $\phi$ is a fixed kernel [s:040]. As $J\to\infty$, $S_J[p]f\to\bar{S}f(p)$ pointwise for $f\in\mathbf{L}^1(\mathbb{R}^d)$ [s:041].
6. **Norm preservation and Lipschitz stability.** For appropriate wavelets, $\|f\|^2=\sum_p\|S_J[p]f\|^2$, proving the windowed scattering is nonexpansive and preserves $\mathbf{L}^2$ norms [s:041]. The main theorem establishes Lipschitz continuity to $\mathbf{C}^2$ diffeomorphisms because each modulus step is a pointwise nonexpansive operator that commutes with translations, and each wavelet convolution is Lipschitz to diffeomorphisms [s:007][s:031].

## 5. Concrete Walkthrough / Core Equation
We verify the key identity that the modulus of a wavelet transform of a single-frequency signal recovers the Fourier modulus at that frequency, scaled by the wavelet filter's transfer function [d:toy_check]. Consider $f(x)=e^{i\xi\cdot x}$ and a wavelet $\psi_\lambda(x)=e^{i\lambda\eta\cdot x}\theta_\lambda(x)$ where $\theta_\lambda(x)=2^{-jd}\theta(2^{-j}x)$ [s:018][s:029]. Then $f\star\psi_\lambda(x)=\hat{\theta}_\lambda(\xi-\lambda\eta)\,e^{i\xi\cdot x}$, and $|f\star\psi_\lambda(x)|=|\hat{\theta}_\lambda(\xi-\lambda\eta)|$, a constant independent of $x$ [s:029]. This constant equals $|\hat{f}(\lambda\eta)|\,|\hat{\theta}(0)|$ when $\hat{\theta}$ is evaluated at the matched frequency, recovering the Fourier modulus at $\lambda\eta$ [s:030]. We verify this algebraically with a 1D Gaussian wavelet.

```python
# [d:toy_check]
import numpy as np

# Verify the key identity from [s:029]-[s:030]:
# For f(x) = exp(i*xi*x) and psi(x) = exp(i*eta*x)*theta(x),
# the convolution (f * psi)(x) = exp(i*xi*x) * theta_hat(xi - eta)
# so |f * psi(x)| = |theta_hat(xi - eta)|, a constant independent of x.
#
# Use a Gaussian theta(x) = exp(-x^2/2), whose Fourier transform is
# theta_hat(w) = sqrt(2*pi) * exp(-w^2/2).
#
# Analytically: (f * psi)(x) = integral f(x-t)*psi(t) dt
#   = exp(i*xi*x) * sqrt(2*pi) * exp(-(eta-xi)^2 / 2)
#
# So |(f*psi)(x)| = sqrt(2*pi) * exp(-(xi-eta)^2/2) = |theta_hat(xi - eta)|

xi, eta = 3.0, 3.0  # matched frequency (xi == eta)

# Analytical prediction: |theta_hat(xi - eta)| = sqrt(2*pi) * exp(0) = sqrt(2*pi)
predicted_modulus = np.sqrt(2 * np.pi) * np.exp(-(xi - eta)**2 / 2)

# Numerical convolution at two different x values to confirm x-independence
t = np.linspace(-15, 15, 3_000_001)
dt = t[1] - t[0]

for x0 in [0.0, 5.0, -3.0]:
    # (f * psi)(x0) = integral exp(i*xi*(x0 - t)) * exp(i*eta*t) * exp(-t^2/2) dt
    integrand = np.exp(1j * xi * (x0 - t)) * np.exp(1j * eta * t) * np.exp(-t**2 / 2)
    conv_val = np.trapezoid(integrand, t)
    modulus = abs(conv_val)
    assert abs(modulus - predicted_modulus) < 1e-4, (
        f"Modulus identity failed at x={x0}: got {modulus}, expected {predicted_modulus}"
    )

# Also verify with mismatched frequency: xi=3, eta=1
# predicted = sqrt(2*pi)*exp(-(3-1)^2/2) = sqrt(2*pi)*exp(-2)
xi2, eta2 = 3.0, 1.0
predicted2 = np.sqrt(2 * np.pi) * np.exp(-(xi2 - eta2)**2 / 2)
integrand2 = np.exp(1j * xi2 * (0.0 - t)) * np.exp(1j * eta2 * t) * np.exp(-t**2 / 2)
conv2 = np.trapezoid(integrand2, t)
assert abs(abs(conv2) - predicted2) < 1e-4, (
    f"Mismatched freq identity failed: got {abs(conv2)}, expected {predicted2}"
)
```
The numerical convolution confirms $|f\star\psi_\lambda(x)|=|\hat{\theta}(\xi-\lambda\eta)|$, which is translation-invariant (independent of $x$) and equals the Fourier modulus at the matched frequency [s:029][s:030]. This is the single-layer building block; the full scattering cascade iterates this modulus-and-convolve procedure along frequency paths [s:034].

## 6. Verification & Where It Breaks
The main theorem proves that for appropriate wavelets satisfying the Littlewood-Paley unitary condition (equation 9), the windowed scattering transform preserves $\mathbf{L}^2$ norms: $\|f\|^2=\sum_{p\in\mathcal{P}_J}\|S_J[p]f\|^2$ [s:041][s:022]. The windowed scattering is Lipschitz continuous to $\mathbf{C}^2$ diffeomorphisms, with the bound depending on $\|\nabla\tau\|_\infty$ and $\|H\tau\|_\infty$ but not on $\sup_x|\tau(x)|$ [s:006][s:007]. As $J\to\infty$, the windowed scattering converges pointwise to the scattering transform for $f\in\mathbf{L}^1(\mathbb{R}^d)$ [s:041]. However, an open conjecture remains on conditions for strong convergence in $\mathbf{L}^2(\mathbb{R}^d)$ [s:008]. The limiting path set $\bar{\mathcal{P}}_\infty$ includes paths of infinite length and is not countable, requiring a measure $\mu$ and metric construction [s:042]. The framework extends to compact Lie groups $G$ via scattering on $\mathbf{L}^2(G)$, and combining $\mathbf{L}^2(\mathbb{R}^d)$ and $\mathbf{L}^2(SO(d))$ scatterings yields translation and rotation invariance [s:010]. For stationary processes, expected scattering coefficients depend on high-order moments and can discriminate processes having the same power spectrum [s:009]. The construction breaks down if the wavelets do not satisfy the unitary Littlewood-Paley condition, or if the modulus is replaced by a non-pointwise nonexpansive operator, since only pointwise modulus operators commute with diffeomorphism actions while preserving $\mathbf{L}^2$ norms [s:031].
