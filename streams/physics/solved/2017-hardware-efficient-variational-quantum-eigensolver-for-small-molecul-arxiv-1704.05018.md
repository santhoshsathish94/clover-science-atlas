---
schema_version: '2.1'
id: ARXIV-1704.05018
kind: solved_problem
title: Hardware-efficient variational quantum eigensolver for small molecules and quantum magnets
year: 2017
streams:
- physics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6be3de20ee3f41af1db593e282a46490438d9d739d52a6ede0dddf6c1d11263e
one_sentence_insight: Building variational quantum trial states from the hardware's own native entangling
  gates instead of a chemistry-derived ansatz enables accurate ground-state energy estimation for molecules
  up to BeH₂ on a noisy six-qubit superconducting processor.
the_trick: Replace the chemistry-specific unitary coupled cluster (UCC) ansatz with a "hardware-efficient"
  ansatz whose entangling layers are the device's own drift Hamiltonian U_ENT = exp(-i H₀ τ), interleaved
  with single-qubit Euler rotations, so the circuit depth and gate set match what the processor can actually
  execute with low error. Combine this with parity-mapping qubit tapering that exploits Z₂ spin-parity
  symmetries to remove two qubits, and SPSA gradient descent that updates all parameters using only two
  energy measurements per iteration regardless of parameter count.
counterfactual: Without the hardware-matched ansatz, one would need high-fidelity CNOT gates approximating
  a theoretical UCC operator whose parameter count scales quartically with spin-orbitals, plus Trotterization
  errors, making six-qubit molecular optimization on noisy hardware impractical. Prior experimental VQE
  demonstrations were confined to the simplest molecules involving only Period I elements because the
  ansatz and hardware requirements were mismatched.
enabling_conditions:
- Superconducting processor provides native cross-resonance entangling gates via a CPW-resonator bus that
  serve as the ansatz's entangling layers
- Parity mapping with qubit tapering exploits Z₂ spin-parity symmetries to reduce the qubit count (e.g.,
  BeH₂ from 8 spin-orbitals to 6 qubits)
- SPSA gradient descent requires only two energy measurements per iteration regardless of parameter-space
  dimension, keeping classical optimization tractable
- Grouped Pauli tensor-product basis sets reduce stochastic measurement fluctuations and the number of
  distinct measurement configurations
- Entangler gate times are calibrated (150 ns CR gates) to balance decoherence against entanglement accuracy
problem_structure:
  objects: Fermionic Hamiltonians for molecular systems (H₂, LiH, BeH₂) and quantum magnets (Heisenberg
    antiferromagnetic chain), mapped to qubit Hamiltonians via parity encoding with qubit tapering. Trial
    states are parameterized unitary circuits acting on N qubits with depth-d entangling layers and single-qubit
    Euler rotations.
  unknown: The ground-state energy of the molecular or magnetic Hamiltonian, approximated as the minimum
    of ⟨ψ(θ)|H|ψ(θ)⟩ over variational parameters θ.
  constraints: Six-qubit hardware with limited coherence times (T₁, T₂*), restricted on-chip connectivity
    (CPW-resonator bus), finite sampling noise, and amplitude damping/dephasing channels. Circuit depth
    is capped at d = 0–2 entanglers. Parity encoding preserves Z₂ spin-parity symmetries enabling qubit
    tapering.
  objective: Minimize the expectation value ⟨ψ(θ)|H|ψ(θ)⟩ over the variational parameters θ to approximate
    the ground-state energy, subject to the constraint that the circuit remains executable on noisy hardware
    with low error.
  regime: Small molecules (up to 10 spin-orbitals mapped to 6 qubits after tapering) and small quantum
    magnets (4-site Heisenberg model) on current-generation noisy intermediate-scale quantum (NISQ) hardware
    with limited coherence.
  invariants: Z₂ spin-parity symmetries of the molecular Hamiltonian are preserved under parity mapping
    and exploited for qubit tapering. The variational principle guarantees that the optimized energy is
    an upper bound to the true ground-state energy. The unitarity of the ansatz circuit is maintained
    for all parameter values.
failed_attempts:
- approach: Unitary coupled cluster (UCC) ansatz with chemistry-motivated entangling structure
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The UCC ansatz has a number of parameters that scales quartically with the number of
    spin-orbitals in the single-and-double excitation approximation, requiring high-fidelity two-qubit
    gates and Trotterization decomposition that are punishing on noisy superconducting processors with
    limited coherence times.
  span: s:008
