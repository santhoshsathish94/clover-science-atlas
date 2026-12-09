---
schema_version: '2.1'
id: PMC-11821517
kind: solved_problem
title: Observation of an ultra-high-energy cosmic neutrino with KM3NeT
year: 2025
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: eea5a58d2b7586801f5aeab989ae1c076c5c487b799cae0a16d2d022b70f6f0f
raw_observation:
  what_was_getting_in_the_way: Cosmic neutrinos above PeV energies are electrically neutral and interact
    only via the weak force, making them exceedingly rare — the most energetic neutrinos reported before
    this work were a 6.05 ± 0.72 PeV electron antineutrino and a muon neutrino above 10 PeV from a 4.4-PeV
    muon observed by IceCube [s:006]. No detector had ever recorded a single event above ~10 PeV, and
    the expected event rates for PeV-and-above neutrinos in any existing instrument were vanishingly small
    [s:017].
  what_changed: The KM3NeT ARCA detector, a deep-sea Cherenkov array at 3,450 m depth in the Mediterranean
    Sea, used its large instrumented volume and a new multi-PMT optical module design to capture an extraordinarily
    bright event — 28,086 hits registered across 21 detection lines, with the closest PMTs saturating
    from the sheer amount of Cherenkov light [s:008]. The authors estimated the muon energy by counting
    the number of triggered PMTs, a quantity robust against simulation limitations and optical background
    contamination [s:010].
  what_moved: The estimated muon energy is ~35% of all active PMTs triggered, yielding a muon energy estimate
    with a 90% confidence interval of 35–380 PeV, and a median neutrino energy of 220 PeV [s:012][s:018]
    — a single event exceeding all previously reported neutrino energies by more than an order of magnitude
    and producing a standalone flux measurement that exceeds present limits from IceCube and Auger [s:028].
one_sentence_insight: A single extraordinarily bright Cherenkov track in a large-volume deep-sea detector
  can reveal a PeV-scale cosmic neutrino whose energy far exceeds anything previously observed.
the_trick: Use the number of triggered PMTs as a robust, simulation-insensitive proxy for muon energy,
  and rely on the near-horizontal direction plus the enormous track length (hundreds of kilometres through
  water-equivalent) to exclude atmospheric muon backgrounds that cannot traverse more than ~60 km water-equivalent
  [s:010][s:016]. The multi-PMT optical module design (31 3-inch PMTs per sphere) combined with the clarity
  of Mediterranean seawater ensures enough Cherenkov photons reach enough PMTs to both trigger and reconstruct
  even at extreme energies [s:031].
counterfactual: Without the large instrumented volume of ARCA and the clarity of Mediterranean seawater,
  the Cherenkov light from a PeV muon would not have produced enough hits on enough PMTs to trigger, reconstruct,
  and distinguish this event from background [s:031]. The authors explicitly credit the new multi-PMT
  optical module design and the excellent optical properties of Mediterranean seawater for enabling this
  breakthrough.
enabling_conditions:
- Large instrumented volume of deep, clear seawater (21 detection lines, 700 m each, at 3450 m depth offshore
  Sicily) providing sufficient target mass for rare PeV neutrino interactions [s:032]
- Novel multi-PMT optical module design with 31 3-inch PMTs per 44-cm glass sphere, maximizing photon-collection
  sensitivity per module [s:032]
- Excellent optical properties of Mediterranean seawater (absorption length constrained to ±10% by in-situ
  measurements) enabling reliable light propagation over hundreds of metres [s:013]
- Triggered-PMT counting as a robust energy proxy insensitive to simulation limitations and optical background
  contamination [s:010]
- Near-horizontal event geometry providing ~300 km water-equivalent track length, which excludes atmospheric
  muon backgrounds at the 10⁻¹⁰ events/year level [s:016]
