---
schema_version: '2.1'
id: PMC-10567572
kind: solved_problem
title: High-fidelity parallel entangling gates on a neutral-atom quantum computer
year: 2023
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 0fd6248a8eec5a5336069b7b0e27a9745158898f1f8207d9d1b9f339ff663da9
one_sentence_insight: Fast single-pulse optimal-control gates with dark-state engineering
  on neutral atoms achieve 99.5% two-qubit fidelity, crossing the error-correction
  threshold.
the_trick: By choosing opposite signs for the intermediate-state detuning Δ and the
  two-photon detuning δ, the atomic population is steered into a dark state |D⟩ ∝
  −|1⟩ + |r⟩ that contains zero amplitude on the lossy intermediate state |e⟩, suppressing
  the dominant scattering error channel. This is combined with a transition to a lower-lying
  n = 53 Rydberg state and a 100-W 1,013-nm laser, which together permit a tenfold-higher
  intermediate-state detuning (Δ/2π = 7.8 GHz) while maintaining a usable two-photon
  Rabi frequency (Ω/2π = 4.6 MHz), breaking the old trade-off between detuning and
  gate speed.
counterfactual: Without dark-state engineering and the upgraded laser power, the detuning–Rabi-frequency
  trade-off persists, capping fidelity near 97.5% and leaving gate errors above 2.5%—far
  beyond the 1% threshold needed for quantum error correction.
enabling_conditions:
- Transition to n = 53 Rydberg state providing 50% higher Rabi frequency than n =
  70 at the same laser power
- 100-W 1,013-nm laser enabling Δ/2π = 7.8 GHz while keeping Ω/2π = 4.6 MHz
- Λ-enhanced grey molasses cooling on the 795-nm D1 line to reduce atomic temperature
  and motional decoherence
- Improved optical pumping technique that avoids heating atoms during state preparation
- Analytically parameterized single-pulse phase profiles robust to systematic offsets
  and finite laser rise time
problem_structure:
  objects: Pairs of neutral ⁸⁷Rb atoms encoded in long-lived m_F = 0 hyperfine qubit
    states, coupled via two-photon transitions through an intermediate state |e⟩ to
    a shared Rydberg state |r⟩, with Rydberg-blockade interaction generating state-dependent
    phase accumulation.
  unknown: The time-dependent laser phase and amplitude profile φ(t) that realizes
    a high-fidelity CZ (or CCZ) entangling gate while minimizing population in the
    lossy intermediate state |e⟩.
  constraints: Intermediate-state scattering rate scales as γ_e/Δ², so large detuning
    suppresses errors but reduces the two-photon Rabi frequency Ω = Ω₄₂₀Ω₁₀₁₃/(2Δ),
    lengthening the gate and exposing atoms to Rydberg decay γ_r and ground-Rydberg
    decoherence. Atomic temperature, laser intensity noise, and finite pulse rise
    time impose additional bounds on achievable fidelity.
  objective: Maximize two-qubit gate fidelity (minimize error rate) subject to fixed
    atom number, fixed Rydberg decay rate, and fixed available laser power, targeting
    fidelity > 99% to surpass the surface-code threshold.
  regime: Large principal quantum number (n ≈ 53–70) Rydberg blockade regime with
    weak-excitation limit, moderate atomic temperatures (µK range), and parallel operation
    on up to 60 qubits simultaneously.
  invariants: The Rydberg blockade mechanism enforces that at most one atom in a pair
    occupies the Rydberg state, creating the state-dependent energy shift that generates
    entanglement. The dark-state subspace (spanned by |1⟩ and |r⟩ with no |e⟩ component)
    is preserved when Δ and δ have opposite signs, making scattering a parametrically
    suppressed error channel.
failed_attempts:
- approach: Increasing intermediate-state detuning Δ alone to suppress scattering
    without adjusting the Rabi frequency or laser power
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Increasing Δ suppresses the scattering rate (∝ 1/Δ²) but simultaneously
    reduces the two-photon Rabi frequency Ω, which lengthens the gate duration and
    exposes atoms to more Rydberg-state decay and dephasing, so the net fidelity improvement
    saturates or reverses.
  span: s:007
- approach: Operating at higher principal quantum numbers (e.g., n = 70) to increase
    Rydberg interaction strength
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Higher-n Rydberg states yield lower Rabi frequencies for a given
    laser power, making it impossible to simultaneously achieve high intermediate-state
    detuning and high two-photon Rabi frequency, which caps the achievable gate speed
    and fidelity.
  span: s:032
