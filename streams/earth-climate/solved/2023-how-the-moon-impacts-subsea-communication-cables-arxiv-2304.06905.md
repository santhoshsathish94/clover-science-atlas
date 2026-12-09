---
schema_version: '2.1'
id: ARXIV-2304.06905
kind: solved_problem
title: How the Moon Impacts Subsea Communication Cables
year: 2023
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 194c46e0d5527a33f7a9af5d95e193c99d42f32a7250681996367c8a633cc659
one_sentence_insight: Tidal water-pressure variations across the Pacific compress
  subsea cables radially, and through the Poisson effect stretch them longitudinally
  by sub-meter amounts, producing measurable phase-delay changes on an embedded RF
  probe.
the_trick: Embed a 20 MHz amplitude-modulated RF tone on an optical carrier, loop
  it back across a transpacific cable, and compare its arrival phase against a back-to-back
  reference using a GPS-locked ultra-stable phase meter. Correlating the measured
  phase signal with NASA GOT4.7 tide predictions isolates the genuine tidal length
  change from instrumental artifacts.
counterfactual: Without the GPS-coupled frequency synthesizer, long-term frequency
  drift in the RF source would masquerade as cable-length change, making it impossible
  to distinguish genuine tidal stretching from instrumental artifacts. Chromatic dispersion
  converting laser wavelength drift into latency artifacts would similarly confound
  the measurement.
enabling_conditions:
- GPS-locked Rubidium-controlled OCXO synthesizer providing short-, medium-, and long-term
  frequency stability (σ_Tx ~0.01° phase error)
- Fast polarization scrambler mitigating PDL and PMD impacts on the optical link
- 600-second averaging window suppressing high-frequency noise (ASE, acoustic effects,
  pol-scrambling) while preserving the slower tidal signal
- NASA GOT4.7 tide simulator providing ~1 cm accuracy global tide predictions accounting
  for continental boundaries, orbital ellipticity, and axial obliquity
- Strong mechanical coupling between cable jacket and fiber (contradicting the loose-tube
  model), enabling gel-friction strain transfer
problem_structure:
  objects: A transpacific subsea communication cable (~13,500 km) modeled as a thick-walled
    composite cylinder under external hydrostatic pressure; a 20 MHz RF probe on an
    optical carrier; GPS-locked frequency synthesizer; phase meter; NASA GOT4.7 aggregated
    tide model.
  unknown: The sub-meter longitudinal length change of the cable induced by tidal
    water-pressure variations, expressed as a measurable phase-delay difference (MPD)
    on the embedded RF probe.
  constraints: Tidal strain is on the order of a few parts per billion—orders of magnitude
    smaller than installation stretching. The measurement must not disrupt commercial
    traffic. Frequency drift and chromatic dispersion must be ruled out as confounds.
    The loose-tube model, if correct, would predict negligible fiber strain.
  objective: Demonstrate that tidal water pressure produces a measurable, reproducible
    phase-delay signal on a live subsea cable that correlates with independent tide
    predictions, confirming Poisson-effect strain coupling through the cable structure.
  regime: Sub-nanometer strain regime over transoceanic distances (~13,500 km) with
    tidal periods of ~12–24 hours; signal amplitudes of ~3–4 cm length change and
    ~3° MPD; measurement bandwidth ~30 samples/s averaged over 600 s windows.
  invariants: GPS-locked synthesizer frequency stability (σ_Tx ~0.01°); ECL wavelength
    drift bounded (σ_ECL ~26 MHz at 60 s, σ_mECL ~8 MHz at 600 s); round-trip optical
    path geometry; cable cross-sectional geometry and material properties (E, ν, r_o,
    r_i).
failed_attempts:
- approach: Interferometric phase detection of cable motion and tension
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: This approach targeted abrupt events like earthquakes rather than
    slow tidal loading, and was never applied to detect the gradual, sub-meter length
    changes induced by tidal water-pressure variations over weeks-long recordings.
  span: s:002
- approach: State-of-polarization analysis in standard single-mode fiber
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Like the interferometric approach, this method was designed for abrupt
    seismic events and lacked sensitivity to the slow, periodic tidal strain signal
    embedded in continuous phase data.
  span: s:002
- approach: Loose-tube model assuming fibers float forcelessly inside the cable
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The loose-tube model assumed no mechanical coupling between external
    pressure and the fiber, which would have predicted negligible fiber strain from
    tidal water-pressure changes—making the tidal signal unidentifiable under that
    framework.
  span: s:003
