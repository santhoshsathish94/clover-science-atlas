---
schema_version: '2.1'
id: ARXIV-2205.03309
kind: solved_problem
title: Direct observation of photon bound states using a single artificial atom
year: 2022
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: c39d923468c49b636ef8956228bc2ac17e7f0ebf39f63ab00366b8bdf5db3ed9
one_sentence_insight: A single quantum dot in a near-unity-beta microcavity binds
  two incoming photons into a temporal bound state, directly observed via photon-number-resolved
  delay measurements.
the_trick: Tune a quantum dot into a high-finesse one-sided open Fabry–Pérot cavity
  so the Purcell-enhanced decay rate Γ dominates all loss channels (β = 0.934), making
  the emitter a deterministic, strongly nonlinear scatterer. Then use photon-number-resolved
  Hanbury Brown–Twiss detection with superconducting nanowire detectors to separate
  the distinct scattering delays and pulse-width ratios for one-, two-, and three-photon
  components, revealing the bound-state fingerprint.
counterfactual: Without near-unity β, most photons would leak into loss channels rather
  than interacting with the emitter, washing out the photon-number-dependent nonlinear
  response. Without photon-number-resolved detection, the distinct delays for one-,
  two-, and three-photon components would average together, erasing the bound-state
  signature entirely.
enabling_conditions:
- Near-unity beta-factor (β = 0.934) achieved by lateral nano-positioning of the quantum
  dot relative to the cavity optical axis
- Open-access tunable Fabry–Pérot microcavity with bottom DBR mirror nearly 100% reflective
  (κ_loss/(2π) ≤ 0.72 GHz)
- InGaAs quantum dot in n-i-p diode heterostructure enabling DC-Stark tuning into
  resonance
- Weak coherent Gaussian pulses with average photon number n̄ ≪ 1 to stay in the unsaturated
  regime (n̄_c = 0.1338)
- Superconducting nanowire single-photon detectors providing photon-number resolution
  in HBT geometry
- Cryogenic operation with ultra-low-loss optics and precise spectral tuning of cavity
  and emitter
problem_structure:
  objects: A single two-level quantum emitter (quantum dot) coupled to a one-sided
    open Fabry–Pérot microcavity mode; incoming weak coherent Gaussian optical pulses;
    photon-number-resolved detection operators (G^(1), G^(2), G^(3) correlation functions).
  unknown: The photon-number-resolved Wigner delay (group delay) and pulse-width ratio
    for one-, two-, and three-photon scattering components, which encode the presence
    or absence of photon–photon bound states mediated by the emitter.
  constraints: The emitter must saturate at sub-photon-per-lifetime powers (n̄ ≪ n̄_c
    = 1/(8β)); β must be near unity so cavity decay is channeled through the emitter;
    the emitter linewidth γ must be much smaller than the Purcell-enhanced rate Γ;
    the bare cavity Wigner delay must be independently characterized and subtracted;
    input pulses must be longer than the emitter lifetime (σΓ ≫ 1) to stay in the
    Gaussian approximation regime.
  objective: Resolve photon-number-dependent scattering delays and pulse-shape distortions
    that match analytical predictions from the single-photon and two-photon scattering
    matrices derived from the Jaynes–Cummings Hamiltonian, confirming a temporal photonic
    bound state.
  regime: Strong-coupling cavity QED in the weak-excitation limit (n̄ ≪ 1), near-unity
    β regime, resonant excitation, cryogenic temperatures, single artificial atom
    in a confined optical mode.
  invariants: The total cavity loss rate κ, the Purcell-enhanced decay rate Γ, the
    coupling rate g, and the β-factor are fixed by cavity-emitter geometry and remain
    constant during measurement; the bare cavity Wigner delay Δτ_C = 4/κ serves as
    a fixed reference for subtracting non-interacting contributions.
failed_attempts:
- approach: Two-sided cavity geometry for photon–photon interaction
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: In a two-sided cavity, half the light escapes through the back mirror
    without ever encountering the atom, diluting the nonlinear interaction and preventing
    the β-factor from approaching unity, which is essential for strong photon–photon
    coupling mediated by a single emitter.
  span: s:011
- approach: Detection without photon-number resolution (standard HBT without number-resolving
    detectors)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without photon-number resolution, the distinct scattering delays
    for one-, two-, and three-photon components would be averaged together in the
    measurement, erasing the bound-state fingerprint that manifests as progressively
    shorter delays for higher photon numbers.
  span: s:022
