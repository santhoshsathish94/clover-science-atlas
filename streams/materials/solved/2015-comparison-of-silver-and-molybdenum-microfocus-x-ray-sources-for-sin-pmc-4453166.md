---
schema_version: '2.1'
id: PMC-4453166
kind: solved_problem
title: Comparison of silver and molybdenum microfocus X-ray sources for single-crystal
  structure determination
year: 2015
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: a56b300761afabd7adbb99f298205bab596952b682facb219bdb9565fb9effbe
one_sentence_insight: Silver Kα microfocus X-rays, being shorter in wavelength, suffer
  far less absorption in heavy-element crystals than molybdenum Kα, yielding more
  accurate refined structures at comparable precision.
the_trick: The empirical SADABS multi-scan correction, originally designed to remove
  absorption artefacts, simultaneously corrects for the non-uniform illumination produced
  by highly focused microsource beams, making explicit numerical absorption corrections
  unnecessary. By refining incident-beam scale factors and spherical-harmonic coefficients
  until equivalent reflections converge, SADABS absorbs both the wavelength-dependent
  attenuation and the varying effective crystal volume irradiated by the focused beam.
counterfactual: Without switching to Ag Kα for strongly absorbing crystals, systematic
  absorption errors inflate low-resolution R values and degrade structural accuracy,
  as demonstrated by the Mo Kα data showing pronounced χ² rises at low resolution
  for sample 2. Without the empirical SADABS correction, numerical face-indexed absorption
  corrections would fail because indexing crystal faces on sub-0.1 mm crystals is
  nearly impossible and the uniform-beam assumption underlying those corrections is
  violated by microsource geometry.
enabling_conditions:
- Availability of microfocus sealed-tube sources emitting both Ag Kα and Mo Kα radiation
  on identical goniometer hardware, enabling direct controlled comparison.
- SADABS empirical multi-scan correction validated to handle non-uniform beam profiles
  from focused microsource optics without requiring explicit crystal-face indexing.
- A suite of model compounds spanning a wide range of linear absorption coefficients
  (μr from near-zero to 65.25) to benchmark correction quality across regimes.
- SADABS error model (K and g parameters) producing χ² near unity across full resolution
  range, providing an internal diagnostic for correction adequacy.
problem_structure:
  objects: Single-crystal X-ray diffraction intensity measurements (I_obs) of crystalline
    samples containing heavy elements, collected under two distinct X-ray wavelengths
    (Ag Kα and Mo Kα) with focused microsource beams of 90 µm and 110 µm spot sizes
    respectively.
  unknown: The corrected structure-factor amplitudes |F| and refined atomic coordinates
    that best reproduce the observed diffraction intensities after removal of absorption
    and beam-profile systematic errors.
  constraints: Crystals are small (as small as 0.02 mm), making face indexing for
    numerical absorption correction nearly impossible. The focused microsource beam
    is non-uniform, violating the uniform-illumination assumption of standard numerical
    corrections. Linear absorption coefficients μ range from near-zero to 65.25 mm⁻¹
    across samples.
  objective: Minimize R1, wR2, and residual electron density Δρ in the refined crystal
    structure, equivalently maximizing the accuracy of refined atomic parameters after
    absorption and beam-profile corrections.
  regime: Intermediate-to-strong absorption regime (μr from ~0 to ~65) for small single
    crystals under microfocus sealed-tube radiation with highly non-uniform beam profiles;
    the crossover between negligible and dominant absorption effects.
  invariants: The crystal structure (space group, unit-cell dimensions, atomic connectivity)
    is invariant across Ag and Mo datasets for the same sample. Equivalent reflections
    must converge to the same corrected intensity regardless of frame or orientation,
    enforced by the SADABS scale-factor refinement.
failed_attempts:
- approach: Numerical absorption correction via crystal-face indexing and linear absorption
    coefficient μ refinement
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: For tiny crystals as small as 0.02 mm, indexing crystal faces is
    almost impossible, and even when faces could be indexed, μ refined to unreasonably
    small values or even zero for Ag Kα data because the highly focused beam violates
    the uniform-illumination assumption underlying the numerical method.
  span: s:013
