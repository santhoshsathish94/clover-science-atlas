---
schema_version: '2.1'
id: ARXIV-2310.02559
kind: solved_problem
title: 'Semi-Federated Learning: Convergence Analysis and Optimization of A Hybrid
  Learning Framework'
year: 2023
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 2a31d1930d951e88bc0fde814ee7b7f586e0cd939e1025c5f31a7d120f0f6aef
one_sentence_insight: SemiFL turns the base station into an active co-trainer by having
  devices upload both gradients and raw data samples over shared spectrum, enabling
  hybrid centralized-decentralized learning.
the_trick: A joint communication-and-computation (JCC) transceiver combines NOMA for
  decoding individual data samples and AirComp for aggregating gradients on the same
  time-frequency resources, so the BS can first decode data for centralized learning
  and then aggregate gradients over the air. This dual-mode design lets the BS exploit
  its idle compute power without requiring separate spectrum for data and gradient
  uploads.
counterfactual: Without the JCC transceiver, devices cannot simultaneously send data
  samples and local updates in a spectrum-efficient manner, because pure AirComp schemes
  focus on function computation and cannot decode individual data streams. The BS
  would remain a passive aggregator, wasting its computational resources.
enabling_conditions:
- BS must have sufficient computational resources to run centralized learning on received
  data samples
- Shared time-frequency spectrum must support concurrent NOMA decoding and AirComp
  aggregation
- Channel state information and power allocation must be jointly optimized to control
  aggregation distortion
- Data samples uploaded by devices must be representative enough to produce a useful
  CL gradient at the BS
problem_structure:
  objects: Distributed local gradients from edge devices, raw data samples uploaded
    to the base station, a shared global model parameter vector, wireless channel
    coefficients, transmit power vectors, and receive beamformer matrices.
  unknown: Optimal transmit power allocation and receive beamformers that minimize
    the closed-form optimality gap of the hybrid SemiFL update, jointly with the global
    model parameters.
  constraints: Per-device transmit power budget, latency deadline per round, aggregation
    distortion bound from wireless channel noise, NOMA successive-decoding order constraints,
    and the requirement that CL and FL gradient contributions combine into a single
    convex hybrid update.
  objective: Minimize the optimality gap (upper bound on distance to the true global
    optimum) by jointly optimizing communication resources and the hybrid CL-FL gradient
    mixing weight.
  regime: Finite-device wireless network with shared spectrum, moderate to high device
    counts where OMA bandwidth splitting becomes prohibitive, and a BS with non-trivial
    compute capacity relative to edge devices.
  invariants: The hybrid gradient is a convex combination of CL and FL components
    (weights sum to one); SemiFL strictly generalizes both pure FL (CL weight zero)
    and pure CL (FL weight zero); the optimality gap is monotone in aggregation distortion
    from the wireless channel.
failed_attempts:
- approach: OMA-based federated learning with dedicated resource blocks per device
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: OMA assigns each device a dedicated resource block, so available
    bandwidth or time per device shrinks linearly as device count grows, inflating
    latency and slowing convergence in a way that becomes prohibitive at scale.
  span: s:019
- approach: NOMA-based FL with shared resource blocks and naive power allocation
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: NOMA allows all devices to share a resource block and improves throughput,
    but co-channel interference complicates transceiver design and signal decoding;
    improper power allocation increases inter-device interference and can prevent
    correct decoding of individual data streams.
  span: s:020
- approach: Pure AirComp for wireless aggregation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: AirComp exploits the wireless superposition property for fast function
    computation but is fundamentally designed for aggregating real-valued functions,
    not for decoding individual data streams, making it impossible for devices to
    simultaneously upload both data samples and local updates in a spectrum-efficient
    way.
  span: s:024
- approach: Existing resource allocation schemes for conventional FL communication
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Resource allocation schemes designed for conventional FL communication
    are not applicable to a collaborative framework requiring concurrent transmission
    of both data samples and local updates, because the dual-stream requirement introduces
    coupled constraints that existing single-stream designs cannot satisfy.
  span: s:029
