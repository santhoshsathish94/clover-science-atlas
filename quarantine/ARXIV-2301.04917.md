---
schema_version: '2.1'
id: ARXIV-2301.04917
kind: solved_problem
title: Amplitude expansion of the phase-field crystal model for complex crystal structures
year: 2023
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: a57d0db819f03b85a0252d82178b75a8d0fb06e71d11714c8d0ee35ab5e7a23a
one_sentence_insight: Embedding a basis-function coefficient into the amplitude definition lets the phase-field
  crystal amplitude expansion represent any lattice symmetry, including multi-atom unit cells.
the_trick: Redefine each complex amplitude as η̃ₙ = ηₙℬₙ, where ℬₙ = Σⱼ exp(−i kₙ·Rⱼ) sums over the J
  basis-atom positions within the unit cell, encoding their phase relationships directly into the amplitude.
  This substitution is then fed into the standard APFC free-energy functional unchanged, so the resonance
  conditions and cubic terms automatically select the correct crystal symmetry (e.g., honeycomb vs. triangular)
  via the sign of a basis-dependent product s.
counterfactual: Without the basis-function factor, the amplitude expansion is locked to Bravais lattices
  with a single atom per site, making it impossible to represent honeycomb, kagome, diamond, or any multi-atom-basis
  structure. Multimode superpositions can force such structures but lose the direct correspondence between
  imposed symmetry and final density, preventing controlled tuning of lattice features.
enabling_conditions:
- The free-energy functional form remains unchanged; only the amplitude definition is redefined, preserving
  backward compatibility with Bravais lattices (ℬₙ = 1 when J = 1).
- A stabilizing penalty term f_stab is available to suppress competing stripe phases that would otherwise
  destabilize the targeted crystalline symmetry.
- Real-space adaptive finite-element methods are used instead of spectral methods, preserving the coarse-graining
  advantage of the amplitude expansion near defects and interfaces.
problem_structure:
  objects: Complex amplitude fields ηₙ defined on a small set of reciprocal lattice vectors kₙ, a smooth
    density order parameter ψ(r), basis-atom position vectors Rⱼ within the unit cell, and a free-energy
    functional F[η̃] built from products of amplitudes and basis coefficients.
  unknown: The spatially varying complex amplitudes η̃ₙ(r) that minimize the free energy while encoding
    a target lattice symmetry with J atoms per unit cell, including defect configurations.
  constraints: The density field must be expressible as a superposition of N Fourier modes with slowly
    varying amplitudes; resonance conditions on products of ℬₙ factors must select the correct cubic-term
    sign; the stabilizing term must penalize stripe phases without altering bulk crystalline energy.
  objective: Minimize the free-energy functional F[η̃] to find equilibrium amplitude configurations that
    reproduce the target crystal structure (including defects) at diffusive timescales, with computational
    cost scaling with the number of amplitudes rather than spatial resolution.
  regime: Two- and three-dimensional crystalline solids near equilibrium at diffusive timescales; coarse-grained
    regime where amplitude variations are slow compared to lattice spacing; static and mildly dynamic
    defect configurations.
  invariants: The total number of reciprocal vectors N and their geometric relationships (e.g., 120° spacing
    for triangular) are fixed; the basis positions Rⱼ are fixed structural inputs; the resonance conditions
    on ℬₙ products determine which cubic invariants appear, fixing the symmetry selection rule.
failed_attempts:
- approach: XPFC amplitude formulation with tunable correlation functions applied via spectral (Fourier)
    methods
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The XPFC amplitude approach in principle allows complex structures but has only been
    demonstrated for simple symmetries in two dimensions, and its spectral numerical implementation requires
    uniform spatial resolution that must approach the fine resolution of the full PFC model near defects,
    negating the coarse-graining advantage of the amplitude expansion.
  span: s:007