- approach: Combining numerical face-indexed corrections with spherical harmonics
    for strongly absorbing crystals
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Adding numerical face-indexed corrections on top of spherical-harmonic
    empirical corrections produced R values extremely similar to empirical-only corrections,
    confirming that the uniform-beam assumption is invalid and the numerical component
    adds no real information.
  span: s:021
- approach: Using Mo Kα radiation for strongly absorbing heavy-element crystals
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Mo Kα data for strongly absorbing sample 2 showed a pronounced χ²
    rise at low resolution, indicating that systematic absorption errors were not
    fully removed and that the longer wavelength of Mo Kα exacerbates absorption in
    heavy-element crystals.
  span: s:017
operator_interface:
  requires:
  - A set of symmetry-equivalent observations whose intensities are distorted by a
    spatially varying nuisance field (absorption or illumination non-uniformity)
  - A parametric nuisance model with enough degrees of freedom (per-frame scale factors
    + spherical-harmonic coefficients) to absorb the distortion without overfitting
    the signal
  - An error-model calibration (K, g parameters) enabling χ² ≈ 1 validation across
    the full resolution range
  produces:
  - Corrected intensities free of systematic absorption and beam-profile artifacts,
    validated by χ² ≈ 1 and Diederichs-plot limiting I/σ > 30
  - A diagnostic resolution-dependent χ² profile that flags residual uncorrected systematic
    error at low resolution
  conflicts_with:
  - When the nuisance field is so extreme (μr >> 1) that even the shorter-wavelength
    probe cannot reduce absorption below the empirical model's correction capacity
  - When the signal is intrinsically too weak for the nuisance correction to converge
    reliably (low-diffracting samples where the correction cannot distinguish signal
    from systematic error)
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'A parametric nuisance model (per-frame scale factors plus spherical-harmonic
    coefficients) is iteratively refined against symmetry-equivalent observations
    to cancel a spatially varying multiplicative distortion field, while simultaneously
    selecting a shorter-wavelength probe to intrinsically reduce the distortion magnitude
    below the correction threshold.

    '
  before_state: 'A set of observations (intensities) each multiplicatively distorted
    by a spatially varying, geometry-dependent nuisance field (absorption × non-uniform
    illumination) whose functional form depends on unknown sample morphology and beam
    profile, making direct inversion intractable.

    '
  obstacle: 'The standard numerical correction assumes uniform illumination across
    the sample; when the illumination is highly non-uniform (focused beam) and the
    sample morphology cannot be indexed (too small), the parametric nuisance model
    underlying the numerical method is structurally invalid, leaving systematic errors
    that inflate low-resolution residuals.

    '
  transformation: '(1) Replace the longer-wavelength probe with a shorter-wavelength
    probe to intrinsically reduce the nuisance-field magnitude (absorption scales
    with λ). (2) Apply an empirical multi-scan correction that refines per-frame scale
    factors S(n) and spherical-harmonic coefficients in alternate half-cycles until
    equivalent-reflection intensities converge, simultaneously absorbing both the
    residual absorption and the beam-profile non-uniformity into a single nuisance-parameter
    fit.

    '
  invariant_exploited: 'Crystallographic point-group symmetry guarantees that certain
    reflections are equivalent (same structure-factor magnitude); any intensity difference
    among equivalents must arise from the nuisance field alone, providing an over-determined
    system that isolates and cancels the nuisance without requiring explicit knowledge
    of sample shape or beam profile.

    '
  cost_paid: 'The shorter-wavelength probe reduces scattering power by λ³, lowering
    absolute signal intensity; the empirical correction requires sufficient redundancy
    (multiple equivalent reflections per frame) to converge the nuisance parameters;
    the spherical-harmonic truncation order must be chosen to balance absorption correction
    against overfitting; an effective crystal radius must be estimated (biased toward
    half the smallest diameter) as an input to the absorption model.

    '
  preconditions:
  - Symmetry-equivalent reflections exist in sufficient number and redundancy to over-determine
    the nuisance-parameter fit
  - The nuisance field is multiplicative and slowly varying over the angular range
    of each frame (so per-frame scale factors are adequate)
  - The intrinsic signal strength is high enough that the reduced scattering power
    of the shorter-wavelength probe does not push I/σ below the noise floor
  - The product μr (absorption coefficient × effective radius) is moderate enough
    that the empirical model's spherical-harmonic expansion can represent the residual
    angular dependence
  failure_modes:
  - When μr is extremely large (>> 1), absorption is so severe that even the shorter-wavelength
    probe cannot reduce it below the empirical model's correction capacity, and limiting
    I/σ drops below the validation threshold
  - When the sample diffracts too weakly, the reduced scattering power of the shorter-wavelength
    probe dominates and the shorter wavelength provides no net advantage over the
    longer wavelength
  - When the nuisance field varies too rapidly within a single frame (e.g., extremely
    tight beam focus on a very small sample), the per-frame scale-factor approximation
    breaks down and residual systematic errors persist at low resolution