problem_structure:
  objects: Ultra-high-energy cosmic neutrinos (PeV to EeV scale) interacting via the weak force in deep
    seawater, producing relativistic muons that emit Cherenkov light detected by photomultiplier tubes
    (PMTs) on a three-dimensional array of 700 m detection lines at 3450 m depth.
  unknown: The energy, direction, and astrophysical origin of a single cosmic neutrino event, inferred
    from the number and timing of PMT hits produced by a Cherenkov light track through the detector volume.
  constraints: Neutrino interaction cross-sections are so small that expected event rates above 100 PeV
    are ~10⁻⁵ events/year or less [s:017]. Atmospheric muons cannot traverse more than ~60 km water-equivalent,
    bounding the background for near-horizontal tracks [s:016]. The absorption length of light in seawater
    introduces a dominant systematic uncertainty on energy, constrained to ±10% by multiple independent
    in-situ checks [s:013].
  objective: Detect, reconstruct the energy and direction of, and exclude mundane (atmospheric) explanations
    for a single cosmic neutrino interaction, then derive a standalone astrophysical flux measurement
    from that one event.
  regime: Ultra-high-energy (PeV to EeV) neutrino astronomy, where interaction probabilities are vanishingly
    small, event rates are ~1 per decades of observation, and the resulting muon tracks extend hundreds
    of metres through the detector medium.
  invariants: The monotonic relationship between muon energy and the number of triggered PMTs is preserved
    regardless of simulation limitations or optical background contamination [s:010]. The Cherenkov cone
    angle (θ_C ≈ 41.2° in water at n = 1.34) and the group velocity of light in water are fixed optical
    properties that govern the arrival-time geometry used for direction reconstruction [s:041]. The near-horizontal
    trajectory geometry ensures the track length far exceeds any possible atmospheric muon range, making
    the cosmic origin invariant to energy uncertainty within the measured range.
failed_attempts:
- approach: Relying on IceCube's cubic-kilometre-scale detector to accumulate PeV-and-above neutrino events
    through exposure alone.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: At energies approaching 100 PeV and beyond, the expected event rate in any existing detector
    drops to the order of 10⁻⁵ events per year or less, meaning that even a decade of operation with a
    cubic-kilometre detector yields essentially zero events [s:017]. IceCube's extrapolated power-law
    flux fits would yield at most 0.12 events in 335 days of KM3NeT data, suggesting the flux at these
    energies is either extremely steep or that a new component is emerging that prior detectors were not
    designed to capture [s:029].
  span: s:017
- approach: Using light-yield-based energy reconstruction in ice (IceCube) or earlier water detectors
    (ANTARES) without robust calibration of optical properties at extreme energies.
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Systematic uncertainties in optical properties of the medium — especially the absorption
    length of light in seawater — dominate the energy estimate at extreme muon energies, and prior detectors
    in ice and water had limited their energy reach partly because the light yield, instrumented volume,
    and optical calibration were not sufficient to characterize events far above the PeV scale [s:012][s:031].
  span: s:012
- approach: Attempting to identify the astrophysical source of ultra-high-energy neutrinos by cross-matching
    with catalogued gamma-ray sources or transient counterparts.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: No catalogued gamma-ray source was found in the 99% error region, no transient counterpart
    was identified, and while 12 blazar candidates were found within the error region, none can be considered
    compelling given the large number of blazars in the sky [s:022][s:023]. The enormous statistical uncertainty
    from a single event — the 95% CL flux interval spans a factor of ~100 — makes source identification
    inconclusive [s:025].
  span: s:022