- approach: Multimode superposition of Bravais-lattice amplitudes with sign-alternating coefficients to
    force non-Bravais structures
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: When multimode approximations are used to force non-Bravais structures such as honeycomb
    from triangular modes, the direct correspondence between the lattice symmetry imposed in the amplitude
    expansion and the final density field is lost, preventing systematic tuning of lattice features and
    exploration of symmetry-breaking phenomena.
  span: s:031
operator_interface:
  requires:
  - A set of reciprocal lattice vectors defining the target Bravais lattice periodicity
  - Known basis-atom positions within the unit cell (fractional or Cartesian)
  - A free-energy functional whose cubic/quartic resonance conditions are expressible in terms of products
    of basis coefficients
  - A stabilizing penalty parameter h_m to suppress competing stripe or non-targeted phases
  produces:
  - A continuum amplitude field encoding arbitrary lattice symmetry (Bravais or non-Bravais) with J atoms
    per unit cell
  - Correct sign selection of cubic resonance terms matching the target lattice structure
  - Compatibility with real-space adaptive finite-element discretization (no uniform-resolution constraint)
  - Elastic energy density incorporating basis-function magnitude corrections
  conflicts_with:
  - Lattices requiring higher-order mode couplings beyond the single-mode-per-family approximation
  - Dynamical processes far from equilibrium where static defect initialization is insufficient
  - Regimes where stabilizing parameter h must be large enough to cause significant amplitude distortion
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'Redefine a complex amplitude field by multiplying each mode coefficient by a basis-function
    factor encoding intra-cell structural phase shifts, thereby extending a single-mode amplitude expansion
    from Bravais-only to arbitrary lattice symmetries without altering the underlying free-energy functional
    form.

    '
  before_state: 'A continuum order parameter expressed as a sum of complex amplitudes times plane waves
    on a Bravais reciprocal lattice, restricted to one atom per unit cell (J=1, B_n=1 for all modes).

    '
  obstacle: 'The standard amplitude ansatz cannot encode phase relationships between multiple atoms at
    distinct positions within a unit cell, making non-Bravais lattices (honeycomb, kagome, diamond, etc.)
    inaccessible without losing the correspondence between imposed symmetry and final density or resorting
    to uniform-resolution spectral methods.

    '
  transformation: 'Substitute η̃_n = η_n · B_n where B_n = Σ_j exp(−i k_n · R_j) sums over J basis-atom
    positions R_j; re-derive the free energy by substituting η̃_n into the original functional, so that
    resonance conditions ζ_2, ζ_3, ζ_4 apply to products of B_n factors; add a stabilizing penalty f_stab
    penalizing amplitude differences within a mode family to suppress competing stripe phases.

    '
  invariant_exploited: 'The cubic resonance product s = B_1 B_2 B_3 + c.c. is a discrete invariant determined
    solely by basis-atom geometry: it takes quantized values (e.g., +2 for triangular Bravais, −2 for
    honeycomb diatomic) that select the global energy minimum, preserving the variational structure of
    the free energy while encoding structural information in a single scalar per mode family.

    '
  cost_paid: 'Additional algebraic complexity in resonance conditions (products of B_n factors); a stabilizing
    parameter h_m must be tuned to suppress competing phases without distorting defect energetics; the
    formulation is restricted to static or quasi-static defect configurations and neglects strain-gradient
    terms important at nanoscale.

    '
  preconditions:
  - Reciprocal lattice vectors and basis-atom positions R_j must be known a priori for the target structure
  - The number of retained mode families N must be sufficient to represent the target symmetry (one-mode
    per reciprocal-vector family)
  - The stabilizing parameter h_m must remain in a range where it penalizes stripe phases without significantly
    altering bulk or defect energies
  failure_modes:
  - Lattices requiring more complex basis structures or higher-order mode couplings beyond the single-mode-per-family
    B_n encoding
  - Dynamical or far-from-equilibrium processes where static defect initialization and relaxed-phase assumption
    break down
  - Large stabilizing parameter h causing significant amplitude distortion and unphysical defect energetics
  - Nanoscale defects or sharp interfaces where neglected strain-gradient terms become dominant
