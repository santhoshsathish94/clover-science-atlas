---
schema_version: '2.1'
id: ARXIV-1510.06499
kind: solved_problem
title: Near-optimal single-photon sources in the solid state
year: 2016
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c1e9070aeaa6b87e7135619dcde3c033932127fbe5567e7f6e6ebc3c19d488d6
raw_observation:
  what_was_getting_in_the_way: Charge noise from nearby semiconductor surfaces spectrally jittered quantum-dot
    emission, destroying photon indistinguishability, while parametric down-conversion sources traded
    brightness for single-photon purity because they intrinsically produced multiphoton events [s:003].
    No existing technology could deliver near-unity indistinguishability, pure single-photons, and high
    brightness simultaneously [s:003].
  what_changed: The authors embedded quantum dots in electrically gated micropillar cavities with an n-i-p
    diode, enabling deterministic Stark tuning of the QD transition into cavity resonance while the gate
    voltage stabilized the local charge environment and suppressed charge noise [s:006].
  what_moved: Under strictly resonant excitation, indistinguishability reached M=0.9956±0.0045 with g(2)(0)=0.0028±0.0012,
    and brightness was enhanced by a factor of 20 compared to state-of-the-art SPDC sources [s:016].
one_sentence_insight: Embedding quantum dots in gated, electrically tunable micropillar cavities eliminates
  charge noise and enables Purcell-enhanced resonant excitation, simultaneously achieving near-perfect
  single-photon purity, indistinguishability, and brightness.
the_trick: A planar λ-cavity with an n-i-p diode allows in-situ electrical Stark tuning to position the
  QD exciton precisely into the cavity resonance while the gate voltage stabilizes the charge environment,
  removing the low-frequency charge noise that plagued earlier open-surface QD designs [s:006]. The Purcell
  enhancement (Fp=7.6) then shortens the radiative lifetime to 150 ps, making the emission faster than
  charge-noise fluctuations can act, so the photon frequency stays sharp enough for near-perfect two-photon
  interference.
counterfactual: Without the electrical gating, charge noise from surface states would continue to spectrally
  jitter the QD emission, preventing the near-unity indistinguishability observed under resonant excitation,
  as prior non-gated devices remained limited to ~80% indistinguishability at reduced brightness [s:005].
  The fundamental trade-off between purity, indistinguishability, and brightness would persist with no
  path to simultaneous optimization.
enabling_conditions:
- Planar λ-cavity with n-i-p diode doping enabling gate-voltage control of the local electrostatic environment
  around the quantum dot
- Advanced in-situ lithography achieving QD positioning within 50 nm of pillar center and 0.5 nm spectral
  accuracy for deterministic QD-cavity alignment
- Purcell factor Fp≥7.6 shortening radiative lifetime to 150 ps, pushing emission faster than charge-noise
  dephasing timescales
- Strictly resonant excitation with shaped 15 ps pulses and ~10⁵ scattered-laser extinction ratio enabling
  near-perfect indistinguishability
- Cryogenic operation at 4 K maintaining exciton coherence
problem_structure:
  objects: Semiconductor quantum dots (InGaAs in GaAs/AlGaAs), photonic micropillar cavities with distributed
    Bragg reflectors, n-i-p electrical gate structure, and single photons propagating through fiber-based
    interferometric setups.
  unknown: The simultaneous optimization of three figures of merit—photon indistinguishability M, single-photon
    purity g(2)(0), and source brightness β·ηout·px—under a single operating condition.
  constraints: Charge noise from surface states introduces low-frequency spectral jitter; Purcell enhancement
    trades off against polarization rotation efficiency governed by exciton fine structure splitting (15
    µeV); brightness is bounded by β=Fp/(Fp+1), out-coupling ηout, and occupation factor px; cryogenic
    operation at 4 K is required.
  objective: Maximize indistinguishability M toward unity while driving g(2)(0) toward zero and brightness
    toward its theoretical maximum, all simultaneously in one device.
  regime: Solid-state quantum emitter regime at cryogenic temperatures, with cavity QED Purcell enhancement
    (Fp~7–10) and sub-nanosecond radiative lifetimes competing against microelectronvolt-scale charge-noise
    spectral diffusion.
  invariants: The fundamental relation β=Fp/(Fp+1) linking Purcell factor to cavity-mode fraction; the
    exciton fine structure splitting as a fixed material property limiting polarization rotation; the
    requirement that emission rate exceed charge-noise bandwidth for indistinguishability.