- approach: Operating with emitter linewidth γ comparable to or larger than the Purcell-enhanced
    rate Γ
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The bound-state mechanism requires γ ≪ Γ so that the emitter acts
    as a strongly nonlinear scatterer; if γ is too large, the photon–photon interaction
    is weakened relative to cavity loss and the nonlinear response fades into the
    linear regime.
  span: s:016
operator_interface:
  requires:
  - A two-level quantum scatterer coupled to a confined mode with near-unity branching
    ratio β → 1 (β ≳ 0.9)
  - Input signal in the weak-excitation regime (mean quanta per pulse n̄ ≪ n̄_c =
    1/(8β))
  - Detection capable of resolving individual quanta (photon-number-resolved or equivalent)
  - Emitter linewidth γ ≪ Purcell-enhanced decay rate Γ, with cavity loss κ well-characterized
    for background subtraction
  produces:
  - Photon-number-resolved group delays and pulse-width ratios distinguishing single-,
    two-, and three-quantum scattering components
  - Analytical scattering-matrix predictions (delays, correlations) parameterized
    by Γ and κ
  - A verified bound-state signature (shorter delay for correlated pairs than for
    single quanta)
  conflicts_with:
  - Input pulse duration too short (σΓ ≲ 1) causing higher-order spectral distortion
    beyond Gaussian approximation
  - Mean excitation number n̄ approaching or exceeding saturation threshold n̄_c =
    1/(8β), washing out nonlinear response
  - Branching ratio β significantly below unity, reducing effective interaction strength
    relative to loss
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Confining a propagating field into a single-mode resonator coupled
    to a saturable two-level scatterer with near-unity emission branching ratio converts
    linear propagation into a strongly nonlinear, photon-number-dependent scattering
    channel whose distinct temporal signatures are resolvable via number-resolved
    detection.

    '
  before_state: 'A weak coherent field of indistinguishable quanta propagating through
    a linear, low-loss channel where each quantum scatters independently and identically,
    producing no measurable interaction between quanta.

    '
  obstacle: 'Parallel loss channels (β ≪ 1) dilute the interaction so that most quanta
    bypass the nonlinear scatterer entirely, and number-blind detection averages distinct
    multi-quantum responses into a single indistinguishable signal, erasing any bound-state
    or correlation fingerprint.

    '
  transformation: '(1) Confine the field into a single-mode open resonator with one
    mirror nearly opaque so that the branching ratio β = Γ/(Γ + κ_loss) approaches
    unity, forcing essentially every quantum through the two-level scatterer. (2)
    Operate in the weak-excitation regime (n̄ ≪ n̄_c) so the scatterer remains in
    the few-quantum nonlinear response. (3) Apply number-resolved correlation detection
    (G^(1), G^(2), G^(3)) to decompose the scattered output into photon-number-resolved
    delay and pulse-width components, each matching a distinct pole of the multi-quantum
    scattering matrix.

    '
  invariant_exploited: 'The two-level system''s saturation nonlinearity: once a single
    quantum occupies the emitter, subsequent quanta scatter differently (phase-shifted,
    delayed), creating a photon-number-dependent effective potential. The poles of
    the one- and two-quantum scattering matrices (at −iΓ/2 and λ_±) encode distinct
    group delays that are invariant under the scattering process and directly observable
    in the temporal domain.

    '
  cost_paid: 'Requires cryogenic operation, ultra-high-finesse low-loss optics, precise
    spectral tuning of emitter to cavity resonance, and nanometer-scale positioning
    accuracy. The weak-excitation constraint (n̄ ≪ 1/(8β)) limits throughput to the
    single-quantum-per-pulse regime. Detection requires photon-number-resolving hardware
    with sub-picosecond timing resolution.

    '
  preconditions:
  - A two-level quantum system with resolvable transition frequency tunable into resonance
    with a confined mode
  - Cavity branching ratio β close to unity (β ≳ 0.9) so that loss channels are negligible
  - Emitter linewidth γ much smaller than Purcell-enhanced rate Γ (γ ≪ Γ)
  - Input pulse bandwidth narrow enough that σΓ ≫ 1 (adiabatic/Gaussian approximation
    valid)
  - Detection system capable of resolving individual quanta and their arrival-time
    correlations
  failure_modes:
  - If β drops below ~0.5, parallel loss dominates and the nonlinear interaction is
    washed out; multi-quantum delays converge to the linear limit
  - If n̄ ≥ n̄_c = 1/(8β), the emitter saturates and higher-photon-number components
    become indistinguishable from the classical linear response
  - If the input pulse is too broadband (σΓ ≲ 1), the Gaussian-pulse approximation
    breaks down and higher-order spectral distortion corrupts delay extraction
  - If emitter spectral diffusion or dephasing broadens γ beyond Γ, the Purcell advantage
    is lost and the scattering matrix poles shift unpredictably