- approach: Standard optical pumping and cooling procedures without improved techniques
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Atomic heating from conventional optical pumping negated the benefits
    of cooling, increasing motional decoherence and degrading gate fidelity through
    position-dependent phase errors across the atom array.
  span: s:027
operator_interface:
  requires:
  - A three-level subsystem with a protected dark state orthogonal to the lossy intermediate
    state
  - Independent tunability of at least two detuning parameters (one-photon and two-photon)
    with opposite-sign access
  - A controllable coupling-strength-to-detuning ratio that can be shifted by increasing
    available drive power
  - A parameterized pulse family with a small number of global calibration knobs robust
    to systematic offsets
  produces:
  - A high-fidelity pairwise interaction gate operating in parallel across N sites
    with fidelity exceeding the error-correction threshold
  - A native multi-qubit gate (three-body) whose duration penalty scales sub-linearly
    relative to the two-body gate
  conflicts_with:
  - When drive power cannot be scaled to maintain coupling strength at larger interaction
    ranges, the detuning-strength tradeoff re-emerges
  - When spatial inhomogeneity of the control field across the array exceeds calibration
    tolerance, site-dependent gate errors degrade parallel fidelity
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Select opposite signs of two independent detuning parameters so
    that the system''s instantaneous state aligns with a dark eigenstate orthogonal
    to the lossy intermediate state, thereby suppressing the dominant error channel
    without sacrificing coupling strength.

    '
  before_state: 'A driven three-level quantum system where the intermediate state
    is lossy (finite spontaneous-emission rate), and increasing detuning to suppress
    loss simultaneously weakens the effective coupling, lengthening the operation
    and exposing the system to secondary decoherence channels.

    '
  obstacle: 'A monotonic tradeoff between detuning (which suppresses the dominant
    loss channel ∝ 1/Δ²) and coupling strength (which scales as Ω ∝ 1/Δ), making it
    impossible to simultaneously minimize loss and operation time through detuning
    alone.

    '
  transformation: '(1) Increase available drive power to shift the operating point,
    enabling larger detuning at fixed coupling strength. (2) Choose opposite signs
    for the one-photon and two-photon detunings so the instantaneous state maximally
    populates the dark eigenstate |D⟩ ∝ −|1⟩ + |r⟩, which has zero overlap with the
    lossy intermediate state |e⟩. (3) Apply a single-pulse parameterized phase profile
    with a small set of global calibration parameters for robustness.

    '
  invariant_exploited: 'The dark state |D⟩ is an exact zero-eigenvector of the intermediate-state
    coupling operator in the large-detuning limit; its orthogonality to |e⟩ (⟨e|D⟩
    = 0) guarantees zero intermediate-state population and hence zero scattering from
    that channel, regardless of detuning magnitude.

    '
  cost_paid: 'Requires ~100 W of additional laser power at a specific wavelength (1013
    nm) to sustain the higher Rabi frequency at larger detuning; requires a lower
    principal quantum number (n = 53 vs n = 70) which introduces coupling to adjacent
    Rydberg levels as a secondary error channel; requires improved cooling to counteract
    heating from optical pumping.

    '
  preconditions:
  - A three-level Λ-system with a well-isolated intermediate state whose decay rate
    is the dominant error channel
  - Ability to independently control at least two detuning parameters with opposite-sign
    access
  - Sufficient laser power to maintain coupling strength at the chosen large detuning
  - A pulse-shaping capability (phase modulation) to engineer the instantaneous state
    trajectory
  failure_modes:
  - If beam inhomogeneity across the array causes site-dependent detuning or coupling
    errors, parallel gate fidelity degrades non-uniformly
  - If the secondary error channel (coupling to adjacent levels) becomes dominant
    at the chosen quantum number, the dark-state protection is undermined
  - If laser power cannot be scaled to larger interaction zones, the detuning-strength
    tradeoff re-emerges and fidelity drops below threshold
sources:
- id: PMC-10567572
  title: High-fidelity parallel entangling gates on a neutral-atom quantum computer
  url: https://doi.org/10.1038/s41586-023-06481-y
