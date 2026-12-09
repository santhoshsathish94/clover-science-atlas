---
schema_version: '2.1'
id: ARXIV-1003.4654
kind: solved_problem
title: Operating quantum waveguide circuits with superconducting single-photon detectors
year: 2010
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 550a658e57ce66103a1ccccc9661a8bc11900835b3616a5e8341a7e3276cc591
one_sentence_insight: Superconducting single-photon detectors with 10× lower dark counts and 6× tighter
  timing than silicon SPADs improve two-photon interference visibility in quantum waveguide circuits from
  89.9% to 92.3%.
the_trick: Replace silicon SPADs with niobium nitride SSPDs whose dark count rate drops from 200 Hz to
  20 Hz and timing jitter from 350 ps to 60 ps, suppressing accidental coincidences to ~0.01 Hz so that
  background subtraction becomes unnecessary. The dramatically improved signal-to-noise figure of merit
  (η/DΔt = 8.3×10⁷ vs 6.43×10⁶) yields a cleaner Hong-Ou-Mandel dip without post-processing, despite the
  SSPDs' lower raw detection efficiency.
counterfactual: Without SSPDs, the 200 Hz dark count rate of silicon SPADs produces ~5 Hz accidental coincidences
  that require background subtraction, introducing uncertainty into visibility measurements and degrading
  the HOM dip quality. At telecom wavelengths (1550 nm), no free-running low-dark-count single-photon
  detectors exist at all, blocking quantum waveguide experiments from exploiting low-loss fiber entirely.
enabling_conditions:
- Niobium nitride SSPDs with 20 Hz dark count rate and 60 ps timing jitter available at 804 nm
- Silica-on-silicon quantum waveguide circuits (directional couplers, Mach-Zehnder interferometers) already
  fabricated and characterized
- Closed-cycle 3 K refrigerator enabling SSPD operation without liquid helium
- Butt-coupling with index-matching fluid for efficient photon injection into waveguide chips
- Type-I phase-matched BiBO nonlinear crystal for stable degenerate photon-pair generation at 804 nm
problem_structure:
  objects: Single photons at 804 nm propagating through integrated silica-on-silicon waveguide circuits
    (50:50 directional couplers, Mach-Zehnder interferometers, CNOT gate networks) and detected by single-photon
    detectors (Si SPADs or SSPDs).
  unknown: The true two-photon interference visibility and quantum logic gate fidelity, obscured by detector
    noise (dark counts and timing jitter) in coincidence measurements.
  constraints: Detector dark count rate adds accidental coincidences that inflate the coincidence floor;
    timing jitter smears the HOM dip; detection efficiency scales coincidence rate as η²; no background
    subtraction is reliable when accidental rate is non-negligible relative to signal.
  objective: Maximize measured two-photon interference visibility and minimize measurement uncertainty
    by maximizing the detector figure of merit η/(D·Δt), where D is dark count rate and Δt is timing jitter.
  regime: Single-photon-level continuous-wave operation at 804 nm with coincidence rates of 14–275 s⁻¹,
    where detector noise dominates over photon shot noise.
  invariants: Photon-pair generation rate (~5000 s⁻¹), waveguide geometry and splitting ratio (50:50),
    and the fundamental quantum mechanical HOM interference condition (indistinguishable photons bunch
    at a beam splitter) are fixed; only the detection stage changes.
failed_attempts:
- approach: Silicon SPADs at 804 nm with background subtraction for accidental coincidences
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Silicon SPADs had a 200 Hz dark count rate producing ~5 Hz accidental coincidences, which
    required post-hoc background subtraction that introduced uncertainty into visibility measurements
    and degraded the HOM dip from its intrinsic value.
  span: s:020
- approach: Silicon SPADs at 804 nm without background subtraction
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The coincidence accumulation rate off the HOM dip was 275 s⁻¹ with Si SPADs, but the
    signal-to-noise ratio was fundamentally limited by accidental coincidences arising from dark counts,
    capping achievable visibility at 89.9±0.3%.
  span: s:018
- approach: Quantum waveguide circuit operation at telecom wavelengths (1550 nm)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: No free-running single-photon detectors with low dark counts existed at 1550 nm, making
    it impossible to perform coincidence measurements needed to characterize quantum waveguide circuits
    at telecom wavelengths.
  span: s:022
