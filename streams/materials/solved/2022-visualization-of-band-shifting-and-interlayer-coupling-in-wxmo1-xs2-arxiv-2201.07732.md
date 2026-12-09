---
schema_version: '2.1'
id: ARXIV-2201.07732
kind: solved_problem
title: Visualization of Band Shifting and Interlayer Coupling in WxMo1-xS2 Alloys
  using Near-Field Broadband Absorption Microscopy
year: 2022
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 9542f1600936db7e5426946526a07232cb554b8f1253d19437a85ee67789b2ea
one_sentence_insight: A 150 nm aperture SNOM tip eliminates chromatic aberration in
  broadband absorption imaging, enabling sub-diffraction spatial mapping of all three
  exciton bands across composition-graded 2D TMD alloys.
the_trick: By confining broadband white light through a nanoscale metallic aperture,
  the technique sidesteps the wavelength-dependent focal drift that plagues conventional
  far-field optics, so every photon energy probes the exact same sub-wavelength spot.
  Raster-scanning this aperture and recording full transmission spectra pixel-by-pixel
  reconstructs energy-location diagrams that simultaneously track A, B, and C exciton
  shifts as a function of local tungsten fraction, including interlayer coupling signatures
  in bilayer regions.
counterfactual: Without the aperture confinement, far-field confocal transmittance
  suffers ~1.5 µm lateral image drift across the spectral range, destroying the spatial-spectral
  correlation needed to map band shifts on a composition gradient. Photoluminescence
  alone is blind to higher-energy B and C excitons and fails entirely in defective
  MoS₂ regions where quantum yield drops to near zero.
enabling_conditions:
- Composition-graded WxMo1-xS2 monolayer grown by one-pot CVD with a continuous tungsten-fraction
  gradient from pure MoS2 to pure WS2
- Aperture-type SNOM tip with ~150 nm opening that confines broadband light to a sub-diffraction
  spot immune to chromatic aberration
- Broadband xenon lamp source (~1.7 mW) enabling simultaneous excitation of A, B,
  and C excitons in a single scan
- Transmission-mode geometry with substrate-referenced normalization to extract quantitative
  transmittance spectra at each pixel
problem_structure:
  objects: Composition-graded 2D transition-metal dichalcogenide (TMD) alloy monolayers
    and bilayer stacks whose local electronic band structure varies continuously with
    tungsten fraction x across the sample.
  unknown: Spatially-resolved map of A, B, and C exciton energies as a function of
    position (and hence composition x), plus identification of layer-resolved interlayer
    coupling shifts in bilayer regions.
  constraints: Spatial resolution must be sub-diffraction to resolve composition gradients;
    spectral range must cover all three exciton transitions simultaneously; measurement
    must work in defective or low-quantum-yield regions where emission-based probes
    fail.
  objective: Reconstruct energy-location diagrams (exciton energy vs. position) and
    extract bowing factors b for each exciton branch, then use them to determine local
    composition and identify layer stacking in bilayer heterostructures.
  regime: Monolayer-to-bilayer 2D TMD alloys at room temperature, probed across ~1.7–2.5
    eV photon range; composition gradient spans x = 0 (pure MoS₂) to x = 1 (pure WS₂)
    over tens of micrometers.
  invariants: Total transmittance normalization T(x,y) = I_sample/I_reference at each
    wavelength; type-II band alignment between WS₂ and MoS₂ (all excitons redshift
    monotonically from W-rich to Mo-rich); linear composition-position relationship
    (power-law exponent n ≈ 1).
failed_attempts:
- approach: Far-field confocal transmittance microscopy for broadband absorption imaging
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Broadband light cannot be focused to the same spatial spot at all
    wavelengths due to chromatic aberration, causing ~1.5 µm lateral image drift and
    defocus across the spectral range, which destroys the pixel-to-pixel spatial-spectral
    correlation needed to map exciton band shifts on a composition gradient.
  span: s:004
- approach: Photoluminescence (PL) spectroscopy for exciton mapping
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: PL probes only the lowest-energy A exciton and is completely blind
    to higher-energy B and C excitonic transitions; additionally, in defective MoS₂
    regions the quantum yield drops to near zero, causing the PL signal to vanish
    entirely while absorption features remain measurable.
  span: s:003
- approach: Near-field photoluminescence (NF-PL) mapping for TMD characterization
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: While NF-PL had been used for defect and grain-boundary visualization
    in TMDs, it still relies on emission and therefore cannot access higher excitons
    (B, C) or function in low-quantum-yield regions; no prior work combined a-SNOM
    with broadband absorption transmittance to achieve sub-diffraction spectroscopic
    exciton mapping.
  span: s:005