- approach: Quantum phase estimation (PEA) for energy estimation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Quantum phase estimation applies stringent requirements on quantum coherence that are
    far beyond current hardware capabilities, making it infeasible on existing noisy superconducting processors.
  span: s:005
- approach: Prior experimental VQE demonstrations restricted to Period I elements
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous experimental VQE implementations were confined to molecules involving only Period
    I elements because the mismatch between the chemistry-derived ansatz requirements and the hardware's
    limited gate fidelity and coherence prevented scaling to larger molecules.
  span: s:002
operator_interface:
  requires:
  - A target Hamiltonian expressible as a weighted sum of tensor-product Pauli operators on N qubits
  - A physical or simulated gate set with native two-qubit entangling interactions and single-qubit rotations
  - Qubit count sufficient to encode the problem after symmetry-based tapering
  - Finite coherence times bounding the maximum feasible circuit depth
  produces:
  - A parameterized trial state whose expectation value upper-bounds the ground-state energy (variational
    guarantee)
  - An optimized energy estimate accurate to within stochastic sampling and decoherence noise floors
  - A calibrated circuit depth d and parameter vector θ minimizing measured energy
  conflicts_with:
  - Problem Hamiltonians requiring circuit depth exceeding the hardware coherence budget
  - Qubit connectivity graphs too sparse to realize the required entangling layer within depth d
  - Variational landscapes with barren plateaus or exponentially many local minima at scale
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A parameterized unitary trial state is constructed from the native gate set of the physical
    substrate (rather than from an analytically motivated ansatz), and its parameters are variationally
    optimized to minimize the expectation value of a target operator, yielding an upper bound on the lowest
    eigenvalue.

    '
  before_state: 'A target Hermitian operator H on an N-dimensional Hilbert space whose ground-state eigenvalue
    is sought, together with a noisy physical substrate whose native two-qubit interactions define a fixed
    entangling unitary U_ENT and whose coherence times bound the feasible circuit depth.

    '
  obstacle: 'The analytically motivated trial-state ansatz requires a gate decomposition (e.g., Trotterized
    exponentials) whose circuit depth and two-qubit gate count far exceed what the noisy substrate can
    execute before decoherence destroys the state, and whose parameter count scales polynomially (quartic
    in system size) making classical optimization intractable.

    '
  transformation: 'Replace the analytically derived entangling structure with the substrate''s own native
    entangling unitary U_ENT = exp(-i H_0 τ), interleaved with single-qubit Euler rotations, producing
    a depth-d ansatz with p = N(3d+2) variational parameters; then minimize ⟨ψ(θ)|H|ψ(θ)⟩ over θ via a
    stochastic gradient method (SPSA) requiring only two energy evaluations per iteration regardless of
    p.

    '
  invariant_exploited: 'The Ritz variational principle guarantees that the expectation value of any trial
    state is an upper bound on the ground-state energy, so the optimization landscape—however rugged—always
    yields a physically valid (if suboptimal) energy estimate at any parameter setting.

    '
  cost_paid: '(1) The hardware-efficient ansatz is not systematically improvable in the way a complete
    ansatz (e.g., full UCC) would be—accuracy is bounded by the fixed entangling structure and depth d.
    (2) Decoherence during circuit execution introduces stochastic energy noise that scales with circuit
    depth. (3) Finite measurement sampling adds shot-noise variance to each energy evaluation. (4) SPSA
    gradient estimates are noisy and may converge to local minima.

    '
  preconditions:
  - Target Hamiltonian must be decomposable into a sum of tensor-product Pauli strings measurable in the
    native basis
  - Symmetry-based qubit tapering must be applicable to reduce the qubit count below the hardware limit
  - The native two-qubit gate fidelity and coherence times must permit at least d = 1–2 entangling layers
  - The variational energy landscape must be navigable by a low-sample stochastic optimizer (no severe
    barren plateaus)
  failure_modes:
  - Required circuit depth for sufficient expressiveness exceeds the coherence budget, causing decoherence
    to dominate the energy signal
  - On-chip qubit connectivity is too sparse to realize the entangling layer within the required depth,
    forcing SWAP insertion that further increases depth
  - The variational landscape develops barren plateaus at larger system sizes, causing gradient-based
    optimization to stall
  - Symmetry-based qubit tapering is unavailable or insufficient, leaving the problem dimension exceeding
    the hardware qubit count
sources:
- id: ARXIV-1704.05018
  title: Hardware-efficient variational quantum eigensolver for small molecules and quantum magnets
  url: https://doi.org/10.1038/nature23879
