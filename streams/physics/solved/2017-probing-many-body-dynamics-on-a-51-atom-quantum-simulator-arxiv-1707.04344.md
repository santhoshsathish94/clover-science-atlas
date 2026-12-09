---
schema_version: '2.1'
id: ARXIV-1707.04344
kind: solved_problem
title: Probing many-body dynamics on a 51-atom quantum simulator
year: 2017
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 1b970f2bf8bb9d14cc83489536705dfa23b81c4142af26f02061cb024c072031
raw_observation:
  what_was_getting_in_the_way: Prior quantum simulators with individually controlled qubits topped out
    around 10–20 atoms, while larger ensembles of over 100 trapped ions lacked individual readout, and
    superconducting/optical Ising machines lacked either coherence or quantum nonlinearity essential for
    full quantum speedup [s:004][s:005].
  what_changed: The authors combined deterministically prepared, reconfigurable arrays of individually
    trapped cold atoms with strong, coherent interactions enabled by excitation to Rydberg states, realizing
    a programmable Ising-type quantum spin model with tunable interactions and system sizes up to 51 qubits
    [s:002][s:007].
  what_moved: Coherent many-body dynamics were demonstrated in a 51-atom system, with robust persistent
    oscillations of crystalline order after a rapid quantum quench, and the perfectly ordered crystalline
    state obtained with P=0.11(2)% (P=0.9(2)% corrected for detection fidelity) in the exponentially large
    2^51-dimensional Hilbert space [s:018][s:002].
one_sentence_insight: Rydberg blockade in defect-free tweezer arrays creates a programmable, coherent
  Ising spin model that preserves quantum coherence across 51 atoms and enables observation of non-trivial
  many-body dynamics far from equilibrium [s:002][s:030].
the_trick: Deterministic atom-by-atom assembly of cold atoms in optical tweezers combined with Rydberg-mediated
  van der Waals interactions (V_ij = C/R_ij^6) provides both individual control and strong coherent coupling,
  enabling programmable quantum spin models at scale [s:007][s:009]. The measurement-and-feedback loading
  procedure eliminates the entropy of probabilistic trap loading, producing defect-free arrays of more
  than 50 atoms, while the Rydberg blockade radius (R_b = 9 μm for Ω = 2π×2 MHz) enforces a hard constraint
  that maps the interacting many-body problem onto an effective Ising spin model with tunable detuning
  and coupling [s:003][s:010].
counterfactual: Without deterministic loading and defect-free arrays, the probabilistic trap loading entropy
  would prevent the clean preparation and readout of large coherent many-body states, making it impossible
  to observe the robust crystalline order and persistent oscillations demonstrated here [s:009][s:018].
  Without Rydberg-mediated interactions, individual atoms would evolve independently and no collective
  many-body phase or blockade-constrained dynamics could emerge.
enabling_conditions:
- Deterministic atom-by-atom loading via measurement-and-feedback to produce defect-free tweezer arrays
  exceeding 50 atoms [s:009]
- Strong Rydberg blockade (V_ij >> Ω) at interatomic spacing a = 5.74 μm with nearest-neighbour interaction
  V = 2π×24 MHz, enforcing an effective hard constraint on simultaneous excitations [s:010][s:014]
- Two-photon coherent excitation to Rydberg state |70S_{1/2}⟩ via intermediate |6P_{3/2}⟩ with low spontaneous
  emission (average 1.1 photons scattered per μs for the entire array) [s:003][s:023]
- Adiabatic detuning sweep Δ(t) from negative to positive values to transform the ground state into crystalline
  ordered phases [s:013][s:014]