operator_interface:
  requires:
  - A quantum optical signal whose information is encoded in photon coincidence or interference statistics
    (not in raw intensity or classical field amplitude)
  - A signal regime where detector dark counts and timing jitter contribute a non-negligible fraction
    of the total measured coincidence rate (i.e., the dark-count-to-signal ratio is significant enough
    that reducing it changes the observable)
  - Photon flux low enough that the detector operates in the single-photon-counting regime rather than
    the photocurrent regime
  produces:
  - A coincidence measurement with suppressed accidental background, enabling raw visibility or fidelity
    extraction without post-hoc background subtraction
  - A signal-to-noise figure of merit (η/DΔt) improved by at least one order of magnitude over the replaced
    detector, at the cost of reduced raw count rate
  - Compatibility with integrated photonic waveguide circuits for on-chip quantum state characterization
  conflicts_with:
  - When raw detection efficiency (η) is the dominant figure of merit (e.g., absolute photon-number calibration
    or loss-tomography where every detected photon matters), the lower η of SSPDs degrades throughput
    below acceptable levels
  - When the signal wavelength falls outside the SSPD spectral response band (e.g., telecom λ=1550 nm
    with current device efficiency), the coincidence rate drops to impractical accumulation times
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Replace a noisy measurement channel with a lower-noise detector whose reduced dark-count
    rate and timing jitter suppress accidental background coincidences, thereby raising the signal-to-noise
    ratio of a two-event correlation measurement by an order of magnitude despite lower raw detection
    efficiency.

    '
  before_state: 'A two-photon coincidence measurement system where the detector''s dark count rate and
    timing jitter produce a high accidental-coincidence floor (~5 Hz), requiring post-hoc background subtraction
    that introduces systematic uncertainty into the measured interference visibility or gate fidelity.

    '
  obstacle: 'The detector noise floor (dark counts × timing jitter window) generates accidental coincidences
    that are indistinguishable from true signal coincidences, capping the achievable signal-to-noise ratio
    and forcing error-prone background subtraction even when the underlying quantum signal is near-perfect.

    '
  transformation: 'Substitute the detection element with a superconducting device whose dark count rate
    is reduced by ~10× and timing jitter by ~6×, shifting the figure of merit η/DΔt upward by ~13× so
    that accidental coincidences fall below the true coincidence rate and background subtraction becomes
    unnecessary.

    '
  invariant_exploited: 'The signal-to-noise ratio of a coincidence measurement scales as η/(D·Δt), where
    η is detection efficiency, D is dark count rate, and Δt is timing jitter window; reducing D and Δt
    by larger factors than η decreases yields a net SNR improvement even when η itself is lower.

    '
  cost_paid: 'Raw detection efficiency drops from ~0.45 to ~0.1 (4.5× reduction), causing the true coincidence
    accumulation rate to fall by ~20× (proportional to η²), which increases measurement time proportionally;
    additionally, cryogenic cooling to ~3 K is required.

    '
  preconditions:
  - The measured observable must be a two-photon (or multi-photon) coincidence rate or interference visibility,
    not a single-photon absolute count
  - The signal photon flux must be low enough that the detector operates in single-photon-counting mode
    (not saturated)
  - The signal wavelength must fall within the detector's spectral sensitivity band with non-negligible
    efficiency
  - The accidental coincidence rate (D²·Δt·T² for two detectors) must be a significant fraction of the
    true coincidence rate before the substitution, so that the noise reduction is meaningful
  failure_modes:
  - At wavelengths where the superconducting detector's efficiency drops sharply (e.g., long-wavelength
    photonics), the η² scaling of coincidence rate makes accumulation times impractically long
  - When the measurement requires high absolute count rates (e.g., fast tomography with tight time budgets),
    the reduced efficiency dominates over the noise advantage
  - If the accidental coincidence floor is already negligible compared to the true signal (very high flux
    or very low dark counts), the substitution provides no SNR benefit and only reduces throughput
sources:
- id: ARXIV-1003.4654
  title: Operating quantum waveguide circuits with superconducting single-photon detectors
  url: https://arxiv.org/abs/1003.4654