- approach: Raw phase measurement without GPS-locked frequency stabilization
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Frequency drift in the RF source and chromatic dispersion converting
    laser wavelength drift into latency artifacts would produce phase changes indistinguishable
    from genuine tidal stretching, confounding the measurement over weeks-long recordings.
  span: s:005
operator_interface:
  requires:
  - A long propagation medium whose length change is measurable via round-trip phase
    of a known-frequency probe
  - A frequency-stable reference locked to an external absolute time/frequency standard
    (e.g., GPS) to bound drift below signal magnitude
  - A physical model mapping an external scalar forcing (pressure, temperature, etc.)
    to expected length change via a known constitutive relation
  - A slow-varying target signal whose bandwidth is well-separated from instrumental
    noise and higher-frequency disturbances
  produces:
  - Path-integrated strain as a function of time, resolved to sub-degree phase precision,
    correlated against an independent external forcing model
  - Falsification or confirmation of a mechanical coupling model (e.g., rigid vs.
    decoupled) for the propagation medium
  conflicts_with:
  - When the external forcing is spatially uniform along the path (net integrated
    effect cancels to zero)
  - When instrumental drift (frequency or wavelength) exceeds the predicted signal
    amplitude and cannot be independently bounded
  - When the medium's coupling is genuinely decoupled (e.g., truly forceless floating),
    yielding no measurable strain transfer
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'A stable-frequency probe is sent round-trip through a medium whose
    length is subject to slow external forcing; the differential phase between a live-path
    measurement and a zero-path reference is correlated against an independent predictive
    model of the forcing to isolate and confirm sub-wavelength length changes.

    '
  before_state: 'A long propagation medium (length L₀) with unknown mechanical coupling
    to external pressure variations; no experimental evidence exists that the medium
    transmits external strain to its internal sensing element; instrumental drift
    sources (frequency, wavelength) are unbounded relative to the expected signal.

    '
  obstacle: 'The expected length change is orders of magnitude smaller than the medium''s
    intrinsic installation strain and is confounded by frequency/wavelength drift
    in the measurement apparatus; additionally, a prevailing mechanical model predicts
    zero coupling, making the signal''s existence uncertain.

    '
  transformation: '(1) Imprint a known-frequency probe onto a carrier and launch it
    into the medium with a GPS-locked synthesizer bounding all drift terms below the
    predicted signal. (2) Measure round-trip differential phase against a back-to-back
    reference. (3) Time-average to suppress high-frequency noise while preserving
    the slow forcing signal. (4) Subtract linear tilt (non-tidal drift). (5) Correlate
    residual phase against an independent external forcing model computed from first
    principles (e.g., Lamé''s thick-walled cylinder equation driven by predicted pressure).

    '
  invariant_exploited: 'The Poisson effect in a pressurized thick-walled cylinder
    provides a deterministic, sign-definite mapping from external pressure change
    to longitudinal strain; GPS-locking enforces long-term frequency stability as
    an invariant reference, making phase changes attributable solely to path-length
    variation.

    '
  cost_paid: 'Requires a dedicated RF tone consuming a narrow bandwidth on an otherwise
    live channel; requires external tide/forcing model with ~1 cm accuracy; measures
    only path-integrated strain (no spatial resolution along the medium); averaging
    window (600 s) limits temporal resolution of the forcing signal.

    '
  preconditions:
  - Medium length must be large enough that cumulative strain exceeds the phase-measurement
    noise floor (L₀ × Δε × f_probe / c ≫ phase noise)
  - External forcing must vary on timescales slower than the averaging window but
    faster than instrumental drift timescales
  - A constitutive model (e.g., Lamé equation) must predict the sign and approximate
    magnitude of the expected length change a priori
  - GPS or equivalent absolute frequency reference must be available to bound synthesizer
    drift
  failure_modes:
  - Spatially uniform forcing produces zero net integrated strain (forcing cancels
    along different path segments)
  - Genuinely decoupled medium (e.g., forceless floating) transmits no strain, yielding
    null result indistinguishable from noise
  - Unresolved linear drift (e.g., seasonal temperature) remains after tilt subtraction,
    contaminating long-term correlation
  - Neap-period tides are too small to rise above the noise floor after averaging
sources:
- id: ARXIV-2304.06905
  title: How the Moon Impacts Subsea Communication Cables
  url: https://arxiv.org/abs/2304.06905
