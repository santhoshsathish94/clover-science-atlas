---
schema_version: '2.1'
id: ARXIV-2202.08802
kind: solved_problem
title: Efficiency of photonic state tomography affected by fiber attenuation
year: 2022
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 57a8dc908fb74dddd133dbf80033a6a96b27a708ce3a92c3f906d8fe32326703
one_sentence_insight: Fiber attenuation degrades photonic tomography exponentially
  with distance, but modeling loss as a binomial open-system process lets one precisely
  predict fidelity collapse.
the_trick: Map the Beer-Lambert exponential power decay onto a quantum channel using
  Kraus operators and a GKSL master equation, so that surviving photon counts follow
  a binomial distribution B(N, exp(-ΛL)). This feeds realistic Poissonian shot noise
  directly into a tomography simulation, bridging classical attenuation physics and
  quantum state estimation in one unified framework.
counterfactual: Without the open-systems mapping, there is no principled way to connect
  fiber length to the statistical noise in photon counts, making it impossible to
  predict the distance at which tomography fidelity drops to the maximally-mixed-state
  floor of approximately 0.5.
enabling_conditions:
- Beer-Lambert attenuation law provides exponential decay that maps cleanly onto an
  amplitude-damping quantum channel
- Binomial distribution of surviving photons allows rigorous injection of shot noise
  into tomography simulation
- SIC-POVM measurement basis enables informationally complete state reconstruction
  via least-squares minimization
- Open quantum systems formalism (Kraus operators, GKSL equation) unifies decoherence
  and photon-number statistics
problem_structure:
  objects: Photonic quantum states (single-photon Fock states, entangled qubit and
    qutrit density matrices), optical fiber channels parameterized by length L and
    attenuation coefficient α, Kraus operators for the amplitude-damping channel,
    SIC-POVM measurement operators, and density matrices reconstructed by least-squares
    tomography.
  unknown: The functional dependence of average tomography fidelity F_av(L), concurrence
    C_av(L1,L2), and negativity on fiber length L, photon number N, and attenuation
    coefficient α — specifically the critical distance at which reconstruction becomes
    impossible.
  constraints: Photon loss follows exponential Beer-Lambert decay; surviving photon
    counts are binomially distributed; measurement counts carry Poissonian shot noise;
    the density matrix must remain physical (positive semi-definite, trace one); entanglement
    measures are bounded by known ranges.
  objective: Quantify how fidelity and entanglement measures degrade as a function
    of fiber length, identifying the distance threshold where tomography fidelity
    converges to the maximally-mixed-state value of approximately 0.5.
  regime: Finite-photon-number regime (N ranging from ~10 to hundreds) with fiber
    lengths from 0 to several hundred kilometers, attenuation coefficients from 0.1
    to 0.3 dB/km, where shot noise and exponential loss jointly determine reconstruction
    quality.
  invariants: Trace of the density matrix is preserved under the Kraus channel; completeness
    relation K†K sum equals identity holds; as L approaches infinity the Fock state
    converges to the vacuum |0><0|; average fidelity converges to approximately 0.5
    (the maximally-mixed-state overlap) regardless of initial state or N.
failed_attempts:
- approach: Ideal-detection tomography assuming all emitted photons reach the detector
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Standard quantum state tomography assumes perfect detection efficiency,
    which is unrealistic for fiber networks where attenuation can be severe over tens
    of kilometers, making the model unable to account for the stochastic photon loss
    that corrupts state estimation.
  span: s:003
- approach: Tomography without modeling stochastic photon loss and shot noise
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without modeling the stochastic nature of photon loss, one cannot
    account for the shot noise arising from Poissonian fluctuations in measured counts,
    leaving the tomography reconstruction unable to distinguish genuine state information
    from statistical artifacts.
  span: s:030
- approach: Analyses lacking a unified open-quantum-systems description of Fock-state
    decoherence
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior analyses lacked a unified open-quantum-systems framework that
    simultaneously captures the decoherence of the Fock state and its downstream effect
    on state estimation fidelity, preventing a bridge between the classical Beer-Lambert
    law and the quantum-channel formalism.
  span: s:005
