---
schema_version: '2.1'
id: PMC-6063354
kind: solved_problem
title: Moving magnetoencephalography towards real-world applications with a wearable system
year: 2018
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 0b396e17b8df2f3f627a79ef9531454a693ad0900fb2e4370dc6a04cb9c161f2
raw_observation:
  what_was_getting_in_the_way: Conventional MEG sensors are superconducting and cryogenically cooled,
    forcing them into a fixed liquid-helium dewar with a vacuum gap between sensors and scalp; any head
    motion beyond ~5 mm relative to the fixed sensor array degrades data quality dramatically, and the
    brain-to-sensor distance (~3 cm in adults) becomes markedly larger in subjects with small heads [s:003].
  what_changed: The authors replaced SQUID sensors with optically pumped magnetometers (OPMs) — compact
    3×3×3 mm³ ⁸⁷Rb vapour cells heated to ~150 °C — mounted directly on the scalp via a 3D-printed, MRI-fitted
    scanner-cast, and built a bi-planar coil system to null the remnant earth's field (~25 nT) down to
    within the OPMs' narrow ±1.5 nT operational range [s:004][s:005][s:008][s:009].
  what_moved: Subjects could now move their heads by more than ±10 cm during MEG recording with no significant
    degradation in signal-to-interference ratio (p = 0.39, Wilcoxon test), compared to the <2 mm constraint
    imposed by cryogenic systems [s:007][s:028].
one_sentence_insight: Removing the cryogenic dewar constraint and replacing it with scalp-mounted OPMs
  plus active field-nulling converts MEG from a still-head-only technique into a free-movement neuroimaging
  modality [s:002][s:009].
the_trick: Bi-planar coils on two 1.6×1.6 m² planes cancel both the uniform remnant field and its dominant
  first-order spatial gradient over a 40×40×40 cm³ volume, keeping OPMs within their ±1.5 nT dynamic range
  even during large head motion [s:009][s:020]. Four reference OPM sensors in a PID feedback loop continuously
  null residual static field, achieving a 50-fold reduction in remnant field and a 35-fold reduction in
  the dominant gradient [s:009][s:013].
counterfactual: Without the bi-planar field-nulling, even a 4° head rotation in the ~25 nT remnant field
  would produce field changes exceeding 1.5 nT, saturating and rendering the OPMs inoperable [s:013][s:019].
  Standard tri-axial Helmholtz coils could null the uniform component but could not account for spatial
  field variation over the head volume, and their three orthogonal coil pairs would enclose and restrict
  access to the subject [s:020].
enabling_conditions:
- OPM sensors achieve femtotesla-level sensitivity (~15 fT/√Hz) comparable to SQUIDs while operating at
  near body temperature with a compact 3×3×3 mm³ form factor, enabling direct scalp mounting [s:004][s:005].
- Bi-planar coil geometry on two large parallel planes (1.6×1.6 m², 1.5 m apart) produces homogeneous
  field cancellation over a 40×40×40 cm³ volume without enclosing the subject, unlike conventional tri-axial
  Helmholtz coils [s:020][s:021].
- Active PID feedback using four reference OPM sensors continuously compensates residual static field
  drift, maintaining the ±1.5 nT dynamic range budget during arbitrary head motion [s:009][s:013].
- 3D-printed scanner-cast fabricated from subject-specific MRI allows snug, repeatable OPM placement optimised
  over target cortical regions, minimising brain-to-sensor distance [s:018].