problem_structure:
  objects: Arrays of N individually trapped neutral ⁸⁷Rb atoms (up to 51) in optical tweezers, each treated
    as a spin-1/2 qubit with ground state |g⟩ and Rydberg state |r⟩, coupled by van der Waals interactions
    V_ij = C/R_ij^6.
  unknown: The time-evolved many-body quantum state of the N-qubit system under a programmable Ising Hamiltonian
    H = (Ω/2)Σσ^x_i − ΔΣn_i + Σ_{i<j} V_ij n_i n_j, including preparation fidelity of target crystalline
    order and persistence of coherent oscillations after quench.
  constraints: Rydberg blockade forbids simultaneous excitation of atoms within blockade radius R_b (V_ij
    ≥ Ω), reducing the local Hilbert space per pair from 4 to 3 states. Spontaneous emission from the
    Rydberg state introduces decoherence at rate ~1.1 photons/μs for the full array. Detection fidelity
    is finite and must be corrected.
  objective: Demonstrate coherent preparation of a Z₂ ordered crystalline state in a 51-qubit system within
    the 2^51-dimensional Hilbert space, and observe persistent non-equilibrium many-body oscillations
    after a quantum quench, verified against exact numerical simulations with no free parameters.
  regime: Intermediate-scale coherent quantum simulation (N ≈ 51 qubits) in the strongly interacting Rydberg
    blockade regime (V >> Ω), far from equilibrium, where classical simulation is intractable (2^51 Hilbert
    space) but full quantum coherence is maintained.
  invariants: Total atom number N is fixed by the defect-free tweezer array. The Rydberg blockade constraint
    (no two atoms within R_b simultaneously excited) is preserved throughout adiabatic preparation. The
    Hamiltonian parameters (Ω, Δ, V_ij) are deterministically set by laser intensities and interatomic
    distances, making the evolution fully programmable and reproducible.
failed_attempts:
- approach: Individually controlled trapped-ion quantum simulators (10–20 ions)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Systems with about 10–20 individually controlled atomic ions could create entangled states
    and explore Ising spin models, but scaling beyond this was difficult because the number of individually
    addressable ions was limited by trap geometry and gate fidelity degradation [s:005].
  span: s:005
- approach: Large ensembles of over 100 trapped ions without individual readout
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Quantum simulations in larger ensembles of more than 100 trapped ions proceeded without
    individual readout, losing the ability to verify and control specific quantum states, making it impossible
    to confirm many-body coherence or measure site-resolved observables [s:005].
  span: s:005
- approach: Optical lattice simulators with strongly interacting quantum dynamics
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Optical lattice simulators explored strongly interacting quantum dynamics and addressed
    computationally difficult problems, but lacked the individual atom control needed for programmable
    quantum simulation, preventing deterministic state preparation and site-resolved readout [s:005].
  span: s:005
- approach: Larger-scale Ising-like machines in superconducting and optical systems
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Larger-scale Ising-like machines in superconducting and optical systems lacked either
    coherence or quantum nonlinearity, which are essential for achieving full quantum speedup, leaving
    them unable to sustain the coherent many-body dynamics required for quantum simulation [s:005].
  span: s:005
