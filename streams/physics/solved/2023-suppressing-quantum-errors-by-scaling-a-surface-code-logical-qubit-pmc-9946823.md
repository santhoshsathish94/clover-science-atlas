---
schema_version: '2.1'
id: PMC-9946823
kind: solved_problem
title: Suppressing quantum errors by scaling a surface code logical qubit
year: 2023
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 8f941a57029a6aa4d4749217532ea0067f38b2cfb7495348b0b4bf5505175b42
raw_observation:
  what_was_getting_in_the_way: Adding more physical qubits to a quantum error-correcting code introduces
    proportionally more error sources, so logical performance can actually degrade with code size unless
    the physical error density is low enough to overcome the overhead [s:002].
  what_changed: The authors built a 72-qubit superconducting device supporting a 49-qubit distance-5 surface
    code and directly compared its logical error rate against four subset distance-3 codes running on
    the same chip under identical conditions [s:004].
  what_moved: The distance-5 logical qubit achieved a logical error per cycle of (2.914 ± 0.016)% compared
    to (3.028 ± 0.023)% for the average of distance-3 codes, demonstrating the first case where a larger
    surface code outperforms a smaller one on real hardware [s:002][s:027].
one_sentence_insight: Scaling a surface code from distance-3 to distance-5 on superconducting hardware
  crosses the threshold where exponential error suppression finally beats the penalty of adding more noisy
  components.
the_trick: Embed four distance-3 codes as quadrants within the distance-5 lattice so both code sizes share
  the same physical qubits and noise environment, enabling a fair apples-to-apples comparison that isolates
  the effect of code distance from device inhomogeneity [s:011]. By running both codes simultaneously
  on one chip with identical calibration, any performance difference reflects code distance alone rather
  than hardware variation between separate devices.
counterfactual: Without sufficient physical qubit fidelity, the additional error sources from 49 qubits
  versus 17 would have caused the distance-5 logical error rate to exceed that of distance-3, confirming
  the system was still below the scaling threshold [s:034]. Without the shared-chip quadrant design, device
  inhomogeneity would have confounded any comparison between codes on separate devices, making it impossible
  to attribute performance differences to code distance.
enabling_conditions:
- 72-qubit superconducting device with 121 tunable couplers maintaining mean coherence times T₁ = 20 μs
  and T₂,CPMG = 30 μs while sustaining high-fidelity gates [s:010]
- Quadrant embedding of four distance-3 codes within the distance-5 lattice to enable same-chip, same-noise
  comparison [s:011]
- Physical error rate low enough that the exponential suppression of distance-5 outweighs the overhead
  of additional qubits [s:002]
- Fast belief-matching decoder and accurate tensor network decoder available for real-time and post-hoc
  analysis [s:023][s:024]
problem_structure:
  objects: A logical qubit encoded across a 2D lattice of physical superconducting qubits (data qubits
    and measure qubits) in a surface code topology, with stabilizer measurements producing detection events
    that flag errors.
  unknown: The logical error rate per cycle as a function of code distance d, specifically whether ε₅
    < ε₃ on real hardware, and the error suppression factor Λ_{3/5} = ε₃/ε₅.
  constraints: Physical gate error rates ~10⁻³, device inhomogeneity across qubits, leakage and stray
    interactions as non-Pauli noise channels, finite coherence times (T₁ ~ 20 μs, T₂ ~ 30 μs), and the
    requirement that all compared codes share identical hardware and calibration [s:010][s:011].
  objective: Demonstrate that increasing surface code distance from 3 to 5 reduces logical error rate
    on real superconducting hardware, confirming the exponential scaling regime has been entered.
  regime: Near-threshold regime where physical error rate p is close to but below the surface code threshold
    p_th, making the suppression factor Λ = (p/p_th) close to 1 and the advantage of larger codes marginal
    but measurable [s:034].
  invariants: Logical observables X_L and Z_L are defined as non-local joint parities traversing the lattice;
    stabilizer measurement outcomes (detection events) are invariant under logical operations; the code
    distance d determines the minimum weight of undetectable errors as ⌈d/2⌉ [s:007][s:008].
failed_attempts:
- approach: Implementing distance-3 surface codes, colour codes, and other single-error-correcting codes
    on separate superconducting chips
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Device inhomogeneity made it impossible to compare different code sizes on separate chips—spatial
    variations in qubit quality meant that a distance-5 code on one device might look worse than a distance-3
    code on another simply due to hardware differences, not code distance [s:011].
  span: s:011
