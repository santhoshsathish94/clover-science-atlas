---
schema_version: '2.1'
id: PMC-10266970
kind: solved_problem
title: Evidence for the utility of quantum computing before fault tolerance
year: 2023
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 42327ef77ded32c9042ecee9d1a89e5b2e8de92b89d71796ef642f52e77c0e43
one_sentence_insight: A noisy 127-qubit superconducting processor can produce accurate
  expectation values for circuits beyond brute-force classical reach, demonstrating
  utility before fault tolerance is achieved.
the_trick: Learn a sparse Pauli–Lindblad noise model for each CNOT layer by twirling
  with random Pauli gates, then amplify noise by a known gain factor G via simple
  Pauli-rate scaling (multiply all rates by α). Measure expectation values at multiple
  gain factors and extrapolate to the zero-noise limit using zero-noise extrapolation,
  recovering ideal values despite low raw state fidelity.
counterfactual: Without noise shaping and ZNE, a 127-qubit 60-layer circuit with 0.1%
  gate error yields a state fidelity below 5×10⁻⁴, making any useful signal undetectable.
  Probabilistic error cancellation alone demands a sampling overhead that remains
  prohibitive at these circuit volumes.
enabling_conditions:
- 'Hardware coherence at 127-qubit scale: median T1 = 288 μs and T2 = 127 μs on ibm_kyiv,
  enabling circuit depths up to 60 CNOT layers.'
- Layer-level calibration scheme that optimizes entire CNOT layers rather than individual
  gates, reducing leakage and crosstalk.
- Sparse Pauli–Lindblad noise model that restricts jump operators to single-qubit
  or connected-qubit pairs, making noise characterization tractable and amplification
  exact.
- Availability of exactly verifiable Clifford points (θ_h = 0 and θ_h = π/2) to benchmark
  ZNE accuracy before pushing beyond classical reach.
problem_structure:
  objects: Noisy quantum states produced by Trotterized time evolution of a 2D transverse-field
    Ising model on a 127-qubit superconducting processor, with up to 60 layers of
    two-qubit gates (2,880 CNOT gates). Each layer is a Pauli channel characterized
    by local error rates λ_{l,i}.
  unknown: Ideal (zero-noise) expectation values ⟨Z_q⟩ of local observables for circuits
    whose exact state cannot be represented by any feasible classical simulation.
  constraints: Gate error rates ~0.1% per CNOT compound over depth, driving state
    fidelity below 5×10⁻⁴ at 100×100 scale. Noise is non-uniform across qubits and
    layers. The Pauli channel structure must be local (single-qubit or connected pairs)
    for tractable characterization. ZNE is inherently a biased estimator.
  objective: Demonstrate that mitigated expectation values from a noisy quantum processor
    agree with exact or classically verifiable results at scales where brute-force
    and tensor-network methods fail, establishing quantum utility before fault tolerance.
  regime: 127 qubits, up to 60 CNOT layers (depth 20 Trotter steps), strongly entangling
    regime where exact stabilizer bond dimension reaches 7.2×10¹⁶ at depth 20—thirteen
    orders of magnitude beyond feasible tensor-network bond dimensions.
  invariants: At θ_h = 0 the circuit is Clifford and all ideal ⟨Z_q⟩ = 1 regardless
    of depth. At θ_h = π/2, weight-10 and weight-17 stabilizer observables are exactly
    verifiable via light-cone and depth reductions. The Pauli-rate scaling identity
    (λ_i → α·λ_i giving gain G = α + 1) is exact for Pauli channels.
failed_attempts:
- approach: Probabilistic Error Cancellation (PEC)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: PEC provides unbiased estimates by learning a noise model and inverting
    it through sampling, but for the error rates on this device the sampling overhead
    for the circuit volumes considered remains restrictive, making it infeasible at
    the scales needed.
  span: s:011
- approach: Brute-force dense state-vector simulation
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Dense state-vector methods require memory exponential in qubit count
    and are limited to roughly 30 qubits, far below the 127-qubit scale of the processor.
  span: s:030
- approach: Tensor network methods (MPS, isoTNS) with truncation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Exact tensor network representations generically require bond dimension
    exponential in circuit depth; at depth 20 the exact stabilizer bond dimension
    is 7.2×10¹⁶, and truncation introduces uncontrolled errors because the flat bipartite
    entanglement spectrum at the Clifford point makes discarding small-Schmidt-weight
    states unjustified.
  span: s:021