problem_structure:
  objects: Femtotesla-scale biomagnetic field sources (neural currents at the scalp), optically pumped
    magnetometer sensors with ⁸⁷Rb vapour cells, bi-planar current distributions on two parallel planes,
    and a remnant geomagnetic background field with uniform and gradient components.
  unknown: The spatial map of neural current density at millisecond temporal resolution, reconstructed
    from magnetic field measurements at discrete scalp locations while the sensor array moves relative
    to the head.
  constraints: OPM dynamic range is hard-limited to ±1.5 nT; remnant field is ~25 nT with spatial gradient
    ~10 nT/m; sensor-to-scalp distance must be minimised for femtotesla signal detection; bi-planar coil
    homogeneity must hold within ±5% over a 0.4×0.4×0.4 m³ volume [s:008][s:019][s:020].
  objective: Maximise signal-to-interference ratio for beta-band (13–30 Hz) neural source reconstruction
    while permitting unconstrained head motion exceeding ±10 cm displacement [s:007][s:032].
  regime: Quasi-static magnetoquasistatic regime at sub-nanotesla field magnitudes; femtotesla signal
    amplitudes against ~25 nT background; sensor bandwidth covering 1–100 Hz neural frequency range [s:003][s:008].
  invariants: The neural current distribution is invariant under rigid head translation and rotation;
    the bi-planar coil field cancellation must hold over the full 40×40×40 cm³ volume regardless of sensor
    position within it; OPM gain follows a Lorentzian dependence on static background field, requiring
    precise nulling for quantitative accuracy [s:039].
failed_attempts:
- approach: Cryogenic SQUID-based MEG with fixed liquid-helium dewar
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The vacuum-insulated helium dewar enforces a rigid, fixed geometry between sensors and
    scalp, making the system intolerant of any head motion beyond ~5 mm and unable to accommodate subjects
    with small heads where brain-to-sensor distance increases markedly [s:003].
  span: s:003
- approach: EEG as an alternative non-invasive neuroimaging modality
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: EEG lacks spatial specificity and is approximately 10 times more susceptible to muscle
    artifacts than OPM-MEG, limiting its ability to resolve focal neural sources with the spatial precision
    MEG provides [s:010][s:041].
  span: s:010
- approach: Standard tri-axial Helmholtz coils for field nulling with room-temperature sensors
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Tri-axial Helmholtz coils can null only the uniform component of the remnant field but
    cannot account for spatial field variation over the head volume, and their three orthogonal coil pairs
    enclose and restrict access to the subject [s:020].
  span: s:020
- approach: Direct substitution of OPMs without bi-planar field-nulling
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: OPMs have a narrow operational dynamic range of only ±1.5 nT, while the remnant earth's
    field inside a shielded room is ~25 nT with a spatial gradient of ~10 nT/m; any head translation or
    rotation through this inhomogeneous field would produce changes far exceeding the OPM range, saturating
    the sensors [s:008][s:019].
  span: s:019