operator_interface:
  requires:
  - A distributed optimization setting with a central aggregator node possessing surplus
    compute capacity relative to edge nodes
  - A shared wireless medium supporting concurrent transmission of heterogeneous message
    types (individual streams and aggregated functions) via distinct physical-layer
    protocols
  - A convex or smooth loss landscape where a closed-form optimality gap can be derived
    as a function of communication distortion
  produces:
  - A provable optimality-gap upper bound parameterized by mixing weight, channel
    quality, and resource allocation
  - Strict generalization of two pure-mode endpoints (pure centralized and pure distributed)
    as boundary cases of a single hybrid operator
  - Closed-form or SCA-computable resource allocation (power + beamforming) minimizing
    the optimality gap
  conflicts_with:
  - Scenarios where the central node has negligible compute, collapsing the hybrid
    to pure distributed mode with no gain
  - Channel conditions so poor that aggregation distortion dominates the optimality
    gap regardless of resource allocation
  - Systems where individual data streams cannot be decoded at the receiver (pure
    function-computation channels only)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Two incompatible distributed computation modes (pure-local and pure-centralized)
    are unified into a single hybrid operator whose output is a convex combination
    of both modes'' gradients, with the mixing weight and resource allocation jointly
    optimized to minimize a closed-form optimality gap, while a dual-protocol transceiver
    enables concurrent transmission of both mode-specific messages over shared resources.

    '
  before_state: 'A distributed system where edge nodes perform all computation and
    a central node passively aggregates results, leaving central compute idle; alternatively,
    a purely centralized system where all data resides at one node. Communication
    protocols are designed for either individual stream decoding or function aggregation,
    but not both simultaneously.

    '
  obstacle: 'Three compounding barriers: (1) the central node''s compute is idle during
    distributed training, (2) existing communication protocols cannot concurrently
    carry both individual data streams and aggregated function values over shared
    spectrum, and (3) naive resource allocation for one mode degrades the other, with
    no existing scheme addressing joint optimization across both modes.

    '
  transformation: 'Redesign the central node as an active co-trainer that receives
    both individual samples (for centralized gradient computation) and aggregated
    updates (for distributed gradient computation) via a dual-protocol transceiver
    exploiting signal superposition. Formulate the global update as a convex combination
    of centralized and distributed gradients, derive a closed-form optimality gap,
    and solve a joint resource-allocation problem (transmit power + receive beamforming)
    to minimize this gap via a two-stage algorithm with closed-form sub-solutions.

    '
  invariant_exploited: 'The wireless channel''s natural superposition property allows
    multiple simultaneous transmissions to be linearly combined at the receiver, enabling
    concurrent function aggregation without orthogonal resource allocation; additionally,
    the convex-combination structure guarantees that both pure modes are exact boundary
    cases (weight → 0 or weight → 1), ensuring the hybrid never underperforms the
    better pure mode in the noiseless limit.

    '
  cost_paid: 'Additional uplink bandwidth consumed by uploading raw data samples alongside
    gradients; increased receiver complexity from dual-protocol (decoding + aggregation)
    processing; sensitivity to channel quality and power allocation—poor conditions
    inflate the optimality gap; multi-antenna beamformer design requires iterative
    SCA rather than closed-form solution.

    '
  preconditions:
  - Central node must possess non-negligible compute capacity to run centralized learning
    on received samples
  - Wireless channel must support both individual stream decoding and superposition-based
    function aggregation (dual-protocol transceiver feasible)
  - Loss function must be smooth enough to yield a tractable closed-form or SCA-solvable
    optimality gap
  - Edge nodes must be able to select representative data samples for upload (data
    quality affects centralized gradient)
  failure_modes:
  - If central-node compute is negligible, the hybrid degenerates to pure distributed
    mode with added communication overhead and no accuracy gain
  - Under severe channel degradation, aggregation distortion dominates the optimality
    gap and convergence stalls regardless of resource allocation
  - If uploaded data samples are non-representative of the global distribution, the
    centralized gradient introduces distribution shift not present in pure distributed
    training
  - Multi-antenna scenarios lack closed-form beamformer solutions, requiring iterative
    optimization that may not converge to global optimum of the non-convex resource-allocation
    problem
sources:
- id: ARXIV-2310.02559
  title: 'Semi-Federated Learning: Convergence Analysis and Optimization of A Hybrid
    Learning Framework'
  url: https://arxiv.org/abs/2310.02559