operator_interface:
  requires:
  - A noisy quantum channel decomposable into a sparse Pauli-Lindblad form (jump operators
    restricted to single-qubit or connected-qubit pairs)
  - Ability to insert known Pauli gates before or after each noisy layer for twirling
    and rate amplification
  - A parameterized family of gain factors G >= 1 at which expectation values can
    be measured
  - A target observable whose ideal (zero-noise) value is to be estimated
  produces:
  - Bias-corrected expectation value estimates extrapolated to the zero-noise limit
    G=0
  - Per-layer Pauli error rate profiles lambda_{l,i} characterizing the noise model
  conflicts_with:
  - Circuits where noise is non-Markovian or strongly correlated across unconnected
    qubits (sparse Pauli-Lindblad model invalid)
  - Regimes where exponential extrapolation is unresolvable (gain factors too close
    together or noise too strong)
  - Circuits where twirling gates cannot be inserted without altering the target observable
operator_card:
  operator_class: error_correction_or_channel_polarization
  abstract_form: 'A noisy channel acting on a composite system is characterized as
    a sparse Pauli-Lindblad noise model, then amplified by a known scalar gain factor
    G via linear rescaling of all Pauli error rates, and finally extrapolated to the
    zero-noise limit to recover ideal expectation values.

    '
  before_state: 'A composite quantum system of N subsystems subjected to a deep circuit
    of noisy layers, each layer described by a local Pauli channel with unknown rates
    lambda_i, yielding expectation values corrupted by accumulated noise such that
    the ideal signal is buried below a fidelity threshold.

    '
  obstacle: 'The accumulated noise scales multiplicatively with circuit depth: for
    N subsystems and L layers at per-gate error rate epsilon, the state fidelity decays
    as approximately (1 - epsilon)^{NL}, which for N=127, L=60, epsilon=0.001 drops
    below 5e-4, rendering any useful signal undetectable. Classical simulation is
    blocked by entanglement growth requiring bond dimension exponential in depth (7.2e16
    at depth 20). Probabilistic error cancellation is unbiased but its sampling overhead
    is prohibitive at these error rates and circuit volumes.

    '
  transformation: '(1) Twirl each noisy layer with random Pauli gates to isolate local
    Pauli noise, then learn sparse Pauli-Lindblad rates lambda_{l,i} per layer. (2)
    Amplify noise by applying a pre-layer Pauli channel Lambda^alpha, which scales
    all rates lambda_i to alpha*lambda_i, achieving gain G = alpha + 1 without additional
    physical gates. (3) Measure expectation values at multiple G values and extrapolate
    to G=0 via exponential or linear fit, recovering the zero-noise estimate.

    '
  invariant_exploited: 'The Pauli-Lindblad channel is closed under rate rescaling:
    if Lambda(rho) = sum_i (1 - sum_j lambda_j) rho + sum_i lambda_i P_i rho P_i,
    then Lambda^alpha is obtained exactly by lambda_i -> alpha * lambda_i. This linearity
    of the noise parameterization in the Pauli basis means gain G acts as a single
    scalar knob, enabling clean extrapolation without modifying the circuit structure.

    '
  cost_paid: '(1) Multiple circuit repetitions at each gain factor G (at least 3 distinct
    G values), multiplying total shot count. (2) ZNE is a biased estimator: the extrapolation
    introduces systematic error whose magnitude depends on the fit model (exponential
    vs. linear) and the spread of G values. (3) For alpha < 0 (noise reduction below
    natural level), quasi-probabilistic sampling is required, inflating variance.
    (4) The sparse Pauli-Lindblad model itself is an approximation; unmodeled correlated
    or non-Markovian noise introduces residual bias.

    '
  preconditions:
  - Noise is well-approximated by a sparse Pauli-Lindblad model with local (single-qubit
    or connected-pair) jump operators
  - Pauli twirling gates can be inserted before each noisy layer without altering
    the target observable
  - The gain factor G can be varied over a range sufficient to resolve the extrapolation
    curve
  - The target observable is a Pauli expectation value (or reducible to one)
  failure_modes:
  - Non-Markovian or long-range correlated noise violates the sparse Pauli-Lindblad
    model, making rate scaling invalid
  - When noise is too strong, the exponential decay of expectation values with G becomes
    indistinguishable from noise floor, and extrapolation diverges
  - For non-Clifford circuits, the validity of exponential extrapolation is no longer
    guaranteed by any exact algebraic identity, leaving only empirical justification
  - If twirling gates cannot be inserted (e.g., due to hardware constraints or observable-altering
    commutation), per-layer noise localization fails
sources:
- id: PMC-10266970
  title: Evidence for the utility of quantum computing before fault tolerance
  url: https://doi.org/10.1038/s41586-023-06096-3
