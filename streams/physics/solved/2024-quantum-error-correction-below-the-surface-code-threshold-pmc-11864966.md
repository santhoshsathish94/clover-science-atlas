---
schema_version: '2.1'
id: PMC-11864966
kind: solved_problem
title: Quantum error correction below the surface code threshold
year: 2024
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: fcb959aa3237197c7790221e0793f35d5c658bb8c33346ba488be04d907feeb4
one_sentence_insight: A distance-7 surface-code logical qubit on superconducting hardware
  achieves 0.143% error per cycle and outlives its best physical qubit by 2.4×, proving
  exponential error suppression below threshold is real.
the_trick: Improved fabrication, participation-ratio engineering, and circuit-parameter
  optimization push physical coherence times high enough (T₁ = 68 μs, T₂,CPMG = 89
  μs) to operate below threshold. Data-qubit leakage removal (DQLR) actively swaps
  leakage excitations off data qubits, boosting the suppression factor Λ by 35%, while
  a streaming real-time decoder with 63 ± 17 μs latency keeps classical decoding within
  the 1.1 μs cycle budget.
counterfactual: Without DQLR, the distance-5 suppression factor Λ drops by roughly
  35%, pushing the logical error rate back toward or above threshold. Without a real-time
  decoder fast enough for the 1.1 μs cycle time, syndrome data would pile up and non-deterministic
  logical operations would stall the entire fault-tolerant pipeline.
enabling_conditions:
- Physical error rate below the surface-code threshold, enabled by improved fabrication
  and coherence times (T₁ = 68 μs, T₂,CPMG = 89 μs)
- Active data-qubit leakage removal (DQLR) to prevent leakage excitations from degrading
  logical performance disproportionately at larger distances
- Real-time streaming decoder (sparse blossom algorithm, 63 ± 17 μs latency) matching
  the 1.1 μs syndrome-extraction cycle time
- High-accuracy offline decoders (neural network, ensembled matching synthesis) fine-tuned
  or reinforcement-learned to adapt to device noise
problem_structure:
  objects: Logical qubits encoded in surface codes of distance d on superconducting
    processors; physical data qubits, measure qubits, and leakage-removal qubits;
    syndrome measurement outcomes (parity bits); classical decoder processing syndrome
    streams.
  unknown: The logical error rate per cycle ε_d as a function of code distance d,
    and whether the suppression factor Λ = ε_d / ε_{d+2} exceeds 1 (below-threshold
    operation with exponential error decay).
  constraints: Physical error rate must be below a critical threshold p_thr; syndrome
    extraction cycles are 1.1 μs; leakage to higher transmon states acts as a correlated
    error source; high-energy impact events cause burst errors localized to ~30-qubit
    neighborhoods; classical decoder latency must not exceed cycle time.
  objective: Demonstrate that ε_d decreases exponentially with d (Λ > 1), achieving
    a logical qubit whose lifetime exceeds the best physical qubit lifetime, and sustain
    below-threshold operation under real-time decoding.
  regime: Sub-threshold physical error regime on superconducting hardware with distances
    d = 3, 5, 7; extrapolation to d = 27 (1,457 qubits) for 10⁻⁶ logical error rate;
    stability tested over 15-hour runs.
  invariants: The logical eigenstate (X_L or Z_L of the ZXXZ surface code) is preserved
    across cycles when correction succeeds; syndrome parity structure is conserved
    per cycle; Λ remains stable across recalibration cycles (average Λ = 2.18 ± 0.07
    over 15 hours).
failed_attempts:
- approach: Repetition codes on prior superconducting processors
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: High-energy impact events occurring approximately once every 10 seconds
    caused large correlated error bursts that manifested a logical error floor around
    10⁻⁶, preventing further exponential suppression of logical error with increasing
    code distance.
  span: s:023
- approach: Surface codes without data-qubit leakage removal
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Leakage to higher excited states of transmon qubits, if unaddressed,
    degraded logical performance disproportionately at larger code distances, confounding
    the measurement of true below-threshold suppression and reducing Λ by roughly
    35%.
  span: s:021
- approach: Classical decoding without real-time streaming capability
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Syndrome information produced by the quantum device at 1.1 μs cycle
    intervals must be decoded as fast as it is generated, but prior decoders could
    not keep pace, and syndrome measurement counts grow quadratically with code distance,
    compounding the real-time decoding bottleneck.
  span: s:005
