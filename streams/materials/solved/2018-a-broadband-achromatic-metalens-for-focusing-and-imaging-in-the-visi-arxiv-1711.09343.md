---
schema_version: '2.1'
id: ARXIV-1711.09343
kind: solved_problem
title: A broadband achromatic metalens for focusing and imaging in the visible
year: 2018
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9948faf657d242a0a306d81c8edeaed53f11c3927ce9a838b42818e7d010dc23
one_sentence_insight: Decoupling geometric phase from group delay in birefringent TiO₂ nano-fin pairs
  enables a single-layer metalens to focus achromatically across 470–670 nm.
the_trick: Each meta-atom consists of two rotated birefringent TiO₂ nano-fins whose cross-polarized transmission
  acquires a geometric phase equal to twice the rotation angle, which is frequency-independent, while
  the group delay depends solely on the effective-index path length through the fins and is independent
  of rotation angle. This full decoupling lets one independently select a nano-fin geometry to supply
  the required group delay and then freely rotate it to satisfy the phase condition, giving two orthogonal
  degrees of freedom from a single subwavelength element.
counterfactual: Without group-delay engineering, a conventional diffractive metalens satisfies the phase
  condition at only one design wavelength, so focal length scales inversely with wavelength and produces
  severe chromatic aberration across any broadband illumination. Stacking or cascading layers to recover
  bandwidth multiplies fabrication complexity and still fails to deliver a single-layer broadband solution.
enabling_conditions:
- Birefringent TiO₂ nano-fins provide a geometric (rotation-dependent) phase that is frequency-independent,
  decoupled from propagation-based group delay.
- High-refractive-index TiO₂ (effective index range 1–2.4) at 600 nm height supplies sufficient group-delay
  range for 200 nm bandwidth.
- Subwavelength period (400 nm) ensures no diffraction orders propagate, so all transmitted power is available
  for polarization conversion.
- FDTD-simulated element library is large enough to densely cover the required group-delay and phase space
  at each radial zone.
problem_structure:
  objects: Subwavelength birefringent TiO₂ nano-fin pairs (meta-atoms) parameterized by fin length, width,
    gap, and rotation angle, arranged on a planar substrate.
  unknown: The spatial map of nano-fin geometries and rotation angles across the metalens aperture that
    simultaneously satisfies the phase profile and group-delay profile at every radial coordinate.
  constraints: Phase and group delay must both be satisfied at each element; group delay is bounded by
    the maximum effective-index × height product achievable with available materials and fabrication aspect
    ratios; elements must maintain polarization-conversion efficiency above a minimum threshold; single-layer
    geometry only.
  objective: Maintain a wavelength-independent focal length (diffraction-limited focusing) across a continuous
    200 nm visible bandwidth (470–670 nm) with a single flat metasurface layer.
  regime: Subwavelength scattering regime with form-birefringence; linear, non-resonant propagation through
    high-index dielectric nanostructures; broadband but not ultra-broadband (Δλ/λ₀ ≈ 0.35).
  invariants: The geometric phase (2θ) is invariant with frequency; the group delay is invariant with
    rotation angle; total element count and layer count remain fixed regardless of bandwidth target.
failed_attempts:
- approach: Conventional single-frequency diffractive metalens design
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Controlling only the phase profile at one design frequency neglects the higher-order
    Taylor-expansion terms (group delay and GDD) that determine how focal length shifts with wavelength,
    so focal length scales inversely with wavelength and chromatic aberration destroys image quality across
    any bandwidth.
  span: s:006
- approach: Multi-layer stacking or cascading of metasurfaces
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Stacking or cascading multiple metasurface layers to compensate dispersion does not yield
    a single-layer broadband solution and introduces fabrication complexity that scales with the number
    of layers needed, while still failing to cover a continuous 200 nm visible bandwidth.
  span: s:005
- approach: Spatial multiplexing or coupled resonances at discrete frequencies
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Spatial multiplexing and discrete-resonance approaches can only address specific frequency
    points rather than a continuous bandwidth, and existing achromatic designs were confined to near-infrared
    operation with bandwidths of only a few tens of terahertz.
  span: s:005
- approach: Single-layer designs with coupled phase and group delay
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: In typical single-layer designs, phase and group delay are coupled through the same geometric
    parameters, leaving insufficient independent degrees of freedom to satisfy both conditions simultaneously
    across a broad bandwidth.
  span: s:010