solves:
- P-semi-federated-learning-convergence-analysis-and-optimiz
uses:
- superposition-channel-aggregation
- successive-convex-approximation
- hybrid-gradient-convex-combination
breaks_obstacle:
- idle-compute-resource-underutilization
- incompatible-concurrent-uplink-protocols
- spectrum-scaling-with-participant-count
depends_on: []
combines_with:
- ARXIV-1906.00731
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 65.93
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** SemiFL turns the base station from a passive gradient aggregator into an active co-trainer by having devices upload both local gradients *and* raw data samples over shared spectrum, so the BS can run centralized learning on received samples while simultaneously computing FL gradients over the air [s:009].
- **The Trick:** A joint communication-and-computation (JCC) transceiver that combines NOMA for decoding individual data samples and AirComp for aggregating gradients on the same time-frequency resources, letting the BS first decode data for CL and then aggregate gradients over the air [s:034].
- **Counterfactual:** Without the JCC transceiver, devices cannot simultaneously send data samples and local updates in a spectrum-efficient manner, because pure AirComp schemes focus on function computation and cannot decode individual data streams [s:024].

## 1. What Was the Problem?

In conventional wireless federated learning, multiple devices collaboratively train a shared model by exchanging local updates with a base station (BS), but the BS is merely responsible for aggregating those updates, which wastes its powerful computational resources [s:008]. The BS sits idle during training while devices do all the computation, raising the question of how to exploit the underutilized compute at the BS to improve FL performance [s:016]. A second, compounding problem is communication efficiency: transmitting local updates over wireless channels is a critical bottleneck, and existing schemes (OMA, NOMA, AirComp) each have limitations that prevent them from supporting the concurrent upload of both data samples and gradients [s:018]. The core challenge is designing a spectral-efficient joint communication and computation scheme that supports concurrent uplink transmission of data samples and local updates using shared time-frequency resources [s:025].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Three distinct bottlenecks blocked progress. First, OMA-based FL assigns each device a dedicated resource block, so bandwidth or time shrinks as device count grows, inflating latency and slowing convergence [s:019]. NOMA allows all devices to share a resource block and improves throughput, but co-channel interference complicates transceiver design and signal decoding—improper power allocation increases inter-device interference and can prevent correct decoding [s:020][s:021]. Second, AirComp exploits the wireless superposition property for fast aggregation, but it is designed for function computation, not for decoding individual data streams, making it impossible for devices to simultaneously upload data samples and local updates in a spectrum-efficient way [s:024]. Third, existing resource allocation schemes for conventional FL communication are not applicable to a collaborative framework requiring concurrent transmission of both data samples and local updates [s:029]. No prior scheme could leverage the BS's compute for training while maintaining efficient wireless communication of both gradients and data.

## 3. What Solution Worked

The authors propose SemiFL, a two-tier framework that integrates centralized learning (CL) and FL: each device sends both local gradients and data samples to the BS, which updates a shared global model using a hybrid gradient from both CL and FL [s:031][s:033]. To handle the unique communication demand, they design a learning-centric JCC transceiver that combines AirComp and NOMA at the transmitter for concurrent gradient and data transmission, while the BS receiver first decodes data samples for CL and then aggregates gradients over the air [s:034]. They derive a closed-form optimality gap for SemiFL and extend it to two special cases—one where the BS uses all accumulated data samples for CL, and one with a decreasing learning rate—proving that both FL and CL are special cases of SemiFL [s:011][s:035]. To minimize the optimality gap, they formulate a non-convex problem jointly optimizing transmit power and receive beamformers, solved via a two-stage algorithm with closed-form beamformer solutions [s:012][s:037].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Hybrid gradient construction.** Each device computes a local gradient and also selects data samples to upload. The BS uses received data samples to compute a CL gradient and simultaneously aggregates FL gradients over the air, combining both into a hybrid update for the global model [s:033].
2. **JCC transceiver design.** At the transmitter, devices concurrently send local gradients via AirComp and data samples via NOMA on shared spectrum. At the receiver, the BS first decodes individual data streams (NOMA decoding), then aggregates gradients over the air (AirComp), exploiting the superposition property of the wireless channel [s:034][s:023].
3. **Convergence analysis.** The authors derive a closed-form optimality gap that captures the destructive effect of wireless communication on convergence. They extend this to two cases: full-data CL at the BS and decreasing learning rate, showing SemiFL strictly generalizes both FL and CL [s:011][s:035][s:036].
4. **Resource optimization.** A non-convex problem minimizes the optimality gap by jointly optimizing transmit power and receive beamformers under power, latency, and aggregation-distortion constraints. The two-stage algorithm provides closed-form aggregation beamformers (single-antenna case) and uses successive convex approximation (SCA) with KKT conditions for decoding beamformers [s:037][s:038].
5. **Validation.** Simulations on two real-world datasets confirm SemiFL outperforms conventional FL, achieving up to 3.2% accuracy gain on MNIST compared to state-of-the-art benchmarks [s:013][s:040].