operator_interface:
  requires:
  - A quantum state encoded in a discrete-degree-of-freedom Hilbert space (qubit,
    qutrit, or Fock-state truncation)
  - A known exponential attenuation law parameterized by decay rate and propagation
    distance
  - A tomographic measurement basis with known POVM elements and a Born-rule forward
    model
  - An initial photon number N setting the ensemble size per measurement setting
  produces:
  - A reconstructed density matrix whose fidelity to the true state degrades predictably
    with propagation distance
  - A critical distance threshold beyond which average fidelity converges to the maximally-mixed-state
    floor (~0.5)
  - Entanglement measures (concurrence, negativity) as explicit functions of distance
    and attenuation coefficient
  conflicts_with:
  - When N is too small (e.g., N <= 10), Poissonian shot noise dominates even at zero
    loss, making reconstruction unreliable regardless of channel quality
  - When the attenuation law is non-exponential (e.g., nonlinear or wavelength-dependent
    loss), the binomial survival model and Kraus decomposition no longer apply
operator_card:
  operator_class: error_correction_or_channel_polarization
  abstract_form: 'Map a classical exponential decay law onto a quantum channel (Kraus
    operators + GKSL master equation) so that stochastic resource loss follows a binomial
    distribution, then inject the resulting count statistics as Poissonian noise into
    a tomographic reconstruction pipeline to quantify fidelity collapse as a function
    of propagation distance.

    '
  before_state: 'A quantum state encoded in a finite-dimensional Hilbert space, assumed
    to reach the detector with unit efficiency; tomography proceeds under ideal detection
    with no stochastic count fluctuations.

    '
  obstacle: 'Classical exponential attenuation (Beer-Lambert law) is disconnected
    from the quantum-channel formalism, so there is no principled way to propagate
    the state through a lossy medium while simultaneously accounting for the Poissonian
    shot noise that arises when fewer discrete resources survive, making it impossible
    to predict the distance at which reconstruction fidelity hits the maximally-mixed-state
    floor.

    '
  transformation: '(1) Reinterpret the exponential decay exponent as a single-resource
    survival probability, yielding a two-outcome Kraus decomposition identical to
    amplitude damping. (2) Generalize to N resources via the binomial distribution
    B(N, p_survival), producing a diagonal Fock-state density matrix and a generalized
    GKSL master equation with ladder jump operators. (3) Feed the attenuated resource
    count into a Poisson-sampled forward model (Born rule expectation → Poisson draw),
    then reconstruct the density matrix by least-squares minimization and evaluate
    fidelity/entanglement measures as functions of distance.

    '
  invariant_exploited: 'The completeness relation of Kraus operators (K†K sum = I)
    guarantees trace preservation, ensuring the output remains a valid density matrix;
    the binomial thinning of N independent Bernoulli trials preserves the product
    structure of i.i.d. survival events, allowing the many-photon channel to factorize
    into a single-photon channel raised to the N-th tensor power.

    '
  cost_paid: 'Exponential fidelity decay with propagation distance — information is
    irreversibly lost at a rate governed by the attenuation coefficient; additionally,
    small initial resource counts amplify Poissonian shot noise, degrading reconstruction
    quality even at zero loss, and the least-squares reconstruction becomes increasingly
    ill-conditioned as the effective sample size shrinks.

    '
  preconditions:
  - Attenuation follows a single-exponential (Beer-Lambert) law with constant decay
    rate per unit length
  - The quantum state lives in a finite-dimensional truncated Hilbert space (Fock
    cutoff)
  - Measurement settings form a tomographically complete POVM (e.g., SIC-POVM)
  - Initial resource count N is large enough that shot noise does not dominate at
    zero loss
  failure_modes:
  - When N is very small, Poissonian fluctuations in measured counts overwhelm the
    signal, causing fidelity to remain poor and highly scattered even at zero propagation
    distance
  - When attenuation is non-exponential (nonlinear, wavelength-dependent, or multi-segment
    with varying coefficients), the binomial survival model and the simple Kraus decomposition
    break down
  - Beyond the critical distance where average fidelity converges to ~0.5 (maximally
    mixed state), the reconstruction carries no information about the input state
    regardless of algorithmic improvements
sources:
- id: ARXIV-2202.08802
  title: Efficiency of photonic state tomography affected by fiber attenuation
  url: https://arxiv.org/abs/2202.08802