operator_interface:
  requires:
  - A physical substrate supporting individually addressable two-level quantum systems with deterministic
    initialization and readout
  - A pairwise interaction mechanism whose strength exceeds the single-site drive amplitude within a tunable
    neighborhood radius (blockade condition V >> Omega)
  - Ability to adiabatically sweep a control parameter (detuning) through a phase boundary and then suddenly
    quench it
  produces:
  - A programmable many-body Hamiltonian on N sites with exponentially large Hilbert space (2^N) accessible
    via polynomial-size physical control
  - Coherent non-equilibrium dynamics (persistent oscillations) in a system far from any known integrable
    point
  - Deterministic preparation of symmetry-broken ordered states with fidelity scaling sub-exponentially
    in N
  conflicts_with:
  - When interaction strength V falls below drive amplitude Omega, blockade is lifted and the constrained
    subspace (and emergent order) collapses
  - When decoherence rate (e.g., spontaneous emission) exceeds the inverse of the many-body oscillation
    period, coherent dynamics are destroyed before observation
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: constrained_interaction_emergent_order
  abstract_form: 'A strong pairwise repulsive interaction between locally addressable binary elements
    enforces a hard-constraint subspace (at most one element excited per neighborhood), which, combined
    with a coherent drive, generates long-range ordered phases and non-trivial many-body dynamics in an
    exponentially large state space that cannot be reached by any unconstrained or weakly-coupled architecture.

    '
  before_state: 'N individually controllable binary elements, each independently preparable and measurable,
    but with no mechanism to generate coherent many-body correlations beyond nearest-neighbor crosstalk;
    system size is limited by the inability to simultaneously maintain individual control and strong coupling.

    '
  obstacle: 'The exponential growth of the Hilbert space (2^N) with system size makes both classical simulation
    and experimental preparation of correlated many-body states intractable; prior platforms could not
    simultaneously scale N while preserving individual addressability, strong coherent interactions, and
    state-specific readout.

    '
  transformation: '(1) Deterministically assemble N defect-free individually trapped elements. (2) Activate
    a distance-dependent pairwise interaction (V_ij = C/R_ij^6) via a shared auxiliary excitation channel,
    such that within a blockade radius R_b the interaction energy exceeds the drive strength (V >> Omega),
    projecting the dynamics into a constrained subspace where no two neighbors are simultaneously excited.
    (3) Adiabatically sweep a control parameter to transform a trivial product state into a symmetry-broken
    ordered state within the constrained subspace. (4) Quench the control parameter to resonant values,
    releasing coherent many-body dynamics confined to the constrained subspace.

    '
  invariant_exploited: 'The Rydberg blockade constraint (V_ij >> Omega within R_b) acts as a hard kinematic
    exclusion rule that reduces the local Hilbert space per pair from 4 to 3 states (spin-1 dimer), creating
    an effective Z_2 symmetry and a conserved local constraint that protects long-range crystalline order
    from rapid thermalization even in a non-integrable Hamiltonian.

    '
  cost_paid: 'Preparation fidelity decreases with system size (from ~77% at N=7 to ~0.9% at N=51 after
    detection-fidelity correction) due to spontaneous emission during the Rydberg pulse (average 1.1 scattered
    photons per microsecond for the full array); the exponentially large Hilbert space means the absolute
    probability of hitting a specific target state shrinks, though the constrained subspace and adiabatic
    pathway keep this sub-exponential.

    '
  preconditions:
  - N individually addressable two-level quantum systems must be deterministically preparable in a defect-free
    arrangement (zero loading entropy)
  - A pairwise interaction channel must exist whose strength at nearest-neighbor distance satisfies V_nn
    >> Omega (blockade condition)
  - The interaction must be switchable on timescales fast compared to the many-body dynamics being studied
  - Individual readout of each element must be available to verify state preparation and measure correlations
  failure_modes:
  - If defect-free assembly fails (stochastic loading), the spatial disorder in R_ij scrambles V_ij, destroying
    the uniform blockade condition and the emergent crystalline order
  - If spontaneous emission from the interaction channel exceeds the inverse oscillation period, coherence
    is lost before many-body dynamics complete a cycle
  - If the adiabatic sweep rate is too fast relative to the minimum energy gap at the phase transition,
    the system undergoes a non-adiabatic transition (Kibble-Zurek defect production) and fails to reach
    the target ordered state
  - At very large N, the exponentially shrinking target-state probability combined with finite detection
    fidelity may render the ordered state indistinguishable from noise
sources:
- id: ARXIV-1707.04344
  title: Probing many-body dynamics on a 51-atom quantum simulator
  url: https://doi.org/10.1038/nature24622
solves:
- P-probing-many-body-dynamics-on-a-51-atom-quantum-simulato
uses:
- rydberg-blockade-constrained-hilbert-space
- deterministic-defect-free-array-assembly
- adiabatic-crystalline-state-preparation
- quantum-quench-dynamics-probe
breaks_obstacle:
- exponential-parameter-scaling-quantum-classifier
- scalability-vs-individual-control-tradeoff
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3ab13d21289e
  domain_engineer:
    role: eng-04
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 57.03
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-10
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-10
    box: BoxC
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Prior quantum simulators with individually controlled qubits were limited to about 10–20 atoms, while larger ensembles of over 100 trapped ions lacked individual readout, and superconducting/optical Ising machines lacked either coherence or quantum nonlinearity essential for full quantum speedup [s:004][s:005].
- **What Changed:** The authors combined deterministically prepared, reconfigurable arrays of individually trapped cold atoms with strong, coherent interactions enabled by excitation to Rydberg states, realizing a programmable Ising-type quantum spin model with tunable interactions and system sizes up to 51 qubits [s:002][s:007].
- **What Moved:** Coherent many-body dynamics were demonstrated in a 51-atom system, with robust persistent oscillations of crystalline order after a rapid quantum quench, and the perfectly ordered crystalline state obtained with $P=0.11(2)\%$ ($P=0.9(2)\%$ corrected for detection fidelity) in the exponentially large $2^{51}$-dimensional Hilbert space [s:018][s:002].
- **One-Sentence Insight:** Rydberg blockade in defect-free tweezer arrays creates a programmable, coherent Ising spin model that preserves quantum coherence across 51 atoms and enables observation of non-trivial many-body dynamics far from equilibrium [s:002][s:030].
- **The Trick:** Deterministic atom-by-atom assembly of cold atoms in optical tweezers combined with Rydberg-mediated van der Waals interactions ($V_{ij}=C/R_{ij}^6$) provides both individual control and strong coherent coupling, enabling programmable quantum spin models at scale [s:007][s:009].
- **Counterfactual:** Without deterministic loading and defect-free arrays, the probabilistic trap loading entropy would prevent the clean preparation and readout of large coherent many-body states, making it impossible to observe the robust crystalline order and persistent oscillations demonstrated here [s:009][s:018].

