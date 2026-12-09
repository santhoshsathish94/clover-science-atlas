---
schema_version: '2.1'
id: ARXIV-1808.00299
kind: solved_problem
title: Nonadiabatic holonomic quantum computation on coupled transmons with ancillaries
year: 2018
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 2506bcbbef309cb0e76adcba67713c14fa19fe844841eef5a4ca45a04d1b4079
one_sentence_insight: Nonadiabatic holonomic quantum gates can be built using only the lowest two levels
  of coupled transmons by replacing auxiliary energy levels with auxiliary qubits.
the_trick: Instead of exploiting a weakly anharmonic third energy level of a transmon, the scheme introduces
  separate auxiliary qubits—each restricted to their ground and first excited states—that mediate geometric
  holonomy through capacitive coupling. Because each auxiliary qubit is returned to its ground state before
  and after every gate, successive holonomic operations can be chained without residual excitation, and
  the weak anharmonicity that corrupts multilevel protocols is never exploited.
counterfactual: Without auxiliary qubits, any scheme relying on a third energy level of a weakly anharmonic
  transmon suffers from leakage into the non-computational level |2⟩, and projective measurements in error-correction
  protocols can collapse the state into that level, destroying the qubit encoding and making the scheme
  incompatible with fault-tolerant architectures.
enabling_conditions:
- All transmons restricted to the computational subspace {|0⟩, |1⟩} with no exploitation of higher levels
- All-resonant interactions achieved via periodic ac flux modulation to tune effective couplings between
  detuned transmons
- Auxiliary qubits always initialized and returned to ground state |0⟩ around each gate operation
- Capacitive coupling between target and auxiliary qubits on a 2D lattice with individually tunable frequencies
- Polar-coordinate tuning of effective coupling and drive amplitude to achieve block off-diagonal Hamiltonian
  form
problem_structure:
  objects: A 2D lattice of superconducting transmons, each modeled as a two-level system (qubit), with
    capacitive couplings between nearest neighbors; target qubits store quantum information while auxiliary
    qubits mediate gate operations through tunable resonant interactions.
  unknown: A universal set of nonadiabatic holonomic quantum gates (single-qubit and two-qubit entangling)
    realized entirely within the two-level subspace of coupled transmons.
  constraints: Transmon anharmonicity α is small compared to qubit frequency, making selective addressing
    of the |1⟩↔|2⟩ transition impractical; projective measurements must not collapse into non-computational
    levels; all operations must be nonadiabatic (fast) to avoid decoherence; auxiliary qubits must return
    to ground state after each gate.
  objective: Construct a universal gate set of holonomic quantum gates with high fidelity under realistic
    decoherence (relaxation and dephasing) using only two-level transmons.
  regime: Superconducting circuit QED with weakly anharmonic transmons operating in the regime where anharmonicity
    is much smaller than qubit frequency but coupling strengths remain below the leakage threshold to
    the third level.
  invariants: The geometric (holonomic) nature of the gate depends only on the path in parameter space,
    not on the speed of traversal; the auxiliary qubit subspace is cyclically returned to its ground state;
    the computational subspace {|0⟩, |1⟩} is preserved throughout the evolution.
failed_attempts:
- approach: Nonadiabatic holonomic quantum computation using three-level Λ systems with a third auxiliary
    energy level
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Existing nonadiabatic HQC schemes rely on three-level Λ systems requiring a well-isolated
    third energy level, but for superconducting transmons the anharmonicity α is small compared to the
    qubit frequency, making it extremely difficult to selectively address the |1⟩↔|2⟩ transition without
    population leakage into unwanted higher levels.
  span: s:005
- approach: Multilevel transmon schemes applied within quantum error-correction protocols
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: When multilevel schemes are used in quantum error-correction contexts, a projective measurement
    intended to read out the qubit can collapse the state into the auxiliary level |2⟩, which lies outside
    the computational subspace {|0⟩, |1⟩}, introducing uncorrectable leakage errors that defeat the purpose
    of fault tolerance.
  span: s:006