solves:
- P-efficiency-of-photonic-state-tomography-affected-by-fibe
uses:
- kraus_operator_channel_decomposition
- binomial_survival_statistics
- poisson_shot_noise_injection
- born_rule_expectation_computation
- least_squares_density_matrix_reconstruction
breaks_obstacle:
- ideal_detection_assumption_in_tomography
- disconnect_between_classical_attenuation_and_quantum_channel_formalism
- unmodeled_shot_noise_in_photon_counting
depends_on: []
combines_with:
- ARXIV-2002.02830
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 56.87
  clarity_editor:
    role: eng-08
    exec_on: eng-08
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
    exec_on: eng-17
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
- **One-Sentence Insight:** Fiber attenuation degrades photonic state tomography exponentially with distance, but modeling the loss as a binomial-distributed open quantum system process lets one precisely quantify how fidelity and entanglement detection collapse as fiber length grows [s:002][s:006].
- **The Trick:** Map the Beer-Lambert exponential power decay onto a quantum channel — Kraus operators and a GKSL master equation — so that the number of surviving photons follows a binomial distribution $\mathcal{B}(\mathcal{N}, e^{-\Lambda L})$, enabling a rigorous open-systems treatment of photon loss that feeds directly into a realistic tomography simulation with Poissonian shot noise [s:011][s:012][s:013].
- **Counterfactual:** Without this open-systems mapping, one would have no principled way to connect fiber length to the statistical noise in photon counts, making it impossible to predict the fiber distance at which tomography fidelity drops to the $F_{av} \approx 0.5$ floor corresponding to a maximally mixed state [s:040][s:010].

## 1. What Was the Problem?
Quantum key distribution and quantum communication rely on transmitting photonic states through optical fiber networks, where losses increase exponentially with fiber length $L$ and attenuation coefficient $\alpha$ (measured in dB/km) [s:003]. The core problem is that photon loss during transmission corrupts the quantum state encoded in a photon's degree of freedom — such as polarization or time-bin — making it harder to reconstruct that state via quantum state tomography (QST) [s:004][s:026]. For entangled qubits or qutrits sent through fiber, the detected amount of entanglement also degrades, but the precise relationship between fiber length, photon loss, and tomography quality was not systematically quantified [s:002][s:006]. The challenge is to build a framework that captures both the physical attenuation process and the statistical noise of photon-counting measurements, then use it to study how fidelity and entanglement measures (concurrence for qubits, negativity for qutrits) depend on distance [s:006][s:033][s:035].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Standard quantum state tomography assumes ideal detection — all emitted photons reach the detector — which is unrealistic for fiber-based communication where attenuation can be severe over tens of kilometers [s:003][s:026]. Without modeling the stochastic nature of photon loss, one cannot account for the shot noise that arises when fewer photons arrive at the detector, leading to Poissonian fluctuations in measured counts [s:030]. Prior analyses lacked a unified open-quantum-systems description that simultaneously captures the decoherence of the Fock state (photon number) and its downstream effect on state estimation fidelity [s:005][s:025]. The bottleneck was bridging the classical Beer-Lambert attenuation law with the quantum-channel formalism so that the binomial statistics of surviving photons could be rigorously fed into a tomography simulation with realistic noise [s:010][s:011][s:012].

## 3. What Solution Worked
The authors construct a complete numerical framework with three integrated components [s:005][s:006]. First, they model fiber attenuation as an open quantum system: a single photon's loss is described by Kraus operators $K_0, K_1$ (amplitude-damping-like) and a GKSL master equation with jump operator $E_{01} = |0\rangle\langle 1|$, while a beam of $\mathcal{N}$ photons follows a binomial distribution $\widetilde{\mathcal{N}} \in \mathcal{B}(\mathcal{N}, e^{-\Lambda L})$ with a generalized master equation [s:012][s:013][s:019][s:021]. Second, they implement SIC-POVM-based tomography: expected counts follow the Born rule $e_k = \lceil \mathcal{N} \operatorname{tr} M_k \rho_x \rfloor$, but measured counts $m_k$ are drawn from a Poisson distribution with mean set by the attenuated photon number $\widetilde{\mathcal{N}}$, injecting realistic shot noise [s:028][s:029][s:030]. Third, they reconstruct the density matrix by least-squares minimization and evaluate fidelity (Uhlmann-Jozsa) for single-particle states, concurrence for two-qubit entanglement, and negativity for two-qutrit entanglement [s:031][s:032][s:033][s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Map attenuation to quantum channel.** The Beer-Lambert law $P_{out}(L) = P_0 \, e^{-\Lambda L}$ (with $\Lambda = \ln 10 \cdot \alpha / 10$) is reinterpreted at the single-photon level: a photon survives with probability $e^{-\Lambda L}$, giving a two-level Kraus decomposition identical to an amplitude damping channel [s:010][s:011][s:012][s:014].
2. **Generalize to $\mathcal{N}$ photons.** The number of surviving photons follows $\mathcal{B}(\mathcal{N}, e^{-\Lambda L})$, yielding a diagonal Fock-state density matrix $\varrho(L)$ with a full Kraus decomposition and a GKSL master equation involving jump operators $E_{(j-1)j}$ [s:019][s:020][s:021].
3. **Simulate realistic tomography.** For each measurement setting $M_k$, compute expected counts from the Born rule, then draw measured counts from a Poisson distribution whose mean depends on the attenuated photon number $\widetilde{\mathcal{N}}$ [s:029][s:030].
4. **Reconstruct and evaluate.** Minimize the least-squares cost $f_{LS} = \sum_k (e_k - m_k)^2$ to obtain $\rho_x$, then compute fidelity $F[\rho_{in}, \rho_x]$, concurrence, or negativity to quantify tomography quality and detected entanglement [s:031][s:032][s:033][s:035].
5. **Sweep fiber length.** Plot average fidelity $F_{av}(L)$ and average concurrence $C_{av}(L_1, L_2)$ as functions of fiber length for various $\mathcal{N}$ and $\alpha$, revealing the distance at which tomography becomes impossible [s:036][s:038][s:040][s:041][s:042].