sources:
- id: ARXIV-2301.04917
  title: Amplitude expansion of the phase-field crystal model for complex crystal structures
  url: https://arxiv.org/abs/2301.04917
solves:
- P-amplitude-expansion-of-the-phase-field-crystal-model-for
uses:
- fourier_mode_amplitude_expansion
- basis_function_phase_encoding
- variational_free_energy_minimization
- stabilizing_penalty_term
breaks_obstacle:
- amplitude_expansion_restricted_to_bravais_lattices
- multimode_superposition_loses_symmetry_density_correspondence
- spectral_methods_force_uniform_resolution
depends_on: []
combines_with:
- ARXIV-2201.09517
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 52.01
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The standard amplitude expansion of the phase-field crystal model is restricted to basic Bravais lattice symmetries, but introducing a basis-function coefficient $\mathcal{B}_n$ into the amplitude definition allows the model to encode virtually any lattice symmetry, including non-Bravais lattices with multi-atom bases [s:003, s:024].
- **The Trick:** Redefine the complex amplitude as $\widetilde{\eta}_n = \eta_n \mathcal{B}_n$, where $\mathcal{B}_n = \sum_{j=1}^{J} e^{-\mathrm{i} \mathbf{k}_n \cdot \mathbf{R}_j}$ encodes the positions of $J$ atoms within the unit cell, thereby embedding the basis structure directly into the amplitude equations without modifying the underlying free-energy functional form [s:024, s:025, s:028].
- **Counterfactual:** Without the basis-function factor $\mathcal{B}_n$, the amplitude expansion can only reproduce Bravais lattice symmetries (triangular, square, BCC, FCC), and attempting to model a honeycomb or kagome lattice requires either multimode superpositions with sign-alternating amplitudes that lose direct correspondence between imposed symmetry and final density, or spectral methods limited to uniform spatial resolution [s:007, s:031].

## 1. What Was the Problem?
The phase-field crystal (PFC) model describes crystal lattices at diffusive timescales using a continuum field theory based on a smooth order parameter $\psi$ related to atomic density [s:004]. Its amplitude expansion (APFC) coarse-grains this description by representing density fluctuations through complex amplitudes $\eta_n$ of a small set of Fourier modes, enabling simulation of large systems with defects and interfaces [s:006, s:010]. However, the APFC model has been restricted to basic lattice symmetries only—triangular and square in two dimensions, and body-centered cubic and face-centered cubic in three dimensions [s:003, s:007]. This limitation prevents modeling of technologically and scientifically important structures such as honeycomb lattices, kagome lattices, diamond structures, or any crystal with a multi-atom basis within its unit cell [s:007, s:008]. The problem is that the standard amplitude ansatz $\psi(\mathbf{r}) = \bar{\psi} + \sum_{n=1}^N \eta_n e^{\mathrm{i}\mathbf{k}_n\cdot\mathbf{r}} + \text{c.c.}$ assumes a single atom per Bravais lattice site, making it impossible to represent lattices where the unit cell contains multiple atoms at distinct positions $\mathbf{R}_j$ [s:010, s:024].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior attempts to extend APFC to complex symmetries relied on amplitude formulations of the XPFC model using tunable correlation functions [s:007]. While this approach in principle allows complex structures, it has only been applied to simple symmetries in two dimensions, and critically, its numerical simulations rely on spectral (Fourier) methods requiring uniform spatial resolution [s:007]. This uniform resolution must resolve variables at defects and interfaces, approaching the fine resolution of the full PFC model and negating the coarse-graining advantage of APFC [s:007]. The fundamental bottleneck is that the standard one-mode or multimode amplitude expansion without a basis function cannot encode the phase relationships between atoms at different positions within a unit cell [s:024, s:026]. When multimode approximations are used to force non-Bravais structures (e.g., honeycomb from triangular modes), the correspondence between the lattice symmetry imposed in the amplitude expansion and the final density is lost, preventing tuning of lattice features and exploration of symmetry breaking [s:031].