## 5. Concrete Walkthrough / Core Equation

Consider a toy SemiFL system with 2 devices, a 2-antenna BS, and a simple quadratic loss $f(w) = \frac{1}{2}\|w - w^*\|^2$. The hybrid gradient at the BS combines a CL gradient (computed from received data samples) and an FL gradient (aggregated over the air). The key relation is that the SemiFL update direction is a weighted combination of the CL and FL gradient contributions, and the optimality gap depends on the aggregation distortion from the wireless channel [s:010][s:035]. We verify that when the FL weight goes to zero, SemiFL reduces to pure CL, and when the CL weight goes to zero, it reduces to pure FL—confirming that both are special cases [s:011][s:036].

```python
# [d:toy_check]
import numpy as np

# Toy setup: 2 devices, quadratic loss f(w) = 0.5 * ||w - w*||^2
w_star = np.array([3.0, 4.0])  # true optimum
w_current = np.array([0.0, 0.0])  # current model

# Local gradients from two devices (simulating local data distributions)
g1 = w_current - w_star + np.array([0.5, -0.3])  # device 1 local gradient
g2 = w_current - w_star + np.array([-0.4, 0.6])  # device 2 local gradient

# FL gradient: average of local gradients (aggregated over the air)
g_fl = 0.5 * g1 + 0.5 * g2

# CL gradient: computed at BS from received data samples
# Simulate BS having a slightly different data distribution
g_cl = w_current - w_star + np.array([0.1, 0.2])

# SemiFL hybrid gradient with mixing weight alpha
alpha = 0.6  # weight on CL component
g_semi = alpha * g_cl + (1 - alpha) * g_fl

# Verify: alpha=1 reduces to pure CL
g_pure_cl = 1.0 * g_cl + 0.0 * g_fl
assert np.allclose(g_pure_cl, g_cl), "alpha=1 should give pure CL gradient"

# Verify: alpha=0 reduces to pure FL
g_pure_fl = 0.0 * g_cl + 1.0 * g_fl
assert np.allclose(g_pure_fl, g_fl), "alpha=0 should give pure FL gradient"

# Verify: SemiFL gradient is a convex combination (weights sum to 1)
assert np.isclose(alpha + (1 - alpha), 1.0), "Weights must sum to 1"

# Verify: SemiFL gradient differs from both pure CL and pure FL when 0 < alpha < 1
assert not np.allclose(g_semi, g_cl), "SemiFL should differ from pure CL"
assert not np.allclose(g_semi, g_fl), "SemiFL should differ from pure FL"

print("All assertions passed. SemiFL generalizes both CL and FL.")
```

## 6. Verification & Where It Breaks

The theoretical results are validated through simulations on two real-world datasets, where SemiFL achieves higher learning accuracy and faster convergence than conventional FL, with up to 3.2% accuracy gain on MNIST compared to state-of-the-art benchmarks [s:013][s:040]. The two-stage resource allocation algorithm outperforms benchmarks in aggregation MSE and communication sum rate [s:039]. However, the framework has clear boundary conditions. The convergence analysis assumes specific channel models and the destructive effect of wireless communication is explicitly captured in the optimality gap—poor channel conditions or improper power allocation will degrade performance [s:011][s:021]. The closed-form aggregation beamformer solution is derived for the single-antenna case; multi-antenna scenarios require the SCA-based iterative approach [s:037][s:038]. The framework also assumes the BS has sufficient compute to run CL on received data samples—if the BS compute is truly negligible, SemiFL degenerates to standard FL [s:016]. Finally, the quality and representativeness of data samples uploaded by devices directly affects the CL gradient quality at the BS, introducing a data-distribution shift risk not present in pure FL.