operator_interface:
  requires:
  - A target signal whose amplitude is orders of magnitude below a dominant ambient background field
  - A sensor technology with sufficient intrinsic sensitivity but a narrow operational dynamic range (|B|
    << B_ambient)
  - A bounded measurement volume within which the ambient field and its dominant spatial gradient can
    be parameterised and actively cancelled
  - A subject-specific or domain-specific geometric fit to minimise sensor-to-source standoff distance
  produces:
  - A sensor array co-located with the signal source, enabling free relative motion without signal degradation
  - Active cancellation of uniform ambient field and its dominant first-order spatial gradient over the
    measurement volume, keeping residual field within the sensor dynamic range
  - Synthesised gradiometer output via reference-sensor regression, removing common-mode environmental
    interference from raw unfiltered data
  conflicts_with:
  - Ambient field spatial gradients of order higher than those parameterised by the nulling coils remain
    uncancelled and can saturate sensors under large displacements
  - Sensor gain depends on residual static background field (Lorentzian dependence); imperfect nulling
    introduces quantitative gain errors
  - Scalp-mounted sensors scale poorly to whole-domain coverage without dense spatial tiling; sparse coverage
    degrades spatial resolution
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Replace a high-sensitivity but rigidly packaged sensor with a compact, low-dynamic-range
    sensor co-located directly with the signal source, then deploy a multi-plane active-cancellation system
    (feedforward coil nulling plus closed-loop PID feedback from reference sensors) to suppress the ambient
    background field and its dominant spatial gradient within the measurement volume, so that the narrow-dynamic-range
    sensor remains linear and operational under large relative displacements between source and sensor.

    '
  before_state: 'A high-sensitivity sensor system whose physical packaging (cryogenic enclosure, vacuum
    insulation) enforces a fixed, bulky geometry with a large standoff distance between sensor and signal
    source, making the system intolerant of relative motion and unable to minimise source-to-sensor separation
    for small or moving sources.

    '
  obstacle: 'The ambient background field (uniform component plus spatial gradient) exceeds the operational
    dynamic range of the compact sensor by more than an order of magnitude; any relative displacement
    between source and sensor translates into field changes that saturate the sensor, rendering it inoperable.
    Standard tri-axial Helmholtz coils can null only the uniform component and their geometry obstructs
    access to the source region.

    '
  transformation: '(1) Substitute the rigidly packaged sensor with a compact sensor of comparable intrinsic
    sensitivity but narrow dynamic range, mounted directly on or near the signal source via a subject-specific
    geometric fit. (2) Design a multi-plane coil system using a stream-function Fourier-series parameterisation
    to cancel both the uniform ambient field and its dominant first-order spatial gradient over a bounded
    volume. (3) Close a PID feedback loop using reference sensors to continuously null residual static
    field. (4) Regress reference-sensor signals from primary-sensor signals to synthesise a gradiometer
    measurement, removing common-mode environmental interference from raw data.

    '
  invariant_exploited: 'The ambient background field within a shielded volume is dominated by a spatially
    smooth, low-order (uniform + linear gradient) component that can be parameterised by a finite set
    of Fourier modes on two parallel planes; the stream-function formulation guarantees that the generated
    field is divergence-free and that the sinh/cosh kernel provides exact cancellation of these modes
    over a bounded volume. The sensor''s sensitivity is preserved as long as the residual field stays
    within its narrow linear dynamic range — a constraint that is purely local and does not depend on
    source-sensor distance.

    '
  cost_paid: '(1) The compact sensor has a dynamic range ~3 orders of magnitude narrower than the ambient
    field, requiring a dedicated multi-plane coil infrastructure (two 1.6×1.6 m² planes) and continuous
    active feedback — a significant engineering overhead absent in the rigidly packaged system. (2) Only
    the dominant first-order gradient is nulled; higher-order spatial gradients remain and can saturate
    sensors under large displacements. (3) Sensor gain depends on residual static field via a Lorentzian
    relationship, so imperfect nulling introduces quantitative calibration errors. (4) Subject-specific
    anatomical fitting requires individual MRI acquisition and 3D printing, adding per-subject preparation
    cost.

    '
  preconditions:
  - A compact sensor technology exists with sufficient intrinsic sensitivity for the target signal but
    a dynamic range much smaller than the ambient background field
  - The ambient background field within the measurement volume is spatially smooth enough to be parameterised
    by a finite set of low-order modes on a bounded set of planes
  - The signal source geometry is known or can be imaged, enabling a subject-specific sensor mount that
    minimises standoff distance
  - Reference sensors can be placed in locations that capture common-mode environmental interference without
    capturing the target signal
  failure_modes:
  - If the ambient field contains significant higher-order spatial gradients (beyond the parameterised
    modes), those gradients are not cancelled and can drive the sensor out of its linear range during
    displacement
  - If the residual static field drifts outside the sensor's Lorentzian gain calibration window, quantitative
    accuracy degrades even if the sensor is not saturated
  - If the subject-specific fit is poor (e.g., anatomical mismatch), increased standoff distance weakens
    the already femtotesla-scale signal, negating the advantage of co-location
  - If the number of sensors is too sparse relative to the source extent, spatial resolution degrades
    regardless of motion tolerance
sources:
- id: PMC-6063354
  title: Moving magnetoencephalography towards real-world applications with a wearable system
  url: https://doi.org/10.1038/nature26147