failed_attempts:
- approach: Quantum dot-based nanowire sources without surface passivation or electrical gating
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Significant charge noise at the nanowire surface spectrally jittered the QD emission,
    preventing high photon indistinguishability despite the nanowire geometry's potential for efficient
    photon extraction [s:005].
  span: s:005
- approach: QDs in micropillar cavities with non-resonant excitation and trap-filling via additional laser
    light
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Purcell-enhanced spontaneous emission achieved 80% indistinguishability at 40–50% brightness,
    but required filling traps around the QDs using additional non-resonant excitation—a technique not
    equally effective across all devices and unable to reach high indistinguishability at maximum brightness
    [s:005].
  span: s:005
- approach: Resonant fluorescence in planar QD structures without cavity integration
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Resonant fluorescence achieved near-unity indistinguishability but lacked efficient photon
    extraction, leaving brightness too low for practical scaling of quantum communication or photonic
    computing protocols [s:005].
  span: s:005
- approach: Parametric down-conversion (SPDC) sources
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: SPDC sources achieved the best indistinguishability but intrinsically produced multiphoton
    events from their probabilistic pair-generation process, forcing operation at very low brightness
    to maintain single-photon purity—a fundamental trade-off with no escape within the SPDC framework
    [s:003].
  span: s:003
operator_interface:
  requires:
  - A confined emitter whose spectral stability is limited by low-frequency environmental charge fluctuations
  - A resonant cavity mode spectrally tunable to match the emitter transition
  - An electrical gate structure capable of stabilizing the local charge environment around the emitter
  - A Purcell-enhanced cavity with known beta-factor enabling extraction efficiency calculation
  produces:
  - Near-unity indistinguishability (M > 0.99) of emitted quanta under resonant driving
  - Near-perfect single-quantum purity (g2(0) < 0.003) simultaneously with high brightness
  - Deterministic spectral alignment between emitter and cavity mode with sub-nm accuracy
  conflicts_with:
  - Fine-structure splitting large relative to Purcell-enhanced coupling, restricting polarization rotation
    efficiency and limiting brightness
  - Environments where electrical gating is incompatible with the emitter material or operating conditions
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Embed a noisy quantum emitter in an electrically gated resonant cavity that simultaneously
    suppresses low-frequency environmental charge fluctuations (the dominant noise source) and enhances
    the desired emission channel via Purcell effect, converting a multi-objective trade-off (purity vs.
    indistinguishability vs. brightness) into a single-device solution by orthogonally addressing each
    degradation mechanism.

    '
  before_state: 'A confined emitter coupled to a lossy or uncontrolled electromagnetic environment, where
    low-frequency charge noise from nearby surfaces causes spectral jitter degrading emitted-quanta indistinguishability,
    and where alternative sources (parametric processes) intrinsically produce multi-quantum events forcing
    low brightness to maintain single-quantum purity.

    '
  obstacle: 'Charge noise from surface states induces low-frequency spectral diffusion in the emitter,
    destroying phase coherence between successive emissions. Simultaneously, the fundamental trade-off
    between single-quantum purity and brightness in probabilistic sources prevents achieving both near-unity
    indistinguishability and high extraction efficiency in any single device.

    '
  transformation: '(1) Enclose the emitter in a doped planar cavity forming a gated diode structure that
    electrostatically pins the local charge environment, eliminating surface-state charge noise. (2) Apply
    electrical Stark tuning to deterministically align the emitter transition with the cavity resonance.
    (3) Exploit Purcell enhancement (Fp = 7.6) to accelerate radiative decay into the cavity mode, spectrally
    narrowing emission beyond the residual noise bandwidth and enhancing beta-factor to 0.88. (4) Switch
    to strictly resonant excitation with polarization-selective coupling to eliminate re-excitation-induced
    multiphoton events.

    '
  invariant_exploited: 'The Purcell factor Fp = tau_bulk / tau_cavity - 1 spectrally narrows the emission
    linewidth by the same factor, pushing the emitter linewidth above the corner frequency of 1/f charge
    noise (>50 kHz), where dephasing is negligible. The beta-factor identity beta = Fp/(Fp+1) guarantees
    that a sufficiently large Fp routes most emission into the cavity mode, making extraction efficiency
    deterministic rather than probabilistic.

    '
  cost_paid: 'Resonant excitation reduces brightness from 0.65 to 0.16 due to polarization rotation limited
    by exciton fine-structure splitting (15 µeV) relative to the Purcell-enhanced coupling, yielding an
    H-emitting occupation factor of only 0.23 at pi-pulse. Cryogenic operation at 4 K is required. Deterministic
    fabrication with sub-50 nm emitter positioning and 0.5 nm spectral accuracy is needed for reproducibility.

    '
  preconditions:
  - Emitter must have a dipole-allowed transition spectrally tunable via DC or low-frequency electric
    field (Stark effect)
  - Cavity must support a mode with sufficiently high Q/V ratio to achieve Purcell factor >> 1
  - Charge noise spectrum must be predominantly low-frequency (< 50 kHz) so that Purcell-broadened linewidth
    exceeds the noise bandwidth
  - Emitter-cavity spectral detuning must be correctable within the tuning range of the electrical gate
  failure_modes:
  - Fine-structure splitting large relative to Purcell-enhanced coupling prevents efficient polarization
    rotation, capping brightness at low values even under resonant excitation
  - Charge noise with significant high-frequency components (> 50 kHz) would not be suppressed by Purcell
    spectral narrowing alone, requiring additional gating bandwidth
  - Inability to deterministically position emitter within ~50 nm of cavity field maximum reduces beta-factor
    and Purcell enhancement below the threshold needed for near-unity indistinguishability
  - Spectral diffusion from two-level-system defects in the cavity mirrors (rather than emitter charge
    noise) would remain unaddressed by the gate structure
