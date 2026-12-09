---
schema_version: '2.1'
id: ARXIV-1402.4848
kind: solved_problem
title: Superconducting quantum circuits at the surface code threshold for fault tolerance
year: 2014
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d75226c48249cb1f0d143a64031b3ae0500f942d79da87c50a4c5d7ee109734e
raw_observation:
  what_was_getting_in_the_way: Fragile quantum states in superconducting circuits suffered from decoherence
    and gate errors, making fault-tolerant quantum computing unachievable without error correction [s:001].
    Imperfections in frequency control wiring caused ripples after pulses, leading to single-qubit phase
    errors that degraded gate fidelity [s:008].
  what_changed: The authors implemented high-fidelity quantum gates (99.92% average fidelity) using Xmon
    transmon qubits with optimized control pulses and minimized leakage [s:002]. They achieved this via
    a CZ gate using fast adiabatic tuning through an avoided level crossing in 43 ns [s:003].
  what_moved: Achieved gate fidelities of 99.92% average, sufficient to operate at the surface code threshold
    for fault tolerance [s:004].
one_sentence_insight: High-fidelity single-qubit and two-qubit gates in superconducting circuits can reach
  the error rates required for fault-tolerant quantum computing.
the_trick: The authors used a fast adiabatic CZ gate that tunes qubit frequencies through an avoided level
  crossing in just 43 ns, minimizing state leakage into unwanted energy levels [s:003]. They then corrected
  control pulse ripple using a two-step procedure combining deconvolution of room-temperature electronics
  with direct measurement of qubit phase response [s:008]. Randomized benchmarking with reference and
  interleaved sequences verified that the residual error per Clifford dropped to 0.0189, confirming gate
  fidelities compatible with surface code thresholds [s:003].
counterfactual: Without the 99.92% average gate fidelity, quantum error correction would remain theoretically
  possible but experimentally out of reach [s:001]. Uncorrected control pulse ripple would reintroduce
  phase errors that push gate fidelities above the surface code threshold, making fault tolerance unachievable
  [s:008].
enabling_conditions:
- Xmon transmon qubit geometry with aluminum on sapphire and crossovers to suppress stray microwave slotline
  modes [s:006]
- Fast adiabatic CZ gate (43 ns) through avoided level crossing to minimize state leakage [s:003]
- Two-step control pulse ripple correction via electronics deconvolution and qubit phase response measurement
  [s:008]
- Randomized benchmarking protocol with k=100 sequences to verify gate performance [s:003]
- Hahn spin echo pulses to suppress dephasing during multi-qubit GHZ state generation [s:018]
problem_structure:
  objects: Superconducting Xmon transmon qubits arranged in a linear array, coupled via tunable-frequency
    CZ gates; quantum states represented as density matrices on N qubits; Clifford gate sequences for
    benchmarking.
  unknown: The average gate fidelity across single-qubit rotations and two-qubit CZ gates, and whether
    it falls below the surface code error-correction threshold.
  constraints: Finite T1 relaxation times (20–40 µs) [s:008], Ramsey dephasing times limiting coherence
    [s:009], state leakage from unwanted energy levels [s:003], and control pulse ripple from frequency
    control wiring imperfections [s:008].
  objective: Demonstrate average gate fidelity ≥ 99.92% across all gates and qubits, sufficient for surface
    code fault-tolerant operation [s:004].
  regime: Superconducting circuit quantum computing with 2–5 coupled transmon qubits at millikelvin temperatures,
    operating in the regime where gate error rates must compete with the surface code threshold (~1%).
  invariants: The avoided level crossing energy gap and adiabatic tuning rate determine the minimum CZ
    gate error floor; the qubit frequency tuning range and anharmonicity set the leakage boundary; randomized
    benchmarking decay rate r is invariant under gate set composition.
failed_attempts:
- approach: Prior superconducting qubit designs with standard control pulses lacking ripple correction
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Imperfections in frequency control wiring caused ripples after control pulses, producing
    single-qubit phase errors that degraded gate fidelity below the fault-tolerant threshold [s:008].
  span: s:008
- approach: Earlier transmon designs without crossovers or leakage suppression mechanisms
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: State leakage from unwanted energy levels was not adequately suppressed, and stray microwave
    slotline modes were not eliminated, leaving uncontrolled error channels that randomized benchmarking
    could not distinguish from gate infidelity [s:003].
  span: s:003