operator_interface:
  requires:
  - Physical error rate strictly below the code threshold p_thr
  - Syndrome extraction cycle time fast enough that a classical decoder can keep pace
    (latency < cycle time)
  - Ability to detect and remove leakage excitations from data qubits each cycle
  - Multi-qubit entangling gates with fidelity sufficient to place p below p_thr
  produces:
  - Exponential logical error suppression ε_d ~ (p/p_thr)^{(d+1)/2} with measured
    suppression factor Λ > 2
  - Logical qubit lifetime exceeding the best constituent physical qubit lifetime
    (beyond-breakeven)
  - A scalable logical error budget parameterized by (p, p_thr, d) for arbitrary code
    distance
  conflicts_with:
  - Correlated error bursts (e.g., cosmic-ray / phonon events) that create spatially
    localized multi-qubit failures exceeding the code's correction radius
  - Physical error rate at or above threshold where increasing distance d amplifies
    rather than suppresses logical error
  - Decoder latency exceeding the syndrome cycle time, stalling the fault-tolerant
    pipeline
operator_card:
  operator_class: error_correction_or_channel_polarization
  abstract_form: 'Encode fragile information into a redundant multi-component code
    whose logical error rate decreases exponentially with code distance, provided
    the physical error rate is below a critical threshold and a real-time decoder
    keeps pace with syndrome generation.

    '
  before_state: 'A set of noisy physical components, each with error rate p, where
    p is close to but below a critical threshold p_thr; logical information is unprotected
    and errors accumulate linearly.

    '
  obstacle: 'Three coupled obstructions: (1) physical error rate too high for exponential
    suppression to manifest, (2) leakage to non-computational states degrades logical
    fidelity disproportionately at larger distances, and (3) classical decoder latency
    exceeds the syndrome extraction cycle time, preventing real-time feedback.

    '
  transformation: '(a) Improve component coherence and reduce p via fabrication and
    parameter engineering so that p < p_thr. (b) After each syndrome extraction cycle,
    detect and swap leakage excitations from data components to ancillary components,
    annihilating the leakage subspace. (c) Deploy a streaming decoder on a constant-size
    graph buffer that processes syndrome data in real time within the cycle-time budget,
    enabling continuous error correction without pipeline stalls.

    '
  invariant_exploited: 'The topological structure of the code guarantees that logical
    errors require strings of physical errors spanning the full code distance d; when
    p < p_thr, the probability of such strings decreases as (p/p_thr)^{(d+1)/2}, yielding
    exponential suppression. Leakage is orthogonal to the computational subspace and
    can be detected and relocated without disturbing encoded logical information.

    '
  cost_paid: 'Quadratic growth in syndrome measurements per cycle with code distance
    d; O(d²) physical components per logical qubit; real-time classical decoder must
    sustain sub-microsecond latency per cycle; residual correlated error bursts (occurring
    ~once per 10⁸ cycles) impose a logical error floor of ~10⁻¹⁰ that scales poorly
    with distance.

    '
  preconditions:
  - Physical error rate p must be strictly below the code threshold p_thr
  - Leakage detection and removal must be available as a per-cycle operation on data
    components
  - Classical decoder throughput must exceed syndrome generation rate (latency < cycle
    time)
  - Component coherence times must be stable over the full experiment duration (hours)
  failure_modes:
  - Correlated error bursts (spatially localized, ~30-component neighborhoods) create
    a logical error floor ~10⁻¹⁰ that does not decrease with increasing distance
  - If p ≥ p_thr, increasing distance d amplifies logical error rather than suppressing
    it
  - Decoder latency exceeding cycle time stalls the error-correction pipeline, reverting
    to uncorrected behavior
  - Error budget overpredicts suppression factor Λ by ~14%, indicating unmodeled error
    channels that grow in relative importance as p decreases
sources:
- id: PMC-11864966
  title: Quantum error correction below the surface code threshold
  url: https://doi.org/10.1038/s41586-024-08449-y