sources:
- id: ARXIV-1510.06499
  title: Near-optimal single-photon sources in the solid state
  url: https://doi.org/10.1038/nphoton.2016.23
solves:
- P-near-optimal-single-photon-sources-in-the-solid-state
uses:
- charge-state-probe-verification
breaks_obstacle:
- charge-noise-decoherence-in-confined-emitters
- purity-brightness-tradeoff-in-single-photon-sources
depends_on: []
combines_with:
- PMC-12095036
provenance:
  memory_snapshot_sha: 34e8cabd23fe
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 66.72
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Charge noise induced by nearby surfaces in semiconductor quantum dots degraded photon indistinguishability, while parametric down-conversion sources, despite high indistinguishability, intrinsically generated multiphoton events forcing very low brightness to maintain single-photon purity [s:003]. No technology had simultaneously delivered near-unity indistinguishability, pure single-photons, and high brightness [s:003].
- **What Changed:** The authors fabricated quantum dots embedded in electrically controlled micropillar cavities with a doped n-i-p diode structure, enabling deterministic Stark tuning of the QD transition into resonance with the cavity mode while simultaneously suppressing charge noise through gate-voltage control of the local electrostatic environment [s:006].
- **What Moved:** Under strictly resonant excitation, indistinguishability reached M=0.9956±0.0045 with g(2)(0)=0.0028±0.0012, and brightness was enhanced by a factor of 20 compared to state-of-the-art SPDC sources [s:016].
- **One-Sentence Insight:** Embedding quantum dots in gated, electrically tunable micropillar cavities eliminates charge noise and enables Purcell-enhanced resonant excitation, simultaneously achieving near-perfect single-photon purity, indistinguishability, and brightness [s:016].
- **The Trick:** A planar λ-cavity with an n-i-p diode allows in-situ electrical Stark tuning to position the QD exciton precisely into the cavity resonance while the gate voltage stabilizes the charge environment, removing the low-frequency charge noise that plagued earlier open-surface QD designs [s:006].
- **Counterfactual:** Without the electrical gating, charge noise from surface states would continue to spectrally jitter the QD emission, preventing the near-unity indistinguishability observed under resonant excitation, as prior non-gated devices remained limited to ~80% indistinguishability at reduced brightness [s:005].

## 1. What Was the Problem?

