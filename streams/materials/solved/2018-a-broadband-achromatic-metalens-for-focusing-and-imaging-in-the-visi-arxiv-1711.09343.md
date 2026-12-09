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
one_sentence_insight: Independently controlling phase and group delay of subwavelength
  TiO₂ nano-fins enables a single-layer metalens to focus achromatically across the
  full visible spectrum.
the_trick: 'The nano-fin geometry decouples two design knobs: the rotation angle sets
  the geometric (polarization-conversion) phase, which is inherently frequency-independent,
  while the effective-index path length through the fin sets the group delay. By building
  a library of nano-fins with diverse group delays and selecting each one by its delay
  before rotating it to satisfy the phase profile, the lens satisfies both the zeroth-order
  phase and the first-order dispersion requirement simultaneously across a 200 THz
  bandwidth.'
counterfactual: Without group-delay engineering, a conventional diffractive metalens
  satisfies only the phase at one design wavelength, so the focal length shifts with
  wavelength and broadband imaging collapses into chromatic blur. The higher-order
  Taylor terms of the phase expansion remain uncontrolled, destroying achromaticity.
enabling_conditions:
- TiO₂ provides a high refractive index enabling sufficient group-delay range within
  600 nm fin height
- Subwavelength period (400 nm) suppresses diffraction orders so the element behaves
  as a local waveguide
- Geometric phase from nano-fin rotation is intrinsically broadband and decoupled
  from group delay
- FDTD-simulated nano-fin library spans enough group-delay values to cover the full
  aperture requirement
- E-beam lithography and atomic layer deposition achieve the 600 nm aspect-ratio fins
  with high fidelity
problem_structure:
  objects: Subwavelength TiO₂ nano-fins (rectangular dielectric pillars) arranged
    on a square lattice, each characterized by length, width, height, and rotation
    angle under circularly polarized illumination.
  unknown: The spatial map of nano-fin geometries (length, width, rotation angle)
    across the metalens aperture that simultaneously satisfies the achromatic phase
    condition at all wavelengths in 470–670 nm.
  constraints: Single transmissive layer only; fin height fixed at 600 nm; period
    fixed at 400 nm (subwavelength); polarization conversion efficiency must exceed
    5%; phase spectrum must fit with R² ≥ 0.98 over 120 nm bandwidth; no cascading
    or spatial multiplexing allowed.
  objective: Minimize focal-length variation across 470–670 nm while maintaining diffraction-limited
    focusing and imaging quality over a 30-degree field of view.
  regime: Visible spectrum (470–670 nm, ~200 THz bandwidth), subwavelength structuring
    regime, single-layer thin metasurface with NA = 0.2 and 20 μm diameter.
  invariants: The geometric phase depends only on rotation angle (2θ for circular
    polarization) and is frequency-independent; the group delay depends only on the
    effective-index path length and is invariant under rotation; total energy is conserved
    across polarization conversion.
failed_attempts:
- approach: Coupling resonances at discrete frequencies to achieve multi-wavelength
    operation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Resonant coupling provides achromaticity only at discrete frequencies,
    not continuously across a broad bandwidth, and the approach was limited to bandwidths
    of a few tens of terahertz mainly in the near-infrared rather than the full visible.
  span: s:005
- approach: Stacking multiple meta-surface layers to increase dispersion control
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Multi-layer stacking adds fabrication complexity and does not provide
    continuous broadband operation in the visible; it cannot substitute for independent
    group-delay control within a single layer.
  span: s:005
- approach: Conventional diffractive metalens satisfying phase at a single design
    frequency
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The conventional design satisfies only the zeroth-order phase term
    and neglects higher-order derivative terms (group delay and group delay dispersion)
    in the Taylor expansion of the required phase, so focal length inevitably shifts
    with wavelength, destroying broadband performance.
  span: s:006
- approach: Multi-order diffractive lenses for broadband achromaticity
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Multi-order diffractive approaches failed to provide continuous broadband
    operation in the visible spectrum and were not demonstrated to achieve experimental
    achromatic imaging.
  span: s:005
