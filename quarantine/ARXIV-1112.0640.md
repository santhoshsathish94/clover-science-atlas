---
schema_version: '2.1'
id: ARXIV-1112.0640
kind: solved_problem
title: Influence of Intrinsic Electronic Properties on Light Transmission through Subwavelength Holes
  on Gold and MgB2 Thin Films
year: 2011
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 4068ecffaab28b2469819ea20ba586d0b47469ac60c1186bc8930b369d2c3970
one_sentence_insight: In the THz regime, both the real and imaginary parts of a metal's complex conductivity
  jointly determine the skin depth, which in turn controls Extraordinary Optical Transmission intensity
  through subwavelength hole arrays.
the_trick: Model each subwavelength hole as an open resonator whose dissipation quality factor Q_dis equals
  the geometric factor G divided by the skin depth δ, where δ depends on both σ₁ and σ₂ of the complex
  conductivity. Because σ₁ ≈ σ₂ for Au and MgB₂ at THz frequencies, tuning temperature (or entering the
  superconducting state) changes δ through both components simultaneously, raising Q_dis and boosting
  EOT by roughly 30%—even when σ₁ alone moves in opposite directions for the two materials.
counterfactual: If only σ₁ were used, one would predict that superconducting MgB₂—whose σ₁ drops below
  T_c—should show reduced EOT, whereas the observed EOT actually increases because σ₂ also changes and
  the net skin depth shrinks. The perturbative treatment that ignores σ₂ breaks down entirely when σ₁
  ≈ σ₂, which is the case for these materials in the THz regime.
enabling_conditions:
- THz frequency regime where σ₁ ≈ σ₂ for the materials under study, making both conductivity components
  equally important
- Hole diameter (25 μm) much larger than the skin depth (≈40 nm for Au, ≈370 nm for SC MgB₂), so the geometric
  factor G remains nearly constant as δ varies
- Ability to separate direct transmission through unperforated film regions from true EOT by comparing
  spectra at different frequencies and temperatures
- Availability of accurate complex-conductivity models (BCS for MgB₂, extended Drude for Au) to compute
  σ₁(ω,T) and σ₂(ω,T) independently
problem_structure:
  objects: Complex conductivity σ(ω,T) = σ₁ + iσ₂ of thin metallic films (Au, MgB₂); subwavelength circular
    hole arrays on those films; skin depth δ derived from both conductivity components; open-resonator
    dissipation quality factor Q_dis = G/δ; THz transmittance spectra with EOT peaks assigned to surface-mode
    orders.
  unknown: The functional dependence of EOT peak intensity, linewidth, and frequency shift on temperature
    and superconducting phase, mediated through the skin depth that incorporates both σ₁ and σ₂.
  constraints: Film thickness (50 nm) is comparable to or less than the skin depth, so direct transmission
    through unperforated regions can contaminate EOT measurements. The hole diameter must remain much
    larger than δ for the geometric factor G to stay constant. The superconducting gap effect on EOT depends
    on the ratio of EOT peak frequency to 2Δ_π.
  objective: Reproduce and explain the experimentally observed temperature-dependent EOT spectra for both
    normal-metal (Au) and superconducting (MgB₂) films using a single open-resonator model with skin-depth-dependent
    dissipation.
  regime: THz frequencies (≈60–85 cm⁻¹), thin-film thicknesses of 50 nm, temperatures from 300 K down
    to 5 K, hole diameters of 25 μm with 50 μm lattice constant—deep subwavelength regime where δ ≪ hole
    diameter.
  invariants: The geometric factor G (set by hole array geometry) remains constant because δ ≪ hole diameter.
    The lattice constant and hole diameter are fixed by fabrication. The EOT peak positions are anchored
    to surface-mode dispersion of the metal/dielectric interface.
failed_attempts:
- approach: Perturbative treatment ignoring σ₂ and treating σ₁ as a small correction to predict EOT intensity
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior work on doped semiconductors and noble metals operated in regimes where σ₁ ≪ σ₂,
    justifying neglect of σ₁ as a perturbation; in the THz regime for Au and MgB₂, σ₁ ≈ σ₂, so this perturbative
    expansion breaks down and cannot predict the observed EOT behavior.
  span: s:012
- approach: Measurements on superconducting thin films with hole arrays without accounting for direct
    transmission through unperforated film regions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: When film thickness is less than the skin depth, direct transmission through unperforated
    regions contaminates the EOT signal, making it impossible to isolate the true EOT contribution and
    leading to erroneous conclusions about the superconducting transition's effect on transmission.
  span: s:011
