---
schema_version: '2.1'
id: PMC-5543157
kind: solved_problem
title: Broadband achromatic optical metasurface devices
year: 2017
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: d8efeec0b1b68162ec0a266ce58c5f9e723a6bc6f3c6d2b60b673692d3c0ee56
raw_observation:
  what_was_getting_in_the_way: Metasurfaces use resonant nanostructures whose phase response changes abruptly
    with wavelength, so a lens designed for one wavelength focuses other wavelengths at different distances
    and produces chromatic aberration [s:002][s:006].
  what_changed: The authors split the required metalens phase into a wavelength-independent geometric-phase
    part and a wavelength-dependent compensation part supplied by integrated-resonant gold nanorod elements
    [s:009][s:013].
  what_moved: The demonstrated reflection metalens kept the same focal plane over a continuous band from
    1200 to 1680 nm, about ~33.3% of the central wavelength [s:002][s:021].
one_sentence_insight: Achromatic metasurface focusing becomes possible when the resonant element's phase
  slope is engineered to cancel the wavelength-dependent part of the ideal lens phase [s:009][s:014].
the_trick: Use rotation angle of circularly polarized scattering elements to supply the desired wavelength-independent
  geometric (lens) phase, and use coupled plasmonic resonances in gold nanorods to supply an opposite
  phase correction that varies nearly linearly with 1/λ. The two contributions are designed to cancel
  the wavelength-dependent focal shift, so the focal plane stays fixed across the band. An additional
  global phase shift α/λ + β is allowed because it is uniform across all radii and does not affect focusing.
counterfactual: Without the integrated-resonant compensation, the metalens would behave like a chromatic
  metasurface whose focal length changes with incident wavelength, producing severe chromatic aberration
  across any broadband illumination [s:021]. Prior discrete-wavelength corrections could not cover a continuous
  band because a single plasmonic resonance gives a sharp phase jump rather than a smooth dispersion slope
  [s:013].
enabling_conditions:
- Gold nanorods in a metal-dielectric-metal stack support multiple coupled plasmonic resonances whose
  inter-resonance phase dispersion is smooth and nearly linear in 1/λ [s:013][s:014]
- Geometric (Pancharatnam-Berry) phase from element rotation is inherently wavelength-independent, cleanly
  separating the lens phase from the compensation phase [s:009]
- The compensation term Δφ(R,λ) has a linear relation with 1/λ, matching the functional form the integrated-resonant
  slope naturally provides [s:009][s:013]
- A global phase shift α/λ + β can absorb constant offsets without disturbing the focal-plane condition
  [s:010][s:011]
- Increasing compensation range is achievable by adding more resonances (two crossed nanorods for >150°
  compensation) [s:017]
problem_structure:
  objects: A planar array of subwavelength gold nanorod unit elements embedded in a metal-dielectric-metal
    stack, each characterized by geometric rotation angle and resonant dimensions (length, width, aspect
    ratio). The target optical field is a focused spot at a designed focal length.
  unknown: The spatial phase profile φ(R, λ) that each unit element must impose so that the focal length
    remains constant across a continuous wavelength band (1200–1680 nm).
  constraints: The phase profile must decompose into a wavelength-independent geometric part (set by rotation)
    plus a wavelength-dependent resonant compensation part. The compensation must vary nearly linearly
    with 1/λ. Unit elements are fixed-period (550 nm) with fixed gold thickness (30 nm) and fixed spacer
    (60 nm SiO₂). Only circularly polarized reflection is considered.
  objective: Maintain a single focal plane (focal length 100 μm) across the full 1200–1680 nm band with
    near diffraction-limited spot quality (FWHM ~1.5λ–2λ).
  regime: Near-infrared broadband (1200–1680 nm, ~33.3% relative bandwidth), subwavelength plasmonic metasurface
    regime, moderate numerical aperture (NA 0.217–0.324).
  invariants: The focal length f must remain constant regardless of incident wavelength. The geometric
    phase contribution depends only on element rotation angle and is invariant across wavelengths. The
    global phase shift α/λ + β is radius-independent and therefore does not alter the focusing condition.