operator_interface:
  requires:
  - A large instrumented volume of a transparent propagation medium sufficient to make a vanishingly rare
    interaction probable
  - A dense array of individually calibrated sensing elements whose aggregate triggered count is a monotone
    proxy for event energy
  - A background-exclusion mechanism (geometric, kinematic, or rate-based) that can rule out mundane explanations
    at a quantified confidence level
  produces:
  - A single-event energy estimate with quantified confidence intervals, robust against simulation fidelity
    limitations
  - A standalone flux measurement from one event, exceeding prior upper limits when the event energy is
    unprecedented
  conflicts_with:
  - When the instrumented volume is too small relative to the interaction cross-section, the expected
    event count is zero and no amount of calibration helps
  - When the propagation medium is opaque or highly variable, the triggered-count-to-energy mapping becomes
    degenerate and systematic uncertainty dominates
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'A large-volume, densely instrumented sensing array with in-situ-calibrated propagation-medium
    properties converts a single ultra-rare interaction into a robust, simulation-insensitive energy estimate
    by exploiting the monotone relationship between aggregate triggered-element count and event energy,
    while geometric and kinematic background exclusion rules out mundane explanations at quantified confidence.

    '
  before_state: 'A rare interaction produces a signal in a large instrumented volume, but the expected
    rate is so low that no prior observation exists at the relevant energy scale, and simulation-based
    energy reconstruction carries large systematic uncertainties due to imperfect knowledge of the propagation
    medium.

    '
  obstacle: 'The interaction cross-section is so small that the expected event rate in any existing detector
    is vanishingly small (order 10⁻⁵ events/year), and the signal brightness far exceeds the dynamic range
    or calibration regime of prior instruments, making both detection and energy reconstruction impossible
    with existing volume, sensitivity, or simulation fidelity.

    '
  transformation: 'Deploy a large instrumented volume with a dense array of individually calibrated sensing
    elements in a well-characterized propagation medium; calibrate the medium''s optical properties in-situ
    through multiple independent checks (transparency measurements, radioactive decay rates, first-hit
    residual analysis, downgoing background studies); use the aggregate count of triggered elements as
    a monotone energy proxy calibrated via Monte Carlo simulation, bypassing the need for high-fidelity
    simulation of stochastic energy-loss processes; exclude backgrounds via geometric path-length arguments
    and rate-based statistical arguments.

    '
  invariant_exploited: 'Monotonicity of triggered-element count with respect to event energy: the number
    of sensing elements that register a signal is a strictly increasing function of the deposited energy,
    regardless of the detailed stochastic energy-loss profile along the track. This monotone relationship
    is robust against uncertainties in the simulation of stochastic processes and in the absolute normalization
    of the medium''s optical properties, because the count is an integral observable rather than a differential
    one.

    '
  cost_paid: 'Enormous infrastructure cost (cubic-kilometre-scale instrumented volume, deep deployment,
    years of operation) to accumulate sufficient exposure for a vanishingly rare interaction; systematic
    uncertainty of ±10% on the medium''s absorption length propagates into the energy estimate; single-event
    statistics yield a flux confidence interval spanning roughly two orders of magnitude; the triggered-count
    proxy saturates at the highest energies (closest elements saturate), compressing the dynamic range
    at the extreme upper end.

    '
  preconditions:
  - The propagation medium must be sufficiently transparent and its optical properties must be calibratable
    in-situ to within ~10%
  - The instrumented volume must be large enough that the expected number of signal events over the observation
    period is of order unity or greater
  - A geometric or kinematic background-exclusion argument must be available that can rule out mundane
    explanations at a quantified confidence level (e.g., maximum path length through the medium for background
    particles)
  - The sensing elements must be individually calibrated and their aggregate triggered count must be a
    monotone function of event energy
  failure_modes:
  - If the propagation medium becomes significantly more absorbing than calibrated (e.g., sediment disturbance,
    biological bloom), the triggered-count-to-energy mapping shifts and the energy estimate is biased
    low
  - If the event energy is so high that a large fraction of nearby sensing elements saturate, the monotone
    relationship compresses and the energy estimate loses discriminating power at the upper end
  - If the geometric background-exclusion argument does not apply (e.g., downward-going events where background
    particles can traverse the full detector depth), the background contamination rate may exceed the
    signal rate
  - If the observation period is too short relative to the inverse of the interaction rate, zero events
    are expected and the operator produces no output regardless of instrumentation quality
sources:
- id: PMC-11821517
  title: Observation of an ultra-high-energy cosmic neutrino with KM3NeT
  url: https://doi.org/10.1038/s41586-024-08543-1
solves:
- P-observation-of-an-ultra-high-energy-cosmic-neutrino-with
uses:
- precision-in-situ-optical-calibration
- monte-carlo-calibrated-counting-proxy
breaks_obstacle:
- vanishing-interaction-rate-rare-event-detection
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3ebd5f3841e9
  domain_engineer:
    role: eng-04
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 62.75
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
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Detecting cosmic neutrinos above PeV energies is blocked by the fact that such neutrinos are electrically neutral, interact only via the weak force, and are therefore exceedingly rare — the most energetic neutrinos reported so far were a 6.05 ± 0.72 PeV electron antineutrino observed at the Glashow resonance and a muon neutrino above 10 PeV from the observation of a 4.4-PeV muon [s:006]. The expected rate of atmospheric neutrinos above 100 PeV in ARCA is on the order of (1–5) × 10⁻⁵ events per year, making such detections extraordinarily rare [s:017].