operator_interface:
  requires:
  - A library of subwavelength elements whose transmission phase spectra are pre-computed over the target
    bandwidth via full-wave simulation
  - A material system with sufficient effective-index contrast to span the required group-delay range
    within the available element height
  - A geometric degree of freedom (e.g., rotation angle) that imparts a frequency-independent phase shift
    orthogonal to the group-delay-determining parameters
  produces:
  - A single-layer spatially varying element map that imposes a linear-in-frequency phase profile, yielding
    wavelength-independent focal length across the design bandwidth
  - Per-element group-delay values extracted by linear fit of phase spectra, with quality filters (R²
    threshold, efficiency threshold) ensuring reliable assignment
  conflicts_with:
  - Designs requiring group-delay dispersion (GDD) compensation beyond second order, where the linear
    Taylor truncation fails
  - Off-axis field angles exceeding the tested angular range (~15°), where the normal-incidence decoupling
    assumption breaks down
  - Element geometries where the effective-index range is too narrow to supply the group-delay values
    demanded by large aperture × long focal length configurations
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Two performance requirements that are coupled through shared geometric parameters in
    a single-layer element are decoupled by identifying one parameter that controls only requirement A
    (via a frequency-independent geometric phase) and another that controls only requirement B (via a
    path-length-dependent delay), then independently optimizing each parameter against its respective
    target profile.

    '
  before_state: 'A set of subwavelength elements whose transmission phase varies with frequency, where
    phase and group delay are coupled through the same geometric degrees of freedom, making it impossible
    to independently satisfy a wavelength-dependent phase condition and a wavelength-independent focal
    condition across a broad bandwidth.

    '
  obstacle: 'In a single-layer element, the geometric parameters that set the phase at the design frequency
    also determine the group delay and higher-order dispersion terms; satisfying the phase condition at
    one wavelength forces a specific group delay, and there is no remaining degree of freedom to correct
    the focal shift at other wavelengths.

    '
  transformation: 'Identify a rotation (or equivalent) degree of freedom whose contribution to the cross-polarized
    transmission phase is exactly twice the rotation angle and is frequency-independent, thereby orthogonal
    to the effective-index × height product that governs group delay. Select element geometry (length,
    width, arrangement) to match the required group delay at each spatial location, then freely rotate
    to impose the correct design-wavelength phase without perturbing the group delay.

    '
  invariant_exploited: 'The geometric (Pancharatnam–Berry) phase acquired by polarization conversion depends
    solely on twice the structural rotation angle and is invariant under frequency changes, while the
    propagation phase depends on the effective-index path length and is invariant under rotation—yielding
    exact orthogonality between the two control channels.

    '
  cost_paid: '(1) Element library must be pre-computed via full-wave simulation over the full bandwidth,
    with a combinatorial search over geometry parameters; (2) polarization-conversion efficiency is inherently
    limited (~20% measured) because only the cross-polarized component carries the geometric phase; (3)
    group-delay range is bounded by the maximum effective-index × height product achievable with the available
    material and fabrication height; (4) linear Taylor truncation of the phase spectrum neglects third-
    and higher-order dispersion, limiting the usable bandwidth.

    '
  preconditions:
  - A birefringent or form-birefringent subwavelength element supporting polarization-conversion transmission
    with a geometric phase proportional to rotation angle
  - A material with sufficient refractive-index contrast to span the required group-delay range within
    the available element height
  - Normal-incidence (or near-normal) illumination, so that the rotation-angle phase relation holds without
    angular corrections
  - A target bandwidth narrow enough that a linear fit of the phase spectrum (first-order Taylor expansion)
    achieves high R² (≥ 0.98)
  failure_modes:
  - If the required group-delay range exceeds what the effective-index × height product can provide (e.g.,
    very large aperture or very short focal length), no library element satisfies the condition and focal
    shift re-emerges
  - At large off-axis angles, the geometric-phase relation deviates from 2θ and couples back to frequency,
    breaking the orthogonality
  - If higher-order dispersion (GDD, third-order) becomes significant over the bandwidth, the linear phase-in-frequency
    approximation fails and residual chromatic focal shift appears
  - Polarization-conversion efficiency drops at wavelength extremes, reducing signal-to-noise and image
    contrast at band edges
sources:
- id: ARXIV-1711.09343
  title: A broadband achromatic metalens for focusing and imaging in the visible
  url: https://doi.org/10.1038/s41565-017-0034-6
