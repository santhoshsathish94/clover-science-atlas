---
schema_version: '2.1'
id: PMC-10567572
kind: solved_problem
title: High-fidelity parallel entangling gates on a neutral-atom quantum computer
year: 2023
streams:
- physics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 0fd6248a8eec5a5336069b7b0e27a9745158898f1f8207d9d1b9f339ff663da9
one_sentence_insight: A single shaped Rydberg pulse with dark-state phase engineering and improved cooling
  pushes parallel neutral-atom CZ gate fidelity to 99.5% on 60 atoms.
the_trick: Shape the phase (and optionally amplitude) of a single global Rydberg laser pulse so the dressed-state
  population tracks the dark state, suppressing intermediate-state scattering without sacrificing two-photon
  drive strength. Simultaneously, increase the intermediate-state detuning by switching to a lower-lying
  Rydberg state driven by a tenfold higher-power laser, and cool atoms with Λ-enhanced grey molasses to
  kill motional decoherence. Calibrate a small set of global parameters so systematic offsets are absorbed
  rather than fought site by site.
counterfactual: Without dark-state bias and larger intermediate-state detuning, spontaneous emission from
  the short-lived intermediate state would dominate the error budget, keeping gate fidelity well below
  the error-correction threshold. Without improved cooling, atomic velocity and position fluctuations
  would introduce decoherence that scales with system size, preventing parallel operation across many
  gate sites.
enabling_conditions:
- Access to a lower-lying Rydberg state that permits larger intermediate-state detuning while maintaining
  high two-photon Rabi frequency via a tenfold higher-power laser
- Λ-enhanced grey molasses cooling and improved optical pumping to suppress motional decoherence below
  the gate error budget
- Global laser control architecture that allows a single pulse to address many gate sites simultaneously,
  enabling parallel calibration of a small parameter set
problem_structure:
  objects: Neutral atoms encoded in long-lived hyperfine qubit states, coupled via two-photon Rydberg
    excitation through an intermediate state; global Rydberg laser pulses with tunable Rabi frequency
    and phase profiles; dressed-state and dark-state population dynamics in a three-level ladder system.
  unknown: The optimal time-dependent phase (and optionally amplitude) profile of a single global Rydberg
    pulse, plus the set of global calibration parameters, that maximizes CZ gate fidelity across many
    parallel gate sites simultaneously.
  constraints: Spontaneous emission from the short-lived intermediate state must be suppressed while maintaining
    a high two-photon Rabi frequency (Ω_eff = Ω₁Ω₂/2Δ). Rydberg-state decay, atomic motional decoherence,
    laser noise, miscalibration, and inhomogeneity all contribute as independent error channels. Control
    is global, not site-specific, so the same pulse shape must work across all gate sites.
  objective: Maximize two-qubit CZ gate fidelity above 99% (the surface-code error-correction threshold)
    while maintaining parallel operation across as many qubits as possible with a single global calibration.
  regime: Intermediate system sizes (up to 60 atoms) where Rydberg blockade is strong, atoms are laser-cooled
    to sub-microkelvin temperatures, and the number of simultaneous gate operations is large enough that
    per-site calibration is infeasible.
  invariants: Rydberg blockade ensures only one atom per blockade sphere is excited to the Rydberg state
    at a time. The dark state of the two-photon transition is immune to single-photon detuning fluctuations
    to first order. Hyperfine qubit coherence times are long relative to gate duration, so ground-state
    decoherence during the gate is negligible compared to intermediate-state and Rydberg-state errors.
failed_attempts:
- approach: Coherent control of hundreds of qubits for analogue simulation without achieving high-fidelity
    entangling gates
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior neutral-atom platforms demonstrated coherent single-qubit control over large arrays
    but entangling-gate fidelity remained substantially below the error-correction threshold, because
    the same laser parameters that enabled simulation did not suppress the dominant error channels in
    Rydberg gates.
  span: s:005
- approach: High-fidelity entangling operations on isolated qubit pairs without parallel scalability
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: High-fidelity operations on isolated pairs had been realized, but extending low error,
    parallel control, and high connectivity together while scaling system size was the hard unsolved part,
    as per-site calibration and cross-site inhomogeneity degraded fidelity when many gates ran simultaneously.
  span: s:004