failed_attempts:
- approach: Discrete-wavelength chromatic correction using resonant metasurfaces at specific design wavelengths
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Prior metasurface lenses could correct color only at discrete wavelengths, while earlier
    broadband claims were limited to much narrower ranges such as a 60-nm bandwidth in the visible [s:006].
    A single plasmonic resonance gives a sharp, abrupt phase jump rather than the smooth phase variation
    needed to compensate wavelength-dependent focusing continuously across a broad band [s:006][s:013].
  span: s:006
- approach: Simply rotating resonant antennas to achieve broadband dispersion compensation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Rotation angle controls only the geometric phase, which is wavelength-independent by
    construction, so it cannot supply the wavelength-dependent compensation needed to cancel chromatic
    focal shift [s:014][s:017]. The required compensation term Δφ(R,λ) varies with wavelength, demanding
    a fundamentally different dispersion mechanism beyond rotation.
  span: s:014
operator_interface:
  requires:
  - A target phase profile that can be algebraically split into a wavelength-independent part and a wavelength-dependent
    residual
  - A physical element whose phase-vs-wavelength dispersion can be engineered to match the residual's
    functional form (e.g., linear in 1/λ)
  - Sufficient dynamic range in the compensating element's phase slope to cover the full bandwidth
  produces:
  - A composite phase profile that maintains a fixed focal-plane condition across a continuous wavelength
    band
  - Wavelength-independent spatial focusing verified by invariant focal length over the operating band
  conflicts_with:
  - Required compensation exceeds the maximum phase slope achievable by the engineered resonant structure
  - Operating bandwidth is so wide that more resonances are needed than the unit element can provide
operator_card:
  operator_class: residual_or_identity_reparameterization
  abstract_form: 'Decompose a target function into a wavelength-independent base component and a wavelength-dependent
    residual, then supply the residual via a second physical mechanism whose engineered dispersion is
    tuned to cancel the residual''s variation, so the composite response remains invariant across the
    parameter range.

    '
  before_state: 'A single physical mechanism must produce a target response that varies with a continuous
    parameter (wavelength), but the mechanism''s own dispersion causes the response to drift, producing
    a parameter-dependent error (chromatic aberration).

    '
  obstacle: 'The resonant building blocks have an abrupt, strongly nonlinear phase-vs-wavelength response
    that cannot naturally track the smooth, wavelength-dependent profile required for broadband operation;
    a single resonance gives a sharp jump, not a smooth compensating slope.

    '
  transformation: 'Algebraically split the ideal target phase into φ_base (wavelength-independent, supplied
    by a geometric/rotational degree of freedom) and Δφ(R, λ) (wavelength-dependent residual). Engineer
    a second physical subsystem (coupled resonances in a composite element) whose phase dispersion is
    designed to match Δφ(R, λ) plus an optional global shift α/λ + β, so the total phase equals the ideal
    target at every wavelength.

    '
  invariant_exploited: 'The ideal focusing phase has a known linear dependence on 1/λ; the geometric-phase
    component is provably wavelength-independent (depends only on element orientation, not λ); therefore
    the residual Δφ(R, λ) = φ(R, λ) − φ(R, λ_max) retains a predictable 1/λ-linear form that a suitably
    tuned resonant dispersion can cancel.

    '
  cost_paid: 'Larger required compensation demands more closely spaced resonances or additional resonator
    elements (up to three per unit cell), reducing fabrication simplicity and lowering polarization-conversion
    efficiency near band edges; focusing efficiency is modest (8–12%) and drops at bandwidth boundaries.

    '
  preconditions:
  - The target phase profile must be algebraically separable into a wavelength-independent part and a
    wavelength-dependent residual with a known functional form in 1/λ
  - The compensating physical element must be designable to produce a smooth, tunable phase slope over
    the required bandwidth
  - The bandwidth must be within the range where the engineered resonance spacing can supply sufficient
    compensation (up to ~150° with two resonances, more with three)
  failure_modes:
  - Required compensation exceeds the maximum phase slope the unit element can deliver, causing residual
    chromatic focal shift at band edges
  - Polarization-conversion efficiency of the resonant elements drops sharply near the wavelength boundaries,
    reducing focusing efficiency
  - If the target phase residual is not well-approximated by the available dispersion profile (e.g., highly
    nonlinear in 1/λ), the cancellation is incomplete and focal-plane drift persists