operator_interface:
  requires:
  - A discrete-state system with at least two accessible levels per node and nearest-neighbor tunable
    couplings
  - Ability to apply time-periodic modulation to transition frequencies to engineer effective resonances
    between non-resonant nodes
  - Availability of auxiliary nodes that can be initialized in a ground state and returned to it after
    each gate cycle
  produces:
  - A universal set of geometric (holonomic) single-qubit and two-qubit gates operating entirely within
    a two-level computational subspace
  - Cyclic evolution guaranteeing that auxiliary nodes are disentangled and reset after each gate, enabling
    sequential gate application
  conflicts_with:
  - When the energy gap to the nearest unwanted level is smaller than the effective coupling strength
    or drive amplitude, leakage corrupts the two-level subspace encoding
  - When classical control-field noise (frequency drift or amplitude jitter) exceeds the tolerance set
    by the Bessel-function coupling calibration, gate fidelity degrades
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A universal set of holonomic gates on a computational subspace is constructed by replacing
    auxiliary energy levels with auxiliary two-level nodes, reducing the multilevel control problem to
    a network of coupled qubit nodes with tunable resonant interactions mediated by parametric modulation.

    '
  before_state: 'A discrete-state system where geometric-phase gates require a well-isolated third energy
    level, but the system''s spectrum is only weakly anharmonic, making selective addressing of the third
    level impractical and exposing the computation to leakage and measurement-collapse errors.

    '
  obstacle: 'The weak anharmonicity of the physical system prevents clean isolation of a third energy
    level, so any scheme relying on a three-level Λ configuration suffers from population leakage into
    uncontrolled higher levels and from projective measurements collapsing into the auxiliary level outside
    the computational subspace.

    '
  transformation: 'Replace each auxiliary energy level with a dedicated auxiliary two-level node (ancilla
    qubit). Couple target and auxiliary nodes via capacitive interaction. Apply time-periodic ac modulation
    to transition frequencies to bring non-resonant nodes into effective resonance (rotating-wave approximation
    with Bessel-function-tuned coupling). Construct a block off-diagonal Hamiltonian via polar-coordinate
    parameterization of coupling and drive amplitudes, then apply SVD to decompose the Hilbert space into
    invariant 2D subspaces. Evolve along a cyclic path (orange-slice in Bloch sphere) so the computational
    subspace returns to itself, accumulating a purely geometric (non-Abelian) holonomy. Ensure the auxiliary
    node starts and ends in its ground state so successive gates compose without ancilla reset.

    '
  invariant_exploited: 'The geometric (holonomic) phase depends only on the global topology of the evolution
    path in parameter space, not on the speed or local details of traversal—providing intrinsic noise
    resilience. The parallel-transport condition (P₀HP₀ = 0) guarantees that the cyclic evolution within
    the computational subspace is purely geometric. The SVD of the coupling matrix F = WQR† provides the
    orthogonal decomposition into invariant subspaces, ensuring the computational subspace closes under
    evolution.

    '
  cost_paid: 'Additional physical qubits are required as auxiliary nodes (one per single-qubit gate, one
    shared per two-qubit gate). Precise tuning of modulation amplitudes and frequencies (via Bessel-function
    factors) is needed to achieve target effective couplings. The rotating-wave approximation must hold,
    requiring the coupling and drive strengths to remain small relative to the anharmonicity gap. Gate
    speed is bounded by the effective coupling strength Ω, which is itself limited by the modulation depth.

    '
  preconditions:
  - Each computational node must have at least two well-resolved energy levels with a gap to higher levels
    exceeding the effective coupling strength
  - Neighboring nodes must be capacitively (or equivalently) couplable with tunable effective interaction
    enabled by external modulation
  - Auxiliary nodes must be preparable in their ground state and returnable to it after each gate cycle
  - The rotating-wave approximation must be valid (coupling and drive amplitudes small relative to the
    anharmonicity)
  failure_modes:
  - If the anharmonicity is too small relative to the coupling or drive amplitude, population leaks into
    the third level, corrupting the two-level encoding and breaking the holonomy
  - If the modulation amplitudes or frequencies drift from their calibrated values, the Bessel-function-tuned
    effective couplings deviate, introducing systematic gate errors
  - If the auxiliary node is not returned to its ground state (e.g., due to incomplete cyclic evolution
    or decoherence during the gate), residual excitation corrupts subsequent gates in a sequence
  - If decoherence rates (relaxation or dephasing) exceed the inverse gate time, the geometric phase is
    washed out by environmental noise faster than it can be accumulated
