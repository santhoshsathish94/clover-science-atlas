---
schema_version: '2.1'
id: ARXIV-1704.05018
kind: solved_problem
title: Hardware-efficient variational quantum eigensolver for small molecules and
  quantum magnets
year: 2017
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6be3de20ee3f41af1db593e282a46490438d9d739d52a6ede0dddf6c1d11263e
one_sentence_insight: Replacing theory-driven ansätze with trial states built from
  the native entangling gates of a superconducting processor enables ground-state
  energy estimation for molecules up to BeH₂ on six qubits.
the_trick: The hardware-efficient VQE substitutes the quartically-scaling unitary
  coupled cluster ansatz with a layered circuit of naturally available entangling
  gates (cross-resonance) interleaved with single-qubit Euler rotations, reducing
  the variational parameter count to p = N(3d+2). Because the ansatz works with any
  entangler that generates sufficient entanglement, it sidesteps the need for precise
  gate calibration and tolerates the coherence limits of current superconducting hardware.
  A SPSA gradient-descent optimizer then updates all parameters using only two energy
  measurements per iteration regardless of parameter-space dimension.
counterfactual: Without the hardware-efficient ansatz, the quartic parameter scaling
  of UCC combined with Trotterization errors and stringent gate-fidelity requirements
  would confine experimental VQE to Period I elements only, leaving LiH and BeH₂ inaccessible
  to superconducting processors. The coherence demands of phase estimation would also
  remain unmitigated, preventing any variational ground-state search on noisy hardware.
enabling_conditions:
- Superconducting processor with native cross-resonance entangling gates available
  on a linear qubit chain
- Parity or binary-tree fermion-to-qubit mapping combined with spin-parity symmetry
  tapering to reduce qubit count
- SPSA stochastic gradient descent that scales to high-dimensional parameter spaces
  with only two energy evaluations per iteration
- Grouped Pauli measurements that reduce energy fluctuation by sharing post-rotation
  bases across tensor-product terms
- Sufficient T₁ and T₂* coherence times to support shallow circuits (depth 0–2) before
  decoherence dominates
problem_structure:
  objects: Second-quantized fermionic Hamiltonians for molecular systems (H₂, LiH,
    BeH₂) and spin-lattice models (Heisenberg antiferromagnet), mapped via parity
    or binary-tree encoding onto qubit operators expressed as sums of Pauli strings.
  unknown: The ground state energy E_G (smallest eigenvalue) of the mapped qubit Hamiltonian,
    approximated by minimizing the expectation value ⟨ψ(θ)|H|ψ(θ)⟩ over variational
    parameters θ.
  constraints: Fermionic antisymmetry enforced by the mapping; spin-parity symmetries
    allow qubit tapering; hardware coherence times (T₁, T₂*) limit circuit depth;
    finite sampling noise scales as 1/√N_samples; gate fidelity is bounded by device
    calibration.
  objective: Minimize the expectation value of the qubit Hamiltonian with respect
    to variational angles θ, subject to the constraint that the trial state is preparable
    within the coherence budget of the device.
  regime: Near-term noisy intermediate-scale quantum (NISQ) regime with 2–6 qubits,
    shallow circuit depths (d = 0–2), and coherence times on the order of tens of
    microseconds, where exact classical diagonalization is feasible but beyond-Period-I
    molecules are of practical interest.
  invariants: Particle number and spin-parity symmetry of the molecular Hamiltonian
    are preserved by the qubit tapering; the trace and spectrum of the Hamiltonian
    are invariant under the fermion-to-qubit mapping; the total number of Pauli terms
    is fixed by the molecular basis set and mapping choice.
failed_attempts:
- approach: Quantum phase estimation algorithm (PEA)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: PEA achieves extremely accurate energy estimates but imposes stringent
    requirements on quantum coherence that exceed the capabilities of current superconducting
    hardware, making it infeasible on noisy intermediate-scale devices.
  span: s:005
- approach: Unitary coupled cluster (UCC) ansatz within VQE
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The number of variational parameters in the UCC ansatz scales quartically
    with the number of spin-orbitals in the single and double excitation approximation,
    overwhelming the classical optimizer and making the ansatz impractical for molecules
    beyond the smallest systems.
  span: s:008
- approach: UCC with Trotterized gate decomposition on superconducting hardware
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Implementing the UCC ansatz requires high-fidelity two-qubit gates
    approximating a theory-tailored unitary operator, but Trotterization errors and
    gate-fidelity limitations on noisy hardware prevent accurate state preparation,
    confining experimental VQE to Period I elements only.
  span: s:011