## 1. What Was the Problem?
The challenge was to create fully controlled, coherent many-body quantum systems that could provide insights into strongly correlated quantum matter, enable studies of new states away from equilibrium, and form the basis for quantum information processors beyond the reach of classical machines [s:004]. Prior systems with individual control were limited to about 10–20 atomic ions or superconducting qubits, while larger ensembles of over 100 trapped ions lacked individual readout capability [s:005]. Larger-scale Ising-like machines in superconducting and optical systems lacked either coherence or quantum nonlinearity, which are essential for achieving full quantum speedup [s:005]. The specific problem was scaling up coherent quantum simulation while maintaining individual qubit control, strong interactions, and the ability to prepare and measure complex many-body states [s:004][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was the trade-off between system size, individual control, and coherence. Systems with about 10–20 individually controlled atomic ions could create entangled states and explore Ising spin models, but scaling beyond this was difficult [s:005]. Similarly sized systems of programmable superconducting qubits had been implemented, but these also faced scaling challenges [s:005]. Quantum simulations in larger ensembles of more than 100 trapped ions proceeded without individual readout, losing the ability to verify and control specific quantum states [s:005]. Optical lattice simulators explored strongly interacting quantum dynamics and addressed computationally difficult problems, but lacked the individual atom control needed for programmable quantum simulation [s:005]. Larger-scale Ising-like machines in superconducting and optical systems lacked either coherence or quantum nonlinearity, which are essential for achieving full quantum speedup [s:005]. The missing ingredient was a platform combining deterministic preparation of many individually controlled atoms with strong, coherent interactions [s:004][s:007].

## 3. What Solution Worked
The solution combined two key technologies: atom-by-atom assembly of cold neutral $^{87}$Rb atoms in optical tweezers, and strong coherent interactions enabled by excitation to Rydberg states [s:007][s:009]. Individual $^{87}$Rb atoms were trapped using optical tweezers and arranged into defect-free arrays through a measurement and feedback procedure that eliminated the entropy associated with probabilistic trap loading, resulting in rapid production of defect-free arrays with more than 50 laser-cooled atoms [s:003][s:009]. Coherent interactions $V_{ij}$ between atoms were enabled by exciting them to Rydberg states via a two-photon process coupling the ground state $|g\rangle=|5S_{1/2},F=2,m_F=-2\rangle$ to the Rydberg state $|r\rangle=|70S_{1/2},J=1/2,m_J=-1/2\rangle$ via an intermediate state $|e\rangle=|6P_{3/2},F=3,m_F=-3\rangle$ [s:003]. The van der Waals interactions $V_{ij}=C/R_{ij}^6$ between Rydberg atom pairs provided repulsive interactions that created the Rydberg blockade effect, preventing simultaneous excitation of nearby atoms [s:007][s:010]. This combination realized a programmable Ising-type quantum spin model with tunable interactions and system sizes up to 51 qubits [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Deterministic atom loading:** Atoms were loaded from a magneto-optical trap into a tweezer array created by an acousto-optic deflector, then a measurement and feedback procedure eliminated loading entropy to produce defect-free arrays with more than 50 atoms [s:009][s:036].
2. **State preparation:** All atoms were optically pumped into the well-defined ground state $|g\rangle=|5S_{1/2},F=2,m_F=-2\rangle$ [s:014][s:036].
3. **Rydberg excitation with blockade:** Two-photon laser excitation coupled atoms to the Rydberg state $|70S_{1/2}\rangle$, with van der Waals interactions $V_{ij}=C/R_{ij}^6$ creating the Rydberg blockade radius $R_b$ where $V_{ij}=\Omega$ ($R_b=9\,\mu$m for $\Omega=2\pi\times 2$ MHz) [s:003][s:010].
4. **Adiabatic state preparation:** The detuning $\Delta(t)$ was swept dynamically from negative to positive values to adiabatically transform the ground state from a product state of all atoms in $|g\rangle$ to crystalline states with different spatial symmetries [s:013][s:014].
5. **Quantum quench dynamics:** After adiabatic preparation deep in the $Z_2$ ordered phase, the detuning was suddenly changed to single-atom resonance $\Delta=0$, revealing robust oscillations of many-body states between the initial crystal and a complementary crystal [s:026].
6. **Detection:** Traps were turned back on to recapture ground-state atoms via atomic fluorescence imaging, while anti-trapped Rydberg atoms were ejected [s:009][s:036].

## 5. Concrete Walkthrough / Core Equation
The core Hamiltonian governing the dynamics is $H = \frac{\Omega}{2}\sum_i \sigma^i_x - \Delta\sum_i n_i + \sum_{i<j} V_{ij} n_i n_j$, where $\Omega$ is the Rabi frequency, $\Delta$ is the detuning, $n_i=|r_i\rangle\langle r_i|$, and $V_{ij}$ are van der Waals interactions [s:008]. In the Rydberg blockade regime where $V_{ij} \gg \Omega$, nearby atoms cannot both be excited simultaneously, creating an effective constraint. For a pair of atoms at distance $a=5.74\,\mu$m with nearest-neighbour interaction $V_{i,i+1}=2\pi\times 24$ MHz and $\Omega=2\pi\times 2$ MHz, the blockade is strong ($V \gg \Omega$), leading to $Z_2$ order where every other atom is excited [s:014]. The toy model of non-interacting dimers explains the quench dynamics: owing to the blockade constraint, each dimer forms an effective spin-1 system with three states ($|rg\rangle$, $|gg\rangle$, $|gr\rangle$), in which the resonant drive rotates the three states over the period $\sqrt{2}(2\pi/\Omega)$, close to the observed oscillation period [s:029].

```python
# [d:toy_check]
import numpy as np

# Rydberg blockade: |rr> is energetically forbidden, detuning Delta >> V
H = np.array([[0.0, 1.0], [1.0, 0.0]])  # 2x2 in {|g>, |r>}

# Drive for exactly one full Rabi period: T = 2*pi / Omega
Omega = 1.0
T = 2.0 * np.pi / Omega

# Time-evolution operator U(T) = exp(-i H T) via eigendecomposition
eigvals, eigvecs = np.linalg.eigh(H)
U = eigvecs @ np.diag(np.exp(-1j * eigvals * T)) @ eigvecs.conj().T

# Start in |g> = (1, 0), evolve one full period
psi0 = np.array([1.0, 0.0])
psi_T = U @ psi0

# After full period the state must return to |g> (global phase is physical identity)
assert np.allclose(psi_T, psi0, atol=1e-12), "State should return to |g> after full period"
```

## 6. Verification & Where It Breaks
The quantum simulator was verified through multiple checks: (1) Exact numerical simulations of the 7-atom system without free parameters showed excellent agreement with observed data when finite detection fidelity was accounted for, with the perfect antiferromagnetic state reached with $P=77(6)\%$ probability after correction [s:016]. (2) The preparation fidelity decreased with system size but remained remarkably large even at 51 atoms, where the perfectly ordered crystalline state was obtained with $P=0.9(2)\%$ corrected for detection fidelity in the $2^{51}$-dimensional Hilbert space [s:018]. (3) Domain-wall density measurements during the phase transition showed excellent agreement with fully coherent simulations based on 51-atom matrix product states, though these simulations underestimated the variance at the phase transition [s:022]. (4) The observed $Z_2$ ordered state could not be characterized by a simple thermal ensemble: the measured correlation length $\xi=3.03(6)$ sites was significantly shorter than the thermal prediction $\xi_{\rm th}=4.48(3)$, suggesting the system does not thermalize within the preparation timescale [s:027]. The persistent oscillations after quantum quench challenge conventional theoretical concepts, as the Hamiltonian is far from any known integrable system and features neither strong disorder nor explicitly conserved quantities, yet oscillations persist well beyond the natural timescale of local relaxation [s:028][s:030]. The system breaks down when spontaneous emission during the laser pulse limits preparation fidelity (an average of 1.1 photons scattered per $\mu$s for the entire array) [s:023], and the preparation fidelity decreases with increasing system size [s:018].