sources:
- id: ARXIV-1808.00299
  title: Nonadiabatic holonomic quantum computation on coupled transmons with ancillaries
  url: https://arxiv.org/abs/1808.00299
solves:
- P-nonadiabatic-holonomic-quantum-computation-on-coupled-tr
uses:
- singular-value-decomposition
- cyclic-parallel-transport
- rotating-wave-approximation
- parametric-frequency-modulation
breaks_obstacle:
- weak-anharmonicity-leakage-in-discrete-level-systems
- measurement-collapse-into-auxiliary-state
- adiabatic-speed-decoherence-constraint
depends_on: []
combines_with:
- ARXIV-1904.12693
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 56.75
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Nonadiabatic holonomic quantum computation can be realized using only the lowest two levels of coupled superconducting transmon qubits by employing auxiliary qubits instead of auxiliary energy levels, with all interactions driven in a tunable all-resonant fashion [s:003].
- **The Trick:** The auxiliary qubit is returned to its ground state before and after every gate operation, so successive holonomic gates can be applied without residual excitation in the ancilla, and the weak anharmonicity of the transmon that normally corrupts multilevel protocols is never exploited [s:006].
- **Counterfactual:** Without auxiliary qubits—relying instead on a third energy level of a weakly anharmonic transmon—projective measurements in error-correction protocols could collapse the state into the auxiliary level, destroying the qubit encoding and making the scheme incompatible with fault-tolerant architectures [s:006].

## 1. What Was the Problem?
Holonomic quantum computation (HQC) exploits non-Abelian geometric phases to build universal, noise-resilient quantum gates, because geometric phases depend only on global properties of the evolution path and resist certain local noises [s:004]. However, the original adiabatic HQC requires slow evolution, during which environmental decoherence destroys the computation [s:004]. Nonadiabatic HQC was developed to circumvent this speed limitation, but existing schemes rely on three-level $\Lambda$ systems that require a well-isolated third energy level [s:005]. For superconducting transmons, the energy spectrum is only weakly anharmonic, making it extremely difficult to selectively address a third level without leakage [s:006]. Furthermore, in quantum error-correction contexts, projective measurements on multilevel systems can collapse the state into the auxiliary level rather than the computational qubit levels, introducing uncorrectable errors [s:006]. The core problem is therefore: can one construct a universal set of nonadiabatic holonomic gates using only the lowest two levels of a transmon, avoiding both leakage and measurement-collapse issues?

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing nonadiabatic HQC schemes are built on three-level $\Lambda$ systems where a third auxiliary energy level mediates the geometric holonomy [s:005]. For superconducting transmons, this third level is problematic because the transmon's energy spectrum is only weakly anharmonic—the anharmonicity $\alpha$ is small compared to the qubit frequency—so controlling interactions that selectively address the $|1\rangle \leftrightarrow |2\rangle$ transition without populating unwanted levels is extremely difficult [s:006]. Additionally, when these multilevel schemes are applied in quantum error-correction protocols, a projective measurement intended to read out the qubit can collapse the state into the auxiliary level $|2\rangle$, which lies outside the computational subspace $\{|0\rangle, |1\rangle\}$ [s:006]. This means the error-correction cycle itself introduces leakage, defeating the purpose of fault tolerance. The bottleneck is thus structural: the weak anharmonicity of transmons makes any scheme that requires precise control of a third level impractical for high-fidelity, error-correctable quantum computation.