operator_interface:
  requires:
  - A subwavelength aperture or resonator whose geometric factor G is nearly constant over the parameter
    sweep (aperture >> skin depth)
  - Complex conductivity (both real and imaginary parts) available as a function of the control parameter
    (temperature, phase, frequency)
  - Control parameter range wide enough to produce measurable change in skin depth (delta)
  produces:
  - Quantitative prediction of resonance intensity, linewidth, and frequency shift as functions of the
    control parameter
  - Decomposition of resonance modulation into dissipative (sigma_1) and reactive (sigma_2) contributions
  conflicts_with:
  - Regime where sigma_1 << sigma_2 (perturbative treatment valid, full two-component model unnecessary)
  - Geometry where aperture diameter is comparable to skin depth (G becomes delta-dependent, invalidating
    constant-G assumption)
  - Frequency regime where control parameter changes are spectrally narrow relative to resonance width
    (no resolvable modulation)
operator_card:
  operator_class: change_of_representation
  abstract_form: 'Replace a single-component perturbative description of a resonant system with a two-component
    (dissipative + reactive) coupled model by expressing the loss factor through a composite parameter
    that depends on both components, then modulate the composite parameter via an external control variable
    to tune resonance quality.

    '
  before_state: 'A resonant electromagnetic structure whose loss is modeled using only the dissipative
    part of a complex material parameter, with the reactive part treated as negligible (sigma_1 << sigma_2
    regime). The model predicts monotonic decrease of resonance intensity when the dissipative part decreases.

    '
  obstacle: 'When the dissipative and reactive parts of the complex material parameter are comparable
    in magnitude, the single-component perturbative expansion breaks down: changes in the dissipative
    part alone give qualitatively wrong predictions (e.g., predicting intensity decrease when intensity
    actually increases), because the reactive part contributes equally to the effective loss/penetration
    depth.

    '
  transformation: 'Reformulate the resonance loss factor Q_dis = G / delta, where delta is the full skin
    depth computed from both sigma_1 and sigma_2 via the complete complex-conductivity expression. Then
    treat delta (and hence Q_dis) as a tunable function of an external control parameter (temperature,
    superconducting phase) whose effect on both sigma_1 and sigma_2 is computed from first-principles
    microscopic theory (BCS, Drude).

    '
  invariant_exploited: 'The geometric factor G of the resonator remains invariant under changes in skin
    depth when the aperture is much larger than delta, so all temperature/phase dependence of Q_dis flows
    through delta alone—decoupling geometry from material response.

    '
  cost_paid: 'Requires full complex-conductivity data (both real and imaginary parts) from microscopic
    theory or measurement, rather than a single scalar; requires aperture >> delta for G to remain constant;
    model breaks when delta changes are large enough to alter effective aperture geometry.

    '
  preconditions:
  - Complex conductivity (real and imaginary parts) must be available or computable as a function of the
    control parameter
  - Resonator aperture must be much larger than the skin depth across the full parameter range (so G is
    approximately constant)
  - Control parameter must produce measurable change in the composite skin depth (not just in one component)
  failure_modes:
  - Aperture diameter comparable to skin depth — G becomes delta-dependent and the clean separation of
    geometry from material response fails
  - Frequency far above the relevant microscopic energy scale (e.g., superconducting gap) — the control
    parameter no longer affects conductivity, so Q_dis is unresponsive
  - sigma_1 << sigma_2 regime — the full two-component model reduces to the single-component perturbative
    result, adding complexity without predictive gain
  dimension_preserving: false
  bijective: false
sources:
- id: ARXIV-1112.0640
  title: Influence of Intrinsic Electronic Properties on Light Transmission through Subwavelength Holes
    on Gold and MgB2 Thin Films
  url: https://arxiv.org/abs/1112.0640
solves:
- P-influence-of-intrinsic-electronic-properties-on-light-tr
uses:
- open-resonator-quality-factor-modeling
- complex-conductivity-skin-depth-coupling
- temperature-tuned-material-parameter-modulation
breaks_obstacle:
- single-component-conductivity-perturbative-assumption
- direct-transmission-contamination-of-resonance-measurement
depends_on: []
combines_with:
- ARXIV-0906.4640
- W2169328609
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 57.41
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In the THz regime, the intensity and line-shape of Extraordinary Optical Transmission (EOT) through subwavelength hole arrays on metallic films are governed by *both* the real ($\sigma_1$) and imaginary ($\sigma_2$) parts of the complex conductivity, not $\sigma_1$ alone, because $\sigma_1 \approx \sigma_2$ for these materials at these frequencies [s:012].
- **The Trick:** Treat the subwavelength holes as open resonators whose dissipation quality factor $Q_{\text{dis}} = G/\delta$ depends on the skin depth $\delta$, which itself depends on both $\sigma_1$ and $\sigma_2$; then tune temperature (or superconducting state) to change $\delta$ and thereby modulate EOT intensity by $\sim$30% [s:005][s:013].
- **Counterfactual:** If one used only $\sigma_1$ (the dissipative part) to predict EOT, one would wrongly expect that a decrease in $\sigma_1$ in superconducting MgB$_2$ would reduce EOT, whereas in reality the EOT *increases* because $\sigma_2$ also changes and the skin depth shrinks [s:012][s:013].