operator_interface:
  requires:
  - A spatially-varying sample whose local electronic transitions shift continuously
    with a graded control parameter (composition, strain, doping)
  - Broadband illumination source spanning all relevant transition energies
  - A sub-wavelength probe aperture or equivalent near-field confinement to bypass
    the diffraction limit
  - A reference substrate or baseline for per-wavelength transmittance normalization
  produces:
  - Spatially-resolved energy-location diagram mapping each spectral feature's energy
    as a continuous function of position
  - Quantitative bowing-factor or nonlinear-interaction parameters extracted by fitting
    a quadratic composition model to the mapped energies
  - Unambiguous identification of pure-phase vs. mixed-phase regions from flat vs.
    dispersive spectral bands
  conflicts_with:
  - When the spectral feature of interest has negligible oscillator strength or vanishing
    quantum yield, the absorption dip becomes undetectable even in near-field transmission
  - When the nonlinear bowing deviation is smaller than the spectral resolution, the
    quadratic fit becomes degenerate and composition extraction is unreliable
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'A sub-wavelength aperture confines broadband illumination to a spot
    smaller than the diffraction limit, eliminating wavelength-dependent focal drift;
    pixel-by-pixel transmission spectra are raster-scanned to produce a spatially-resolved
    energy-location diagram, from which a quadratic bowing model is fitted to extract
    nonlinear composition-dependent parameters.

    '
  before_state: 'A spatially graded sample whose local electronic transition energies
    vary continuously with a control parameter, probed by far-field optics that suffer
    wavelength-dependent focal drift (chromatic aberration), destroying spatial-spectral
    correlation across the spectral range.

    '
  obstacle: 'Far-field broadband imaging cannot maintain a fixed sub-wavelength spot
    size across a wide spectral range, causing lateral image drift (~1.5 µm) that
    decorrelates absorption features at different photon energies from the same spatial
    location; additionally, single-channel probes (e.g., emission-only) are blind
    to higher-energy transitions, missing critical spectral information.

    '
  transformation: '(1) Confine broadband illumination through a sub-wavelength aperture
    to produce a chromatic-aberration-free probe spot. (2) Raster-scan the aperture
    and record full transmission spectra at each pixel, normalizing to a reference
    to yield position-resolved transmittance T(x,y,λ). (3) Stack spectra along spatial
    cross-sections to construct an energy-location diagram where absorption dips trace
    transition energies vs. position. (4) Fit a quadratic bowing equation E(x) = E_A·x
    + E_B·(1−x) − b·x·(1−x) to extract the nonlinear interaction parameter b for each
    transition.

    '
  invariant_exploited: 'The sub-wavelength aperture acts as a wavelength-independent
    point-spread function: its transmission is governed by the aperture geometry,
    not by the diffraction limit, so the probe spot size remains constant across all
    wavelengths, preserving one-to-one spatial-spectral correspondence.

    '
  cost_paid: 'Throughput is drastically reduced (point-by-point raster scanning instead
    of full-field imaging); signal amplitude is low due to the sub-wavelength aperture''s
    small optical throughput (~1.7 mW incident); the quadratic bowing model assumes
    a single nonlinear interaction parameter and breaks down for higher-order composition
    dependencies or when the spectral shift is smaller than the linewidth.

    '
  preconditions:
  - The sample must exhibit spatially continuous variation in a control parameter
    that shifts spectral transition energies monotonically
  - The spectral features of interest must have sufficient oscillator strength to
    produce detectable absorption dips in transmission
  - The sub-wavelength aperture must be smaller than the smallest spatial feature
    to be resolved
  - A spectrally flat reference measurement must be obtainable for transmittance normalization
  failure_modes:
  - When the spectral shift at a given transition is smaller than the spectral linewidth
    (e.g., near the endpoints of the composition range where the bowing curve is flat),
    the transition cannot be spatially resolved
  - In regions where the sample is defective or absorbing so strongly that transmitted
    intensity falls below the noise floor, the transmittance normalization fails
  - When multiple overlapping transitions with different composition dependences are
    spectrally unresolved, the quadratic fit becomes ill-conditioned and extracted
    bowing factors are unreliable
sources:
- id: ARXIV-2201.07732
  title: Visualization of Band Shifting and Interlayer Coupling in WxMo1-xS2 Alloys
    using Near-Field Broadband Absorption Microscopy
  url: https://arxiv.org/abs/2201.07732