solves:
- P-hardware-efficient-variational-quantum-eigensolver-for-s
uses:
- variational-ritz-minimization
- hardware-native-entangling-layer
- parity-qubit-tapering
- grouped-pauli-sampling
- spsa-stochastic-gradient-descent
breaks_obstacle:
- ansatz-hardware-gate-set-mismatch
- exponential-scaling-exact-eigensolver
- fermionic-sign-problem
depends_on: []
combines_with:
- ARXIV-2506.12448
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 52.77
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Trial states for a variational quantum eigensolver can be built from whatever entangling gates the physical hardware natively provides—rather than from a chemistry-motivated ansatz—yielding accurate ground-state energies for molecules up to BeH₂ on a six-qubit superconducting processor [s:008].
- **The Trick:** Replace the chemistry-specific unitary coupled cluster (UCC) ansatz with a "hardware-efficient" ansatz whose entangling layers are the device's own drift Hamiltonian $U_{\text{ENT}}=\exp(-iH_0\tau)$, interleaved with single-qubit Euler rotations, so the circuit depth and gate set match what the processor can actually execute with low error [s:010][s:011].
- **Counterfactual:** Without this hardware-matched ansatz, one would need high-fidelity CNOT gates approximating a theoretical UCC operator whose parameter count scales quartically with spin-orbitals, plus Trotterization errors, making six-qubit molecular optimization on noisy hardware impractical [s:008].

## 1. What Was the Problem?
Finding the ground-state energy of many-body interacting fermionic Hamiltonians is a central problem in molecular structure, materials science, and condensed matter physics, and it stretches the limits of classical high-performance computing because exact numerical solutions carry exponential cost while Monte Carlo methods are plagued by the fermionic sign problem [s:002]. For $k\geq 2$ the local Hamiltonian problem is QMA-complete, meaning no efficient general algorithm is known [s:004]. Quantum computers offer a path via phase estimation or variational optimizers, but prior experimental implementations had been restricted to molecules involving only Period I elements [s:002]. The challenge was to push experimental quantum computation to larger molecules—specifically H₂, LiH, and BeH₂—on a noisy superconducting processor with only six qubits, while also demonstrating applicability to a quantum magnetism problem (a four-qubit Heisenberg antiferromagnetic model) [s:008][s:020].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard variational quantum eigensolver (VQE) approach used a unitary coupled cluster (UCC) ansatz for the trial state, whose number of parameters scales quartically with the number of spin-orbitals in the single-and-double excitation approximation [s:008]. Implementing UCC on real hardware requires high-fidelity two-qubit gates that approximate a specific theoretical unitary operator, and one must additionally account for Trotterization errors when decomposing the exponential into gate sequences [s:008][s:011]. On a noisy superconducting processor with limited coherence times, these requirements are punishing: deeper circuits with more gates accumulate decoherence faster, and the large parameter space makes classical optimization harder. Meanwhile, quantum phase estimation (PEA), while capable of extremely accurate energy estimates, applies stringent requirements on quantum coherence that are far beyond current hardware [s:005]. The result was that experimental VQE demonstrations had been confined to the simplest molecules—Period I elements only—because the ansatz and hardware requirements were mismatched [s:002][s:008].