solves:
- P-quantum-error-correction-below-the-surface-code-threshol
uses:
- surface-code-distance-scaling
- real-time-streaming-decoding
- leakage-subspace-annihilation
- participation-ratio-engineering
- neural-network-syndrome-decoding
breaks_obstacle:
- correlated-error-burst-floor
- real-time-decoding-latency-bottleneck
- leakage-induced-logical-error-floor
depends_on: []
combines_with:
- ARXIV-0905.2246
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 58.65
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** On superconducting processors, a distance-7 surface-code logical qubit achieves 0.143% ± 0.003 per cent error per cycle and lives 2.4 ± 0.3 times longer than its best physical qubit, proving exponential logical error suppression below threshold is real on hardware [s:002].
- **The Trick:** Improved fabrication, participation ratio engineering, and circuit parameter optimization yield higher coherence (T₁ = 68 μs, T₂,CPMG = 89 μs), while data qubit leakage removal (DQLR) and a streaming real-time decoder with 63 ± 17 μs average latency keep the full error-correction stack below threshold [s:009][s:032].
- **Counterfactual:** Without DQLR, distance-5 Λ drops by roughly 35%, and without real-time decoding meeting the 1.1 μs cycle time, non-deterministic logical operations would stall the entire fault-tolerant pipeline [s:021][s:029].