operator_interface:
  requires:
  - A target operator decomposable into a weighted sum of locally measurable Pauli
    (or equivalently tensor-product) terms acting on N qubits
  - A physical or simulated quantum device whose native two-qubit gate set generates
    sufficient entanglement within available coherence time
  - A classical optimizer capable of handling O(N·d) stochastic gradient evaluations
    with two-measurement-per-iteration cost
  produces:
  - An approximate ground-state energy eigenvalue E_G of the target operator, accurate
    to within the coherence-limited depth budget
  - A parameterized trial state |ψ(θ*)⟩ in hardware-native gate basis ready for downstream
    property measurement
  conflicts_with:
  - Required circuit depth for chemical accuracy exceeds the device coherence budget
    (d_critical > d_coherence)
  - Number of Pauli terms grows super-polynomially, making grouped measurement sampling
    intractable
  - Hardware qubit connectivity graph cannot deliver all-to-all entanglement within
    the critical depth
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A parameterized trial state, constructed from a depth-d layered
    circuit of native entangling gates interleaved with single-qubit Euler rotations,
    is variationally optimized via stochastic gradient descent to minimize the expectation
    value of a target operator, yielding an approximate ground-state eigenvalue without
    requiring coherent superposition over many ancilla rounds.

    '
  before_state: 'A target operator H expressed as a weighted sum of local tensor-product
    terms on N qubits, with a known or assumed ground-state energy E_G that cannot
    be computed exactly due to exponential Hilbert-space dimension or fermionic sign
    obstructions.

    '
  obstacle: 'Exact eigenvalue solvers (e.g., quantum phase estimation) demand coherence
    times and gate fidelities exceeding current hardware; theory-driven ansätze (e.g.,
    unitary coupled cluster) scale parameter count quartically with system size and
    require high-fidelity gates that noisy hardware cannot deliver, creating a double
    bottleneck of optimizer overload and gate-fidelity shortfall.

    '
  transformation: 'Replace the theory-driven parameterized trial state with a hardware-efficient
    ansatz whose entangling layers are built from whatever two-qubit interaction the
    physical device natively provides (U_ENT = exp(-i H₀ τ)), interleaved with single-qubit
    Euler rotations, yielding p = N(3d+2) variational parameters; minimize ⟨ψ(θ)|H|ψ(θ)⟩
    over θ using a stochastic gradient estimator requiring only two energy measurements
    per iteration regardless of p.

    '
  invariant_exploited: 'The variational principle guarantees ⟨ψ(θ)|H|ψ(θ)⟩ ≥ E_G for
    all θ, so the optimization landscape is bounded below by the true eigenvalue;
    additionally, spin-parity symmetries of the target operator allow qubit tapering
    (removing two qubits) without loss of the ground-state sector.

    '
  cost_paid: '(1) Approximation error from finite circuit depth d: chemical accuracy
    requires d ≈ 6 in noiseless simulation, but decoherence caps practical d at 0–2,
    leaving residual energy error above chemical accuracy. (2) Stochastic gradient
    noise from finite sampling (10³–10⁵ shots per iteration) introduces variance in
    the energy estimate. (3) The hardware-efficient ansatz sacrifices the systematic
    improvability of a theory-driven ansatz—there is no guarantee of reaching chemical
    accuracy at any fixed depth, only empirical convergence within the coherence budget.

    '
  preconditions:
  - Target operator must be expressible as a sum of ≤ poly(N) locally measurable Pauli
    terms after fermion-to-qubit mapping
  - Physical device must provide at least one entangling two-qubit gate with fidelity
    sufficient for depth-d circuits where d is small (0–2)
  - Ground-state sector must be identifiable via available symmetries (e.g., spin-parity)
    to enable qubit tapering
  - Classical optimizer must tolerate stochastic gradients with O(1/p)-cost per iteration
  failure_modes:
  - Required entangling depth for target accuracy exceeds coherence-limited depth,
    causing decoherence to dominate over variational error
  - Pauli term count grows beyond efficient sampling capacity, making energy estimation
    noise overwhelm the spectral gap
  - Hardware connectivity graph is insufficient to route all required entangling gates
    within the critical depth, leaving parts of Hilbert space unexplored
  - Optimization landscape develops barren plateaus at large depth d, causing gradient
    variance to vanish exponentially with N
sources:
- id: ARXIV-1704.05018
  title: Hardware-efficient variational quantum eigensolver for small molecules and
    quantum magnets
  url: https://doi.org/10.1038/nature23879