sources:
- id: ARXIV-2205.03309
  title: Direct observation of photon bound states using a single artificial atom
  url: https://arxiv.org/abs/2205.03309
solves:
- P-direct-observation-of-photon-bound-states-using-a-single
uses:
- purcell_enhanced_emitter_cavity_coupling
- photon_number_resolved_correlation_detection
- resonant_scattering_matrix_analysis
breaks_obstacle:
- weak_nonlinearity_from_parallel_loss_channels
- photon_number_blind_detection_averaging
depends_on: []
combines_with:
- ARXIV-1904.12693
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 52.32
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A single two-level quantum dot coupled to a one-sided microcavity with near-unity β-factor acts as a deterministic, strongly nonlinear scatterer that binds two incoming photons into a temporal bound state, directly observable via photon-number-resolved delay and correlation measurements [s:011][s:012][s:024].
- **The Trick:** Tune a quantum dot into a high-finesse open Fabry–Pérot cavity so that the Purcell-enhanced decay rate Γ dominates all other loss channels (β = 0.934), then use photon-number-resolved Hanbury Brown–Twiss detection to separate the distinct scattering delays and pulse-width ratios for one-, two-, and three-photon components [s:012][s:024].
- **Counterfactual:** Without near-unity β, most photons would leak into loss channels rather than interacting with the emitter, washing out the photon-number-dependent nonlinear response that produces the bound-state signature [s:011][s:012].