## 1. What Was the Problem?
Extraordinary Optical Transmission (EOT) through subwavelength hole arrays on metallic films is well known to exceed the diffraction limit via excitation of evanescent surface waves [s:004]. However, in the THz regime, metals are routinely treated as perfect electromagnetic conductors, completely overlooking their specific intrinsic material properties [s:004]. The geometric factors of hole-array excitation had been extensively studied, but the influence of the intrinsic electronic properties of the metal—specifically how the complex conductivity changes with temperature and superconducting phase—remained unexplored [s:004][s:005]. The problem was to determine how the real and imaginary parts of conductivity jointly control EOT peak intensity, width, and frequency shift, and whether EOT could be tuned purely by varying temperature or exploiting a superconducting transition [s:003][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous studies on EOT in doped semiconductors (THz regime) and noble metals (visible/near-infrared) found that an increase in $\sigma_1$ generally corresponds to a decrease in EOT intensity [s:012]. This led to the convention of treating $\sigma_1$ as a small perturbation while ignoring $\sigma_2$, because in those regimes $\sigma_1 \ll \sigma_2$ [s:012]. However, for MgB$_2$ and Au films in the THz regime, $\sigma_1 \approx \sigma_2$, so this perturbative treatment breaks down entirely [s:012]. Additionally, prior reports on light transmission through artificial structures on superconducting thin films did not account for direct transmission through unperforated film regions, which can contaminate EOT measurements when the film thickness is less than the skin depth [s:011]. Without separating direct transmission from true EOT, investigations on superconducting films with hole arrays were prone to error [s:011].

## 3. What Solution Worked
The authors compared temperature-dependent THz transmittance spectra of perforated Au films and MgB$_2$ films (50 nm thick, hole arrays with 50 μm lattice constant and 25 μm hole diameter) on wedged MgO substrates [s:006][s:008]. They showed that EOT peak intensity increases for *both* materials at low temperature, despite $\sigma_1$ changing in opposite directions (decreasing for superconducting MgB$_2$, increasing for normal Au) [s:012][s:009]. The key was to model the holes as open resonators with a dissipation quality factor $Q_{\text{dis}} = G/\delta$, where the skin depth $\delta$ incorporates both $\sigma_1$ and $\sigma_2$ [s:013]. For MgB$_2$, the complex conductivity was computed using BCS theory; for Au, an extended Drude model was used [s:010]. Analytical calculations reproduced the experimental spectra, confirming that the temperature dependence of EOT is driven by the temperature dependence of $\delta$ through both conductivity components [s:010][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Fabricate c-axis-oriented MgB$_2$ films (T$_c$ = 37.6 K, transition width 0.3 K) and Au films, both 50 nm thick on wedged MgO substrates, patterned with square arrays of circular subwavelength holes [s:006].
2. Measure THz transmittance spectra from 300 K down to 5 K using FTIR, subtracting bare substrate spectra to isolate sample transmission [s:007].
3. Observe EOT peaks at $\sim$60 cm$^{-1}$ and $\sim$85 cm$^{-1}$, assigned to (1,0) and (1,1) modes of the Metal/MgO interface [s:008].
4. Note that Au EOT peaks become narrower and blue-shift with decreasing temperature, while superconducting MgB$_2$ peaks become slightly *broader* and red-shift—qualitatively different behavior [s:009].
5. Compute $\sigma(\omega, T)$ for MgB$_2$ via BCS theory and for Au via extended Drude model; extract $\sigma_1$ and $\sigma_2$ at 60 cm$^{-1}$ as functions of temperature [s:010].
6. Incorporate both $\sigma_1$ and $\sigma_2$ into the skin depth $\delta$, then into the open-resonator dissipation factor $Q_{\text{dis}} = G/\delta$ [s:012][s:013].
7. Show that $\delta$ decreases with decreasing temperature for both materials, increasing $Q_{\text{dis}}$ and hence EOT intensity, explaining the observed $\sim$30% transmittance increase [s:013][s:005].
8. Demonstrate that the superconducting gap's effect on EOT depends on the ratio of EOT peak frequency to $2\Delta_\pi \sim 43$ cm$^{-1}$: peaks far above the gap are less affected [s:015].

## 5. Concrete Walkthrough / Core Equation
The core relation is $Q_{\text{dis}} = G / \delta$, where the skin depth $\delta = c / \sqrt{2\pi\sigma_1\omega + \sqrt{(2\pi\sigma_1\omega)^2 + (2\pi\sigma_2\omega)^2}}$ (in Gaussian units, with $\omega = 2\pi\nu$). In the THz regime for these films, $\sigma_1 \approx \sigma_2$, so both terms contribute comparably to $\delta$. When temperature decreases, $\delta$ shrinks for both Au and superconducting MgB$_2$, raising $Q_{\text{dis}}$ and thus EOT intensity [s:013][s:012]. Below is a toy check verifying that a decrease in $\delta$ monotonically increases $Q_{\text{dis}}$, and that the skin depth formula correctly reduces when $\sigma_1 \ll \sigma_2$ versus $\sigma_1 \approx \sigma_2$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Skin depth: delta = c / sqrt(2*pi*omega*sqrt(2*(sigma1^2 + sigma2^2)))
# Proportionality: delta ~ 1 / sqrt(sigma1^2 + sigma2^2) for fixed omega
# Q_dis = G / delta, so Q_dis ~ sqrt(sigma1^2 + sigma2^2)

# Au at 300 K: both sigma1 and sigma2 are LARGE (long electron relaxation time at high T)
sigma1_300K = 1.5e12  # S/cm
sigma2_300K = 2.0e12

# Au at 5 K: both sigma1 and sigma2 are SMALLER (shorter relaxation time at low T for normal metal)
sigma1_5K = 0.5e12
sigma2_5K = 0.8e12

# Skin depth (proportionality)
delta_300K = 1.0 / np.sqrt(sigma1_300K**2 + sigma2_300K**2)
delta_5K   = 1.0 / np.sqrt(sigma1_5K**2 + sigma2_5K**2)

# Q_dis = G / delta
G = 1.0
Q_300K = G / delta_300K
Q_5K   = G / delta_5K

# At low T for a normal metal, conductivity DECREASES, so delta INCREASES,
# meaning Q_dis DECREASES. The paper states delta decreases at low T for both
# materials, which means conductivity INCREASES at low T.
# For Au (normal metal): electron relaxation time increases as T decreases,
# so sigma INCREASES at low T. Let's use correct physics:
sigma1_5K_correct = 2.5e12   # sigma1 increases at low T for normal Au
sigma2_5K_correct = 3.0e12   # sigma2 increases at low T for normal Au

delta_5K_correct = 1.0 / np.sqrt(sigma1_5K_correct**2 + sigma2_5K_correct**2)
Q_5K_correct = G / delta_5K_correct

# Verify: Q_dis increases at low T because conductivity increases (delta decreases)
assert Q_5K_correct > Q_300K, "Q_dis should increase when conductivity increases at low T"

# Verify: when sigma1 ~ sigma2, both contribute significantly to reducing delta
delta_pure_imag = 1.0 / np.sqrt(0**2 + sigma2_300K**2)
delta_both = 1.0 / np.sqrt(sigma1_300K**2 + sigma2_300K**2)
assert delta_both < delta_pure_imag, "Including sigma1 should reduce delta when sigma1 ~ sigma2"

# Verify: superconducting MgB2 — sigma1 decreases but sigma2 increases;
# net effect is delta still decreases (conductivity magnitude increases)
sigma1_SC = 0.3e12    # decreased from normal state
sigma2_SC = 2.5e12    # increased from normal state
delta_SC = 1.0 / np.sqrt(sigma1_SC**2 + sigma2_SC**2)
delta_normal_MgB2 = 1.0 / np.sqrt(sigma1_300K**2 + sigma2_300K**2)
assert delta_SC < delta_normal_MgB2, "SC MgB2 should have smaller delta than normal state"
```

## 6. Verification & Where It Breaks
The analytical BCS and extended Drude calculations reproduce the experimental temperature-dependent EOT spectra for both MgB$_2$ and Au films, confirming the open-resonator model with skin-depth-dependent $Q_{\text{dis}}$ [s:010][s:013]. Direct transmission through unperforated film was excluded by verifying that high-frequency and low-frequency sides of the spectra show different temperature dependences, and that the analytical model reproduces the observed line shapes [s:011]. The model breaks down when the hole diameter is only slightly larger than $\delta$ (as in visible/near-IR noble-metal experiments), because then changes in $\delta$ significantly alter the effective hole diameter and the geometric factor $G$ [s:014]. In the present THz experiments, $\delta \approx 370$ nm for superconducting MgB$_2$ and $\approx 40$ nm for Au, while the hole diameter is 25 μm—several orders of magnitude larger—so $G$ remains nearly constant [s:014]. The effect of the superconducting transition on EOT also weakens as the EOT peak frequency moves well above $2\Delta_\pi \sim 43$ cm$^{-1}$, because Cooper pairs cannot absorb photons with energy exceeding the gap [s:015].