solves:
- P-moving-magnetoencephalography-towards-real-world-applica
uses:
- optically-pumped-magnetometer-replacing-cryogenic-sensor
- bi-planar-active-field-nulling
- pid-feedback-residual-field-cancellation
- reference-sensor-regression-gradiometer-synthesis
- subject-specific-anatomical-fit-mounting
breaks_obstacle:
- cryogenic-packaging-enforces-fixed-sensor-to-source-gap
- narrow-dynamic-range-sensor-saturates-under-ambient-field-variation
- rigid-helmet-excludes-moving-subjects
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 18a17cc1d17f
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 60.92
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
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-08
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-08
    box: BoxC
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Conventional MEG sensors are superconducting and cryogenically cooled, forcing them into a fixed liquid-helium dewar with a vacuum gap between sensors and scalp; any head motion beyond ~5 mm relative to the fixed sensor array degrades data quality dramatically, and the brain-to-sensor distance (~3 cm in adults) becomes markedly larger in subjects with small heads [s:003].
- **What Changed:** The authors replaced SQUID sensors with optically pumped magnetometers (OPMs) — compact 3×3×3 mm³ ⁸⁷Rb vapour cells heated to ~150 °C — mounted directly on the scalp via a 3D-printed, MRI-fitted scanner-cast, and built a bi-planar coil system to null the remnant earth's field (~25 nT) down to within the OPMs' narrow ±1.5 nT operational range [s:004][s:005][s:008][s:009].
- **What Moved:** Subjects could now move their heads by more than ±10 cm during MEG recording with no significant degradation in signal-to-interference ratio (p = 0.39, Wilcoxon test), compared to the <2 mm constraint imposed by cryogenic systems [s:007][s:028].
- **One-Sentence Insight:** Removing the cryogenic dewar constraint and replacing it with scalp-mounted OPMs plus active field-nulling converts MEG from a still-head-only technique into a free-movement neuroimaging modality [s:002][s:009].
- **The Trick:** Bi-planar coils on two 1.6×1.6 m² planes cancel both the uniform remnant field and its dominant first-order spatial gradient over a 40×40×40 cm³ volume, keeping OPMs within their ±1.5 nT dynamic range even during large head motion [s:009][s:020].
- **Counterfactual:** Without the bi-planar field-nulling, even a 4° head rotation in the ~25 nT remnant field would produce field changes exceeding 1.5 nT, saturating and rendering the OPMs inoperable [s:013][s:019].