## 1. What Was the Problem?
Observing photon–photon interactions mediated by a single quantum emitter requires that each photon reliably scatters off the emitter before the next arrives, which demands strong coupling between a single two-level system and a confined optical mode [s:011][s:012]. The challenge is to reach a regime where a single artificial atom saturates at sub-photon-per-lifetime powers, producing measurable, photon-number-dependent changes in delay and pulse shape that can be resolved experimentally [s:021][s:022]. The system must operate at cryogenic temperatures with ultra-low-loss optics and precise spectral tuning of both the cavity and the emitter [s:003][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The key bottleneck is achieving a β-factor close to unity so that essentially all cavity decay is channeled through the emitter rather than lost to non-interacting channels [s:011][s:012]. In a two-sided cavity, half the light escapes without ever encountering the atom, diluting the nonlinear interaction. Additionally, the emitter linewidth γ must be much smaller than the Purcell-enhanced rate Γ, and the cavity loss κ must be well-characterized so that the Wigner delay from the bare cavity can be subtracted from the emitter-induced delay [s:016][s:017]. Without photon-number resolution in detection, the distinct delays for one-, two-, and three-photon components would be averaged together, erasing the bound-state fingerprint [s:022][s:024].

## 3. What Solution Worked
The team used an open-access, tunable Fabry–Pérot microcavity with a bottom DBR mirror that is nearly 100% reflective (κ_loss/(2π) ≤ 0.72 GHz) and a top curved DBR mirror, coupled to an InGaAs quantum dot in an n-i-p diode heterostructure [s:003]. By laterally positioning the quantum dot relative to the cavity optical axis using nano-positioners, they maximized the coupling rate g and achieved β = 0.934, giving Γ/(2π) = 4.24 GHz and τ_QD = 37.5 ps [s:012][s:013]. They then sent weak Gaussian pulses (average photon number n̄ ≪ 1) resonantly through the cavity in back-reflection geometry and measured G^(1), G^(2), and G^(3) correlation functions with superconducting nanowire single-photon detectors to resolve photon-number-dependent scattering dynamics [s:014][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Characterize the cavity: measure the mode splitting (58.8 GHz between H and V polarizations), total loss rate κ/(2π) = (20.1 ± 1.5) GHz, and quality factor Q = 16,200 ± 1,200 via Lorentzian fitting of cavity transmission scans [s:005].
2. Tune the quantum dot transition ω_QD into resonance with the H-polarized cavity mode using the DC-Stark effect via gate voltage on the diode [s:005].
3. Maximize β by laterally scanning the QD with nano-positioners to find the position where Γ_H is largest, yielding β = 0.934, Γ/(2π) = 4.24 GHz, and τ_QD = 37.5 ps [s:012][s:013].
4. Verify the classical cavity Wigner delay Δτ_C = 4/κ at resonance by measuring pulse arrival times as a function of detuning, extracting κ_fit/(2π) = (21.6 ± 0.2) GHz [s:016][s:017].
5. Send weak coherent Gaussian pulses (n̄ ≪ 1) resonantly in back-reflection mode and measure G^(1)(τ), G^(2)(τ,τ), and G^(3)(τ,τ,τ) using SNSPDs in a Hanbury Brown–Twiss configuration [s:014][s:022].
6. Extract photon-number-resolved delays: Δτ₁ = (144.02 ± 27.90) ps, Δτ₂ = (66.48 ± 5.97) ps, Δτ₃ = (45.51 ± 0.09) ps, and pulse-width ratios σ₁/σ_in = 1.06 ± 0.08, σ₂/σ_in = 0.75 ± 0.02, σ₃/σ_in = 0.52 ± 0.00 [s:024].
7. Confirm that the two-photon delay matches the theoretical prediction Δτ₂^theory = 1/Γ + 3/κ = 61.3 ps, consistent with a bound state of two photons interacting via the emitter [s:024].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We verify the theoretical two-photon delay formula Δτ₂ = 1/Γ + 3/κ using the experimental parameters Γ/(2π) = 4.24 GHz and κ/(2π) = 20.1 GHz, and confirm it matches the measured value within uncertainty. We also verify the single-photon delay Δτ₁ = 4/Γ.

```python
# [d:toy_check]
import numpy as np

# Experimental parameters from [s:012] and [s:005]
Gamma_over_2pi = 4.24e9   # Hz, Purcell-enhanced decay rate
kappa_over_2pi = 20.1e9   # Hz, cavity loss rate

Gamma = 2 * np.pi * Gamma_over_2pi
kappa = 2 * np.pi * kappa_over_2pi

# Theoretical delays
delta_tau_1_theory = 4.0 / Gamma          # single-photon delay
delta_tau_2_theory = 1.0 / Gamma + 3.0 / kappa  # two-photon bound-state delay

# Convert to picoseconds
delta_tau_1_ps = delta_tau_1_theory * 1e12
delta_tau_2_ps = delta_tau_2_theory * 1e12

print(f"Theoretical single-photon delay: {delta_tau_1_ps:.2f} ps")
print(f"Theoretical two-photon delay:    {delta_tau_2_ps:.2f} ps")

# Measured values from [s:024]
delta_tau_1_meas = 144.02   # ps
delta_tau_1_err  = 27.90    # ps
delta_tau_2_meas = 66.48    # ps
delta_tau_2_err  = 5.97     # ps

# Check single-photon delay within 1 sigma
assert abs(delta_tau_1_meas - delta_tau_1_ps) < 1.0 * delta_tau_1_err, \
    f"Single-photon delay mismatch: measured {delta_tau_1_meas} ps vs theory {delta_tau_1_ps:.2f} ps"

# Check two-photon delay within 1 sigma
assert abs(delta_tau_2_meas - delta_tau_2_ps) < 1.0 * delta_tau_2_err, \
    f"Two-photon delay mismatch: measured {delta_tau_2_meas} ps vs theory {delta_tau_2_ps:.2f} ps"

# Verify two-photon delay is shorter than single-photon delay (bound state signature)
assert delta_tau_2_theory < delta_tau_1_theory, \
    "Two-photon bound state should experience less delay than single photon"

print("All checks passed.")
```

[d:toy_check] The single-photon delay 4/Γ ≈ 150.00 ps matches the measured 144.02 ± 27.90 ps within one standard deviation. The two-photon delay 1/Γ + 3/κ ≈ 61.3 ps matches the measured 66.48 ± 5.97 ps within one standard deviation. The two-photon delay is shorter than the single-photon delay, which is the hallmark of a photonic bound state: the two photons interact via the emitter and travel together as a composite object with reduced effective interaction time [s:024].

## 6. Verification & Where It Breaks
The delay measurements are verified against analytical predictions derived from the single-photon scattering matrix t_k and the two-photon scattering matrix computed from the Jaynes–Cummings Hamiltonian [s:026][s:030][s:032]. The single-photon delay Δτ₁ = 4/Γ arises from the first derivative of the transmission phase φ(Δ_L), while the two-photon bound-state delay reflects the correlated dynamics encoded in the two-photon scattering matrix poles λ_± [s:034][s:042]. The approach breaks down when: (1) the input pulse is too short (σΓ ≲ 1), causing higher-order spectral distortion beyond the Gaussian approximation [s:020][s:042]; (2) the average photon number n̄ approaches or exceeds the saturation photon number n̄_c = 1/(8β) = 0.1338, where the emitter saturates and the nonlinear response fades [s:021]; or (3) β drops significantly below unity, reducing Γ relative to κ and weakening the photon–photon interaction relative to cavity loss [s:011][s:012]. The three-photon delay Δτ₃ = (45.51 ± 0.09) ps continues the trend toward the classical cavity-only limit, consistent with convergence to 4/κ as n → ∞ [s:024].