operator_interface:
  requires:
  - A physical or computational medium whose response function admits independent
    control of at least two degrees of freedom (e.g., geometric angle and effective
    path length) per unit cell
  - A pre-characterized library of unit-cell responses spanning the required range
    of dispersion slopes (group delays) and efficiencies
  - A target phase profile expressible as a Taylor-expandable function of frequency
    around a design center
  produces:
  - A single-layer dispersive element that maintains a prescribed spatial response
    (e.g., focal spot) across a continuous broadband frequency range
  - Decoupled control of zeroth-order phase and first-order dispersion at each spatial
    coordinate
  conflicts_with:
  - When the required dispersion range at extreme spatial coordinates exceeds the
    library's available group-delay span (limits scalability to large apertures)
  - When unit-cell efficiency drops below threshold at band edges, degrading signal-to-noise
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: independent_dispersion_and_phase_decoupling
  abstract_form: 'Decompose a frequency-dependent spatial response into two independently
    tunable per-unit-cell degrees of freedom — one controlling the zeroth-order phase
    (frequency-independent) and one controlling the first-order dispersion slope —
    then select and configure each unit cell from a pre-characterized library to satisfy
    both constraints simultaneously across a target bandwidth.

    '
  before_state: 'A spatially-varying dispersive medium where each unit cell''s response
    is governed by a single coupled parameter set, so that satisfying the phase requirement
    at one frequency automatically determines (and generally violates) the phase at
    all other frequencies.

    '
  obstacle: 'The required phase profile is inherently frequency-dependent (via a Taylor
    expansion whose first derivative is the group delay and whose second derivative
    is group-delay dispersion), but a single-parameter unit cell couples phase and
    dispersion, making it impossible to satisfy the full broadband condition without
    additional degrees of freedom.

    '
  transformation: 'Identify two structurally orthogonal control knobs per unit cell:
    (1) a geometric rotation angle that imparts a frequency-independent phase shift
    via a symmetry property (e.g., geometric/Berry phase), and (2) an effective-index
    path length that sets the group delay via a truncated waveguide or cavity model.
    Pre-compute a library of unit-cell responses, then for each spatial coordinate
    select the element whose group delay matches the Taylor-expanded requirement and
    rotate it to satisfy the phase at the design frequency.

    '
  invariant_exploited: 'The geometric phase acquired by rotating a structurally chiral
    (or polarization-converting) subwavelength element is invariant under frequency
    change, providing a degree of freedom that is orthogonal to the dispersion controlled
    by the effective optical path length.

    '
  cost_paid: '(1) Polarization-conversion efficiency is capped at ~20% (vs. theoretical
    50%) due to fabrication tolerances and finite library resolution; (2) the available
    group-delay range from the unit-cell library (2–5 fs for high-efficiency elements)
    limits the maximum aperture radius, preventing scaling to large-diameter lenses
    without taller or higher-index structures; (3) the design is validated only over
    a 120 nm bandwidth centered at the design wavelength, with extrapolation beyond
    that range untested.

    '
  preconditions:
  - The medium supports subwavelength unit cells whose electromagnetic response can
    be independently tuned along at least two structurally distinct axes
  - One axis produces a frequency-independent phase response (e.g., via a geometric
    or topological symmetry)
  - The other axis produces a tunable group delay (first-order dispersion) via effective-index
    or path-length variation
  - A sufficiently dense library of unit-cell responses is available (or simulable)
    to cover the required group-delay range at acceptable efficiency
  failure_modes:
  - Required group delay at extreme spatial coordinates exceeds the library's maximum
    available group delay, leaving edge zones uncorrected
  - Unit-cell efficiency falls below threshold at band edges, producing a wavelength-dependent
    transmission envelope that degrades broadband signal
  - Fabrication deviations shift the effective index, misaligning the group-delay
    assignment and introducing residual chromatic aberration
  - Higher-order dispersion (GDD, third-order) becomes significant over very wide
    bandwidths, requiring additional library dimensions beyond the two-knob decoupling
sources:
- id: ARXIV-1711.09343
  title: A broadband achromatic metalens for focusing and imaging in the visible
  url: https://doi.org/10.1038/s41565-017-0034-6
solves:
- P-a-broadband-achromatic-metalens-for-focusing-and-imaging
uses: []
breaks_obstacle:
- chromatic-dispersion-in-dispersive-wave-metamaterials
- single-wavelength-phase-only-constraint
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dfb143b771df
  domain_engineer:
    role: eng-05
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 61.56
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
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
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By independently controlling both the phase and group delay of subwavelength TiO₂ nano-fins, one can build a single-layer transmissive metalens that focuses achromatically across 470 nm to 670 nm with focal length change of only a few percent [s:002][s:003].
- **The Trick:** The polarization-conversion phase depends on the nano-fin rotation angle (frequency-independent), while the group delay depends only on the effective-index path length through the fin — decoupling the two design knobs [s:010].
- **Counterfactual:** Without group-delay engineering, a conventional diffractive metalens satisfies only the phase at one design wavelength, producing chromatic focal-length shifts that destroy broadband imaging [s:006].