sources:
- id: PMC-5543157
  title: Broadband achromatic optical metasurface devices
  url: https://doi.org/10.1038/s41467-017-00166-7
solves:
- P-broadband-achromatic-optical-metasurface-devices
uses:
- geometric-phase-decoupling
- engineered-dispersion-compensation
breaks_obstacle:
- resonant-dispersion-chromatic-aberration
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: cc17687ac335
  domain_engineer:
    role: eng-05
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 62.49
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
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Metasurfaces use resonant nanostructures whose phase response changes abruptly with wavelength, so a lens designed for one wavelength focuses other wavelengths at different distances and produces chromatic aberration [s:002][s:006].
- **What Changed:** The authors split the required metalens phase into a wavelength-independent geometric-phase part and a wavelength-dependent compensation part supplied by integrated-resonant gold nanorod elements [s:009][s:013].
- **What Moved:** The demonstrated reflection metalens kept the same focal plane over a continuous band from 1200 to 1680 nm, about ~33.3% of the central wavelength [s:002][s:021].
- **One-Sentence Insight:** Achromatic metasurface focusing becomes possible when the resonant element’s phase slope is engineered to cancel the wavelength-dependent part of the ideal lens phase [s:009][s:014].
- **The Trick:** Use rotation angle for the desired lens phase and use coupled-resonance dispersion for the opposite phase correction [s:009][s:013].
- **Counterfactual:** Without the integrated-resonant compensation, the metalens would behave like a chromatic metasurface whose focal length changes with incident wavelength [s:021].

## 1. What Was the Problem?
The problem was not simply making a flat lens; it was making a flat lens whose focal length does not move when the incident wavelength changes across a broad continuous band [s:007][s:008]. In conventional refractive optics, chromatic dispersion makes longer wavelengths focus differently, and correcting that usually requires combining multiple materials, which adds weight, complexity, and cost [s:004]. Metasurfaces offer compact phase, amplitude, and polarization control, but their resonant building blocks introduce strong phase dispersion [s:005]. For a metalens, the ideal phase profile depends on wavelength through the focusing term, so different wavelengths acquire different effective focal lengths unless the metasurface supplies an additional wavelength-dependent phase [s:008][s:009]. The authors targeted circularly polarized reflection over 1200 to 1680 nm and demonstrated both a broadband achromatic metalens and a broadband achromatic gradient metasurface [s:002][s:024].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior metasurface lenses could correct color only at discrete wavelengths, while earlier broadband claims were limited to much narrower ranges such as a 60-nm bandwidth in the visible [s:006]. The real bottleneck was the abrupt phase change from resonant unit elements, which does not naturally provide the smooth phase variation needed to compensate wavelength-dependent focusing over a continuous band [s:006][s:013]. A single plasmonic resonance gives a sharp phase jump, which is useful for phase control but bad for broadband dispersion compensation [s:013]. The authors therefore needed a unit element whose phase response between resonances was smooth and nearly linear in 1/λ, because the required compensation term Δφ′(R, λ) also has a linear relation with 1/λ [s:009][s:013]. This ruled out simply rotating resonant antennas and instead required engineering the resonance spacing itself [s:014][s:017].

## 3. What Solution Worked
The working solution was an integrated-resonant unit element made from gold metallic nanorods in a metal-dielectric-metal stack, where cavity-like resonance improves operation and coupled resonances create a smooth phase slope [s:012][s:013]. Each unit element had 550 nm periods along x and y axes, gold nanorods with fixed 30 nm thickness, and a 60 nm SiO₂ dielectric spacer [s:012]. The metalens phase was divided into a basic profile φ(R, λmax), supplied by geometric phase from element rotation, and a compensation term Δφ(R, λ), supplied by the engineered resonant dispersion [s:009]. An additional phase shift φshift(λ) = α/λ + β was allowed because it does not affect focusing, and it helped match the required linear-in-1/λ compensation [s:010][s:011]. The fabricated metalens had NA = 0.268, diameter 55.55 μm, and designed focal length 100 μm [s:019].