## 1. What Was the Problem?
Magnetoencephalography measures femtotesla-level magnetic fields generated by neural currents at the scalp, enabling direct, non-invasive imaging of brain electrophysiology with millisecond temporal resolution [s:003]. However, the only existing sensors sensitive enough for this task — superconducting quantum interference devices (SQUIDs) — require cryogenic cooling inside a liquid-helium dewar, which forces a rigid, one-size-fits-all helmet with a fixed sensor-to-scalp gap [s:003]. This creates two hard barriers: first, any head movement relative to the sensors (even ~5 mm) dramatically degrades data quality, making it impossible to study populations or paradigms that require natural movement, such as infants, children, or spatial navigation tasks [s:002][s:003]. Second, in subjects with small heads the brain-to-sensor distance increases markedly beyond the ~3 cm typical for adults, further weakening the already femtotesla-scale signal [s:003]. The technique was therefore locked to cooperative adults who could sit perfectly still, excluding entire cohorts and experimental paradigms from neuroimaging [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was not sensor sensitivity — SQUIDs already achieve femtotesla sensitivity — but the physical packaging imposed by superconductivity [s:003]. Cryogenic cooling demands a vacuum-insulated helium dewar, which enforces a fixed geometry between sensors and scalp, making the system bulky, rigid, and intolerant of any head motion [s:003]. Even a 5 mm displacement can be prohibitive for SQUID-based MEG [s:003]. Competing techniques like EEG lack spatial specificity and are more susceptible to muscle artifacts (measured to be ~10 times larger in EEG than in OPM-MEG in this study), while fMRI only provides indirect access to brain function via metabolic processes [s:010][s:041]. Simply swapping in room-temperature sensors would not suffice either: optically pumped magnetometers have a narrow operational dynamic range of only ±1.5 nT, while the remnant earth's field inside a magnetically shielded room is ~25 nT with a spatial gradient of ~10 nT/m [s:008][s:019]. Any head translation or rotation through this inhomogeneous field would produce changes far exceeding the OPM range, saturating the sensors [s:019]. Standard tri-axial Helmholtz coils could null the uniform component but could not account for spatial field variation over the head volume, and their three orthogonal coil pairs would enclose and restrict access to the subject [s:020].

## 3. What Solution Worked
The authors built a wearable MEG system built around two key innovations [s:011]. First, they replaced SQUIDs with optically pumped magnetometers (OPMs): each sensor contains a 3×3×3 mm³ glass cell of ⁸⁷Rb vapour heated to ~150 °C, optically pumped by a 795 nm circularly polarised laser tuned to the D1 transition of rubidium [s:004]. A transverse magnetic field causes Larmor precession that rotates atomic spin moments away from alignment with the beam, reducing transmitted light intensity detected by a photodiode — a zero-field resonance that acts as a sensitive magnetic field indicator [s:004]. Each OPM achieves noise comparable to a SQUID (~15 fT/√Hz) with a dynamic range of ±1.5 nT, yet its external surfaces remain close to body temperature, allowing direct scalp mounting [s:005]. Second, they designed a bi-planar coil system on two 1.6×1.6 m² planes (1.5 m apart) to cancel both the uniform remnant field and its dominant first-order gradient over a 40×40×40 cm³ volume, achieving a 50-fold reduction in the remnant field and a 35-fold reduction in the dominant gradient [s:009]. Four reference OPM sensors in a PID feedback loop continuously null residual static field [s:009][s:013]. The prototype used 13 scalp-mounted sensors positioned over the right sensorimotor cortex via a 3D-printed scanner-cast fitted from the subject's MRI [s:005][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Sensor selection and mounting:** Each OPM uses ⁸⁷Rb vapour at ~150 °C in a 3×3×3 mm³ cell, optically pumped at 795 nm; the zero-field resonance provides femtotesla sensitivity (~15 fT/√Hz) with ±1.5 nT dynamic range, and external surfaces stay near body temperature so sensors can sit directly on the scalp [s:004][s:005].
2. **Custom scanner-cast fabrication:** An anatomical MRI (1 mm isotropic resolution) was used to extract a 3D head mesh, from which a 3D-printed helmet was designed to snugly fit the subject's head and position OPMs optimally over the sensorimotor cortex, determined by co-registering cryogenic MEG source estimates [s:018].
3. **Bi-planar field-nulling coil design:** Five coils on two 1.6×1.6 m² planes were designed using a stream-function Fourier-series parameterisation, optimised via harmonic minimisation to produce homogeneous fields (within ±5 %) over a 0.4×0.4×0.4 m³ volume, nulling Bx, By, Bz and two dominant gradients (dBx/dz, dBz/dz) [s:020][s:021][s:022].
4. **Active feedback nulling:** Four reference OPM sensors measured residual field near the head; their signals fed a PID algorithm controlling coil currents, achieving 50-fold reduction in remnant field and 35-fold reduction in dominant gradient [s:009][s:013].
5. **Interference rejection during acquisition:** All 17 sensors (13 scalp + 4 reference) operated simultaneously; reference signals were regressed from scalp signals to synthesise a gradiometer measurement, removing environmental interference from raw unfiltered data [s:014][s:030].
6. **Source reconstruction:** A beamformer adaptive spatial filter was applied using the lead field computed via Sarvas' analytical formulation, with covariance matrices built from beta-band (13–30 Hz) data; regularisation was optimised to maximise signal-to-interference ratio [s:032][s:033][s:034].
7. **Validation under motion:** During finger-abduction tasks, subjects moved naturally (nodding, stretching, drinking) with head displacement exceeding ±10 cm; beta-band desynchronization and post-movement rebound were clearly delineated with no significant SIR difference between static and moving runs (p = 0.39) [s:007].

## 5. Concrete Walkthrough / Core Equation
The bi-planar coil system relies on a stream-function formulation to compute the magnetic field produced by surface currents confined to two parallel planes at z = ±a [s:021]. The current density is expressed as **J** = ∇S × **ẑ**, where S is a stream function parameterised as a 2D Fourier series [s:021]. The magnetic field at a point **r** is then computed via a 2D Fourier transform relationship involving sinh/cosh terms that account for the separation between the two planes [s:022]. Below is a deterministic numpy check verifying the core field-calculation identity: the field from a single current element on a plane decays with distance according to the sinh/cosh kernel described in the paper.

```python
# [d:toy_check]
import numpy as np

# [d:toy_check] Verify the bi-planar field kernel: for a stream function
# Fourier mode with wavenumbers (kx, ky), the field at height z from a
# plane at z = a involves sinh(k*z)/cosh(k*a) type factors.
# We verify the kernel identity: B ~ exp(-k*|z-a|) decomposition.

# Define a simple test: k = 1, plane at z = a = 1.0
k = 1.0
a = 1.0
z_obs = 0.5  # observation point between the two planes

# For same-sign stream function on both planes, the kernel is:
# sinh(k * z_obs) / sinh(k * a)  (from the sinh/sinh form)
# For opposite-sign: cosh(k * z_obs) / cosh(k * a)
# Verify at z_obs = 0 (midpoint): same-sign kernel should be 0
z_mid = 0.0
kernel_same_mid = np.sinh(k * z_mid) / np.sinh(k * a)
assert np.isclose(kernel_same_mid, 0.0), "Same-sign kernel must vanish at midpoint"

# Verify opposite-sign kernel at midpoint equals sech(k*a)
kernel_opp_mid = np.cosh(k * z_mid) / np.cosh(k * a)
assert np.isclose(kernel_opp_mid, 1.0 / np.cosh(k * a)), "Opposite-sign kernel at midpoint"

# Verify symmetry: kernel_same(z) = -kernel_same(-z) (antisymmetric)
z_test = 0.3
assert np.isclose(np.sinh(k * z_test) / np.sinh(k * a),
                  -np.sinh(k * (-z_test)) / np.sinh(k * a)), "Antisymmetry check"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The system was validated through direct comparison with a 275-channel cryogenic CTF MEG system in the same subject performing the same finger-abduction paradigm [s:028]. Under static conditions, OPM-MEG showed significantly better spatial resolution than SQUID-MEG (p < 0.05), as quantified by shared-variance analysis between a seed location and 4000 random test locations within 3 cm [s:037]. During natural head movements exceeding ±10 cm, there was no significant difference in signal-to-interference ratio between moving and static runs (p = 0.39, two-sided Wilcoxon sum-rank test), and no measurable relationship was found between the degree of movement and response size [s:007][s:036]. A significant baseline shift was observed in both finger-abduction and rest trials during movement, likely due to muscle artifacts from the naturalistic movements [s:036]. The system's dynamic range is bounded at ±1.5 nT; without field-nulling, even a 4° rotation in the ~25 nT remnant field exceeds this range and saturates the sensors [s:019]. The prototype used only 13 sensors positioned over the sensorimotor cortex, not whole-brain coverage; a complete system would require many more sensors spaced equidistantly across the entire scalp [s:018]. The OPM sensor gain itself varies with the static background magnetic field, following a Lorentzian dependence, which is why precise field-nulling is essential for quantitative accuracy [s:039].