solves:
- P-hardware-efficient-variational-quantum-eigensolver-for-s
uses:
- spsa-stochastic-gradient-descent
breaks_obstacle:
- coherence-demand-of-exact-eigensolvers
- quartic-parameter-scaling-of-theory-driven-ansatze
depends_on: []
combines_with:
- ARXIV-1804.11326
provenance:
  memory_snapshot_sha: db0a67b22061
  domain_engineer:
    role: eng-04
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 55.65
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A hardware-efficient variational quantum eigensolver using trial states tailored to the native entangling interactions of a superconducting processor can determine ground state energies for molecules up to BeH₂ on six qubits, overcoming the coherence demands of phase estimation approaches [s:002][s:008].
- **The Trick:** Replace the theory-driven unitary coupled cluster ansatz—which scales quartically with spin-orbitals and demands high-fidelity two-qubit gates—with a hardware-efficient ansatz built from naturally available entangling gates interleaved with single-qubit Euler rotations, reducing the variational parameter count to $p = N(3d+2)$ and eliminating the need for precise gate calibration [s:008][s:010][s:011].
- **Counterfactual:** Without this hardware-efficient ansatz, the quartic parameter scaling of UCC combined with Trotterization errors and stringent coherence requirements would have confined experimental VQE to Period I elements only, leaving BeH₂ and LiH inaccessible to superconducting processors [s:005][s:008].