## 3. What Solution Worked
The solution is a "hardware-efficient" ansatz: instead of building trial states from a chemistry-derived unitary, the circuit uses the superconducting processor's own native entangling interactions—generated by a drift Hamiltonian $H_0$ that produces $U_{\text{ENT}}=\exp(-iH_0\tau)$—interleaved with arbitrary single-qubit Euler rotations $Z\text{-}X\text{-}Z$ [s:010]. The total number of variational parameters is $p = N(3d+2)$ for $N$ qubits and depth $d$, which for the six-qubit BeH₂ problem at $d=1$ gives 30 angles [s:011][s:017]. Fermionic Hamiltonians are compactly encoded using a parity mapping with qubit tapering that removes two qubits associated with spin-parity symmetries, reducing BeH₂'s 8 spin-orbital problem to 6 qubits [s:016][s:037]. Energy estimation uses grouped Pauli tensor-product basis sets to reduce stochastic fluctuations, and a simultaneous perturbation stochastic approximation (SPSA) gradient descent updates all 30 parameters using only two energy measurements per iteration, regardless of parameter-space dimension [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Fermion-to-qubit encoding with qubit tapering.** The molecular Hamiltonian (e.g., BeH₂ with 10 spin-orbitals) is mapped via parity encoding onto qubits, then two qubits are removed by exploiting $\mathbb{Z}_2$ spin-parity symmetries, yielding a 6-qubit Hamiltonian with 164 Pauli terms [s:016][s:037][s:038].
2. **Hardware-efficient ansatz construction.** Starting from $|00\ldots0\rangle$, the circuit applies $d$ layers of entanglers $U_{\text{ENT}}$ (composed of cross-resonance gates on the device's CPW-resonator bus connectivity) interleaved with $N$ Euler rotations per layer, totaling $p=N(3d+2)$ variational angles [s:010][s:011].
3. **Entangler calibration.** The CR gate times are set to 150 ns to balance decoherence against entanglement accuracy; Hamiltonian tomography reveals the interaction strengths, and gate phases are chosen near points of maximal concurrence where energy error plateaus [s:013][s:040][s:041].
4. **Energy measurement via grouped Pauli sampling.** Pauli terms are grouped into tensor-product basis sets requiring the same post-rotations, reducing the number of distinct measurement configurations and thus the time overhead and stochastic fluctuations [s:014].
5. **SPSA optimization loop.** A gradient descent algorithm using simultaneous perturbation stochastic approximation updates all 30 angles simultaneously using only two energy estimates per iteration (at $\vec{\theta_k^+}$ and $\vec{\theta_k^-}$), achieving accuracy comparable to standard gradient descent under stochastic noise [s:014][s:012].
6. **Depth selection as a physics-dependent trade-off.** For separable ground states ($J=0$ in the Heisenberg model), depth $d=0$ suffices; as entanglement increases, $d=2$ is better despite added decoherence, showing the optimal depth depends on the target Hamiltonian's entanglement structure [s:020].

## 5. Concrete Walkthrough / Core Equation
The core variational principle is Ritz's: the ground-state energy is the minimum of $\langle\psi(\vec\theta)|H|\psi(\vec\theta)\rangle$ over all trial states $|\psi(\vec\theta)\rangle$ parameterized by $\vec\theta$ [s:007]. To illustrate the Euler rotation structure used in the hardware-efficient ansatz, consider a single qubit with three Euler angles $\vec\theta = (\theta_1, \theta_2, \theta_3)$. The rotation is $U(\vec\theta) = Z(\theta_1) X(\theta_2) Z(\theta_3)$, exactly as defined in the paper [s:010]. We verify that this product of single-qubit gates is a valid unitary (i.e., $U^\dagger U = I$) using explicit matrix multiplication. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Pauli matrices
I2 = np.eye(2)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)

def rx(theta):
    """Rotation about X-axis: exp(-i theta/2 X) = cos(t/2) I - i sin(t/2) X"""
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    return c * I2 - 1j * s * X

def rz(theta):
    """Rotation about Z-axis: exp(-i theta/2 Z) = cos(t/2) I - i sin(t/2) Z"""
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    return c * I2 - 1j * s * Z

# Build U(theta) = Z(theta1) @ X(theta2) @ Z(theta3) for arbitrary angles
t1, t2, t3 = 0.7, 1.2, 0.4
U = rz(t1) @ rx(t2) @ rz(t3)

# Verify unitarity: U^dagger @ U == I
assert np.allclose(U.conj().T @ U, I2, atol=1e-12), "U is not unitary"

# Verify determinant is 1 (SU(2) membership)
assert np.isclose(np.linalg.det(U), 1.0 + 0j, atol=1e-12), "det(U) != 1"
```

This confirms the Euler decomposition $Z(\theta_1)X(\theta_2)Z(\theta_3)$ produces a valid SU(2) unitary for any real angles, which is the building block of the hardware-efficient ansatz [s:010][d:toy_check].

## 6. Verification & Where It Breaks
The experimental results for H₂, LiH, and BeH₂ potential energy surfaces show that the deviation of experimental energies from exact diagonalization curves is well explained by stochastic simulations that include amplitude damping and dephasing channels derived from measured $T_1$ and $T_2^*$ coherence times, plus finite sampling noise [s:015][s:018]. The optimal circuit depth on the hardware is $d=0$–$2$ entanglers, because the combined effect of decoherence and finite sampling penalizes deeper circuits [s:017]. The approach breaks down or requires dramatic improvements when: (1) larger molecules demand more qubits, increasing decoherence exposure; (2) higher accuracy demands longer circuit depths that exceed the coherence budget; (3) the hardware's limited on-chip qubit connectivity forces critical depth requirements that cannot be met [s:021]. The paper notes that increased coherence, faster gates, improved on-chip connectivity, and fast reset schemes would each be needed to scale beyond the demonstrated six-qubit regime [s:021]. Additionally, the hardware-efficient ansatz does not guarantee convergence to the global minimum—the variational landscape can have barren plateaus or local minima, though the paper does not explicitly address this failure mode [s:007].