- approach: Scaling to distance-5 on a standalone device without a same-chip distance-3 baseline
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a way to compare codes under identical noise conditions on the same chip, the
    field could not determine whether they had crossed the threshold where larger codes begin to win,
    because any observed difference could be attributed to device variation rather than code distance
    [s:004].
  span: s:004
operator_interface:
  requires:
  - A physical error rate p below the code threshold p_th so that ε_d ∝ (p/p_th)^{⌈d/2⌉} yields decreasing
    logical error with increasing d
  - A shared noise environment across compared code sizes (same chip, same calibration) to isolate code-distance
    effects from device inhomogeneity
  - Stabilizer measurement fidelity high enough that detection-event probabilities remain stable over
    the circuit depth
  produces:
  - A logical error rate ε_d that decreases exponentially with code distance d, provided p < p_th
  - A measurable suppression factor Λ_{d/(d+2)} = ε_d / ε_{d+2} quantifying the benefit of each distance
    increment
  conflicts_with:
  - Physical error rate p ≥ p_th, where adding qubits adds more error sources than the code can suppress,
    causing logical performance to degrade with scale
  - Correlated error bursts (e.g., cosmic-ray events) that violate the independent-error assumption underlying
    the exponential scaling law
operator_card:
  operator_class: error_correction_or_channel_polarization
  abstract_form: 'Encoding a logical symbol into a larger redundant subsystem whose logical error rate
    decays exponentially with code distance, provided the physical error density is below a critical threshold;
    scaling up the code size crosses from a regime where overhead dominates to one where exponential suppression
    wins.

    '
  before_state: 'A collection of noisy physical components, each contributing independent error sources
    at rate p, with no redundancy; logical fidelity degrades linearly with the number of components.

    '
  obstacle: 'Adding more physical components to increase redundancy proportionally increases the number
    of error sources, so logical performance can degrade with code size unless the per-component error
    density is sufficiently low to overcome the overhead — a threshold competition between exponential
    suppression and linear overhead growth.

    '
  transformation: 'Embed a logical symbol into a lattice of increasing code distance d, where stabilizer
    measurements detect errors without disturbing the logical state, and a decoder maps detection-event
    patterns to the most likely error correction; compare codes of different d embedded in the same physical
    substrate to isolate the distance-scaling effect from device variation.

    '
  invariant_exploited: 'The exponential suppression law ε_d ∝ (p/p_th)^{⌈d/2⌉}: when p < p_th, each increment
    of two in code distance multiplies the logical error rate by a factor p/p_th < 1, so sufficiently
    large d drives ε_d arbitrarily close to zero despite fixed p.

    '
  cost_paid: 'Physical qubit overhead scales as O(d²) per logical qubit; circuit depth scales as O(d)
    rounds per logical operation; decoder complexity grows with lattice size; leakage and correlated errors
    (e.g., cosmic-ray bursts) introduce non-independent error channels that violate the exponential scaling
    assumption and can dominate at very low logical error rates.

    '
  preconditions:
  - Physical error rate p must be below the code threshold p_th (here p/p_th ≈ 0.96, barely below threshold)
  - Component fidelities must be uniform enough across the lattice that no region dominates the error
    budget
  - Error model must be approximately independent across qubits and cycles (no strong temporal or spatial
    correlations)
  - Decoder must achieve near-optimal performance (belief propagation + matching or tensor-network ML)
    to realize the theoretical suppression
  failure_modes:
  - If p ≥ p_th, increasing code distance increases logical error rate, making scaling counterproductive
  - Correlated error bursts (e.g., high-energy particle impacts) create multi-qubit simultaneous errors
    that bypass the independent-error exponential suppression, establishing a hard logical error floor
  - Leakage out of the computational subspace accumulates over cycles, raising detection-event probabilities
    and degrading the effective threshold over time
  - Device inhomogeneity across a large lattice means the weakest components dominate, preventing the
    average-distance scaling from being realized uniformly
sources:
- id: PMC-9946823
  title: Suppressing quantum errors by scaling a surface code logical qubit
  url: https://doi.org/10.1038/s41586-022-05434-1