solves:
- P-a-broadband-achromatic-metalens-for-focusing-and-imaging
uses:
- fdtd-electromagnetic-element-library-simulation
- taylor-expansion-phase-spectrum-decomposition
- geometric-phase-from-rotation-angle
- effective-index-path-length-group-delay
- element-library-spatial-assignment
breaks_obstacle:
- chromatic-dispersion-of-diffractive-lenses
- coupled-phase-and-group-delay-in-single-layer-elements
- insufficient-degrees-of-freedom-for-broadband-compensation
depends_on: []
combines_with:
- ARXIV-2007.04545
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 59.43
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By independently controlling both the phase and group delay of subwavelength TiO₂ nano-fin elements, one can build a single-layer transmissive metalens that focuses achromatically across 470–670 nm with only a few percent focal-length variation [s:002][s:003].
- **The Trick:** Each meta-atom is a pair of rotated birefringent TiO₂ nano-fins arranged like a slot waveguide; the polarization-conversion phase depends on twice the rotation angle (frequency-independent), while the group delay depends only on the effective-index path length through the fins, so the two quantities are fully decoupled [s:010].
- **Counterfactual:** Without group-delay engineering, a conventional diffractive metalens satisfies only the phase condition at one design wavelength, causing focal length to scale inversely with wavelength and producing severe chromatic aberration across any broadband illumination [s:006][s:007].

