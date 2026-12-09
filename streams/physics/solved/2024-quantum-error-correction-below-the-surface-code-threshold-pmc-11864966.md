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
one_sentence_insight: Operating surface codes below the critical physical error threshold on improved
  superconducting processors achieves exponential logical error suppression, with a distance-7 logical
  qubit outliving its best physical qubit by 2.4×.
the_trick: 'Three ingredients combine to push below threshold: improved fabrication and coherence (T₁
  = 68 μs, T₂ = 89 μs) that lowers the physical error rate, active data-qubit leakage removal that swaps
  stray excitations to dedicated qubits (boosting Λ by 35%), and a streaming real-time decoder with a
  sparse blossom algorithm that keeps pace with the 1.1 μs cycle time at 63 μs average latency. Together
  these ensure the physical error rate stays below the critical threshold where exponential suppression
  kicks in.'
counterfactual: Without below-threshold operation, adding more physical qubits per logical qubit would
  not reduce logical error rates, making scalable fault-tolerant quantum computing impossible. Without
  the real-time decoder, a growing backlog of syndrome data would cause computation time to increase exponentially,
  stalling the error-correction cycle entirely.
enabling_conditions:
- Improved qubit coherence via fabrication advances, participation ratio engineering, and circuit parameter
  optimization (T₁ = 68 μs, T₂,CPMG = 89 μs)
- Active data-qubit leakage removal (DQLR) using dedicated swap qubits to expel leakage excitations each
  cycle
- Streaming real-time decoder (sparse blossom algorithm with parallelized block processing) sustaining
  below-threshold performance at 63 ± 17 μs average latency
- Physical error rate pushed sufficiently below the surface code critical threshold to enter the exponential
  suppression regime
problem_structure:
  objects: Logical qubits encoded via surface codes on superconducting processors, with data qubits, measure
    qubits, and leakage-removal qubits undergoing repeated syndrome-extraction cycles at 1.1 μs intervals.
  unknown: The logical error rate ε_d as a function of code distance d, and whether the physical error
    rate p lies below the critical threshold p_thr to guarantee exponential suppression.
  constraints: Physical error rate must be below threshold; correlated error bursts (cosmic-ray-like events)
    cause localized multi-qubit damage; leakage errors must be actively removed each cycle; classical
    decoder throughput must match the 1.1 μs syndrome generation rate; system must remain stable over
    hours-long timescales.
  objective: Demonstrate that logical error rate ε_d decreases exponentially with code distance d (i.e.,
    suppression factor Λ > 1), achieving logical qubit lifetime exceeding the best physical qubit lifetime.
  regime: Below-threshold regime where p/p_thr < 1, with code distances d = 3, 5, 7 on 72–105 qubit superconducting
    processors, targeting sustained operation over 10⁶ cycles (~1 s) and stability over 15+ hours.
  invariants: The logical information is encoded in a topological subspace protected by the surface code's
    gauge structure; parity-check measurements extract error syndromes without collapsing the logical
    state; the suppression factor Λ is extracted from the slope of ln(ε_d) versus d and should remain
    constant below threshold.
failed_attempts:
- approach: High-distance repetition codes on prior superconducting processors
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: High-energy impact events occurred approximately once every 10 seconds, causing large
    correlated error bursts that manifested a logical error floor around 10⁻⁶, which blocked the ability
    to run error-corrected algorithms at scale.
  span: s:023
- approach: Prior processors without real-time decoding infrastructure
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: 'The classical decoding bottleneck was severe: if the decoder cannot process syndrome
    measurements fast enough relative to the 1.1 μs cycle time, an increasing backlog causes computation
    time to grow exponentially, making sustained error correction infeasible.'
  span: s:029
- approach: Prior processors lacking sufficient coherence times for below-threshold operation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Earlier processors lacked both the coherence times and the real-time decoding infrastructure
    needed to push the physical error rate below the surface code threshold, preventing the exponential
    suppression regime from being reached.
  span: s:006