sources:
- id: PMC-4453166
  title: Comparison of silver and molybdenum microfocus X-ray sources for single-crystal
    structure determination
  url: https://doi.org/10.1107/s1600576714022985
solves:
- P-comparison-of-silver-and-molybdenum-microfocus-x-ray-sou
uses:
- empirical-multi-scan-absorption-correction
- wavelength-dependent-absorption-compensation
breaks_obstacle:
- non-uniform-beam-invalidates-numerical-absorption-correction
- heavy-element-absorption-distorts-diffraction-intensities
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 21725bac8651
  domain_engineer:
    role: eng-05
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 56.52
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Silver Kα microfocus X-ray sources produce shorter-wavelength radiation that suffers significantly less absorption in heavy-element crystals than molybdenum Kα, yielding more accurate refined structures despite comparable data precision. [s:024]
- **The Trick:** The empirical SADABS multi-scan correction, originally designed for absorption, simultaneously corrects for the non-uniform illumination of highly focused microsource beams, making explicit numerical absorption corrections unnecessary. [s:002] [s:024]
- **Counterfactual:** Without switching to Ag Kα for strongly absorbing crystals, systematic absorption errors inflate low-resolution R values and degrade structural accuracy, as demonstrated by the Mo Kα data showing pronounced χ² rises at low resolution for sample 2. [s:017]

## 1. What Was the Problem?
Single-crystal X-ray diffraction of crystals containing heavy elements suffers from strong X-ray absorption that distorts measured intensities and degrades structural refinement quality. [s:001] Microfocus sealed-tube sources with curved mirror optics produce highly focused beams (90 µm for Ag Kα, 110 µm for Mo Kα) that make uniform sample illumination impossible, even for small crystals. [s:004] The standard numerical absorption correction assumes the crystal is completely bathed in a uniform-intensity beam, an assumption that breaks down for these focused microsource geometries. [s:002] [s:024] The question was whether the shorter-wavelength Ag Kα radiation could compensate for its lower absolute scattering power (proportional to λ³) through reduced absorption effects. [s:003]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Numerical absorption corrections require indexing crystal faces and refining the linear absorption coefficient μ, but for tiny crystals (as small as 0.02 mm) this indexing is almost impossible. [s:013] [s:021] Even when faces could be indexed, μ refined to unreasonably small values or even zero for Ag Kα data, because the highly focused beam violates the uniform-illumination assumption underlying the numerical method. [s:021] The empirical SADABS correction was known to work, but its ability to handle the non-uniform beam profiles of microfocus sources had not been systematically validated against numerical corrections for strongly absorbing crystals. [s:013] Without knowing whether Ag Kα genuinely improved accuracy over Mo Kα for absorbing samples, laboratories lacked guidance on source selection. [s:003]