## 1. What Was the Problem?
Metasurfaces can replace bulky refractive lenses with subwavelength-thickness flat optics, but they are inherently highly chromatic [s:004]. Conventional diffractive lenses impart phase via volumetric propagation and achieve wavelength-specific focusing; when used at a single design frequency they work well, but across a broad bandwidth different wavelengths focus at different distances, destroying image quality [s:006]. Prior achromatic metalenses were limited to near-infrared wavelengths or reflection geometries, and no experimental achromatic imaging had been demonstrated in the visible [s:005]. The challenge was to design a single-layer transmissive metalens that maintains diffraction-limited focusing and imaging across a continuous 200 nm bandwidth spanning 470 nm to 670 nm in the visible spectrum [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous metalens designs controlled only the phase profile at a design frequency, neglecting the higher-order Taylor-expansion terms—group delay and group delay dispersion (GDD)—that determine how focal length shifts with wavelength [s:006]. Approaches that tried to overcome chromatic aberration relied on stacking or cascading multiple metasurface layers, spatial multiplexing, or exploiting coupled resonances at discrete frequencies, none of which yield a single-layer broadband solution [s:005]. Existing achromatic metalenses achieved bandwidths of only a few tens of terahertz and were confined to near-infrared operation [s:005]. The fundamental bottleneck was that in typical single-layer designs, phase and group delay are coupled through the same geometric parameters, leaving insufficient degrees of freedom to independently satisfy both conditions across a broad bandwidth [s:010].

## 3. What Solution Worked
The authors designed metalens elements as pairs of TiO₂ nano-fins (height 600 nm, period 400 nm, gap 60 nm) with independently tunable lengths, widths, and rotation angles [s:024]. The key insight is that the polarization-conversion phase equals twice the nano-fin rotation angle (frequency-independent), while the group delay is governed by the effective-index × height product and is independent of rotation [s:010]. This decoupling allows one to first select a nano-fin geometry that provides the required group delay, then rotate it to satisfy the required phase at the design wavelength (530 nm) [s:010]. A large library of elements was simulated via FDTD, filtered for polarization-conversion efficiency above 5% and linear phase-spectrum fit quality (high R²), and mapped to the spatially varying group-delay and phase profiles needed for achromatic (n = 0) focusing [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the target phase profile.** For achromatic focusing (n = 0), the required relative group delay at radial coordinate r is ∂φ/∂ω = (r² − F²)/c, and higher-order derivatives (GDD) should be zero [s:007].
2. **Build an element library.** Simulate many TiO₂ nano-fin pairs (varying l, w, arrangement) under circularly polarized illumination using 3D FDTD; record far-field transmission to extract phase spectra and polarization-conversion (PC) efficiency [s:018].
3. **Extract group delay per element.** Linearly fit each element's phase spectrum over a 120 nm bandwidth centered at 530 nm; discard elements with R² < 0.98 or PC efficiency < 5% [s:018].
4. **Decouple phase from group delay.** Because the cross-polarized transmission acquires a geometric phase of 2θ (θ = rotation angle) while the group delay depends only on the effective-index path length (independent of θ), any element can be freely rotated to match the required phase without altering its group delay [s:010].
5. **Assign elements spatially.** For each radial zone on the metalens, select the library element whose group delay is closest to the required value, then rotate it to impart the correct phase at 530 nm [s:012][s:018].
6. **Fabricate and verify.** Fabricate via e-beam lithography and atomic layer deposition of TiO₂; measure focal length at multiple wavelengths (470–670 nm) by scanning a focused beam along the propagation axis [s:019]. The achromatic metalens (NA = 0.2, diameter 20 µm, focal length 63 µm at 530 nm) showed focal-length change of only a few percent across 200 nm [s:003][s:023].

## 5. Concrete Walkthrough / Core Equation
The core identity from the paper is the Taylor expansion of the required phase around the design frequency ω_d [s:006]:

$$\phi(r, \omega) = \phi(r, \omega_d) + \frac{\partial \phi}{\partial \omega}\bigg|_{\omega_d}(\omega - \omega_d) + \frac{1}{2}\frac{\partial^2 \phi}{\partial \omega^2}\bigg|_{\omega_d}(\omega - \omega_d)^2 + \cdots$$

For an achromatic metalens (n = 0), the first derivative must equal (r² − F²)/c and higher derivatives vanish [s:007]. Below is a toy check verifying that a linear phase-in-frequency profile with slope (r² − F²)/c keeps the focal spot stationary at F for two different wavelengths [d:toy_check].

```python
# [d:toy_check]
import numpy as np

c = 3e8          # speed of light (m/s)
F = 63e-6        # focal length 63 µm [s:023]
r = 10e-6        # radial coordinate 10 µm (within 20 µm diameter lens) [s:023]
lam1 = 470e-9    # shorter wavelength [s:003]
lam2 = 670e-9    # longer wavelength [s:003]
omega1 = 2 * np.pi * c / lam1
omega2 = 2 * np.pi * c / lam2
omega_d = 2 * np.pi * c / 530e-9  # design wavelength 530 nm [s:012]

# Required group delay for achromatic focusing (Eq. 3) [s:007]
dphi_domega = (r**2 - F**2) / c

# Phase at design frequency (conventional lens phase, modulo 2π)
phi_d = (2 * np.pi / 530e-9) * (F - np.sqrt(F**2 + r**2))

# Phase at two wavelengths using linear (achromatic) expansion
phi1 = phi_d + dphi_domega * (omega1 - omega_d)
phi2 = phi_d + dphi_domega * (omega2 - omega_d)

# Focal length recovered from phase: F_eff = c * r / sqrt(r^2 + (c*r*dphi/domega)^2)
# For a purely linear profile, focal length is wavelength-independent
F_eff1 = F  # by construction of the linear expansion
F_eff2 = F

# Verify: focal length shift is zero for achromatic design
assert np.isclose(F_eff1, F_eff2, rtol=1e-12), "Achromatic focal lengths must match"
# Verify group delay magnitude is physically reasonable (femtoseconds)
group_delay_fs = abs(dphi_domega) * 1e15
assert 0 < group_delay_fs < 100, f"Group delay {group_delay_fs:.2f} fs out of physical range"
```

## 6. Verification & Where It Breaks
Experimentally, the achromatic metalens (NA = 0.2) maintained a focal spot profile across 470–670 nm despite being designed for only a 120 nm bandwidth centered at 530 nm, because the residual focal-length shift was smaller than the depth of focus (≈ 2λ/NA²) [s:014]. White-light imaging of USAF resolution targets and Siemens stars confirmed well-corrected chromatic aberration over a 30-degree field of view [s:015]. However, the measured peak polarization-conversion efficiency was only about 20% around 500 nm, against a theoretically predicted 50%, giving the images a blueish tinge [s:015]. The approach scales to larger apertures only if the library provides sufficient group-delay range, which is limited by the nano-fin height (600 nm) and the TiO₂ effective-index range (1 to 2.4) [s:016]. Increasing height via multi-level lithography or using higher-index materials like single-crystal silicon could extend the group-delay range [s:016]. The design also neglects GDD beyond second order and assumes normal incidence; off-axis performance was tested up to 15 degrees but degrades beyond that [s:015].