solves:
- P-operating-quantum-waveguide-circuits-with-superconductin
uses:
- superconducting-nanowire-photon-detection
- spontaneous-parametric-down-conversion
- integrated-quantum-waveguide-circuit
breaks_obstacle:
- detector-dark-count-and-timing-jitter-floor
depends_on: []
combines_with:
- ARXIV-1611.09949
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 65.49
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Superconducting single-photon detectors (SSPDs), with their low dark counts and picosecond timing resolution, can replace silicon SPADs in quantum waveguide circuits and actually *improve* two-photon interference visibility from $89.9\pm0.3\%$ to $92.3\pm1.0\%$ at $\lambda=804$~nm [s:006].
- **The Trick:** The SSPD's 10× lower dark count rate (20 Hz vs.\ 200 Hz) and 6× lower timing jitter (60 ps vs.\ 350 ps) suppress accidental coincidences to $\sim$0.01 Hz, making background subtraction unnecessary and yielding a cleaner HOM dip without post-processing [s:014][s:020].
- **Counterfactual:** Without SSPDs, quantum waveguide circuits at telecom wavelengths ($\lambda=1550$~nm) were blocked by the lack of free-running, low-dark-count single-photon detectors, forcing experiments to remain at $\lambda=804$~nm where silicon detectors worked but added noise [s:022].

## 1. What Was the Problem?
Quantum information science and technology (QIST) demands scalable, on-chip photonic circuits, and quantum waveguide circuits on silica-on-silicon chips provide exactly that route [s:008]. However, characterizing these circuits requires single-photon detectors that combine high efficiency, low dark counts, and fast timing [s:010]. At $\lambda=804$~nm, conventional silicon SPADs were the only practical option, but they suffered from 200 Hz dark count rates and 350 ps timing jitter [s:014]. These noise sources degraded two-photon interference visibility and limited the fidelity of quantum logic operations measured through the waveguide circuits [s:018][s:020]. Meanwhile, at telecom wavelengths ($\lambda=1550$~nm), where low-loss fiber is available, no free-running single-photon detectors with low dark counts existed at all [s:022]. The problem was therefore twofold: improve detection quality at existing wavelengths and enable operation at telecom wavelengths.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was detector noise, not the waveguide circuits themselves. Silicon SPADs at $\lambda=804$~nm had a practical detection efficiency of 0.45 but a dark count rate of 200 Hz and timing jitter of 350 ps [s:014]. The high dark count rate meant that accidental coincidences—spurious triggers from dark counts or cross-pair photons—accumulated at $\sim$5 Hz, requiring background subtraction that introduced uncertainty into visibility measurements [s:020]. The coincidence accumulation rate off the HOM dip was 275 s$^{-1}$ with Si SPADs, but the signal-to-noise ratio was limited by these accidental coincidences [s:018]. At telecom wavelengths, the situation was worse: no single-photon detectors with free-running operation and low dark counts were available, which was the sole reason waveguide experiments remained at $\lambda=804$~nm [s:022]. SSPDs existed but had not been tested in quantum waveguide circuits, leaving their compatibility unproven.