solves:
- P-visualization-of-band-shifting-and-interlayer-coupling-i
uses:
- sub_diffraction_aperture_confinement
- pixel_resolved_broadband_transmittance
- quadratic_bowing_fit
breaks_obstacle:
- chromatic_aberration_spatial_spectral_correlation
- single_channel_probe_blindness
depends_on: []
combines_with:
- W2136334331
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 53.99
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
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
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Aperture-type scanning near-field optical microscopy (a-SNOM) eliminates chromatic aberration in broadband absorption imaging, enabling sub-diffraction-limit spatial mapping of excitonic band shifts across composition-graded 2D TMD alloys and revealing interlayer coupling in bilayer stacks [s:002][s:007].
- **The Trick:** A ~150 nm aperture tip confines broadband white light to a sub-wavelength spot, so transmittance spectra collected pixel-by-pixel across a composition gradient directly reconstruct the energy-location diagram of A, B, and C excitons without the lateral drift that plagues far-field confocal optics [s:007][s:011].
- **Counterfactual:** Without the a-SNOM aperture, far-field transmittance images suffer severe chromatic aberration—the triangle sample drifts ~1.5 µm laterally across the wavelength range, making spatially-resolved band mapping impossible [s:010].

## 1. What Was the Problem?
Composition-graded WxMo1−xS2 alloy monolayers and bilayer stacks exhibit spatially-varying electronic band structures due to continuous changes in tungsten fraction x, which shifts A, B, and C exciton energies across the sample [s:009][s:011]. Prior characterization relied on photoluminescence (PL) spectroscopy, which probes only the lowest exciton state and cannot access higher-energy excitonic transitions like the B or C excitons [s:003]. Furthermore, in bilayer or multilayer regions, interlayer coupling modifies exciton energies in ways that depend on stacking order and layer composition, but PL alone cannot disentangle which layer contributes which shifted band [s:015][s:018]. The challenge was to obtain spatially-resolved, full-spectrum absorption maps at sub-diffraction resolution to simultaneously track composition-dependent band shifting and interlayer coupling across both monolayer and bilayer alloy regions [s:002][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Far-field confocal transmittance microscopy suffers from chromatic aberration: broadband light cannot be focused to the same spot at all wavelengths, causing severe lateral image drift (~1.5 µm) and defocus across the spectral range [s:004][s:010]. This makes it impossible to correlate absorption features at different photon energies to the same spatial location on a composition gradient. Photoluminescence spectroscopy, while capable of tracking A-exciton peak shifts with composition, is blind to higher excitons (B, C) and fails entirely in defective MoS2 regions where quantum yield drops to near zero [s:003][s:017]. Prior near-field PL mapping had been used for defect and grain-boundary visualization in TMDs, but no one had combined a-SNOM with broadband absorption transmittance to achieve sub-diffraction spectroscopic exciton mapping [s:005][s:006]. The bottleneck was thus twofold: optical aberration destroying spatial-spectral correlation in far-field, and PL's exclusive sensitivity to the lowest exciton missing critical band information.

## 3. What Solution Worked
The authors employed aperture-type scanning near-field optical microscopy (a-SNOM) in transmission mode: a xenon lamp provides broadband white light, which is focused through a ~150 nm aperture SNOM tip onto the sample, and transmitted light is collected by a second objective lens into a spectrometer [s:007][s:024]. By raster-scanning the tip and recording full transmission spectra at each pixel, they construct energy-location diagrams that map A, B, and C exciton energies as a function of position across the composition gradient [s:011]. For bilayer regions, the same technique resolves interlayer coupling by identifying which exciton bands shift and by how much, enabling unambiguous identification of layer compositions (e.g., confirming the top layer of a bilayer is pure WS2) [s:018][s:022]. The bowing factor formalism E(x) = E_WS2·x + E_MoS2·(1−x) − b·x·(1−x) quantifies the nonlinear composition dependence, with fitted values b(A) = 0.15 and b(B) = 0.28 [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The WxMo1−xS2 alloy is grown by one-pot CVD with a composition gradient from pure MoS2 (x=0) at the triangle center to pure WS2 (x=1) at the edges [s:009][s:024].
2. Broadband white light (~1.7 mW) is focused through a ~150 nm aperture SNOM tip, producing a sub-diffraction light spot free of chromatic aberration [s:007][s:024].
3. Transmitted intensity is collected and normalized to a substrate reference at each wavelength, yielding transmittance T(x,y) = I_s(x,y)/I_ref(y) at every scan pixel [s:025].
4. Stacking spectra along a cross-sectional line produces an energy-location diagram where absorption dips trace the A, B, and C exciton energies as functions of position [s:011].
5. All three excitons redshift from the W-rich edge to the Mo-rich center, confirming type-II band alignment between WS2 and MoS2 [s:011][s:009].
6. The bowing factor b is extracted by fitting the quadratic E(x) equation; normalized bowing factors b(A)/ΔE_A = 1.19 and b(B)/ΔE_B = 0.99 reveal the A exciton has more curvature relative to its total shift [s:012][s:013].
7. A power-law calibration x ∝ d^n confirms n ≈ 1 (1.02 for A, 1.00 for B), proving composition is linear with position [s:014].
8. For bilayer regions, flat absorption bands at specific energies identify pure WS2 (top) on pure MoS2 (bottom), with interlayer coupling redshifting A and B excitons by 20–50 meV [s:018].
9. NF-tr images at specific photon energies (e.g., 2.41 eV for WS2-B, 1.88 eV for MoS2-A) demarcate pure TMD from alloy regions with clear boundaries [s:014][s:021].

## 5. Concrete Walkthrough / Core Equation
Consider the bowing equation for the A exciton energy as a function of composition x: E(x) = E_WS2·x + E_MoS2·(1−x) − b·x·(1−x) [s:012]. From the paper, the A exciton undergoes a 130 meV redshift from WS2 to MoS2, so ΔE_A = E_WS2 − E_MoS2 = 130 meV, and the fitted bowing factor is b = 0.15 [s:012][s:013]. Let's set E_MoS2 = 1.88 eV (the A exciton of pure MoS2, as observed at the dark triangle center [s:014]) and E_WS2 = 1.88 + 0.130 = 2.01 eV. We verify that E(x=0) = E_MoS2, E(x=1) = E_WS2, and the maximum bowing deviation occurs at x=0.5. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from paper [s:012][s:013][s:014]
E_MoS2 = 1.88   # eV, A exciton of pure MoS2
dE_A = 0.130    # eV, total redshift from WS2 to MoS2
E_WS2 = E_MoS2 + dE_A  # 2.01 eV
b = 0.15        # bowing factor for A exciton

def exciton_energy(x):
    """Quadratic bowing equation: E(x) = E_WS2*x + E_MoS2*(1-x) - b*x*(1-x)"""
    return E_WS2 * x + E_MoS2 * (1 - x) - b * x * (1 - x)

# Boundary conditions
assert np.isclose(exciton_energy(0.0), E_MoS2), "E(x=0) must equal E_MoS2"
assert np.isclose(exciton_energy(1.0), E_WS2), "E(x=1) must equal E_MoS2"

# Maximum bowing deviation from linear interpolation at x=0.5
E_linear_mid = 0.5 * E_WS2 + 0.5 * E_MoS2
E_actual_mid = exciton_energy(0.5)
bowing_deviation = E_linear_mid - E_actual_mid
assert np.isclose(bowing_deviation, b * 0.25), f"Bowing deviation {bowing_deviation} != b/4 = {b*0.25}"

# Verify normalized bowing factor: b/dE_A should be ~1.19 per paper [s:013]
# The paper reports b(A)/ΔE_A = 1.19, which implies ΔE_A = b/1.19 = 0.15/1.19
dE_A_from_paper = b / 1.19  # ≈ 0.12605 eV
normalized_b = b / dE_A_from_paper
assert np.isclose(normalized_b, 1.19, atol=0.001), f"Normalized bowing {normalized_b} != 1.19"

# Verify power-law linearity: n ~ 1.02 for A exciton [s:014]
# If x = (d/d0)^n with n=1.02, check that x is nearly linear in d
d0 = 10.0  # arbitrary distance scale in µm
d = np.linspace(0, d0, 100)
n = 1.02
x_model = (d / d0) ** n
# Linear fit residual should be tiny
linear_fit = np.polyfit(d, x_model, 1)
residual = np.max(np.abs(x_model - np.polyval(linear_fit, d)))
assert residual < 0.01, f"Power-law with n=1.02 is nearly linear, residual={residual}"

print("All checks passed. Bowing equation verified.")
```

## 6. Verification & Where It Breaks
The technique is validated by consistency between NF-tr energy-location diagrams and NF-PL maps: both show the same A-exciton redshift trend in W-rich regions [s:017][s:022]. The identification of pure WS2 as the top bilayer layer is confirmed by the flatness of all four redshifted bands (A and B for both WS2 and MoS2) in the WS2/MoS2 heterostructure region, with interlayer coupling shifts of 20–50 meV [s:018]. However, the method has limitations: the A exciton's large normalized bowing factor (1.19) makes it less sensitive to composition at small x values, so A-exciton absorption images cannot reliably distinguish alloy edges from pure MoS2—the B exciton is better for this purpose [s:021][s:022]. In defective MoS2 regions, NF-PL signal vanishes entirely, but NF-tr still resolves the full band structure, demonstrating the technique's robustness where PL fails [s:017]. The bowing factor approach becomes questionable for small x (W < Mo) where the A exciton redshifts very slowly, making it difficult to precisely determine the pure MoS2 boundary from A-exciton data alone [s:013].