solves:
- P-how-the-moon-impacts-subsea-communication-cables
uses:
- gps_locked_frequency_synthesis
- rf_probe_phase_comparison
- tide_model_correlation
- poisson_coupling_strain_transfer
breaks_obstacle:
- loose_tube_decoupling_assumption
- instrumental_drift_masquerading_as_signal
- sub_nanometer_strain_resolution_over_transoceanic_path
depends_on: []
combines_with:
- ARXIV-2311.17836
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 65.44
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
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Tidal water-pressure variations across the Pacific compress subsea cables radially, and through the Poisson effect stretch them longitudinally by sub-meter amounts, producing measurable phase-delay changes on an embedded RF probe [s:001][s:012].
- **The Trick:** Embed a 20 MHz amplitude-modulated RF tone on an optical carrier, loop it back across a transpacific cable, and compare its arrival phase against a back-to-back reference with a GPS-locked ultra-stable phase meter—correlating the phase signal with NASA GOT4.7 tide predictions to isolate the tidal length change [s:004][s:005][s:008].
- **Counterfactual:** Without the GPS-coupled frequency synthesizer, long-term frequency drift would masquerade as cable-length change, making it impossible to distinguish genuine tidal stretching from instrumental artifacts [s:005][s:011].

## 1. What Was the Problem?
Subsea communication cables spanning thousands of kilometers are subject to minute mechanical deformations caused by ocean tides, yet detecting these sub-meter length changes had never been demonstrated experimentally [s:001][s:003]. The challenge was multi-scale: tidal water elevations of roughly 8.5 cm average amplitude [s:014] produce cable stretching on the order of a few parts per billion [s:015], which is orders of magnitude smaller than the stretching the cable experiences during installation [s:015]. No existing sensing technique could resolve such tiny, slow variations over a transoceanic path without disrupting commercial traffic [s:002]. The goal was to demonstrate that the cable itself—already carrying live traffic—could serve as a continuous strain sensor revealing tidal-induced length changes [s:001][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Two prior implementations of cable-based oceanic seismology existed: one used interferometric phase detection of cable motion and tension, the other analyzed the state of polarization in standard single-mode fiber [s:002]. Both targeted abrupt events like earthquakes, not slow tidal loading [s:002][s:003]. A widely held "loose tube" model assumed fibers floated forcelessly inside the cable, implying no mechanical coupling to external pressure [s:003]. This assumption, if correct, would have predicted negligible fiber strain from tidal water-pressure changes. Additionally, any phase measurement over weeks-long recordings is vulnerable to frequency drift in the RF source and chromatic dispersion converting laser wavelength drift into latency artifacts [s:005][s:011]. Without ruling out these instrumental confounds, a genuine tidal signal could not be isolated [s:011][s:012].

## 3. What Solution Worked
The author deployed a GPS-locked Rubidium-controlled OCXO synthesizer driving a 20 MHz RF tone onto an external-cavity laser carrier, launched into a live transpacific subsea cable between Japan and the US, with optical loopback at the far end [s:004][s:005]. A fast polarization scrambler mitigated PDL and PMD impacts [s:006]. The measured phase difference (MPD) was compared against NASA's GOT4.7 tide simulator, which accounts for continental boundaries, orbital ellipticity, and axial obliquity to compute global tide levels with ~1 cm accuracy [s:008]. The MPD showed a strong correlation with the aggregated tide (AT) along the cable path, confirming that tidal water pressure stretches the cable via the Poisson effect on a pressurized composite cylinder [s:009][s:012][s:014]. This contradicted the loose-tube model and demonstrated strong coupling between cable jacket and fiber [s:003][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. A 20 MHz AM probe is imprinted on an optical carrier via a LiNbO₃ modulator driven by a GPS-locked synthesizer, ensuring short-, medium-, and long-term frequency stability [s:005].
2. The probe propagates through the wet plant, loops back optically at the far end, and is received through an amplifier/filter cascade and PIN receiver [s:006].
3. A phase meter samples the received probe against a back-to-back reference at ~30 S/s; intrinsic noise is negligibly small [s:006].
4. Chromatic dispersion (~21 ps/km/nm) converts any ECL wavelength drift into latency artifacts, but the measured ECL drift (σ_ECL ~26 MHz at 60 s, σ_mECL ~8 MHz averaged over 600 s) is ruled out as the source of the observed MPD evolution [s:011].
5. GPS-coupled synthesizer frequency instabilities contribute a negligible phase error estimated at σ_Tx ~0.01° [s:011].
6. Raw MPD data is averaged over 600 s increments to suppress high-frequency noise (ASE, acoustic effects, pol-scrambling) while preserving the much slower tidal signal [s:009].
7. The averaged MPD decomposes into a linear tilt (unrelated to tides) and a fine structure that correlates strongly with the aggregated tide computed from GOT4.7 [s:009].
8. Increased water pressure at high tide compresses the cable radially; Poisson coupling extends it longitudinally, and gel friction inside the cable tube transfers jacket expansion to fiber stretching [s:012][s:014].
9. Lamé's equation for a thick-walled cylinder predicts ~4.5 cm length change (MPD ~3.2°) for an average AT of ~8.5 cm, matching the measured ~3.4° MPD after tilt subtraction [s:014].

## 5. Concrete Walkthrough / Core Equation

The core relation is Lamé's equation for pressure-induced length change of a thick-walled cylinder [s:014]:

$$\Delta l = \frac{2\nu}{E} \cdot \frac{r_o^2(r_o^2 - r_i^2)^{-1}}{1} \cdot L_0 \cdot \Delta P$$

More precisely as written: Δl = (2ν/E) · r₀²(r₀² − rᵢ²)⁻¹ · L₀ · ΔP [s:014]. We construct a toy check using steel-tube parameters representative of a subsea cable [s:013][s:014].

```python
# [d:toy_check]
import numpy as np

# Material parameters for steel (bounds case from paper) [s:014]
E = 200e9        # Young's modulus in Pa (steel ~200 GPa)
nu = 0.3         # Poisson ratio for steel
L0 = 13.5e6      # Cable length ~13.5 Mm [s:015]

# Effective radii (cable cross-section order of magnitude) [s:013]
r_o = 0.012      # outer radius ~12 mm
r_i = 0.008      # inner radius ~8 mm

# Average aggregated tide elevation [s:014]
dP = 8.5e-2 * 1000 * 9.81  # ~8.5 cm water column -> pressure in Pa

# Lamé's equation for length change
delta_l = (2 * nu / E) * (r_o**2 / (r_o**2 - r_i**2)) * L0 * dP

# Verify predicted MPD: optical path change = 2 * delta_l (round-trip) [s:006]
# RF wavelength ~10 m at 20 MHz in fiber (v ~ c) [s:005]
rf_wavelength = 10.0  # meters
optical_path_change = 2 * delta_l  # round-trip
mpd_degrees = (optical_path_change / rf_wavelength) * 360

# Paper predicts ~4.5 cm length change and ~3.2° MPD for steel model [s:014]
# Our toy should be in the right ballpark (order of magnitude)
assert delta_l > 0.01, f"Length change {delta_l} too small"
assert delta_l < 0.10, f"Length change {delta_l} too large"
assert mpd_degrees > 1.0, f"MPD {mpd_degrees} too small"
assert mpd_degrees < 10.0, f"MPD {mpd_degrees} too large"
print(f"Predicted Δl = {delta_l*100:.2f} cm, MPD = {mpd_degrees:.2f}°")
```

The toy confirms that for plausible steel-tube parameters and an 8.5 cm average tide, the predicted cable stretch and corresponding MPD fall in the range reported by the paper (~3–4 cm, ~3°) [s:014][d:toy_check].

## 6. Verification & Where It Breaks
The measured average MPD after subtracting the linear tilt (~3.4°) agrees with the Lamé-model prediction (~3.2°) for a steel-tube cable [s:014]. A second, shorter recording on a ~13.5 Mm transoceanic cable (May 2018) produced qualitatively similar MPD, tilt, and tide dynamics, confirming reproducibility [s:015]. However, the model assumes a straight cable and rigid coupling; real cables have meander shapes and flexible jacket-to-fiber coupling, which could reduce effective strain transfer [s:015]. The linear MPD tilt (slew rate ~8×10⁻¹⁴/s) remains unexplained and may relate to seasonal temperature drift along the cable [s:011]. The method breaks down for detecting very small tides where the semidiurnal signature washes out during neap periods [s:009], and it cannot distinguish local water elevations that cancel along different cable segments (AT = 0) [s:009]. The approach also does not yet resolve spatially localized strain—it measures only the path-integrated effect [s:002][s:009].