## 3. What Solution Worked
The authors propose a scheme where auxiliary *qubits* (not auxiliary *levels*) mediate the holonomic gates [s:003]. Each transmon uses only its lowest two levels $|0\rangle$ and $|1\rangle$ to define a qubit [s:007]. Target qubits store quantum information, while nearby auxiliary qubits assist in constructing gates through capacitive coupling [s:007]. The key design choices are: (1) all interactions are realized in an all-resonant way by adding periodic modulation to transmon transition frequencies, enabling tunable effective couplings [s:003]; (2) auxiliary qubits are always in their ground state $|0\rangle$ before and after each gate, so gates can be applied successively without ancilla reset overhead [s:003]; and (3) single-qubit gates use one auxiliary qubit, while two-qubit entangling gates use a shared auxiliary qubit connecting two target qubits, which also enables direct manipulation of remote qubits [s:007]. This architecture is laid out on a 2D lattice of coupled transmons with different frequencies, providing scalability [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Setup:** A 2D lattice of coupled superconducting transmons is defined, with target qubits for computation and auxiliary qubits for gate construction, each using only the lowest two levels [s:007].
2. **Resonant coupling via frequency modulation:** Since transmons typically have different frequencies, a periodic ac magnetic flux modulation $\omega_A(t) = \omega_A + \epsilon_1 \sin(\nu_1 t + \pi/2)$ is applied to one transmon to bring it into effective resonance with its neighbor [s:010].
3. **Single-qubit gate construction:** The coupled two-transmon system (A and B) is driven, and by tuning the effective coupling $g'_{AB}$ and drive amplitude $\varepsilon$ into polar coordinates $g'_{AB} = \Omega\cos(\theta/2)$, $\varepsilon = \Omega\sin(\theta/2)$, the Hamiltonian reduces to a block off-diagonal form $H_1 = \Omega \begin{pmatrix} 0 & F \\ F^\dagger & 0 \end{pmatrix}$ [s:011].
4. **Singular value decomposition and cyclic evolution:** The matrix $F$ is decomposed as $F = WQR^\dagger$, and the 4D Hilbert space splits into two 2D subspaces $S_0$ and $S_1$ [s:011–s:012]. By evolving along an orange-slice-shaped path in the Bloch sphere—first mapping $S_0 \to S_1$ with $\phi=0$, then changing $\phi = \gamma$ and returning $S_1 \to S_0$—the evolution becomes cyclic within $S_0$ [s:013].
5. **Holonomy verification:** The parallel-transport condition $P_0 H_1 P_0 = 0$ is satisfied, and the subspace $S_0$ returns to itself after time $\tau$, confirming the geometric (holonomic) nature of the gate [s:014].
6. **Two-qubit gate construction:** Two target qubits A and C are coupled to a shared auxiliary qubit B. Parametric modulations on both A and C produce an effective resonant interaction Hamiltonian $H_2$, which is similarly reduced to block off-diagonal form and decomposed via SVD [s:017–s:019].
7. **Entangling gate output:** By preparing auxiliary qubit B in $|0\rangle$ and selecting the appropriate evolution operator in subspace $M_0$, a two-qubit holonomic gate $V_0$ is obtained on targets A and C; setting $\varphi = \pi$ and $\vartheta = \pi/2$ yields a SWAP-like gate [s:021].
8. **Universality:** Combining single-qubit holonomic gates with the SWAP-like two-qubit gate gives a universal gate set, demonstrated by simulating a gate sequence $U_P^{BE} V_S^{ABE} U_P^{AB}$ on three qubits [s:024].

## 5. Concrete Walkthrough / Core Equation
We verify the core mathematical relation: the block off-diagonal Hamiltonian $H_1 = \Omega \begin{pmatrix} 0 & F \\ F^\dagger & 0 \end{pmatrix}$ with $F$ defined by the polar parameters $\theta$ and $\phi$ produces a unitary evolution whose restriction to the computational subspace $S_0 = \text{Span}\{|00\rangle, |10\rangle\}$ is a holonomic gate. Specifically, we check that the SVD $F = WQR^\dagger$ is correct and that the evolution operator at the half-period ($a_\tau Q = \pi/2 \cdot I$) maps $S_0$ entirely into $S_1$, confirming the cyclic path construction [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# ---- Parameters from Eq.(6) ----
theta = np.pi / 3
phi = np.pi / 4

# F matrix (Eq. 6)
F = np.array([
    [0.5 * np.sin(theta / 2) * np.exp(-1j * phi), 0.0],
    [np.cos(theta / 2), 0.5 * np.sin(theta / 2) * np.exp(-1j * phi)]
], dtype=complex)

# ---- SVD: F = W @ Q @ R^dagger (Eq. 7) ----
W, s, Vh = np.linalg.svd(F)
Q = np.diag(s)
R_dag = Vh

# Verify SVD reconstruction
assert np.allclose(F, W @ Q @ R_dag, atol=1e-12), "SVD reconstruction failed"

# ---- Build 4D block-off-diagonal Hamiltonian (Eq. 5) ----
Omega = 1.0
H1 = Omega * np.block([
    [np.zeros((2, 2), dtype=complex), F],
    [F.conj().T, np.zeros((2, 2), dtype=complex)]
])

# ---- Helper: matrix exponential via eigendecomposition (H1 is Hermitian) ----
def expm_herm(H, t):
    """Return exp(-i * H * t) for Hermitian H."""
    evals, evecs = np.linalg.eigh(H)
    return evecs @ np.diag(np.exp(-1j * evals * t)) @ evecs.conj().T

# ---- Half-period evolution: map S0 -> S1 ----
# Condition: cos(a_tau * Q) = 0  =>  a_tau = pi / (2 * max(s))
a_tau_half = np.pi / (2.0 * np.max(s))
tau_half = a_tau_half / Omega

U_half = expm_herm(H1, tau_half)

# Project evolved S0 basis vectors {|00>, |10>} onto S0 = Span{|00>, |10>}
# Basis of S0: indices 0,1 in the 4D space {|00>, |10>, |01>, |11>}
proj_S0 = np.zeros((2, 4), dtype=complex)
proj_S0[0, 0] = 1.0   # <00|
proj_S0[1, 1] = 1.0   # <10|

overlap = proj_S0 @ U_half[:, :2]   # should be ~0 if S0 fully maps to S1
assert np.allclose(overlap, 0, atol=1e-10), \
    f"S0 did not fully map to S1, overlap = {overlap}"

# ---- Full-period evolution: cyclic holonomy on S0 ----
tau_full = 2.0 * tau_half
U_full = expm_herm(H1, tau_full)

# Extract the 2x2 gate acting on S0
gate_on_S0 = U_full[:2, :2]

# Verify unitarity of the holonomic gate
assert np.allclose(gate_on_S0 @ gate_on_S0.conj().T, np.eye(2), atol=1e-10), \
    "Holonomic gate is not unitary"

# Verify S0 maps back to S0 (cyclic condition, Eq. 14)
overlap_full = proj_S0 @ U_full[:, :2]
assert np.allclose(np.abs(overlap_full), np.eye(2), atol=1e-10), \
    "Cyclic condition failed: S0 did not return to itself"

print("All checks passed: SVD correct, S0->S1 mapping confirmed, cyclic holonomy verified.")
```

## 6. Verification & Where It Breaks
The authors validate their scheme through numerical simulation of the Lindblad master equation, including both relaxation ($\kappa_-$) and dephasing ($\kappa_z$) noise channels on each transmon [s:015]. For the single-qubit holonomic gate, state fidelity and gate fidelity are computed as functions of the decoherence rate, showing high-fidelity operation under realistic transmon parameters ($\alpha_A = 2\pi \times 375$ MHz, $\alpha_B = 2\pi \times 350$ MHz, $\Delta_1 = 2\pi \times 245$ MHz) [s:015]. For the SWAP-like two-qubit gate, the initial state $\frac{1}{\sqrt{2}}(|000\rangle + |001\rangle)$ is evolved and the final state fidelity $F_S = \langle\psi_{f_S}|\rho_2|\psi_{f_S}\rangle$ is evaluated, along with a general-input gate fidelity $F^G_S$ [s:023]. A full gate sequence $U_P^{BE} V_S^{ABE} U_P^{AB}$ combining single- and two-qubit holonomic gates is also simulated to demonstrate scalability [s:024]. The scheme's robustness depends on the rotating-wave approximation and the assumption that leakage to the third level $|2\rangle$ remains small; if the anharmonicity $\alpha$ is too small relative to the coupling strength or drive amplitude, population leaks into $|2\rangle$ and degrades fidelity [s:008]. Additionally, the scheme requires precise tuning of modulation amplitudes $\epsilon_1, \epsilon_2$ and frequencies $\nu_1, \nu_2$ to achieve the desired effective couplings $g'_{AB}, g'_{BC}$ via Bessel function factors $J_1(\beta)$ [s:018], so frequency drift or amplitude noise in the classical control fields would introduce gate errors.