## 1. What Was the Problem?
Quantum information is fragile and quantum operations are error prone; state-of-the-art many-qubit platforms have only recently demonstrated entangling gates with 99.9% fidelity, far short of the <10⁻¹⁰ error rates needed for many applications [s:004]. Quantum error correction promises to fix this by distributing quantum information across many entangled physical qubits, but exponential suppression of logical error only occurs if the physical error rate is below a critical threshold [s:004]. Achieving below-threshold physical error rates is itself a formidable challenge, and fault-tolerant quantum computing imposes further requirements: stability for hours-long timescales, active removal of correlated error sources like leakage, and classical co-processors that decode syndrome information as fast as it is generated [s:005]. The fast operation times of superconducting qubits—ranging from tens to hundreds of nanoseconds—provide a speed advantage but also a challenge for decoding errors both quickly and accurately [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous work running repetition codes found that high-energy impact events occurred approximately once every 10 s, causing large correlated error bursts that manifested a logical error floor of around 10⁻⁶ [s:023]. Such errors would block the ability to run error-corrected algorithms in the future [s:023]. Beyond raw error rates, fault-tolerant quantum computing requires stability for hours-long timescales and active removal of correlated error sources like leakage [s:005]. The classical decoding bottleneck is equally severe: syndrome information produced by the quantum device must be decoded as fast as it is generated, and the fast cycle times of superconducting qubits make this a challenge [s:005]. Prior processors also suffered from leakage to higher excited states of transmon qubits, which, if unaddressed, degrade logical performance disproportionately at larger code distances [s:021].

## 3. What Solution Worked
The team realized surface codes operating below threshold on two Willow processors: a 72-qubit processor running a distance-5 surface code with an integrated real-time decoder, and a 105-qubit processor running a distance-7 surface code [s:006]. Key hardware improvements include improved fabrication techniques, participation ratio engineering, and circuit parameter optimization yielding mean T₁ of 68 μs and T₂,CPMG of 89 μs [s:009]. Data qubit leakage removal (DQLR) swaps leakage excitations to measure qubits or additional leakage removal qubits, boosting distance-5 Λ by 35% [s:021]. Two high-accuracy offline decoders—a neural network decoder and an ensemble of correlated minimum-weight perfect matching decoders augmented with matching synthesis—adapt to device noise via fine-tuning and reinforcement learning [s:010]. A streaming real-time decoder using a sparse blossom algorithm with parallelized block processing achieves 63 ± 17 μs average latency at distance 5, maintaining below-threshold performance under strict 1.1 μs cycle timing [s:031][s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initialize** data qubits in a product state corresponding to a logical eigenstate of either the X_L or Z_L basis of the ZXXZ surface code [s:011].
2. **Repeat** error-correction cycles: measure qubits extract parity information from data qubits and send it to the decoder [s:011].
3. **Remove leakage** after each syndrome extraction via DQLR, swapping leakage excitations from data qubits to measure qubits or dedicated leakage removal qubits [s:011][s:021].
4. **Decode** syndrome data offline with a neural network or ensembled matching synthesis, or in real time with a streaming sparse blossom algorithm operating on a constant-sized graph buffer that does not grow with experiment length [s:010][s:031].
5. **Measure** individual data qubits and check whether the corrected logical measurement outcome agrees with the initial logical state [s:011].
6. **Fit** logical error per cycle ε_d across distances d = 3, 5, 7 and compute Λ via linear regression of ln[ε_d] versus d, obtaining Λ = 2.14 ± 0.02 with the neural network decoder [s:013].
7. **Verify** below-threshold operation by simulating higher distances with a noise model including leakage and stray interactions, observing decisive error suppression [s:014].
8. **Confirm** real-time decoding maintains below-threshold performance: real-time decoder achieves ε₅ = 0.35% ± 0.01% and Λ = 2.0 ± 0.1, compared to offline neural network ε₅ = 0.269% ± 0.008% and Λ = 2.18 ± 0.09 [s:033].

## 5. Concrete Walkthrough / Core Equation
The core scaling law from the paper relates logical error rate ε_d to physical error rate p and threshold p_thr as ε_d ≈ (p / p_thr)^{(d+1)/2} [s:004]. The error suppression factor Λ is defined as the factor by which ε_d decreases when code distance increases by 2, computed via linear regression of ln[ε_d] versus d [s:013]. Let us verify this relationship with concrete numbers from the paper. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Measured logical error rates from the paper (neural network decoder)
# d=3, d=5, d=7 logical error per cycle values
# From s:013: epsilon_7 = 1.43e-3, Lambda = 2.14
# Lambda = eps_d / eps_{d+2}, so eps_5 = eps_7 * Lambda, eps_3 = eps_5 * Lambda
eps7 = 1.43e-3
Lambda = 2.14
eps5 = eps7 * Lambda
eps3 = eps5 * Lambda

# Verify Lambda from ln(eps_d) vs d linear regression
# ln(eps_d) should decrease linearly with slope -ln(Lambda)/2 per unit d
d_vals = np.array([3, 5, 7])
ln_eps = np.log([eps3, eps5, eps7])
slope = np.polyfit(d_vals, ln_eps, 1)[0]
Lambda_from_fit = np.exp(-slope * 2)

# The fit should recover Lambda = 2.14 exactly (by construction)
assert abs(Lambda_from_fit - Lambda) < 1e-10, f"Lambda mismatch: {Lambda_from_fit}"

# Verify the theoretical scaling exponent: eps ~ (p/p_thr)^{(d+1)/2}
# Ratio eps_3/eps_7 should equal (p/p_thr)^{(3+1)/2 - (7+1)/2} = (p/p_thr)^{-2}
# And eps_5/eps_7 = (p/p_thr)^{(5+1)/2 - (7+1)/2} = (p/p_thr)^{-1}
# So Lambda = eps_5/eps_7 = (p/p_thr)^{-1}, meaning p/p_thr = 1/Lambda
p_over_pthr = 1.0 / Lambda
ratio_3_7 = p_over_pthr ** ((3 + 1) / 2 - (7 + 1) / 2)
assert abs(eps3 / eps7 - ratio_3_7) < 1e-10, "Scaling law check failed"
print(f"p/p_thr = {p_over_pthr:.4f}, eps3/eps7 = {eps3/eps7:.4f} — consistent")
```

## 6. Verification & Where It Breaks
The distance-7 logical qubit lifetime of 291 ± 6 μs exceeds the lifetimes of all constituent physical qubits (median 85 ± 7 μs; best 119 ± 13 μs) by a factor of 2.4 ± 0.3, confirming beyond-breakeven operation [s:015]. Stability was verified over 15 hours of repeated runs with recalibration every four runs, maintaining average Λ = 2.18 ± 0.07 [s:022]. However, high-distance repetition codes reveal a logical error floor of 10⁻¹⁰ caused by correlated error bursts—spatially localized to neighborhoods of roughly 30 qubits—that occurred six times over 2 × 10¹⁰ cycles [s:026][s:027]. These bursts, whose origins are not yet understood, preclude larger fault-tolerant circuits [s:026]. The error budget overpredicts Λ by 14%, indicating that most but not all error effects have been captured, and leakage plus stray interactions account for an estimated 17% of the budget, expected to grow in importance as error rates decrease [s:020]. Scaling to a 10⁻⁶ error rate would require a distance-27 logical qubit using 1,457 physical qubits, and syndrome measurements per cycle increase quadratically with code distance, compounding the real-time decoding challenge [s:036].