- approach: Rydberg gates with small intermediate-state detuning and standard cooling
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Scattering from the short-lived intermediate state had to be suppressed while maintaining
    a high two-photon Rabi frequency, and decoherence from atomic velocity and position fluctuations remained
    significant, making the gate error budget dominated by intermediate-state emission and motional heating.
  span: s:010
operator_interface:
  requires:
  - A two-level quantum system with a long-lived encoded subspace and a short-lived auxiliary (intermediate)
    state coupled by external drive fields
  - A pairwise interaction mechanism that activates only when both participants are simultaneously driven
    into the auxiliary state (blockade condition)
  - Ability to shape the phase and optionally amplitude of the drive envelope with sub-pulse-duration
    temporal resolution
  - A global control bus that can address multiple pairs in parallel with shared parameter sets
  produces:
  - A high-fidelity two-qubit entangling gate (CZ or equivalent) operating in parallel across many sites
    with a single global calibration
  - Suppressed population leakage into the short-lived auxiliary state, quantified by a scattering-error
    bound set by the detuning-to-Rabi-frequency ratio
  - Gate fidelity exceeding a specified error-correction threshold, verified by independent benchmarking
    protocols
  conflicts_with:
  - When the auxiliary-state detuning is reduced to increase drive strength, scattering errors grow super-linearly
    and the dark-state protection is lost
  - When spatial inhomogeneity of the global drive field exceeds the calibration absorption bandwidth,
    per-site fidelity drops below threshold
  - When the auxiliary state lifetime is comparable to the gate duration, decay errors dominate regardless
    of phase shaping
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: dark_state_adiabatic_shaping
  abstract_form: 'Shape the temporal phase (and optionally amplitude) profile of a multi-field drive so
    that the system population is steered through a dark state of the dressed Hamiltonian, suppressing
    leakage into a lossy auxiliary level while maintaining a target unitary evolution on the encoded subspace.

    '
  before_state: 'A multi-level quantum system where two encoded states are coupled to a shared lossy auxiliary
    state via external drive fields, with population leakage into the auxiliary state causing decoherence
    and gate infidelity.

    '
  obstacle: 'The drive fields needed to produce the target entangling interaction necessarily populate
    the lossy auxiliary state, and the scattering error from this population scales unfavorably with the
    ratio of drive strength to detuning, making it impossible to simultaneously achieve fast gates and
    low error under unshaped pulses.

    '
  transformation: 'Apply a smooth, parameterized phase modulation (and optionally amplitude shaping) to
    the drive envelope such that the instantaneous dressed-state eigenbasis contains a dark state with
    large overlap with the encoded subspace; adiabatic or near-adiabatic following of this dark state
    suppresses auxiliary-state population to second order in the drive-to-detuning ratio. Combine with
    a global calibration that absorbs systematic offsets (e.g., finite pulse rise time) into a shifted
    optimal parameter set rather than per-site correction.

    '
  invariant_exploited: 'The existence of a dark (non-coupled) eigenstate in the three-level dressed Hamiltonian
    whose population is protected by destructive interference between the two excitation pathways; the
    detuning-to-Rabi-frequency ratio controls the leading-order scattering amplitude, and the phase-shaping
    profile is chosen to maximize dark-state adiabaticity.

    '
  cost_paid: 'Increased drive power (tenfold higher laser power to maintain Rabi frequency at larger detuning),
    longer or more complex pulse shapes requiring precise temporal control, and a cooling overhead to
    suppress motional decoherence that would otherwise dephase the dark-state following.

    '
  preconditions:
  - A three-level subsystem exists with a well-characterized lossy intermediate state whose spontaneous
    emission rate is known and bounded
  - The pairwise interaction (blockade) mechanism is strong enough to enforce conditional phase accumulation
    within the gate duration
  - Global drive fields can be shaped in phase and amplitude with sufficient temporal bandwidth and spatial
    uniformity across all target sites
  - Atomic motional temperatures are low enough that Doppler and position-fluctuation dephasing remain
    subdominant to the shaped-gate error budget
  failure_modes:
  - If the drive detuning is too small relative to the Rabi frequency, dark-state protection weakens and
    scattering errors grow, breaking the fidelity threshold
  - If spatial inhomogeneity of the global drive exceeds the calibration absorption range, individual
    sites fall outside the shared parameter set and fidelity drops non-uniformly
  - If the auxiliary state lifetime is too short (comparable to gate time), decay errors dominate and
    no phase-shaping profile can recover the target fidelity
  - If motional decoherence is not suppressed below the gate error budget, the dark-state following is
    dephased and the gate reverts to unshaped performance