solves:
- P-high-fidelity-parallel-entangling-gates-on-a-neutral-ato
uses:
- dark-state-scattering-suppression
- single-pulse-optimal-control
breaks_obstacle:
- detuning-strength-fidelity-tradeoff
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4d1a1ec02707
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 59.57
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
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Two-qubit entangling gates on up to 60 neutral-atom qubits in parallel achieve 99.5% fidelity, surpassing the surface-code threshold for error correction, by using fast single-pulse optimal-control gates with dark-state engineering to suppress scattering errors [s:002][s:003].
- **The Trick:** Choose opposite signs for the intermediate-state detuning (Δ) and two-photon detuning (δ) at the beginning of the gate to maximize population in the dark state |D⟩ ∝ −|1⟩ + |r⟩, which contains no intermediate-state |e⟩ component and therefore minimizes scattering errors [s:007][s:010].
- **Counterfactual:** Without dark-state engineering and optimal single-pulse control, the previously demonstrated fidelity ceiling of approximately 97.5% would persist, leaving gate errors above the 1% threshold required for quantum error correction [s:005][s:004].

## 1. What Was the Problem?
Errors limit the computational capabilities of current quantum devices and must be made sufficiently low to permit efficient quantum error correction [s:004]. Specifically, two-qubit-gate error rates below 1% (that is, fidelities above 99%) are required to surpass quantum error-correcting thresholds [s:004]. Neutral-atom arrays feature coherent control over hundreds of qubits and any-to-any gate connectivity in a flexible, dynamically reconfigurable architecture [s:002]. However, the main outstanding challenge has been to reduce errors in entangling operations mediated through Rydberg interactions [s:002]. The previously demonstrated fidelity for neutral-atom entangling gates was approximately 97.5%, leaving a substantial gap to other state-of-the-art platforms such as 99.4% fidelity on a 72-qubit superconducting chip and 99.4–99.6% fidelity on a 31-ion chain [s:005][s:004]. Maintaining low error rates, highly parallel control, and high connectivity while scaling system size is crucial for realizing large-scale quantum computers [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Errors in Rydberg-mediated entangling operations arise from multiple physical sources: spontaneous emission from the intermediate atomic state |e⟩, atomic temperature effects, Rydberg-state decay during the gate, and miscalibrations such as laser noise or inhomogeneity [s:008]. The dominant error channel is intermediate-state scattering, governed by the rate γ_e, which is suppressed by increasing the intermediate-state detuning Δ [s:007][s:042]. Increasing Δ suppresses scattering but simultaneously reduces the two-photon Rabi frequency Ω, lengthening the gate and exposing atoms to more Rydberg decay (γ_r) and dephasing [s:007][s:011]. Prior approaches could not simultaneously achieve high detuning and high Rabi frequency because operating at higher principal quantum numbers (e.g., n = 70) yielded lower Rabi frequencies for a given laser power [s:032]. Additionally, atomic heating from optical pumping procedures negated the benefits of cooling, degrading gate fidelity through increased motional decoherence [s:027].

## 3. What Solution Worked
The solution combines three advances: (1) a family of single-pulse optimal-control gate schemes with analytically parameterized phase profiles that are robust to systematic offsets [s:009][s:037], (2) a transition to a lower-lying n = 53 Rydberg state with a tenfold higher power 1,013-nm laser (100 W), enabling intermediate-state detuning of Δ/2π = 7.8 GHz while maintaining a two-photon Rabi frequency of Ω/2π = 4.6 MHz [s:011][s:032], and (3) Λ-enhanced grey molasses cooling combined with an improved optical pumping technique to achieve colder atoms [s:011][s:028]. The dark-state engineering—selecting opposite signs for Δ and δ—maximizes population in the dark state |D⟩ ∝ −|1⟩ + |r⟩ that does not contain |e⟩, thereby suppressing intermediate-state scattering [s:010][s:007]. The parameterized phase profiles allow calibration through a small set of global parameters, making gates robust to experimental imperfections such as finite laser pulse rise time [s:010][s:037].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Atoms are encoded in long-lived m_F = 0 hyperfine qubits of ⁸⁷Rb, with single-qubit rotations achieving >99.97% fidelity via Raman laser pulses [s:008][s:031].
2. Atoms are rearranged into defect-free arrays using optical tweezers and cooled via polarization gradient cooling followed by Λ-enhanced grey molasses cooling on the 795-nm D1 line [s:026].
3. Entangling gates are implemented by state-selective two-photon excitation to the 53S₁/₂ Rydberg state using 420-nm and 1,013-nm lasers, exploiting the Rydberg-blockade mechanism [s:007][s:032].
4. The intermediate-state detuning is increased to Δ/2π = 7.8 GHz by operating at n = 53 (50% higher Rabi frequency than n = 70) and upgrading to a 100-W 1,013-nm laser, while maintaining Ω/2π = 4.6 MHz [s:032].
5. The gate pulse uses a single laser with a smooth phase modulation φ(t) whose slope corresponds to the two-photon detuning δ(t), with opposite signs of Δ and δ chosen to maximize dark-state population and minimize intermediate-state scattering [s:007][s:010].
6. The parameterized time-optimal gate has duration ΩT/2π = 1.215 and the smooth-amplitude gate has duration ΩT/2π = 1.207, both realizing exact CZ gates [s:039][s:040].
7. Bell-state characterization yields a raw fidelity of 98.0(2)%, and repeated-gate exponential fitting extracts F_CZ = 99.52(4)% [s:014][s:013].
8. Global randomized benchmarking independently confirms F_CZ = 99.54(2)% for the time-optimal gate and 99.55(3)% for the smooth-amplitude gate on 20 atoms in parallel [s:017][s:016].
9. Scaling to 60 qubits in parallel with larger Rydberg beams achieves F_CZ = 99.48(2)% with good homogeneity across the array [s:019][s:016].
10. The method generalizes to a native three-qubit CCZ gate with duration ΩT/2π = 1.751, only 44% longer than the time-optimal CZ, achieving F = 97.9(2)% across 21 qubits in parallel [s:023][s:041].

## 5. Concrete Walkthrough / Core Equation
The two-photon Rabi frequency Ω relates to the single-photon Rabi frequencies Ω₄₂₀ and Ω₁₀₁₃ and the intermediate-state detuning Δ through the identity Ω = Ω₄₂₀Ω₁₀₁₃ / 2Δ [s:035]. This relation captures how increasing detuning suppresses scattering but also reduces the effective coupling strength, lengthening the gate [s:042]. We verify this algebraic identity numerically using the experimental values: Ω₄₂₀ = 2π × 237 MHz, Ω₁₀₁₃ = 2π × 303 MHz, and Δ/2π = 7.8 GHz, which should yield Ω/2π = 4.6 MHz [s:035][s:032].

```python
# [d:toy_check]
import numpy as np

# Experimental single-photon Rabi frequencies and detuning from [s:035] and [s:032]
Omega_420 = 2 * np.pi * 237e6   # rad/s
Omega_1013 = 2 * np.pi * 303e6  # rad/s
Delta = 2 * np.pi * 7.8e9       # rad/s (intermediate-state detuning)

# Two-photon Rabi frequency identity: Omega = Omega_420 * Omega_1013 / (2 * Delta)
Omega_computed = Omega_420 * Omega_1013 / (2 * Delta)

# Verify against reported value Omega/2pi = 4.6 MHz
Omega_reported = 2 * np.pi * 4.6e6

# Check agreement within 1% tolerance (rounding in reported values)
assert np.isclose(Omega_computed, Omega_reported, rtol=0.01), \
    f"Mismatch: computed {Omega_computed/(2*np.pi)/1e6:.2f} MHz vs reported 4.6 MHz"
```
[d:toy_check]

## 6. Verification & Where It Breaks
Gate fidelity was verified through three independent methods: Bell-state oscillation fitting (F_CZ = 99.52(4)%) [s:014], global randomized benchmarking (F_CZ = 99.54(2)%) [s:017], and cross-site homogeneity analysis confirming consistent fidelity across all ten gate sites within statistical error [s:019]. The four main identified error sources are Rydberg decay, coupling to the other Rydberg m_J level, intermediate-state scattering, and ground-Rydberg decoherence dominated by laser-light-shift fluctuations and finite atomic temperature [s:020]. High-weight correlated errors are largely absent, suggesting feasibility of stable large-scale operation [s:020]. The dominant challenge for further scaling is maintaining laser power and beam homogeneity across larger entangling zones, as other decoherence mechanisms appear independent of system size [s:021]. Performing the gate at three times higher Rabi frequency and two times further detuning would theoretically yield 99.9% fidelity, but requires suppressing coupling to the adjacent Rydberg state and managing high laser intensity [s:024]. The method breaks down if beam inhomogeneity across larger entangling zones causes site-dependent gate errors, or if laser power cannot be scaled to maintain the required Rabi frequency at larger atom separations [s:021][s:034].