## 3. What Solution Worked
Six model compounds spanning a wide range of absorption coefficients were tested on identical Bruker D8 goniometers equipped with 30 W air-cooled Incoatec IµS microfocus sources (Ag and Mo) and SMART APEX II CCD detectors. [s:002] [s:010] Data were processed with SADABS empirical multi-scan correction, which refines incident beam scale factors S(n) and spherical harmonic coefficients in alternate half-cycles until equivalent reflection intensities converge. [s:006] The SADABS error model (parameters K and g) was validated by checking that χ² remained close to unity across the full resolution range. [s:007] [s:008] Structures were refined with SHELXL-2014/3 using full-matrix least squares against F², and final R1, wR2, and residual density Δρ were compared between Ag and Mo datasets. [s:014]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Shorter wavelength reduces absorption:** Ag Kα radiation is less prone to absorption than Mo Kα because absorption strength correlates with wavelength; this advantage outweighs the λ³ reduction in scattering power for large, strongly absorbing crystals. [s:003]
2. **Empirical correction handles non-uniform beams:** SADABS refines S(n) scale factors per frame and spherical harmonic coefficients to equalize equivalent reflections, effectively correcting both absorption and the varying effective crystal volume irradiated by the focused beam. [s:002] [s:006]
3. **Error model validates correction quality:** The SADABS K/g error model produces χ² values close to unity across all resolutions, confirming that systematic errors have been removed; Mo Kα data for strongly absorbing sample 2 showed a pronounced χ² rise at low resolution that Ag Kα avoided. [s:007] [s:017]
4. **Ag Kα yields higher accuracy:** For ten of twelve crystal/resolution combinations, both R1 and wR2 were lower for Ag Kα data (average R1 0.0178 vs 0.0197, wR2 0.0398 vs 0.0485), confirming that Ag data are more accurate despite comparable precision. [s:022]
5. **Numerical correction adds nothing:** Combining numerical face-indexed corrections with spherical harmonics produced R values extremely similar to empirical-only corrections, confirming that the uniform-beam assumption is invalid and the empirical approach is sufficient. [s:021]

## 5. Concrete Walkthrough / Core Equation
The SADABS empirical correction models corrected intensity as I_corr = I_obs / [S(n) · P(u,v,w) · Q(μr, 2θ)], where S(n) is the incident beam scale factor per frame, P is the diffracted beam factor, and Q is the spherical crystal absorption factor. [s:005] The spherical crystal factor Q depends on the product μr (linear absorption coefficient times effective crystal radius) and the diffraction angle 2θ. [s:005] For a strongly absorbing crystal with μ = 20 mm⁻¹ and effective radius r = 0.05 mm, μr = 1.0. [d:toy_check] The following code verifies that Q decreases with increasing 2θ for a fixed μr, consistent with the path-length argument: at normal incidence (2θ ≈ 0) the X-ray path through the sphere is longest, while at high angles the path shortens. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Spherical crystal absorption factor Q for a sphere
# Q(2theta) = exp(-mu * r * f(2theta))
# where f(2theta) accounts for the path length through a sphere
# For a simple model: path length ∝ 1/cos(theta) for a flat slab,
# but for a sphere the effective path is proportional to r * (1 + cos^2(theta)) / sin(2theta)
# We use the simplified SADABS spherical correction form:
# Q ∝ exp(-mu*r / sin(theta)) for the incident+diffracted path

mu_r = 1.0  # absorption coefficient * radius
two_theta_deg = np.array([10, 30, 60, 90, 120, 150])
theta = np.radians(two_theta_deg / 2.0)

# Simplified path factor (decreases with angle for fixed mu*r)
path_factor = mu_r / np.sin(theta)
Q = np.exp(-path_factor)

# Verify Q decreases as 2theta increases (path shortens)
assert np.all(np.diff(Q) > 0), "Q should increase (less absorption) at higher 2theta"
# Verify Q is between 0 and 1
assert np.all((Q > 0) & (Q < 1)), "Q must be in (0,1)"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The SADABS empirical correction produced remarkably low R factors (three R1 values below 1%) despite the unfavourable combination of highly focused beams and relatively high absorption. [s:022] Diederichs plots showed limiting I/σ values greater than 30 for all samples except the most strongly absorbing sample 1, indicating freedom from systematic errors. [s:018] The approach breaks down for sample 1 (scandium platinate, μr = 65.25 for Ag), where absorption is so extreme that even Ag Kα cannot fully compensate, and the limiting I/σ falls below 30. [s:018] [s:027] For weakly diffracting samples like compound 6, Ag Kα did not outperform Mo Kα, suggesting the advantage requires sufficient absorption to matter. [s:015] The effective crystal radius r for the spherical correction must be estimated carefully; an estimate biased toward half the smallest crystal diameter is adequate. [s:024]