Scaling quantum technologies—quantum communication networks, photonic quantum computing, boson sampling—demands on-demand sources producing highly indistinguishable, pure single-photons at high brightness simultaneously [s:003]. The transfer rate of quantum communications scales exponentially with photon number over long distances, and boson sampling advantages scale exponentially with increasing photon number, making source efficiency and quality critical bottlenecks [s:004]. Semiconductor quantum dots in photonic structures offer ultrabright single-photon emission, but charge noise from nearby surfaces degrades photon indistinguishability [s:003]. Meanwhile, parametric down-conversion sources achieve the best indistinguishability but intrinsically produce multiphoton events, forcing operation at very low brightness to maintain single-photon purity [s:003]. No existing technology could deliver near-unity indistinguishability and pure single-photons with high brightness in a single device [s:003]. The challenge was to overcome this fundamental trade-off between purity, indistinguishability, and brightness in a scalable solid-state platform [s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Quantum dot-based nanowire sources had not achieved high photon indistinguishability, likely due to significant charge noise at the wire surface [s:005]. For QDs in micropillar cavities, Purcell-enhanced spontaneous emission demonstrated 80% indistinguishability at 40–50% brightness, but these results required filling traps around the QDs using additional non-resonant excitation—a technique not equally effective across all devices and unable to reach high indistinguishability at maximum brightness [s:005]. Resonant fluorescence in planar QD structures achieved near-unity indistinguishability but lacked efficient photon extraction [s:005]. Charge noise in gated structures was shown to occur at low frequency, with negligible dephasing at generation frequencies above 50 kHz [s:005]. The core bottleneck was that prior approaches could not simultaneously control the charge environment and maintain efficient cavity coupling, leaving a persistent gap between indistinguishability and brightness [s:015].

## 3. What Solution Worked

The authors fabricated quantum dots embedded in electrically controlled micropillar cavities using a planar λ-cavity with an InGaAs QD layer surrounded by GaAs/Al₀.₉Ga₀.₁As distributed Bragg reflectors, doped to form an effective n-i-p diode structure [s:006]. Advanced in-situ lithography positioned the QD within 50 nm of the pillar center and spectrally adjusted the cavity resonance to the QD transition with 0.5 nm accuracy [s:006]. Under non-resonant excitation, the devices achieved a Purcell factor Fp=7.6, single-photon purity g(2)(0)=0.024±0.007, brightness of 0.65±0.07, and indistinguishability M=0.78±0.07 [s:007][s:008][s:010]. Under strictly resonant excitation with shaped 15 ps laser pulses coupled through the cavity mode, the devices reached g(2)(0)=0.0028±0.0012 and indistinguishability M=0.9956±0.0045, with brightness of 0.16±0.02 in crossed-polarization detection [s:013][s:014]. The electrical control of the charge environment was the key enabler, allowing deterministic fabrication and reproducible device performance [s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Device fabrication with electrical gating:** A planar λ-cavity embedding an InGaAs QD layer was surrounded by GaAs/Al₀.₉Ga₀.₁As distributed Bragg reflectors and doped to form an n-i-p diode structure, with a Fermi level positioned around the QD while minimizing free carrier losses in the mirrors [s:006]. A single micropillar was connected to a surrounding circular frame by four 1.5 µm wide wires, with the top p-contact on a large mesa and n-contact on the back [s:006].

2. **Deterministic QD-cavity alignment:** Advanced in-situ lithography positioned the QD within 50 nm of the pillar center and spectrally adjusted the cavity resonance to the QD transition with 0.5 nm spectral accuracy, enabling full control of QD-cavity coupling [s:006].

3. **Electrical Stark tuning:** Applying an electrical bias tuned the QD resonance to the cavity mode, shortening the radiative lifetime down to 150 ps, corresponding to a Purcell factor Fp=7.6 relative to a bulk QD exciton lifetime of ~1.3 ns [s:007].

4. **Charge noise suppression:** The gated structure controlled the charge environment around the QD, eliminating the low-frequency charge noise that had limited indistinguishability in prior non-gated devices [s:005][s:011].

5. **Non-resonant excitation performance:** Under 3-picosecond pulsed non-resonant excitation at 890 nm, the device achieved g(2)(0)=0.024±0.007, brightness of 0.65±0.07 (consistent with px=1, β=0.88, ηout=0.70), and indistinguishability M=0.78±0.07, reaching the theoretical limit predicted by Kiraz et al. for the reported Purcell enhancement [s:007][s:008][s:010][s:011].

6. **Resonant excitation for near-perfect indistinguishability:** Shaped 15 ps laser pulses were coupled through the cavity mode with polarization set along one cavity axis (V), creating a coherent superposition of exciton states that evolved toward the orthogonal state coupled to the H-polarized cavity mode [s:012]. Emission was collected in orthogonal H polarization with a scattered laser extinction ratio of ~10⁵ [s:012].

7. **Resonant excitation results:** Under resonant excitation, the device achieved g(2)(0)=0.0028±0.0012 and indistinguishability M=0.9956±0.0045 (0.989±0.004 without g(2) correction), with brightness of 0.16±0.02 in crossed-polarization detection [s:013][s:014]. The reduced brightness arose from polarization rotation limited by exciton fine structure splitting (15 µeV) and Purcell factor FP=9.8, yielding an H-emitting exciton occupation factor pX of 0.23 at π-pulse [s:014].

8. **Brightness enhancement potential:** Implementing side excitation through the lateral 1D wires would bring source brightness to 0.65 while maintaining all other characteristics, demonstrating the scalability of the approach [s:014].

## 5. Concrete Walkthrough / Core Equation

The brightness of the source is defined as β·ηout·px, where β=Fp/(Fp+1) is the fraction of emission into the cavity mode, ηout=κtop/κ is the out-coupling efficiency, and px is the QD state occupation factor [s:008]. For QD1 under non-resonant excitation, the measured brightness was 0.65±0.07, consistent with px=1, β=0.88, and ηout=0.70 [s:008]. The Purcell factor Fp=7.6 was derived from a measured radiative lifetime of 150 ps compared to a bulk QD exciton lifetime of ~1.3 ns [s:007]. Let us verify the consistency of these values using the fundamental relation β=Fp/(Fp+1) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Measured values from [s:007] and [s:008]
Fp_measured = 7.6  # Purcell factor
lifetime_measured = 150e-12  # 150 ps
lifetime_bulk = 1.3e-9  # ~1.3 ns

# Verify Purcell factor from lifetime ratio
Fp_from_lifetime = lifetime_bulk / lifetime_measured - 1  # Fp = (tau_bulk/tau_cav) - 1

# Calculate beta from Fp
beta_calc = Fp_measured / (Fp_measured + 1)

# Measured parameters
px = 1.0  # occupation factor at saturation
eta_out = 0.70  # out-coupling efficiency

# Calculate brightness
brightness_calc = beta_calc * eta_out * px
brightness_measured = 0.65  # from [s:008]

# Verify consistency
assert abs(Fp_from_lifetime - Fp_measured) < 0.5, f"Purcell factor mismatch: {Fp_from_lifetime} vs {Fp_measured}"
assert abs(beta_calc - 0.88) < 0.02, f"Beta mismatch: {beta_calc} vs 0.88"
assert abs(brightness_calc - brightness_measured) < 0.05, f"Brightness mismatch: {brightness_calc} vs {brightness_measured}"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The indistinguishability measurements were verified using Hong-Ou-Mandel interference, where successively emitted photons were temporally overlapped using a fiber beam splitter and delay line, then sent to a free-space HOM interferometer with two single-photon detectors measuring correlation events [s:009]. Under resonant excitation, the vanishing count at zero delay in the HOM histograms confirmed near-perfect two-photon coalescence [s:013]. As a control test, repeating the experiment with photons prepared in cross polarization—a fully distinguishable condition—yielded vanishing interference with M=0.057±0.084, confirming the measurement validity [s:013]. The non-resonant indistinguishability of M=0.78±0.07 matched the theoretical limit predicted by Kiraz et al. for the reported Purcell enhancement, supporting the assumption that charge noise was efficiently cancelled [s:011]. However, the resonant-excitation brightness of 0.16±0.02 is limited by polarization rotation constrained by exciton fine structure splitting (15 µeV) and strong Purcell effect in the V mode, yielding an H-emitting exciton occupation factor of only 0.23 at π-pulse [s:014]. The approach breaks down when fine structure splitting is large relative to the Purcell-enhanced coupling, restricting polarization rotation efficiency [s:014]. Additionally, the devices require cryogenic operation at 4K [s:007], and scalability depends on the deterministic fabrication process maintaining QD-cavity alignment across multiple devices [s:017].