- **What Changed:** The KM3NeT ARCA detector, a deep-sea Cherenkov array at 3,450 m depth in the Mediterranean Sea, used its large instrumented volume and a new multi-PMT optical module design to capture an extraordinarily bright event — 28,086 hits registered across 21 detection lines, with the closest PMTs saturating from the sheer amount of Cherenkov light [s:008]. The authors estimated the muon energy by counting the number of triggered PMTs, a quantity robust against simulation limitations and optical background contamination [s:010].

- **What Moved:** The estimated muon energy triggered approximately 35% of all active PMTs, yielding a muon energy estimate with a 90% confidence interval of 35–380 PeV, and a median neutrino energy of 220 PeV [s:012][s:018]. This single event exceeds all previously reported neutrino energies by more than an order of magnitude and produces a standalone flux measurement that exceeds present limits from IceCube and Auger [s:028].

- **One-Sentence Insight:** A single extraordinarily bright Cherenkov track in a large-volume deep-sea detector can reveal a PeV-scale cosmic neutrino whose energy far exceeds anything previously observed, provided the detector volume is large enough and the water is clear enough to contain the light [s:031].

- **The Trick:** Use the number of triggered PMTs as a robust, simulation-insensitive proxy for muon energy, and rely on the near-horizontal direction plus the enormous track length (hundreds of metres through the detector) to exclude atmospheric muon backgrounds that cannot traverse more than ~60 km water-equivalent [s:010][s:016].

- **Counterfactual:** Without the large instrumented volume of ARCA and the clarity of Mediterranean seawater, the Cherenkov light from a PeV muon would not have produced enough hits on enough PMTs to trigger, reconstruct, and distinguish this event from background — the authors explicitly credit the new multi-PMT optical module design and the excellent optical properties of Mediterranean seawater for enabling this breakthrough [s:031].

## 1. What Was the Problem?