## 5. Concrete Walkthrough / Core Equation
Let's verify the single-photon Kraus decomposition for fiber attenuation. For a single photon ($\mathcal{N}=1$) with attenuation parameter $\Lambda = 0.05$ per km over fiber length $L = 10$ km, the survival probability is $p = e^{-\Lambda L} = e^{-0.5}$. The initial state is $\varrho_{in} = |1\rangle\langle 1|$. The Kraus operators are $K_0 = \begin{pmatrix} 0 & \sqrt{1-p} \\ 0 & 0 \end{pmatrix}$ and $K_1 = \begin{pmatrix} 1 & 0 \\ 0 & \sqrt{p} \end{pmatrix}$, and we verify that $K_0 \varrho_{in} K_0^\dagger + K_1 \varrho_{in} K_1^\dagger$ reproduces the expected density matrix $\varrho(L) = (1-p)|0\rangle\langle 0| + p|1\rangle\langle 1|$ [s:012].

```python
# [d:toy_check]
import numpy as np

Lambda = 0.05  # attenuation parameter per km
L = 10.0       # fiber length in km
p = np.exp(-Lambda * L)  # survival probability

# Initial state: |1><1|
rho_in = np.array([[0, 0], [0, 1]], dtype=float)

# Kraus operators from [s:012]
K0 = np.array([[0, np.sqrt(1 - p)], [0, 0]], dtype=float)
K1 = np.array([[1, 0], [0, np.sqrt(p)]], dtype=float)

# Apply Kraus channel
rho_out = K0 @ rho_in @ K0.T + K1 @ rho_in @ K1.T

# Expected result: (1-p)|0><0| + p|1><1|
rho_expected = np.array([[1 - p, 0], [0, p]], dtype=float)

# Verify completeness: K0^dagger K0 + K1^dagger K1 = I
completeness = K0.T @ K0 + K1.T @ K1
assert np.allclose(completeness, np.eye(2)), "Kraus completeness failed"

# Verify output matches expected density matrix
assert np.allclose(rho_out, rho_expected), f"Mismatch: {rho_out} vs {rho_expected}"

# Verify trace is preserved
assert np.isclose(np.trace(rho_out), 1.0), "Trace not preserved"

# Verify the off-diagonal coherence is destroyed (decoherence)
assert np.isclose(rho_out[0, 1], 0.0), "Off-diagonal should vanish"

print(f"Survival probability p = {p:.6f}")
print(f"rho_out =\n{rho_out}")
print("All assertions passed!")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The framework's predictions are validated by the convergence behavior of average fidelity. For all tested configurations — varying photon number $\mathcal{N}$ and attenuation coefficient $\alpha$ — the average fidelity $F_{av}(L)$ ultimately converges to approximately $0.5$ with large standard deviation, which matches the theoretical fidelity between any pure state and a maximally mixed state [s:040]. This confirms the open-systems model correctly captures the information loss. For $\alpha = 0.1$ dB/km, tomography remains efficient even over long fibers, while for $\alpha = 0.3$ dB/km, fidelity declines sharply and stabilizes around $L \approx 100$ km [s:041][s:042]. The framework breaks down when photon loss is so severe that shot noise dominates entirely — with $\mathcal{N} = 10$ photons per measurement, even at zero fiber length the fidelity is already poor and highly scattered, because shot noise affects small ensembles most significantly [s:038]. The purity and von Neumann entropy of the Fock state also show that coherence is rapidly lost, with the state converging to $|0\rangle\langle 0|$ as $L \to \infty$ [s:024].