## 4. How & Why It Worked (Step-by-Phase, Zero Noise)
1. The ideal metalens phase requires a fixed focal length across wavelengths, so the phase profile is rewritten into a wavelength-independent part and a wavelength-dependent difference [s:008][s:009].
2. The wavelength-independent part is assigned to geometric phase, which depends only on the orientation of circularly polarized scattering elements and not on wavelength [s:009].
3. The wavelength-dependent part is assigned to an engineered phase compensation that varies nearly linearly with 1/λ, matching the form needed for broadband focusing [s:009][s:014].
4. A single nanorod supports multiple plasmonic resonances, but the region between resonances gives a smoother phase trend than an abrupt resonance jump [s:013].
5. Small compensation uses a single nanorod with large aspect ratio, where the fundamental dipole mode and a higher-order mode are placed far apart [s:015].
6. Larger compensation reduces the wavelength distance between resonances, including two dipole modes, giving about 120° compensation in the shown case [s:016].
7. Compensation beyond about 150° requires a third resonance, so two perpendicularly aligned nanorods with different lengths and widths are used [s:017].
8. The fabricated metalens showed unchanged focal length across wavelength for different NA values, while chromatic metalenses showed wavelength-dependent focal length [s:021].

## 5. Concrete Walkthrough / Core Equation
Take a tiny toy metalens with three wavelengths and two radii, where the ideal phase is φ(R, λ) = −2π f(R)/λ [d:toy_check]. The basic part is φ(R, λmax), supplied by rotation, and the compensation part is Δφ(R, λ) = φ(R, λ) − φ(R, λmax) [s:009]. The paper’s allowed extra shift has the form φshift(λ) = α/λ + β, so the total designed phase can be written as φbasic(R) + Δφ(R, λ) + α/λ + β [s:010][s:011]. The exact identity to check is that adding α/λ + β does not change the focal-plane condition, because it is the same at every radius for a fixed wavelength [s:010]. The Python block below uses fixed arrays and verifies the algebraic cancellation of the basic phase plus compensation term [d:toy_check].

```python
# [d:toy_check]
import numpy as np

lam = np.array([1200.0, 1500.0, 1680.0])
lam_max = 1680.0
R = np.array([0.0, 20.0, 40.0])
f = 100.0
alpha = 1.0e-13
beta = 0.2

phi_target = -2.0 * np.pi * f / lam[:, None]
phi_basic = -2.0 * np.pi * f / lam_max
phi_comp = phi_target - phi_basic
phi_shift = alpha / lam[:, None] + beta

phi_total = phi_basic + phi_comp + phi_shift
phi_ideal_plus_shift = phi_target + phi_shift

assert np.allclose(phi_total, phi_ideal_plus_shift)
assert np.allclose(phi_total - phi_shift, phi_target)
```

## 6. Verification & Where It Breaks
The authors verified the metalens with fabricated samples, SEM imaging, IR objective scanning, and comparisons against chromatic metalenses [s:018][s:019][s:021]. The measured focal spots were highly symmetric, and the measured focal length stayed unchanged with incident wavelength for achromatic metalenses with different NA values [s:019][s:021]. Measured FWHM values were in the range of 1.5λ~2λ, described as nearly diffraction-limited [s:022]. Maximum focusing efficiencies were 8.4, 12.44, and 8.56% for NA = 0.217, 0.268, and 0.324, respectively [s:022]. Efficiency dropped near wavelength boundaries because the unit elements had lower polarization conversion efficiency at λmin and λmax [s:022]. The design also breaks down conceptually when required compensation exceeds what the integrated-resonant slope can supply, motivating more resonances or resonators [s:017][s:026].