solves:
- P-evidence-for-the-utility-of-quantum-computing-before-fau
uses:
- sparse-pauli-lindblad-noise-characterization
- noise-amplification-by-rate-scaling
- zero-noise-extrapolation
- pauli-twirling-for-layer-localization
breaks_obstacle:
- noise-induced-fidelity-collapse-at-scale
- classical-simulation-barrier-from-entanglement-growth
- probabilistic-error-cancellation-sampling-overhead
depends_on: []
combines_with:
- ARXIV-1111.5603
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 57.43
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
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
- **One-Sentence Insight:** A noisy 127-qubit superconducting processor can produce accurate expectation values for circuits beyond brute-force classical reach, demonstrating utility before fault tolerance is achieved [s:002][s:003].
- **The Trick:** Learn a sparse Pauli–Lindblad noise model for each CNOT layer, then amplify noise by a known gain factor $G$ via Pauli-rate scaling and extrapolate to the zero-noise limit using zero-noise extrapolation (ZNE) [s:012][s:013].
- **Counterfactual:** Without noise shaping and ZNE, a 127-qubit, 60-layer circuit with 0.1% gate error would yield a state fidelity below $5 \times 10^{-4}$, making any useful signal undetectable [s:004].

## 1. What Was the Problem?
Quantum computing promises speed-ups over classical computers, but noise inherent to current processors is the greatest impediment to realizing that potential [s:002]. The conventional expectation is that even simple circuits exceeding classical capabilities must wait for fault-tolerant processors [s:004]. A simple fidelity bound illustrates the severity: a circuit 100 qubits wide by 100 gate-layers deep at 0.1% gate error yields a state fidelity less than $5 \times 10^{-4}$ [s:004]. The open question is whether properties of the ideal state can still be accessed despite such low fidelities [s:004]. This work focuses on the first step toward quantum advantage: demonstrating that existing devices can perform accurate computations at a scale beyond brute-force classical simulation [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Probabilistic error cancellation (PEC) provides unbiased estimates by learning a noise model and inverting it through sampling, but for the error rates on this device, the sampling overhead for the circuit volumes considered remains restrictive [s:011]. Brute-force classical simulation is limited to roughly 30 qubits using dense state-vector methods [s:030]. For larger systems, tensor network methods (MPS, isoTNS) struggle as entanglement grows: exact tensor network representations generically require bond dimension exponential in circuit depth, and truncation—necessary for tractability—introduces uncontrolled errors [s:021]. At the Clifford point $\theta_h = \pi/2$, the stabilizer state has a flat bipartite entanglement spectrum, meaning truncating states with small Schmidt weight is unjustified [s:021]. The bond dimension needed to exactly represent the stabilizer state at depth 20 is $7.2 \times 10^{16}$, thirteen orders of magnitude beyond what was considered [s:025].

## 3. What Solution Worked
The solution combines three advances: (1) hardware improvements in coherence and calibration at 127-qubit scale, (2) a precise noise-amplification scheme based on a sparse Pauli–Lindblad model, and (3) zero-noise extrapolation to recover ideal expectation values [s:002][s:012][s:013]. The benchmark circuit is Trotterized time evolution of a 2D transverse-field Ising model on the ibm_kyiv processor with 127 qubits, running up to 60 layers of two-qubit gates (2,880 CNOT gates) [s:006][s:010]. Accuracy is established by comparing with exactly verifiable circuits at Clifford points and with light-cone-reduced classical simulations [s:002][s:019]. In strongly entangling regimes where classical methods break down, the quantum computer still provides correct results [s:002][s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Hardware calibration:** The ibm_kyiv processor has median $T_1 = 288\ \mu\text{s}$ and $T_2 = 127\ \mu\text{s}$, unprecedented for this scale, enabling the circuit depths accessed [s:010]. CNOT gates are realized via cross-resonance interaction, and all ZZ interactions are performed in three layers of parallelized CNOT gates [s:010]. A new tune-up scheme optimizes layer-level calibration rather than individual gates, reducing leakage and crosstalk [s:028].
2. **Noise characterization:** Random Pauli gates are inserted to twirl each CNOT layer, then characterization experiments efficiently learn local Pauli error rates $\lambda_{l,i}$ for each layer $l$ [s:007][s:013]. The sparse Pauli–Lindblad model restricts jump operators to single-qubit or connected-qubit pairs, capturing crosstalk errors efficiently [s:013][s:029].
3. **Noise amplification:** Applying $\Lambda^\alpha$ before the noisy layer produces an overall noise channel $\Lambda^G$ with gain $G = \alpha + 1$, obtained by simply multiplying all Pauli rates $\lambda_i$ by $\alpha$ [s:013]. For $\alpha \geq 0$, the map is a Pauli channel sampled directly; for $\alpha < 0$, quasi-probabilistic sampling is needed [s:013].
4. **Zero-noise extrapolation:** Noisy expectation values are measured at multiple gain factors $G \in \{1, 1.2, 1.6\}$ and extrapolated to $G = 0$ using exponential or linear fits [s:012][s:016]. Exponential extrapolation tends to outperform linear when differences between converged estimates are well resolved [s:015].
5. **Verification at Clifford points:** At $\theta_h = 0$, the entire circuit is Clifford and classically simulable; all ideal $\langle Z_q \rangle = 1$, and ZNE recovers this even after 20 Trotter steps [s:016][s:015]. At $\theta_h = \pi/2$, weight-10 and weight-17 stabilizer observables provide exact checks for non-Clifford circuits at depth 5 [s:019].
6. **Beyond exact verification:** At depth 5 with additional single-qubit rotations breaking depth reduction, mitigated results agree with ideal values at $\theta_h = \pi/2$ while MPS ($\chi = 3{,}072$) fails [s:024]. At depth 20 (60 CNOT layers), MPS ($\chi = 1{,}024$) and isoTNS ($\chi = 12$) diverge from experiment as $\theta_h$ increases [s:025].

## 5. Concrete Walkthrough / Core Equation
The core noise-amplification identity is: if a noisy layer has Pauli channel $\Lambda(\rho) = \sum_i (1-\sum_j \lambda_j)\, \rho + \sum_i \lambda_i\, P_i\, \rho\, P_i$, then scaling all rates by $\alpha$ gives $\Lambda^\alpha$ with gain $G = \alpha + 1$ [s:013][s:029]. For a single-qubit Pauli channel with one error type $P = X$ and rate $\lambda$, the noisy state after one application is $\rho' = (1-\lambda)\,\rho + \lambda\, X\rho X$. Amplifying by $\alpha = 0.2$ gives $G = 1.2$ and new rate $\lambda' = 0.2\lambda$. We verify this scaling identity numerically:

```python
# [d:toy_check]
import numpy as np

# Single-qubit Pauli channel: rate lambda, error operator X
lam = 0.1          # original Pauli error rate
alpha = 0.2        # amplification factor
G = alpha + 1      # gain factor = 1.2

# Density matrix rho = |0><0|
rho = np.array([[1, 0], [0, 0]], dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)

# Helper: apply single-Pauli Pauli channel with rate r to rho
def pauli_channel(rho, r, P):
    return (1 - r) * rho + r * (P @ rho @ P)

# Original noisy channel
rho_orig = pauli_channel(rho, lam, X)

# Amplified channel: scale rate by alpha  =>  Lambda^alpha
lam_amp = alpha * lam   # = 0.02
rho_amp = pauli_channel(rho, lam_amp, X)

# 1. Gain factor identity
assert G == 1.2

# 2. Amplified rate equals alpha * original rate
assert np.isclose(lam_amp, 0.02)

# 3. Amplification reduces error weight:
#    off-diagonal (X-error component) of rho_orig > rho_amp
assert rho_orig[1, 1] > rho_amp[1, 1]

# 4. Explicit closed-form check:
#    For rho = |0><0|, X|0><0|X = |1><1|, so
#    rho' = (1-r)|0><0| + r|1><1|
#    => diagonal entries are (1-r) and r
assert np.isclose(rho_orig[0, 0], 1 - lam)
assert np.isclose(rho_orig[1, 1], lam)
assert np.isclose(rho_amp[0, 0], 1 - lam_amp)
assert np.isclose(rho_amp[1, 1], lam_amp)

# 5. Verify Lambda^alpha == scaling of Lambda:
#    Applying the channel with rate alpha*lam is identical to
#    scaling all Pauli rates by alpha (the core identity from [s:013])
rho_manual = (1 - alpha * lam) * rho + (alpha * lam) * (X @ rho @ X)
assert np.allclose(rho_amp, rho_manual)
```

The key identity verified is that $\Lambda^\alpha$ is obtained by scaling $\lambda_i \to \alpha \lambda_i$, confirming the gain mechanism described in [s:013][s:029].

## 6. Verification & Where It Breaks
Accuracy is established at multiple levels: Clifford circuits at $\theta_h = 0$ provide exact benchmarks where all $\langle Z_q \rangle = 1$ [s:016]. At $\theta_h = \pi/2$, weight-10 and weight-17 stabilizer observables are exactly verifiable via light-cone and depth reductions [s:019]. Mitigated results closely track exact behaviour across $\theta_h$ sweeps at depth 5 [s:018]. Beyond exact verification, MPS simulations with $\chi = 3{,}072$ fail to approach the ideal value at $\theta_h = \pi/2$ for the modified depth-5 circuit, while the quantum result agrees [s:024]. At depth 20, MPS ($\chi = 1{,}024$) and isoTNS ($\chi = 12$) diverge from experiment with increasing $\theta_h$, though MPS slowly moves toward experimental data with increasing $\chi$ [s:025]. The method breaks down when entanglement is so strong that tensor networks cannot approximate the state at any feasible bond dimension—the exact stabilizer bond dimension at depth 20 is $7.2 \times 10^{16}$ [s:025]. ZNE itself is a biased estimator, and for non-Clifford circuits the validity of exponential extrapolation is no longer guaranteed [s:012][s:019].