## 1. What Was the Problem?
The fundamental challenge is solving for the ground state energy of many-body interacting fermionic Hamiltonians, a problem central to molecular structure, materials science, and condensed matter physics [s:003]. Exact numerical solutions to these interacting fermion problems carry exponential cost, while Monte Carlo methods are plagued by the fermionic sign problem, making even few-atom molecular structures problems of practical interest for medium-sized quantum computers [s:002]. For $k \geq 2$ the local Hamiltonian problem is QMA-complete, meaning no efficient classical algorithm is known in full generality [s:004]. Prior to this work, experimental implementations of quantum ground state solvers had been restricted to molecules involving only Period I elements, leaving larger molecules like LiH and BeH₂ as unexplored territory [s:002][s:008]. The problem requires mapping fermionic operators onto qubit operators, then finding the smallest eigenvalue $E_G$ of the resulting local Hamiltonian acting on a set of qubits [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The quantum phase estimation algorithm (PEA) achieves extremely accurate energy estimates but applies stringent requirements on quantum coherence that exceed current hardware capabilities [s:005]. The variational quantum eigensolver (VQE) was introduced to reduce these coherence requirements, but the standard unitary coupled cluster (UCC) ansatz for the trial state has a number of parameters that scales quartically with the number of spin-orbitals in the single and double excitation approximation [s:008]. Furthermore, implementing the UCC ansatz on a quantum computer requires accounting for Trotterization errors, and demands high-fidelity quantum gates approximating a unitary operator tailored on a theoretical ansatz [s:008][s:011]. On noisy superconducting hardware with limited coherence times, these requirements create a double bottleneck: the parameter count overwhelms the classical optimizer, and the gate fidelity requirements exceed what the device can deliver, confining experimental VQE to the smallest molecules [s:008].

## 3. What Solution Worked
The hardware-efficient VQE replaces the theory-driven UCC ansatz with trial states parameterized by quantum gates tailored to the physical device available [s:008]. The trial states use the naturally available entangling interactions of the superconducting hardware, described by a drift Hamiltonian $H_0$ that generates entanglers $U_{\text{ENT}} = \exp(-iH_0\tau)$, interleaved with arbitrary single-qubit Euler rotations $U^{q,i}(\vec{\theta}) = Z^q_{\theta^q_{i1}} X^q_{\theta^q_{i2}} Z^q_{\theta^q_{i3}}$ [s:010]. The total number of independent variational angles is $p = N(3d+2)$, where $N$ is the number of qubits and $d$ is the circuit depth [s:011]. This approach does not rely on accurate implementation of specific two-qubit gates and works with any $U_{\text{ENT}}$ that generates sufficient entanglement [s:011]. The energy expectation values are estimated by measuring Pauli terms grouped into tensor product basis sets, then fed to a simultaneous perturbation stochastic approximation (SPSA) gradient descent algorithm that approximates the gradient using only two energy measurements regardless of parameter space dimension [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Fermion-to-qubit mapping with qubit tapering:** The molecular Hamiltonian is mapped from second-quantized fermionic operators onto qubit operators using a parity mapping (for LiH and BeH₂) or binary-tree encoding (for H₂), then two qubits are removed by exploiting spin-parity symmetries, reducing BeH₂ from 8 spin-orbitals to a 6-qubit problem with 164 Pauli terms [s:016][s:037][s:038].
2. **Hardware-efficient ansatz construction:** Trial states are built from $d$ entanglers $U_{\text{ENT}}$ composed of cross-resonance (CR) gates, alternating with $N$ layers of single-qubit Euler rotations, yielding $p = N(3d+2)$ variational parameters—30 angles for the 6-qubit BeH₂ experiment at depth $d=1$ [s:010][s:011][s:017].
3. **Energy estimation via grouped Pauli measurements:** After each trial state preparation, expectation values of individual Pauli terms are measured, with operators grouped into tensor product basis sets requiring the same post-rotations to reduce energy fluctuations [s:014].
4. **SPSA optimization:** A gradient descent algorithm using simultaneous perturbation stochastic approximation updates the 30 control parameters, approximating the gradient with only two energy measurements per iteration using $10^3$ samples, with a final estimate using $10^5$ samples averaged over the last 25 angle updates [s:014][s:012].
5. **Depth selection driven by entanglement vs. decoherence tradeoff:** For molecular problems, optimal depth is $d=0$–$2$ entanglers due to decoherence; for the Heisenberg antiferromagnet at higher $J/B$, deeper circuits ($d=2$) outperform shallower ones despite increased decoherence, because the ground state is increasingly entangled [s:017][s:020].

## 5. Concrete Walkthrough / Core Equation
The core parameter count formula for the hardware-efficient ansatz is $p = N(3d + 2)$, where $N$ is the number of qubits and $d$ is the circuit depth [s:011]. This arises because each of the $d$ entangler layers contributes $N$ Euler rotations of 3 angles each (giving $3Nd$), plus a final layer of $N$ rotations contributing $2N$ angles (the first $Z$ rotation of the initial layer is omitted since qubits start in $|0\rangle$), totaling $3Nd + 2N = N(3d+2)$ [s:011]. For the 6-qubit BeH₂ experiment at depth $d=1$, this gives $p = 6(3 \times 1 + 2) = 30$ variational angles, matching the 30 Euler angles reported in the experiment [s:017]. We verify this formula with a deterministic check:

```python
# [d:toy_check]
import numpy as np

def hardware_efficient_param_count(N, d):
    """p = N*(3*d + 2) per Eq. in [s:011]."""
    return N * (3 * d + 2)

# Verify for known experimental configurations from the paper
assert hardware_efficient_param_count(6, 1) == 30, "6 qubits, depth 1 → 30 params (BeH2)"
assert hardware_efficient_param_count(4, 1) == 20, "4 qubits, depth 1 → 20 params (LiH)"
assert hardware_efficient_param_count(2, 1) == 10, "2 qubits, depth 1 → 10 params (H2)"
assert hardware_efficient_param_count(4, 0) == 8,  "4 qubits, depth 0 → 8 params (Heisenberg d=0)"
assert hardware_efficient_param_count(4, 2) == 32, "4 qubits, depth 2 → 32 params (Heisenberg d=2)"
# Depth-0 case: only final layer of N rotations with 2 angles each → 2N
assert hardware_efficient_param_count(6, 0) == 12, "6 qubits, depth 0 → 12 params"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The experimental results for H₂, LiH, and BeH₂ potential energy surfaces were compared against exact diagonalization and numerical simulations that account for decoherence (amplitude damping and dephasing channels after each gate layer) and finite sampling noise, with noise strengths derived from measured $T_1$ and $T_2^*$ coherence times [s:018]. The deviation of experimental results from exact curves is well explained by these stochastic simulations, confirming that the hardware-efficient ansatz captures the essential physics [s:015]. Chemical accuracy ($\approx$ 0.0016 Hartree) can be reached for a range of fixed gate phases around points of maximum concurrence, requiring a critical depth $d=6$ in noiseless simulations [s:041][s:042]. However, on actual hardware, the combined effect of decoherence and finite sampling sets the optimal depth to $0$–$2$ entanglers [s:017]. The approach breaks down when: (1) the required circuit depth for chemical accuracy exceeds what coherence times permit, (2) the number of Pauli terms grows beyond what can be sampled efficiently, or (3) the hardware connectivity is insufficient to deliver entanglement across all qubits within the critical depth [s:021][s:017]. The authors note that dramatic improvements in coherence, sampling rates, and on-chip qubit connectivity are needed to address more complex problems [s:021].