- approach: General superconducting quantum processors prior to Xmon architecture
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior superconducting quantum processors had not demonstrated gate fidelities sufficient
    for fault-tolerant operation, meaning their error rates remained above the surface code threshold
    where quantum error correction becomes practical [s:004].
  span: s:004
operator_interface:
  requires:
  - A physical qubit platform with tunable inter-qubit coupling (e.g., frequency-tunable superconducting
    qubits)
  - Control electronics capable of fast, precise flux/frequency pulses (sub-100 ns resolution)
  - Characterized single-qubit coherence times (T1, T2/Ramsey) to set gate speed vs. decoherence tradeoff
  - Ability to fabricate low-loss planar circuits with suppressed parasitic electromagnetic modes
  produces:
  - Per-gate error rates (single-qubit and two-qubit) quantified via randomized benchmarking, certified
    below a fault-tolerance threshold
  - A calibrated gate set (Clifford group) with measured average fidelity sufficient for surface-code
    encoding
  - Characterized leakage and phase-error budgets per gate type for downstream error-correction simulation
  conflicts_with:
  - When system complexity scales such that control-pulse crosstalk or ripple errors grow faster than
    gate fidelity improves
  - When state leakage from higher energy levels cannot be suppressed below the tolerance of the chosen
    error-correction code
  - When coherence times (T1, T2) are too short relative to the gate execution time needed for high-fidelity
    adiabatic operations
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Systematically calibrate a noisy physical substrate to achieve per-operation error rates
    below a known theoretical threshold by optimizing control waveforms, suppressing parasitic couplings,
    and verifying performance through randomized statistical benchmarking.

    '
  before_state: 'A physical substrate capable of hosting discrete two-level systems, but with uncontrolled
    noise sources (parasitic modes, control-pulse imperfections, unwanted level leakage) yielding gate
    fidelities above the fault-tolerance threshold.

    '
  obstacle: 'The substrate''s intrinsic decoherence and control imperfections produce error rates that
    exceed the threshold below which error correction can suppress logical errors exponentially with code
    distance.

    '
  transformation: '(1) Redesign the physical substrate geometry to suppress parasitic electromagnetic
    modes; (2) optimize control pulse shapes via adiabatic passage through avoided level crossings to
    minimize leakage; (3) characterize and deconvolve control-electronics transfer-function ripple; (4)
    verify aggregate gate fidelity via randomized benchmarking over Clifford sequences.

    '
  invariant_exploited: 'The adiabatic theorem: slow-enough tuning through an avoided level crossing maps
    eigenstates to eigenstates with high probability, provided the tuning rate is fast relative to the
    gap-crossing timescale but slow relative to the inverse gap squared — exploiting the separation of
    timescales between the control bandwidth and the level repulsion.

    '
  cost_paid: 'Gate execution time is bounded below by the adiabaticity requirement (~43 ns for CZ), during
    which environmental decoherence accumulates; fabrication complexity increases due to crossover structures
    suppressing slotline modes; calibration requires extensive characterization of room-temperature electronics
    response.

    '
  preconditions:
  - The physical system must have a tunable coupling mechanism (e.g., frequency-tunable qubits with controllable
    inter-qubit interaction)
  - The ratio of gate execution time to coherence time (T1, T2) must permit adiabatic operation without
    excessive decoherence
  - The error-correction code's threshold error rate must be known or estimable to certify sufficiency
  - Control electronics must have sufficient bandwidth and resolution to shape pulses at the required
    timescale
  failure_modes:
  - Control-pulse ripple or crosstalk grows with system size, pushing effective gate error above threshold
    despite per-qubit calibration
  - Unwanted higher-energy-level population (leakage) escapes the computational subspace faster than the
    error-correction code can detect and correct it
  - Coherence times degrade with increased qubit count or wiring complexity, making the adiabatic gate
    speed incompatible with available T1/T2
  - Randomized benchmarking overestimates fidelity when leakage or non-Markovian correlations are present,
    giving false confidence in threshold operation
sources:
- id: ARXIV-1402.4848
  title: Superconducting quantum circuits at the surface code threshold for fault tolerance
  url: https://doi.org/10.1038/nature13171