sources:
- id: PMC-10567572
  title: High-fidelity parallel entangling gates on a neutral-atom quantum computer
  url: https://doi.org/10.1038/s41586-023-06481-y
solves:
- P-high-fidelity-parallel-entangling-gates-on-a-neutral-ato
uses:
- dark_state_population_engineering
- smooth_phase_modulation_of_drive
- global_parameter_calibration_with_systematic_absorption
- nuisance_detuning_suppression_via_off_resonant_scaling
- motional_decoherence_suppression_via_cooling
breaks_obstacle:
- intermediate_state_scattering_in_two_photon_drive
- parallel_gate_fidelity_degradation_with_system_size
- calibration_drift_across_many_sites
depends_on: []
combines_with:
- PMC-10266970
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 53.44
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
    exec_on: eng-11
    box: BoxC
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
- **One-Sentence Insight:** Fast, single-pulse Rydberg gates with optimal-control phase shaping, dark-state population engineering, and improved cooling/excitation push parallel neutral-atom CZ fidelity to 99.5% on up to 60 atoms [s:002].
- **The Trick:** Use a single Rydberg laser pulse with smooth phase modulation, choose detuning signs to populate the dark state, and calibrate a small set of global gate parameters so systematic offsets are absorbed rather than fought site by site [s:007][s:009][s:010].
- **Counterfactual:** Without dark-state bias, larger intermediate-state detuning, and improved cooling, the same Rydberg-blockade architecture would remain exposed to intermediate-state scattering, atomic motion, and calibration drift, which were the main barriers to crossing the error-correction threshold [s:004][s:008][s:011].