operator_interface:
  requires:
  - Physical error rate strictly below a critical threshold p_thr for the encoding scheme
  - Coherence times of constituent physical units long enough to sustain many correction cycles
  - Classical coprocessor throughput matching or exceeding the syndrome generation rate
  - Active mechanism to remove non-computational-state leakage faster than it accumulates
  produces:
  - Logical error rate suppressed exponentially with code distance d, with suppression factor Lambda >
    1
  - Logical qubit lifetime exceeding the best physical qubit lifetime (beyond-breakeven regime)
  - Scalable encoding where increasing physical resources monotonically decreases logical error
  conflicts_with:
  - Physical error rate at or above threshold p_thr, where increasing code distance does not reduce logical
    error
  - Correlated error bursts spanning more than the code distance, which defeat local syndrome extraction
  - Decoder latency exceeding the syndrome cycle time, causing unbounded backlog and exponential computation
    growth
operator_card:
  operator_class: error_correction_or_channel_polarization
  abstract_form: 'Encode fragile information into a redundant multi-unit representation, repeatedly extract
    local syndrome parity to detect and correct errors, and exploit sub-threshold physical error rates
    to achieve exponential suppression of logical error with increasing code distance.

    '
  before_state: 'A set of noisy physical units each storing fragile information with error rate p, where
    p is close to but below a critical threshold p_thr, and where correlated error sources (leakage, burst
    events) threaten to dominate over independent stochastic errors.

    '
  obstacle: 'When p >= p_thr, adding more redundant units increases rather than decreases logical error;
    even below threshold, correlated error bursts and decoder throughput bottlenecks create a logical
    error floor that prevents exponential suppression from being realized in practice.

    '
  transformation: 'Distribute logical information across d physical units in a topological code lattice;
    cycle through syndrome extraction to measure local parities; apply real-time decoding to identify
    error chains; actively swap non-computational leakage to dedicated removal qubits; repeat at cycle
    time matching decoder latency to maintain a bounded backlog.

    '
  invariant_exploited: 'Below-threshold exponential scaling law: logical error rate ε_d ~ (p/p_thr)^{(d+1)/2},
    so the ratio ε_{d+2}/ε_d = p/p_thr < 1 is invariant under code-distance increase, guaranteeing monotonic
    improvement with scale.

    '
  cost_paid: 'Overhead of d physical qubits per logical qubit (quadratic in code distance for 2D surface
    codes); real-time classical decoding hardware with latency budget matching the cycle time; dedicated
    leakage-removal ancillae; ~17% of error budget unaccounted for by the noise model (stray interactions,
    TLS defects).

    '
  preconditions:
  - Physical error rate p must be strictly below threshold p_thr of the encoding scheme
  - Constituent unit coherence times must exceed the total correction cycle duration by a sufficient margin
  - Classical decoder must process syndromes at a rate >= syndrome generation rate to avoid backlog divergence
  - Correlated error burst size must be smaller than the code distance d
  failure_modes:
  - Correlated error bursts spanning ~30 qubits create a logical error floor at ~10⁻¹⁰, precluding larger
    fault-tolerant circuits
  - Decoder latency exceeding cycle time causes exponential growth in syndrome backlog, destroying real-time
    correction
  - At or above threshold, increasing code distance increases logical error rate, making scalability impossible
  - Uncharacterized error mechanisms (e.g., transient TLS defects) can cause quadrant-dependent fluctuations
    that degrade suppression factor Λ
sources:
- id: PMC-11864966
  title: Quantum error correction below the surface code threshold
  url: https://doi.org/10.1038/s41586-024-08449-y