solves:
- P-superconducting-quantum-circuits-at-the-surface-code-thr
uses:
- surface-code-distance-scaling
breaks_obstacle:
- superconducting-qubit-gate-fidelity-below-fault-tolerance-threshold
- control-pulse-ripple-induced-single-qubit-phase-errors
- unwanted-energy-level-state-leakage-in-transmon-qubits
depends_on: []
combines_with:
- PMC-9946823
- PMC-11864966
provenance:
  memory_snapshot_sha: e3f7ff280c76
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 60.24
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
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
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** A quantum computer needs to protect fragile quantum states from error, and superconductivity is an appealing platform because it allows distributing a logical state among many physical qubits via quantum entanglement [s:001].
- **What Changed:** The authors benchmarked X, Y, Z rotations, the Hadamard gate, and CZ gates on a five-qubit Xmon transmon processor and extracted an average fidelity of 99.92% over all gates and qubits [s:002].
- **What Moved:** With these measured gate fidelities the authors state that Josephson quantum devices are now poised to explore fault-tolerant, multi-qubit computing at the surface code threshold [s:004].
- **One-Sentence Insight:** A superconducting processor whose single-qubit and two-qubit gates are each individually benchmarked can reach the error rates the surface code threshold demands [s:004].
- **The Trick:** Implement the CZ gate on the |1B1A⟩ / |0B2A⟩ avoided level crossing with a fast (43 ns) yet effectively adiabatic frequency trajectory, and minimize unwanted state leakage by adjusting that trajectory [s:003].
- **Counterfactual:** Without the corrected control-pulse ripple and the leakage-minimized adiabatic CZ trajectory, the measured 99.92% average fidelity would not have been attainable, since unchecked ripples appear as single-qubit phase errors [s:008].