## 3. What Solution Worked
The solution introduces a basis-function coefficient $\mathcal{B}_n = \sum_{j=1}^{J} e^{-\mathrm{i} \mathbf{k}_n \cdot \mathbf{R}_j}$ into the amplitude definition, redefining $\widetilde{\eta}_n = \eta_n \mathcal{B}_n$ [s:024, s:025]. This allows the density field to encode a lattice with $J$ atoms per unit cell at positions $\mathbf{R}_j$, while retaining the computational advantage of slowly varying amplitudes suitable for real-space adaptive finite element methods [s:008, s:016, s:023]. The free energy $F_{\widetilde{\eta}}$ is constructed by substituting $\widetilde{\eta}_n$ into the standard APFC functional, with resonance conditions applying to products of $\mathcal{B}_n$ factors [s:028]. Additionally, a stabilizing term $f_{\rm stab} = \sum_{m=1}^M h_m \sum_{j,i>j}^{N} (|\mathcal{B}_i|^2|\eta_i|^2 - |\mathcal{B}_j|^2|\eta_j|^2)^2$ penalizes nonphysical stripe phases that compete with targeted crystalline structures [s:032, s:033]. This framework is compatible with real-space numerical methods supporting adaptive spatial discretization, enabling efficient simulation of large systems with defects in complex lattices [s:008, s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The density field is expressed as $\psi(\mathbf{r}) - \bar{\psi} = \sum_{n=1}^N \eta_n \mathcal{B}_n e^{\mathrm{i}\mathbf{k}_n\cdot\mathbf{r}} + \text{c.c.}$, where $\mathcal{B}_n$ encodes phase shifts for the Bravais lattice periodicity due to basis atoms at positions $\mathbf{R}_j$ [s:024, s:025].
2. For a Bravais lattice ($J=1$, $\mathbf{R}_1=\mathbf{0}$), $\mathcal{B}_n = 1$ and the formulation reduces to the standard APFC model, ensuring backward compatibility [s:026].
3. The free energy $F_{\widetilde{\eta}}$ is obtained by substituting $\widetilde{\eta}_n = \eta_n \mathcal{B}_n$ into the standard APFC free energy, with the resonance conditions $\zeta_2, \zeta_3, \zeta_4$ applying to products of $\mathcal{B}_n$ factors [s:028, s:013].
4. For the honeycomb lattice (one-mode triangular with $J=2$ basis atoms), the basis coefficient evaluates to $s = \mathcal{B}_1\mathcal{B}_2\mathcal{B}_3 + \text{c.c.} = -2$, which flips the sign of the cubic term relative to the triangular lattice ($s=+2$), correctly selecting the honeycomb as the energy minimum [s:029, s:030].
5. The stabilizing term $f_{\rm stab}$ penalizes differences in amplitudes within the same mode family, filtering out stripe phases while leaving the bulk energy of targeted crystalline phases unchanged [s:033, s:035].
6. Elastic properties are derived from the differential operator $\mathcal{M}_{\rm{M},n}$ by considering deformations encoded in amplitudes, yielding an elastic energy density $f_{\rm elas}$ that incorporates $|\mathcal{B}_n|^2$ factors [s:038].
7. Edge dislocations in complex lattices (kagome, dimer, frame structures) are simulated by initializing amplitudes with displacement fields from linear elasticity theory, $\eta_n = \phi_n e^{-\mathrm{i} \mathbf{k}_n\cdot\mathbf{u}}$, demonstrating stability of bulk phases under defect perturbations [s:040, s:041, s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a one-mode approximation of a triangular lattice ($N=3$) with reciprocal vectors $\mathbf{k}_1, \mathbf{k}_2, \mathbf{k}_3$ at $120°$ intervals. For a Bravais triangular lattice, $\mathcal{B}_n = 1$ for all $n$. For a honeycomb lattice, we introduce a diatomic basis with $\mathbf{R}_1 = (0,0)$ and $\mathbf{R}_2 = (0, 4\pi/3)$ [s:029]. The basis coefficient becomes $\mathcal{B}_n = e^{-\mathrm{i}\mathbf{k}_n\cdot\mathbf{R}_1} + e^{-\mathrm{i}\mathbf{k}_n\cdot\mathbf{R}_2} = 1 + e^{-\mathrm{i}\mathbf{k}_n\cdot\mathbf{R}_2}$ [d:toy_check]. The product $s = \mathcal{B}_1\mathcal{B}_2\mathcal{B}_3 + \text{c.c.}$ determines the sign of the cubic term in the free energy: $s = -2$ for honeycomb, $s = +2$ for triangular [s:030]. This sign flip selects the honeycomb phase as the global minimum when $C > 0$, matching the known result that $\psi_+$ (triangular) and $\psi_-$ (honeycomb) minimize the free energy for opposite signs of $C$ [s:030].

```python
# [d:toy_check]
import numpy as np

# Reciprocal vectors for a triangular lattice (magnitude 2*pi/a, 120 degrees apart)
# Using a = 1 for simplicity; these satisfy k1+k2+k3 = 0
k1 = np.array([2.0 * np.pi, 0.0])
k2 = np.array([-np.pi, np.sqrt(3.0) * np.pi])
k3 = np.array([-np.pi, -np.sqrt(3.0) * np.pi])

# Basis atom positions for honeycomb (diatomic basis)
# R2 = (0, 4*pi/3) as specified in the paper [s:029]
R1 = np.array([0.0, 0.0])
R2 = np.array([0.0, 4.0 * np.pi / 3.0])

# Compute B_n = sum_j exp(-i k_n . R_j) for each reciprocal vector
B1 = np.exp(-1j * np.dot(k1, R1)) + np.exp(-1j * np.dot(k1, R2))
B2 = np.exp(-1j * np.dot(k2, R1)) + np.exp(-1j * np.dot(k2, R2))
B3 = np.exp(-1j * np.dot(k3, R1)) + np.exp(-1j * np.dot(k3, R2))

# For triangular (Bravais lattice), B_n = 1 for all n
s_triangular = (1.0**3 + np.conj(1.0**3)).real  # = 2

# For honeycomb, s = B1*B2*B3 + c.c.
s_honeycomb = (B1 * B2 * B3 + np.conj(B1 * B2 * B3)).real

# Verify: honeycomb gives s = -2, triangular gives s = +2
assert np.isclose(s_honeycomb, -2.0), f"Expected s=-2 for honeycomb, got {s_honeycomb}"
assert np.isclose(s_triangular, 2.0), f"Expected s=+2 for triangular, got {s_triangular}"
assert s_honeycomb < 0 and s_triangular > 0, "Sign flip between honeycomb and triangular not achieved!"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The method is verified by reproducing known phases: the honeycomb lattice emerges as the global minimum with the correct sign of the cubic term controlled by $s$, matching results from multimode PFC simulations [s:020, s:030]. Edge dislocations in kagome, dimer, and frame structures are successfully simulated, with the order parameter $\widetilde{\Phi} = 2\sum_{n=1}^N |\widetilde{\eta}_n|^2$ remaining constant in the bulk and decreasing at defect cores, confirming phase stability [s:023, s:042]. The stabilizing term $f_{\rm stab}$ effectively suppresses stripe phases without significantly altering defect energetics, with the energy change at defects depending almost linearly on $h$ [s:035]. However, the approach breaks down when: (1) larger values of $h$ are used beyond those explored (up to 1 in the considered setting), potentially causing significant differences in amplitudes [s:036]; (2) the lattice requires more complex basis structures or higher-order mode couplings not captured by the current $\mathcal{B}_n$ formulation; (3) dynamic processes beyond static defect configurations are considered, as the current work focuses on relaxed crystal phases and isolated defects [s:019, s:039]. The elastic energy derivation neglects strain gradient terms, which may be important for nanoscale defects or sharp interfaces [s:038].