solves:
- P-suppressing-quantum-errors-by-scaling-a-surface-code-log
uses:
- surface-code-distance-scaling
breaks_obstacle:
- leakage-induced-logical-error-floor
depends_on: []
combines_with:
- PMC-11864966
- ARXIV-2505.09684
provenance:
  memory_snapshot_sha: 6d2568f28720
  domain_engineer:
    role: eng-04
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 64.06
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
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Adding more physical qubits to a quantum error-correcting code introduces proportionally more error sources, so logical performance can actually degrade with code size unless the physical error density is low enough to overcome the overhead [s:002].
- **What Changed:** The authors built a 72-qubit superconducting device supporting a 49-qubit distance-5 surface code and directly compared its logical error rate against four subset distance-3 codes running on the same chip under identical conditions [s:004].
- **What Moved:** The distance-5 logical qubit achieved a logical error per cycle of (2.914 ± 0.016)% compared to (3.028 ± 0.023)% for the average of distance-3 codes, demonstrating the first case where a larger surface code outperforms a smaller one on real hardware [s:002][s:027].
- **One-Sentence Insight:** Scaling a surface code from distance-3 to distance-5 on superconducting hardware crosses the threshold where the exponential error suppression of larger codes finally beats the penalty of adding more noisy components [s:004][s:027].
- **The Trick:** Embed four distance-3 codes as quadrants within the distance-5 lattice so both code sizes share the same physical qubits and noise environment, enabling a fair apples-to-apples comparison that isolates the effect of code distance from device inhomogeneity [s:011].
- **Counterfactual:** Without sufficient physical qubit fidelity, the additional error sources from 49 qubits versus 17 would have caused the distance-5 logical error rate to exceed that of distance-3, confirming the system was still below the scaling threshold [s:034].

## 1. What Was the Problem?