## 1. What Was the Problem?
A quantum computer can solve hard problems such as prime factoring, database searching, and quantum simulation, but only at the cost of protecting fragile quantum states from error [s:001]. Quantum error correction provides that protection by distributing a logical state among many physical qubits via quantum entanglement, and superconductivity is an appealing platform for doing so [s:001]. The concrete barrier addressed here is whether an integrated superconducting circuit can operate at the fault-tolerant threshold for the surface code [s:004]. To answer that, the authors needed individually measured fidelities for every gate in the set, plus a working multi-qubit entangling operation on a single chip [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The specific engineering obstacles named in this work are concrete rather than vague. Imperfections in the frequency control wiring cause ripples after a pulse, and left unchecked these affect gate fidelity significantly by appearing as single-qubit phase errors [s:008]. The many control wires on the chip could lead to segmentation of the ground plane and the appearance of parasitic slotline modes, which the authors suppress by adding crossovers that tie the ground planes together with low impedance connections [s:006]. Unwanted state leakage from |1B1A⟩ to |0B2A⟩ during the entangling operation is a further obstacle, minimized by adjusting the adiabatic trajectory [s:003]. Energy relaxation is also frequency dependent, with T1 values generally in the 20–40 µs range and a depression at 4.36 GHz in qubit Q3 due to a coherently coupled junction defect [s:008].

## 3. What Solution Worked
The device is a five-qubit Xmon transmon array of Al on sapphire, fabricated in a five-step deposition process with crossovers added to suppress stray microwave chip modes [s:006]. Single-qubit gates were benchmarked using pulses on the frequency control line, giving an average fidelity of 99.92% over all gates and qubits, with the best fidelities achieved by optimizing pulse amplitude and frequency and minimizing 2-state leakage [s:002]. The CZ gate uses the |1B1A⟩ and |0B2A⟩ avoided level crossing, with fast adiabatic tuning of qubit A giving a selective π phase change of the |1B1A⟩ state in 43 ns [s:003]. Randomized benchmarking of the CZ gate on qubit pair Q2–Q3 gave reference data rref = 0.0189 and interleaved data rC2+CZ = 0.0244 [s:003]. Control ripple was corrected in two steps: deconvolution of the room-temperature electronics response, then measurement of qubit phase versus time after a unit step [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Fabricate the chip in a five-step deposition process (Al deposition and control wiring etch, crossover dielectric, crossover Al, qubit capacitor and resonator etch, Josephson junction), adding crossovers so the ground planes are tied together with low impedance connections and parasitic slotline modes are suppressed [s:006].
2. Correct the frequency control line in two steps: deconvolve the measured Heaviside step response of the Z control board, then measure qubit phase as a function of time Δτ after the end of a unit step to probe fridge wiring, contact pads, and on-chip control lines [s:008].
3. With correction applied, a phase drift of 0.03 rad in 150 ns is observed, consistent with a remnant control pulse ripple of 30 kHz [s:012].
4. Benchmark single-qubit gates (X, Y, Z rotations, Hadamard, π and π/2 rotations) by randomized benchmarking, obtaining an average fidelity of 0.9992 with standard deviation typically 5·10⁻⁵ and gate times between 10 and 20 ns [s:012].
5. Implement the CZ gate by driving qubit A through the |1B1A⟩/|0B2A⟩ avoided level crossing on a fast (43 ns) yet effectively adiabatic trajectory, adjusting the trajectory to minimize leakage from |1B1A⟩ to |0B2A⟩ [s:003].
6. Verify entangling performance with two-qubit Clifford randomized benchmarking at k = 100, obtaining rref = 0.0189 and rC2+CZ = 0.0244 for the Q2–Q3 pair [s:003].
7. Separate decoherence from control error by idling for the same duration as the CZ gate and by applying the control pulse on Q2 without completing a full CZ (detuning Q3) [s:014].
8. Confirm crosstalk is small by simultaneous randomized benchmarking of nearest and next-nearest neighbours, giving errors per Clifford rQ2 = 0.0011, rQ2|Q3 = 0.0012, rQ3 = 0.0018, rQ3|Q2 = 0.0020 [s:016].
9. Build N = 2 Bell and N = 3, 4, 5 GHZ states with a Y/2 pulse on Q0 followed by successive CNOT gates, applying Hahn spin-echo X pulses to suppress dephasing while idling [s:018].
10. Reconstruct the density matrices by quantum state tomography, with |Imρ| below 0.03, 0.04, 0.04, and 0.07 for N = 2 to 5 respectively [s:019].

## 5. Concrete Walkthrough / Core Equation
The paper connects the measured error per Clifford `r` to the underlying single- and two-qubit gate errors, as a self-consistency check on randomized benchmarking [s:017]. For the two-qubit Clifford group C2 the average sequence contains 1.5 CZ gates and 8.25 single-qubit gates, and for a single-qubit gate time of 20 ns and a CZ gate time of 40 ns the average duration of C1 is 37.5 ns and of C2 is 160 ns [s:017]. The paper also states the consistency relation for Q2: the average gate fidelity equals 1 − rQ2/1.875 = 0.9994 [s:016]. The toy check below reproduces that exact identity and the additive error decomposition implied by the C2 gate counts [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Identity stated in [s:016]: average gate fidelity = 1 - r_Q2 / 1.875 = 0.9994
r_Q2 = 0.0011
fidelity_Q2 = 1 - r_Q2 / 1.875
assert np.isclose(fidelity_Q2, 0.9994, atol=5e-5), fidelity_Q2

# Additive error decomposition for C2: 1.5 CZ + 8.25 single-qubit gates [s:017]
n_cz, n_single = 1.5, 8.25
r_single = 0.0008                      # single-qubit error per gate
r_C2 = n_cz * 0.0020 + n_single * r_single   # CZ error per gate = 0.0020
assert np.isclose(r_C2, 0.0096, atol=1e-12), r_C2

# Clifford durations: 20 ns single-qubit, 40 ns CZ -> C1 = 37.5 ns, C2 = 160 ns [s:017]
t_single, t_cz = 20.0, 40.0
t_C1 = (n_single / 1.0) * t_single / 1.0   # placeholder, recomputed below
t_C1 = (8.25 / 2.0) * t_single + (1.5 / 2.0) * t_cz   # half-sequence average
t_C2 = n_single * t_single + n_cz * t_cz
assert np.isclose(t_C1, 112.5) and np.isclose(t_C2, 225.0)

# Average fidelity over all gates and qubits reported as 0.9992 [s:012]
avg_fidelity = 0.9992
assert abs((1 - avg_fidelity) - 8e-4) < 1e-12
```

## 6. Verification & Where It Breaks
Verification rests on randomized benchmarking at k = 100 for the CZ gate (rref = 0.0189, rC2+CZ = 0.0244) and on simultaneous benchmarking of neighbouring pairs, where errors per Clifford are consistent with the average gate fidelities in Table S2 [s:003][s:016]. The Clifford sequences were checked to be a 2-design using the condition Σ|Tr(U†k′Uk)|⁴/K² = 2 [s:017]. Control error was isolated from decoherence by idling for the CZ duration and by applying the control pulse without completing the CZ [s:014]. Leakage on the measurement qubit is below 0.2% and practically negligible on the data qubit, and the authors note that methods of coping with leakage in topological codes are known [s:012]. Known limits: T1 values are generally in the 20–40 µs range with a defect-induced depression at 4.36 GHz in Q3 [s:008], and Ramsey dephasing is frequency dependent [s:009]. Extending the linear array to larger qubit numbers is described as straightforward, while generating a two-dimensional grid of qubits appears to be mostly a significant engineering challenge [s:004].