solves:
- P-quantum-error-correction-below-the-surface-code-threshol
uses:
- exponential-error-suppression-below-threshold
- active-leakage-removal-via-swap
- streaming-real-time-decoder
breaks_obstacle:
- logical-error-floor-from-correlated-bursts
- classical-decoder-throughput-bottleneck
- leakage-induced-correlated-error-accumulation
depends_on: []
combines_with:
- ARXIV-0905.2246
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 58.0
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By operating surface codes below the critical physical error threshold on a new generation of superconducting processors, the logical error rate is suppressed exponentially with code distance, achieving a distance-7 logical qubit whose lifetime exceeds its best physical qubit by a factor of 2.4 ± 0.3 [s:002].
- **The Trick:** The key enabler is a combination of improved qubit coherence, active leakage removal via dedicated swap qubits, and a streaming real-time decoder that keeps pace with the 1.1 μs cycle time, all of which together push the physical error rate sufficiently below threshold to realize exponential suppression [s:006][s:031].
- **Counterfactual:** Without below-threshold operation, adding more physical qubits per logical qubit would not reduce logical error rates, making scalable fault-tolerant quantum computing impossible [s:004].

## 1. What Was the Problem?

Quantum information is fragile and quantum operations are error-prone, with state-of-the-art many-qubit platforms demonstrating entangling gates at only 99.9% fidelity—far short of the <10⁻¹⁰ error rates needed for many applications [s:004]. Quantum error correction promises to solve this by distributing quantum information across many entangled physical qubits, but exponential suppression of logical error rates only occurs if the physical error rate is below a critical threshold [s:004]. Achieving below-threshold physical error rates is itself a formidable challenge, and fault-tolerant quantum computing imposes additional requirements: stability over hours-long timescales, active removal of correlated error sources like leakage, and classical co-processors that decode syndrome information as fast as it is generated [s:005]. The fast operation times of superconducting qubits (tens to hundreds of nanoseconds) provide a speed advantage but also create a severe decoding challenge [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous work running repetition codes found that high-energy impact events occurred approximately once every 10 s, causing large correlated error bursts that manifested a logical error floor of around 10⁻⁶ [s:023]. Such errors would block the ability to run error-corrected algorithms in the future [s:023]. Beyond raw error rates, fault-tolerant quantum computing requires stability for hours-long timescales and active removal of correlated error sources like leakage [s:005]. The classical decoding bottleneck is equally severe: the throughput of transmitting, processing, and decoding syndrome information must keep pace with the fast error-correcting cycle time of 1.1 μs [s:029]. If the decoder cannot process measurements fast enough, an increasing backlog of syndrome information causes an exponential increase in computation time [s:029]. Prior processors lacked both the coherence times and the real-time decoding infrastructure needed to demonstrate sustained below-threshold surface code operation [s:006][s:009].

## 3. What Solution Worked

The team realized surface codes operating below threshold on two Willow processors: a 72-qubit processor running a distance-5 surface code with an integrated real-time decoder, and a 105-qubit processor running a distance-7 surface code [s:006]. The 105-qubit processor features improved fabrication techniques, participation ratio engineering, and circuit parameter optimization, yielding a mean coherence time T₁ of 68 μs and T₂,CPMG of 89 μs [s:009]. Active data qubit leakage removal (DQLR) swaps leakage excitations to measure qubits or additional leakage removal qubits, substantially boosting distance-5 performance with a 35% increase in Λ [s:021]. Two high-accuracy offline decoders—a neural network decoder and an ensemble of correlated minimum-weight perfect matching decoders—are fine-tuned to device noise [s:010]. A streaming real-time decoder using a sparse blossom algorithm with parallelized block processing maintains below-threshold performance at 63 ± 17 μs average latency for distance-5 codes up to 10⁶ cycles [s:031][s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Improved processor fabrication and coherence:** The Willow processor achieves mean T₁ of 68 μs and T₂,CPMG of 89 μs through improved fabrication, participation ratio engineering, and circuit parameter optimization, which increases the fidelity of all operations [s:009].
2. **Surface code memory protocol:** Data qubits are prepared in a logical eigenstate, then repeated cycles of error correction extract parity information via measure qubits, with data qubit leakage removal (DQLR) run after each syndrome extraction to ensure leakage is short-lived [s:011].
3. **Below-threshold physical error rates:** The bulk error detection probability is pdet = (7.7%, 8.5%, 8.7%) for d = (3, 5, 7), with the increase attributed to finite-size effects and parasitic couplings expected to saturate at larger sizes [s:012].
4. **Exponential logical error suppression:** With the neural network decoder, Λ = 2.14 ± 0.02 and ε₇ = (1.43 ± 0.03) × 10⁻³, confirming below-threshold operation [s:013].
5. **Beyond breakeven:** The distance-7 logical qubit lifetime is 291 ± 6 μs, exceeding the lifetimes of all constituent physical qubits (median, 85 ± 7 μs; best, 119 ± 13 μs) by a factor of 2.4 ± 0.3 [s:015].
6. **Leakage mitigation:** DQLR boosts distance-5 performance by 35% in Λ while detection probability decreases by only 12%, showing detection probability is only a good proxy for logical error suppression if errors are uncorrelated [s:021].
7. **Real-time decoding:** A streaming decoder with a sparse blossom algorithm and parallelized block processing achieves 63 ± 17 μs average latency independent of experiment length up to 1.1 s, maintaining below-threshold performance with ε₅ = 0.35% ± 0.01% and Λ = 2.0 ± 0.1 [s:032][s:033].

## 5. Concrete Walkthrough / Core Equation

The core equation from the paper relates logical error rate ε_d to physical error rate p and threshold p_thr as ε_d ≈ (p/p_thr)^{(d+1)/2} [s:004]. The error suppression factor Λ is defined as the factor by which logical error rate decreases when code distance increases by 2, computed via linear regression of ln[ε_d] versus d [s:013]. Let us verify this exponential scaling relationship with a concrete toy example [d:toy_check].

Suppose p/p_thr = 0.1 and we compare distances d = 3, 5, 7. The theoretical logical error rates are ε₃ = 0.1² = 0.01, ε₅ = 0.1³ = 0.001, ε₇ = 0.1⁴ = 0.0001. The suppression factor Λ should satisfy ε_{d+2}/ε_d = (p/p_thr) = 0.1, so Λ = 1/0.1 = 10 in this idealized case. We verify the ratio identity [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters: p/p_thr ratio and code distances
p_over_pthr = 0.1
distances = [3, 5, 7]

# Compute logical error rates: eps_d = (p/p_thr)^((d+1)/2)
eps = {d: p_over_pthr ** ((d + 1) / 2) for d in distances}

# Verify exponential suppression: eps_{d+2} / eps_d = p/p_thr
for d in [3, 5]:
    ratio = eps[d + 2] / eps[d]
    assert abs(ratio - p_over_pthr) < 1e-12, f"Ratio mismatch at d={d}"

# Verify Lambda from linear regression of ln(eps) vs d
ln_eps = np.array([np.log(eps[d]) for d in distances])
d_arr = np.array(distances, dtype=float)
slope, intercept = np.polyfit(d_arr, ln_eps, 1)
# slope = ln(p/p_thr), so Lambda = exp(-slope * 2)
Lambda = np.exp(-slope * 2)
assert abs(Lambda - 1 / p_over_pthr) < 1e-10, f"Lambda mismatch: {Lambda}"
```

## 6. Verification & Where It Breaks

The below-threshold performance is verified through multiple independent checks. Simulations based on a detailed noise model including leakage and stray interactions show reasonable agreement with experiment and decisive error suppression, affirming below-threshold operation [s:014]. The error budget analysis overpredicts Λ by only 14%, indicating most but not all error effects are captured, with leakage and stray interactions making up an estimated 17% of the budget [s:020]. Performance is stable over 15 hours of repeated runs with an average Λ = 2.18 ± 0.07, though a transient TLS causes fluctuation in the worst distance-3 quadrant that is suppressed in the distance-5 code [s:022]. However, high-distance repetition codes reveal a logical error floor of 10⁻¹⁰ caused by correlated error bursts localized to neighborhoods of roughly 30 qubits, occurring six times over 2 × 10¹⁰ cycles [s:026][s:027]. These bursts, whose origins are not yet understood, set a current error floor that precludes larger fault-tolerant circuits [s:026]. Additionally, achieving a 10⁻⁶ error rate would require a distance-27 logical qubit using 1,457 physical qubits, and scaling up will bring additional real-time decoding challenges as syndrome measurements per cycle increase quadratically with code distance [s:036].