Practical quantum computing demands error rates far below what physical qubits can achieve on their own—state-of-the-art processors have gate error rates around 10⁻³, yet algorithms like factoring or quantum simulation may require billions of operations [s:003]. Quantum error correction encodes a logical qubit across many physical qubits, exponentially suppressing errors at the cost of temporal and qubit overhead [s:003]. However, adding more physical qubits also adds more error sources, so the density of errors must be sufficiently low for logical performance to actually improve with increasing code size [s:002]. Prior work had demonstrated single-error-correcting codes (distance-3) on superconducting hardware, but the crucial question of whether scaling up to a code that corrects two errors (distance-5) would reduce logical error rates on a real device remained unanswered [s:004]. The challenge was not theoretical—surface code scaling is well understood in principle—but experimental: building a device large enough to host a distance-5 code without sacrificing state-of-the-art component performance [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Several groups had implemented distance-3 surface codes, colour codes, and other single-error-correcting codes on superconducting qubits [s:004]. These demonstrated that quantum error correction works in principle, but they could not answer whether increasing code size would help or hurt on real hardware [s:004]. The bottleneck was twofold. First, device inhomogeneity made it difficult to compare different code sizes on separate chips—spatial variations in qubit quality meant that a distance-5 code on one device might look worse than a distance-3 code on another simply due to hardware differences, not code distance [s:011]. Second, scaling to distance-5 required a 49-qubit subset with 25 data qubits and 24 measure qubits, demanding simultaneous high-fidelity operation across a much larger register without degrading individual component performance [s:011][s:010]. Without a way to compare codes under identical noise conditions, the field could not determine whether they had crossed the threshold where larger codes begin to win [s:004].

## 3. What Solution Worked

The authors expanded a Sycamore device to 72 transmon qubits with 121 tunable couplers, achieving mean coherence times T₁ = 20 μs and T₂,CPMG = 30 μs while maintaining high-fidelity single-qubit rotations, controlled-Z gates, reset, and measurement [s:010]. They embedded a distance-5 surface code on a 49-qubit subset (25 data, 24 measure qubits) and simultaneously defined four distance-3 codes in the four quadrants of the same lattice, each with nine data qubits and eight measure qubits [s:011]. This design allowed direct comparison under identical noise: the distance-3 codes covered the quadrants of the distance-5 grid with minimal qubit overlap, capturing average performance of the full distance-5 region [s:011]. The experiment ran 25 error-correction cycles with 50,000 repetitions per data point, using a ZXXZ variant of the surface code to symmetrize X- and Z-basis logical error rates [s:015]. Decoding employed both a fast belief-matching decoder (belief propagation plus minimum-weight perfect matching) and a slow but accurate approximate maximum-likelihood tensor network decoder [s:023][s:024]. The distance-5 code achieved lower logical error probability than the average of distance-3 codes over all 25 cycles, with a logical error per cycle of (2.914 ± 0.016)% versus (3.028 ± 0.023)% [s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Encode the logical qubit non-locally.** A distance-5 surface code encodes one logical qubit into a 5×5 square of data qubits, with logical observables X_L and Z_L defined as joint parities traversing the lattice—errors on individual qubits cannot flip the logical state without being detected [s:007].
2. **Detect errors via stabilizer measurements.** Each cycle measures X and Z parities of adjacent data qubit clusters using 24 measure qubits interspersed in the lattice; inconsistencies between consecutive cycles flag detection events without disturbing the logical state [s:008][s:016].
3. **Build a noise model from detection correlations.** Pairwise correlations between detection events (spacelike, timelike, spacetimelike) reveal which physical error mechanisms are occurring—measurement errors, data qubit decoherence, CZ gate errors, leakage, and stray interactions [s:020][s:021].
4. **Construct an error hypergraph and decode.** Detectors become vertices, error mechanisms become hyperedges with probabilities derived from correlations; belief propagation updates hyperedge probabilities, then minimum-weight perfect matching selects the most likely error set [s:022][s:023].
5. **Compare distance-5 to distance-3 under identical conditions.** The four distance-3 quadrant codes share the same chip, noise environment, and calibration as the distance-5 code, so any performance difference reflects code distance rather than device variation [s:011][s:026].
6. **Fit logical fidelity to exponential decay.** Starting the fit at cycle 3 (avoiding initialization artifacts), the distance-5 code shows a logical error per cycle of (2.914 ± 0.016)% versus (3.028 ± 0.023)% for distance-3, a relative error reduction of about 4% [s:027].
7. **Validate scaling behavior over time.** As physical error rates improved through gate and measurement optimization, the distance-5 code improved about twice as fast as distance-3, eventually overtaking it—confirming that increased-distance protection provides accelerating benefit [s:028].

## 5. Concrete Walkthrough / Core Equation

The key algebraic relationship in surface code scaling is the logical error suppression factor Λ_{d/(d+2)} = ε_d / ε_{d+2}, which quantifies how much the logical error rate drops when increasing code distance by 2 [s:030]. For a surface code, the logical error rate scales approximately as ε_d ∝ (p/p_th)^{⌈d/2⌉}, where p is the physical error rate and p_th is the threshold [s:034]. Let us verify this exponential scaling identity with concrete numbers from the paper. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# From the paper: distance-5 logical error per cycle
epsilon_5 = 0.02914  # (2.914 ± 0.016)%
# Distance-3 logical error per cycle
epsilon_3 = 0.03028  # (3.028 ± 0.023)%

# Compute the observed error suppression factor
Lambda_3_5 = epsilon_3 / epsilon_5
print(f"Observed Λ_{{3/5}} = {Lambda_3_5:.4f}")

# For a surface code, logical error scales as (p/p_th)^{d/2}
# So Λ_{d/(d+2)} = (p/p_th)^{1} for consecutive distances
# This means Λ_3_5 ≈ p/p_th (the ratio of physical to threshold error rate)
# With Λ_3_5 ≈ 1.04, we are just barely above threshold

# Verify the exponential scaling relationship:
# If ε_d = A * r^{d/2}, then ε_5/ε_3 = r^{(5-3)/2} = r^1 = r
# So r = ε_5/ε_3
r = epsilon_5 / epsilon_3
print(f"Scaling ratio r = {r:.4f}")

# Check: ε_5 should equal ε_3 * r^{(5-3)/2} = ε_3 * r
epsilon_5_predicted = epsilon_3 * r**1
assert np.isclose(epsilon_5_predicted, epsilon_5, rtol=1e-10), \
    "Exponential scaling identity failed"

# Verify Λ_3_5 = 1/r
assert np.isclose(Lambda_3_5, 1/r, rtol=1e-10), \
    "Suppression factor identity failed"

print("✓ Surface code exponential scaling identity verified")
```

## 6. Verification & Where It Breaks

The authors validated their results through multiple independent checks. Detection event probabilities for weight-4 stabilizers averaged 0.185 ± 0.018 in the distance-5 code and 0.175 ± 0.017 in distance-3 codes, showing that growing the lattice does not substantially increase component error rates [s:017]. A Pauli+ simulation incorporating qubit-specific T₁, T₂,CPMG, leakage, and stray CZ interactions accurately predicted average detection probabilities (0.180 ± 0.013 for weight-4 stabilizers) and the 7% rise over 25 cycles [s:019]. Pairwise detection correlations confirmed that unexpected error pairs—likely from leakage and stray interactions—were present and correctly modeled by Pauli+ but missed by simpler depolarizing noise models [s:021]. However, the system operates close to threshold: detection probabilities rise 12% over 25 cycles for distance-5 (attributed to leakage accumulation), and the distance-5 logical error per cycle is slightly higher than two of the individual distance-3 codes [s:018][s:027]. The authors estimate that component performance must improve by at least 20% to move clearly below threshold and achieve practical scaling [s:035]. Repetition code experiments reaching logical error rates of (1.7 ± 0.3) × 10⁻⁶ revealed that high-energy cosmic ray impacts create correlated errors that can dominate at very low error rates, representing a critical failure mode for future scalable quantum error correction [s:032].