## 1. What Was the Problem?
The problem was to make entangling operations both low-error and scalable in a neutral-atom quantum computer, where hundreds of qubits can be controlled coherently and connected through a dynamically reconfigurable architecture [s:002]. Two-qubit gate error rates below 1%, meaning fidelities above 99%, are required to surpass quantum error-correcting thresholds, while highly parallel control and high connectivity must survive as system size grows [s:004]. In this platform, entangling operations are mediated through Rydberg interactions, and the main outstanding challenge was to reduce errors in those operations while preserving any-to-any connectivity [s:002][s:005]. The reported solution reaches 99.5% fidelity on up to 60 atoms in parallel, exceeding the surface-code threshold for error correction [s:003]. The work therefore targets the practical gap between small high-fidelity demonstrations and large arrays where many entangling gates must run simultaneously without losing fidelity or calibration simplicity [s:004][s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior neutral-atom work had demonstrated coherent control over hundreds of qubits for analogue simulation, but the entangling-gate fidelity had remained substantially below the level needed for error correction [s:005]. The relevant barrier was not merely making one entangling operation, because high-fidelity operations on isolated qubit pairs had been realized earlier; the hard part was extending low error, parallel control, and high connectivity together while scaling system size [s:004]. The paper identifies concrete error channels in Rydberg gates: spontaneous emission from the intermediate atomic state, atomic temperature effects, Rydberg-state decay during the gate, miscalibrations, laser noise, and inhomogeneity [s:008]. A second bottleneck was experimental: scattering from the short-lived intermediate state had to be suppressed while maintaining a high two-photon Rabi frequency, and decoherence from atomic velocity and position fluctuations had to be reduced [s:010][s:011].

## 3. What Solution Worked
The solution combined optimal-control gate design with experimental upgrades to Rydberg excitation and atom cooling [s:009]. The gate uses a family of single-pulse schemes based on Rydberg blockade, including a parameterized sinusoidal phase modulation resembling a time-optimal gate and a smooth-amplitude gate [s:009][s:018]. The control is global: atoms are arranged into designated gate sites, global Rydberg lasers are pulsed, and two-qubit or three-qubit gates are implemented by shaping the Rabi frequency and phase profiles of the laser driving the first leg of the two-photon Rydberg excitation [s:007]. The experimental side increased intermediate-state detuning while maintaining a high two-photon Rabi frequency by using a lower-lying Rydberg state and a tenfold higher power laser, and it reduced motional decoherence with Λ-enhanced grey molasses cooling and improved optical pumping [s:011]. The result is a CZ gate measured at 99.52(4)% by Bell-state sequences and 99.54(2)% by global randomized benchmarking, with 99.48(2)% on 60 qubits in parallel [s:014][s:016][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Encode information in long-lived hyperfine qubits, where single-qubit rotations are driven by Raman laser pulses with high-fidelity coherent control [s:008].  
2. Arrange atoms into designated gate sites so selected pairs interact through Rydberg-blockade interactions when global Rydberg lasers are pulsed [s:007].  
3. Drive a two-photon transition from the qubit state to a Rydberg state through an intermediate excited state, while leaving atoms in the other qubit state unexcited [s:007].  
4. Shape the laser phase, and in one variant the amplitude, so the dressed-state population favors the dark state and suppresses intermediate-state scattering [s:010][s:042].  
5. Increase intermediate-state detuning while maintaining a high two-photon Rabi frequency by operating at a lower-lying Rydberg state with a higher-power laser [s:011][s:032].  
6. Cool atoms with Λ-enhanced grey molasses and improve optical pumping to suppress decoherence from atomic velocity and position fluctuations [s:011][s:026][s:028].  
7. Calibrate a small set of global gate parameters so systematic offsets, such as finite pulse rise time, are absorbed by a slightly different optimal parameter set [s:010][s:037].  
8. Benchmark with repeated Bell-state sequences and global randomized benchmarking, obtaining consistent CZ fidelities across gate sites and scaling to 60 qubits in parallel [s:014][s:016][s:019].

## 5. Concrete Walkthrough / Core Equation
A tiny check of the paper’s two-photon Rabi-frequency convention is enough to expose the core scaling: the effective two-photon Rabi frequency is set by the product of the two single-photon Rabi frequencies divided by twice the intermediate-state detuning [s:035]. Using the paper’s stated values, Ω420 = 2π × 237 MHz, Ω1013 = 2π × 303 MHz, and Δ/2π = 7.8 GHz, the formula should reproduce the stated Ω/2π = 4.6 MHz to the precision shown by the rounded inputs [s:032][s:035]. This is not a simulation of the full gate; it only verifies the algebraic identity used to connect laser couplings, detuning, and the effective drive strength in the three-level Rydberg excitation [s:042]. The same detuning also controls scattering, because the paper notes that first-order scattering is proportional to the relevant ratio involving the single-photon Rabi frequencies and detuning [s:035].

```python
# [d:toy_check]
import numpy as np

omega_420_mhz = 237.0
omega_1013_mhz = 303.0
delta_mhz = 7800.0

omega_two_photon_mhz = omega_420_mhz * omega_1013_mhz / (2.0 * delta_mhz)

assert abs(omega_two_photon_mhz - 4.6) < 0.05
```

## 6. Verification & Where It Breaks
Verification uses multiple independent benchmarks: Bell-state parity measurements, repeated odd-numbered CZ sequences, and global randomized benchmarking with random single-qubit rotations [s:014][s:016][s:017]. The Bell-state method gives a raw Bell-state fidelity of 98.0(2)% for a single CZ gate, while repeated CZ sequences extract FCZ = 99.52(4)%, and global randomized benchmarking extracts 99.54(2)% and 99.55(3)% for the two gate variants [s:014][s:016][s:018]. Scalability is checked by applying the same global calibration across ten gate sites and then extending to 60 qubits in parallel, where the time-optimal gate reaches 99.48(2)% with good homogeneity [s:019]. The main limits are laser power scaling and beam homogeneity for larger parallel gate regions, while other decoherence mechanisms appear largely independent of system size [s:021]. The paper also identifies Rydberg decay, coupling to the other Rydberg level, intermediate-state scattering, and measured ground-Rydberg decoherence as the main modeled error sources [s:020].