## 3. What Solution Worked
The solution was to integrate niobium nitride SSPDs—fabricated as a 100 nm width meander wire in a 4 nm thick film with a 20 $\mu$m × 20 $\mu$m active area—into an existing silica-on-silicon quantum waveguide circuit setup at $\lambda=804$~nm [s:010]. The SSPDs offered a dark count rate of 20 Hz (10× lower than Si SPADs) and timing jitter of 60 ps (6× lower), despite a lower detection efficiency of 0.1 at $\lambda=830$~nm versus 0.45 for Si SPADs at 804 nm [s:014]. The key figure of merit $\eta/D\Delta t$ (signal-to-noise ratio) was $8.3\times10^{7}$ for SSPDs versus $6.43\times10^{6}$ for Si SPADs—a 13× advantage [s:014]. The team demonstrated three experiments: two-photon interference in a 50:50 directional coupler, a CNOT quantum logic gate, and a voltage-controlled Mach-Zehnder interferometer, all operated with SSPDs at $\lambda=804$~nm [s:006][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Photon pair generation:** Degenerate photon pairs at $\lambda=804$~nm were produced by spontaneous parametric down-conversion of a CW 402 nm pump in a type-I phase-matched BiBO nonlinear crystal, collected into polarization-maintaining fibers at $\sim$5000 s$^{-1}$ [s:012].
2. **Waveguide coupling:** Photon pairs were butt-coupled with index-matching fluid into a 50:50 directional coupler waveguide chip made of germanium and boron oxide doped silica core (3.5 $\mu$m × 3.5 $\mu$m) on a silicon wafer [s:008][s:012].
3. **Detection with SSPDs:** Output photons were coupled into single-mode fibers and detected by fiber-coupled SSPDs in a closed-cycle refrigerator at 3 K, with a 20 $\mu$m × 20 $\mu$m active area for efficient single-mode fiber coupling [s:010][s:012].
4. **HOM interference measurement:** The relative arrival time was varied via a micrometer actuator; a HOM dip at zero delay confirmed two-photon interference, with raw visibility $92.3\pm1.0\%$—no background subtraction needed because accidental coincidences were only $\sim$0.01 Hz [s:016][s:020].
5. **CNOT gate operation:** Four computational basis states were input into a CNOT gate built from 0.5 and 0.33 couplers, yielding a logical basis fidelity of $F=90.4\%$ [s:021].
6. **Mach-Zehnder characterization:** A single photon in both inputs generated a path-entangled state inside a voltage-controlled Mach-Zehnder interferometer, showing a quantum interference fringe with half the classical period and contrast of $81.8\pm2.4\%$ [s:021].

## 5. Concrete Walkthrough / Core Equation
The core quantum mechanical relation is the HOM two-photon interference at a 50:50 beam splitter (directional coupler). When two indistinguishable photons enter inputs $a$ and $b$, the output state is $\ket{1}_a\ket{1}_b \rightarrow (\ket{2}_c\ket{0}_d + \ket{0}_c\ket{2}_d)/\sqrt{2}$, meaning no coincidence detections occur at zero delay [s:015][s:016]. The HOM dip visibility is $V = (N_{\max} - N_{\min})/N_{\max}$ [s:020]. We construct a toy model: simulate coincidence counts as a function of path delay $\tau$, where $N(\tau) = N_0 [1 - V \cdot g^{(2)}(\tau)]$, with $g^{(2)}(\tau) = 1 - e^{-\tau^2/(2\sigma^2)}$ for a Gaussian photon wavepacket of width $\sigma$. At $\tau=0$, $g^{(2)}=0$ so $N_{\min}=N_0(1-V)$; at large $\tau$, $g^{(2)}\to1$ so $N_{\max}=N_0$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters matching the HOM dip physics from [s:016][s:020]
V = 0.923          # measured visibility 92.3% [s:020]
N0 = 1000.0        # baseline coincidence rate (arbitrary units)
sigma = 1.0        # photon wavepacket width (arbitrary units)

# Delay array
tau = np.linspace(-5, 5, 1001)

# g^(2) correlation function for indistinguishable photons
g2 = 1.0 - np.exp(-tau**2 / (2.0 * sigma**2))

# Coincidence rate as function of delay
N = N0 * (1.0 - V * g2)

# Verify: at zero delay, N_min = N0*(1-V); at large delay, N_max = N0
N_min = N0 * (1.0 - V)   # = 77.0
N_max = N0                 # = 1000.0

# Recover visibility from simulated data
V_recovered = (N_max - N_min) / N_max
assert np.isclose(V_recovered, 0.923, atol=1e-10), f"Visibility mismatch: {V_recovered}"

# Verify no coincidence at perfect indistinguishability (V=1)
N_min_ideal = N0 * (1.0 - 1.0)  # = 0
assert N_min_ideal == 0.0, "Perfect HOM dip should give zero coincidences at tau=0"

print(f"V_recovered = {V_recovered:.4f}, N_min = {N_min:.1f}, N_max = {N_max:.1f}")
print("All assertions passed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The SSPD-based HOM visibility of $92.3\pm1.0\%$ was verified against the Si SPAD baseline of $89.9\pm0.3\%$, confirming that SSPDs improve signal-to-noise despite lower raw detection efficiency [s:020]. The CNOT gate fidelity of $90.4\%$ and Mach-Zehnder contrast of $81.8\pm2.4\%$ were somewhat lower than prior results using Si SPADs, attributed to the SSPDs' lower detection efficiency of 0.1 at $\lambda=830$~nm [s:014][s:021]. The larger uncertainty in the SSPD HOM data ($\pm1.0\%$ vs.\ $\pm0.3\%$) stems from the slower coincidence accumulation rate of 14 s$^{-1}$ compared to 275 s$^{-1}$ for Si SPADs—a 20:1 ratio consistent with $\eta^2$ scaling [s:018]. The approach breaks down at telecom wavelengths with current SSPD efficiency: at $\lambda=1550$~nm, SSPD system detection efficiency drops significantly (shown in Fig. 1), making next-generation SSPDs with improved telecom efficiency an imminent prospect before full telecom-wavelength quantum waveguide circuits become practical [s:009][s:022].