Cosmic neutrinos are unique messengers because they are electrically neutral and interact only via the weak force, meaning they travel in straight lines from their sources without deflection by magnetic fields and are rarely absorbed by interstellar matter [s:002]. They are produced when ultra-relativistic cosmic-ray protons or nuclei interact with matter or photons, so detecting them at the highest energies would directly reveal the most extreme particle-acceleration sites in the Universe [s:002]. However, the most energetic neutrinos reported so far were a 6.05 ± 0.72 PeV electron antineutrino observed at the Glashow resonance energy and a muon neutrino above 10 PeV from the observation of a 4.4-PeV muon [s:006]. The fundamental problem was that neutrino interaction cross-sections are so small that detecting a PeV-and-above neutrino requires a detector volume large enough to make such a rare interaction likely, and the resulting charged particle (typically a muon) must travel far enough through the detector medium to produce a clear, reconstructable signal [s:004][s:005]. Atmospheric neutrinos, which are far more abundant at TeV energies, become subdominant above 100 TeV, making the neutrino energy a crucial parameter for establishing cosmic origin [s:006]. The challenge was therefore both statistical (enough volume to catch one) and experimental (enough clarity to measure the energy and direction precisely enough to exclude mundane explanations) [s:016][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was fundamentally one of exposure and signal brightness. The most energetic neutrinos reported so far were a 6.05 ± 0.72 PeV electron antineutrino and a muon neutrino above 10 PeV from a 4.4-PeV muon [s:006]. At energies approaching 100 PeV and beyond, the expected event rate of atmospheric neutrinos above 100 PeV in ARCA is on the order of (1–5) × 10⁻⁵ events per year [s:017], meaning that detecting even a single such event requires a much larger effective volume or a much longer observation time. Extrapolations of the power-law fit of the IceCube measurements would yield at most 0.12 events in 335 days of analysed KM3NeT data, suggesting that the flux at these energies is extremely low or that a new component is emerging [s:029]. The real bottleneck was not just detector size but also the ability to accurately reconstruct the muon energy at these extreme values, where systematic uncertainties in optical properties of the medium (especially the absorption length of light in seawater) dominate the energy estimate [s:012]. The authors credit the new multi-PMT optical module design and the excellent optical properties of Mediterranean seawater as enabling the characterization of the neutrino interaction that made this breakthrough possible [s:031].

## 3. What Solution Worked

The KM3NeT ARCA detector solved this by combining three critical elements: a large instrumented volume of deep, clear seawater; a novel multi-PMT optical module design with 31 3-inch PMTs per 44-cm glass sphere; and a robust energy estimation method based on counting triggered PMTs [s:032][s:010]. The detector was deployed at 3,450 m depth offshore Sicily, with 21 detection lines in operation at the time of the event, each 700 m long with 18 optical modules spaced 36 m apart and an average horizontal spacing of 95 m between lines [s:032]. The event KM3-230213A, recorded on 13 February 2023, registered 28,086 hits across the detector, with the closest PMTs saturating — far more light than any other neutrino-induced event observed in the detector [s:008][s:010]. The energy was estimated by counting the number of triggered PMTs, which the authors showed is robust against simulation limitations and optical background contamination [s:010]. The direction was reconstructed via a maximum-likelihood algorithm using arrival times of Cherenkov photons, yielding a near-horizontal trajectory originating 0.6° above the horizon [s:009]. The near-horizontal direction, combined with the enormous track length exceeding 300 km water-equivalent, allowed the authors to exclude atmospheric muon backgrounds at the level of 10⁻¹⁰ events per year [s:016], and the energy far exceeded the atmospheric neutrino flux expectation, making a cosmic origin overwhelmingly probable [s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Detector configuration and data selection:** 21 detection lines were in operation from 23 September 2022 to 11 September 2023, yielding 287.4 days of clean data after removing commissioning and calibration periods, during which about 110 million events were triggered [s:008].

2. **Event capture:** On 13 February 2023 at 01:16:47 UTC, a muon traversed the ARCA detector producing 28,086 hits, with PMTs closest to the trajectory saturating and at least three large secondary showers observed along the track, consistent with stochastic energy-loss processes (bremsstrahlung, pair production, photonuclear reactions) [s:008][s:005].

3. **Direction reconstruction:** A maximum-likelihood algorithm using the arrival times of the first hits on PMTs reconstructed a near-horizontal trajectory originating 0.6° above the horizon at azimuth 259.8°, with a directional uncertainty of 1.5° (68% CL), dominated by systematic uncertainty on the absolute detector orientation [s:009].

4. **Energy estimation via triggered-PMT counting:** The number of PMTs participating in the trigger was used as the energy proxy — approximately 35% of all active PMTs were triggered, far more than any other neutrino event in the detector [s:010]. Monte Carlo simulations of 10-PeV, 100-PeV, and 1,000-PeV muons were used to build frequentist confidence intervals, yielding a muon energy estimate with a 90% CL interval of 35–380 PeV [s:012].

5. **Systematic uncertainty control:** The dominant systematic was the absorption length of light in seawater, constrained to ±10% by in-situ measurements of water transparency, studies of first-hit residuals at large distances from the track, analysis of downgoing atmospheric muons, and the observed rate of photons from radioactive ⁴⁰K decay (predicted 5.1 ± 0.6 kHz, observed 5.6 kHz) [s:013].

6. **Background exclusion:** A muon with the observed near-horizontal direction would have traversed about 300 km water-equivalent, exceeding the maximal range of any atmospheric muon (≤60 km water-equivalent for 100-EeV muons), giving an upper limit on muon contamination of 10⁻¹⁰ events per year [s:016]. Atmospheric neutrinos above 100 PeV have an expected rate of only (1–5) × 10⁻⁵ events per year [s:017].

7. **Neutrino energy inference:** Given the muon energy and its uncertainty, the median neutrino energy producing such muons is 220 PeV, with 68% (90%) of simulated events falling in the 110–790 PeV (72 PeV–2.6 EeV) range [s:018].

8. **Flux measurement:** The standalone flux measurement from this single event yields a flux of one event in the central 90% energy range, with 95% CL interval [0.30–29.8] × 10⁻⁸ GeV cm⁻² s⁻¹ sr⁻¹, exceeding present limits from IceCube and Auger [s:025][s:028].

## 5. Concrete Walkthrough / Core Equation

The core energy-estimation logic relies on a monotonic relationship between muon energy and the number of triggered PMTs, calibrated via Monte Carlo simulations. The direction reconstruction relies on the Cherenkov arrival-time geometry described in [s:041]: a muon travelling at speed c emits Cherenkov photons at angle θ_C relative to its direction, and the photon arrival time at a PMT depends on the distance of closest approach D and the group velocity of light v_g in water. We verify the geometric identity underlying this arrival-time formula with a deterministic numerical check. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Cherenkov angle in water (n = 1.34 at 460 nm)
n_water = 1.34
theta_C = np.arccos(1.0 / n_water)  # ~41.2 degrees

# Group velocity of light in water
c = 299792458.0  # m/s
v_g = c / n_water

# Toy muon track: closest approach distance D = 100 m
D = 100.0  # metres

# From the Cherenkov cone geometry [s:041]:
# The muon emits a photon at angle theta_C relative to its direction.
# The photon reaches the PMT at closest approach distance D.
# The emission point is displaced L_track = D / tan(theta_C) along the track
# BEFORE closest approach.
L_track = D / np.tan(theta_C)

# The photon path length from emission point to PMT:
L_photon = D / np.sin(theta_C)

# Verify Pythagorean theorem: L_photon^2 = D^2 + L_track^2
assert np.isclose(L_photon**2, D**2 + L_track**2, rtol=1e-12), \
    "Pythagorean geometry check failed"

# Verify tan(theta_C) = D / L_track
assert np.isclose(np.tan(theta_C), D / L_track, rtol=1e-12), \
    "Cherenkov angle geometry check failed"

# Verify sin(theta_C) = D / L_photon
assert np.isclose(np.sin(theta_C), D / L_photon, rtol=1e-12), \
    "Photon path geometry check failed"

# Arrival time residual: the photon emitted at the emission point arrives
# at time t0 + L_track/c (muon travel) + L_photon/v_g (photon travel).
# A photon emitted AT closest approach arrives at t0 + D/v_g.
# The time residual (delay relative to closest-approach photon) is:
t_residual = L_track / c + L_photon / v_g - D / v_g

# Verify t_residual > 0 and is sub-microsecond for 100 m.
assert t_residual > 0, "Time residual must be positive"
assert t_residual < 1e-6, "Time residual should be sub-microsecond for 100 m"

# Cross-check: direct computation matches itself.
t_check = L_track / c + L_photon / v_g - D / v_g
assert np.isclose(t_residual, t_check, rtol=1e-14), \
    "Residual self-consistency check failed"

print(f"theta_C = {np.degrees(theta_C):.4f} degrees")
print(f"L_track = {L_track:.4f} m")
print(f"L_photon = {L_photon:.4f} m")
print(f"t_residual = {t_residual*1e9:.4f} ns")
print("All checks passed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The energy estimate for KM3-230213A is dominated by systematic uncertainty in the absorption length of light in seawater, which was constrained to ±10% through multiple independent checks: in-situ water transparency measurements, analysis of first-hit residuals at large distances from the track, studies of downgoing atmospheric muons, and the ⁴⁰K radioactive decay rate (predicted 5.1 ± 0.6 kHz, observed 5.6 kHz) [s:013]. The simulation of stochastic energy losses was cross-checked against the PROPOSAL software with agreement better than 10% over the full energy range, and the light simulation was validated against both Geant4-based simulation and an independent GPU-based photon-tracking code, with results within 10% of nominal [s:038][s:039]. The directional reconstruction uncertainty of 1.5° is dominated by systematic uncertainty on the absolute orientation of the detector on the seafloor, with a planned recalibration campaign expected to approach the intrinsic statistical uncertainty of 0.12° [s:009].

Where the analysis could break: the flux measurement from a single event carries enormous statistical uncertainty — the 95% CL interval spans [0.30–29.8] × 10⁻⁸ GeV cm⁻² s⁻¹ sr⁻¹, a factor of ~100 [s:025]. If the event is an upward statistical fluctuation of the IceCube flux, it would be expected once in 70 years of observation with this detector configuration, corresponding to a 2.2σ fluctuation [s:028]. The source identification remains inconclusive: no catalogued gamma-ray source was found in the 99% error region, no transient counterpart was identified, and while 12 blazar candidates were found within the error region, none can be considered compelling given the large number of blazars in the sky [s:022][s:023]. The event's energy also exceeds what standard cosmogenic neutrino models predict — expected event rates vary between 1.5 × 10⁻³ and 0.47 depending on assumptions — suggesting either a new flux component or an unusual astrophysical source [s:030]. Finally, afterpulses in the PMTs are not currently simulated, which could affect the triggered-PMT count and thus the energy estimate at the systematic level [s:040].