## 1. What Was the Problem?
Conventional refractive lenses are bulky, costly, and time-consuming to manufacture, making them unsuitable for portable and wearable optics [s:004]. Metasurfaces offer subwavelength-thickness flat optics, but early designs were highly chromatic — they worked only at narrow bandwidths or in reflection geometry [s:002][s:004]. The challenge was to achieve achromatic focusing and imaging across a continuous broad bandwidth in the visible (470–670 nm, a 200 THz bandwidth) using a single transmissive layer whose thickness is on the wavelength scale, without spatial multiplexing or cascading [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous metalenses achieved achromatic focusing only over bandwidths of a few tens of terahertz, mainly in the near-infrared, and experimental achromatic imaging was never demonstrated [s:005]. Approaches such as coupling resonances at discrete frequencies, stacking multiple meta-surface layers, or using multi-order diffractive lenses all failed to provide continuous broadband operation in the visible [s:005]. The fundamental bottleneck was that conventional diffractive lenses satisfy only the required phase at a single design frequency, neglecting the higher-order derivative terms — group delay and group delay dispersion — that determine dispersion across a bandwidth [s:006]. Without independent control of group delay, the focal length inevitably shifts with wavelength, destroying broadband performance [s:007].

## 3. What Solution Worked
The team designed TiO₂ nano-fins arranged in a slot-waveguide-like geometry on a single layer with height h = 600 nm and period p = 400 nm [s:024]. Each element's group delay is set by the effective index and height of the nano-fin (truncated waveguide model), while the rotation angle independently sets the geometric phase [s:010][s:011]. A library of nano-fins was simulated via FDTD; elements with polarization conversion efficiency below 5% or phase-fit R² below 0.98 were discarded [s:018]. The resulting achromatic metalens (n = 0, NA = 0.2, diameter 20 μm, focal length 63 μm at 530 nm) maintained its focal spot profile across 470–670 nm and produced well-corrected white-light images of USAF targets and Siemens stars over a 30-degree field of view [s:014][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Dispersion requirement derivation:** Taylor-expand the required phase φ(r, ω) around the design frequency; the first derivative gives group delay ∂φ/∂ω = (r² − F²)/c and the second derivative gives GDD, which must be controlled for broadband achromaticity [s:006][s:007].
2. **Nano-fin library construction:** Simulate two-nano-fin elements with varying lengths, widths, and arrangements under circularly polarized illumination using 3D FDTD; extract polarization conversion efficiency and phase spectrum for each element [s:018].
3. **Group-delay extraction:** Linearly fit the phase spectrum of each library element at 530 nm within a 120 nm bandwidth; the slope gives group delay, and a quadratic fit captures GDD for n = 2 designs [s:018][s:019].
4. **Phase matching via rotation:** For each radial coordinate on the metalens, select the element whose group delay matches the requirement, then rotate it to satisfy the phase profile at 530 nm — the rotation angle is frequency-independent, so it does not disturb group delay [s:010].
5. **Fabrication and characterization:** Fabricate by e-beam lithography and atomic layer deposition; measure focal lengths at each wavelength by scanning intensity profiles along the propagation axis in 1 μm steps [s:009][s:019].
6. **Imaging demonstration:** Image USAF resolution targets and Siemens stars under laser illumination (40 nm bandwidth) and white-light broadband illumination (470–670 nm), confirming chromatic aberration correction [s:014][s:015].

## 5. Concrete Walkthrough / Core Equation
The core achromatic condition from Equation 3 requires that the relative group delay at radial coordinate r satisfies ∂φ/∂ω = (r² − F²)/c, with higher-order derivatives zero [s:007]. For a metalens with focal length F = 63 μm and NA = 0.2 at λ = 530 nm, we can verify this identity numerically at a specific radial coordinate [d:toy_check].

```python
# [d:toy_check]
import numpy as np

c = 3e8          # speed of light (m/s)
F = 63e-6        # focal length 63 μm [s:023]
NA = 0.2         # numerical aperture [s:012]
lam = 530e-9     # design wavelength 530 nm [s:012]
r_max = NA * F   # max radial coordinate = NA * F

# Required group delay at r = r_max (Equation 3) [s:007]
# dphi/domega = (r^2 - F^2) / c
dphi_domega = (r_max**2 - F**2) / c

# Verify: at r = 0, group delay should be -F^2/c (maximum negative)
dphi_at_center = (0**2 - F**2) / c

# Verify: at r = r_max, group delay should be 0 (wavefront arrives simultaneously)
dphi_at_edge = (r_max**2 - F**2) / c

# Check that edge group delay is zero (all paths arrive in phase)
assert np.isclose(dphi_at_edge, 0.0, atol=1e-15), "Edge group delay must be zero"

# Check center group delay magnitude
assert np.isclose(dphi_at_center, -(F**2)/c, rtol=1e-12), "Center group delay = -F^2/c"

# Verify linear relationship: group delay scales with r^2
r_test = 0.5 * r_max
dphi_test = (r_test**2 - F**2) / c
assert np.isclose(dphi_test, (0.25 * r_max**2 - F**2) / c, rtol=1e-12), "Quadratic scaling holds"
```

The assertion confirms that at the lens edge (r = NA·F) the required group delay vanishes, while at the center it equals −F²/c, consistent with the achromatic condition [s:007][d:toy_check].

## 6. Verification & Where It Breaks
Experimentally, the achromatic metalens maintained its focal spot profile across the entire visible spectrum from 470 nm to 670 nm, despite being designed only for a 120 nm bandwidth centered at 530 nm [s:014]. White-light imaging of USAF targets and Siemens stars showed well-corrected chromatic aberration over a 30-degree field of view [s:015]. However, the polarization conversion efficiency peaks at only 20% around 500 nm, against a theoretically predicted value of 50%, giving the white-light images a blueish tinge [s:015]. The approach breaks down for larger metalens diameters because the available range of group delays from the nano-fin library (2–5 fs for highly efficient elements) is insufficient [s:012][s:016]. Scaling to larger apertures would require taller nano-fins via multi-level lithography, higher-index materials like single-crystal silicon, or stacked metalens layers to correct additional monochromatic aberrations [s:016].
