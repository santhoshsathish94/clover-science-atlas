---
schema_version: '2.1'
id: W1550186202
kind: solved_problem
title: Phonons and related crystal properties from density-functional perturbation theory
year: 2001
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e3a82b669fc92e6a13ef7405a5d084ace4ad472a6f794861a442594e45c78124
one_sentence_insight: Density-functional perturbation theory computes phonon frequencies and related crystal
  properties by solving first-order perturbed Kohn-Sham equations self-consistently, eliminating the need
  for large supercells.
the_trick: Because perturbations of different wave-vectors are decoupled within DFPT, phonon frequencies
  at arbitrary wave-vector q can be obtained with a workload essentially independent of the phonon wavelength,
  using only the primitive unit cell. The second-order energy derivative problem is reformulated as a
  set of self-consistent linear equations (the Sternheimer equation) for first-order perturbed wavefunctions,
  avoiding explicit summation over all unoccupied states.
counterfactual: Without DFPT, computing phonon dispersion across the full Brillouin zone would require
  supercell frozen-phonon methods or molecular-dynamics spectral analysis, both of which scale prohibitively
  with system size and wavelength. The cost would grow with the number of atoms in the supercell rather
  than the primitive cell.
enabling_conditions:
- Plane-wave pseudopotential basis eliminates Pulay terms, making Hellmann-Feynman force expressions exact
  without correction.
- Decoupling of different wave-vector perturbations allows independent calculations at each q-point within
  the primitive cell.
- Sternheimer equation provides first-order wavefunction corrections without explicit summation over unoccupied
  states.
- Smearing and regularization operator Q handle singular energy denominators at the Fermi surface for
  metals.
- Electric displacement field and compensating Fermi-energy shift resolve macroscopic electric field treatment
  in periodic boundary conditions.
problem_structure:
  objects: Crystal lattice with atoms at periodic sites, Kohn-Sham eigenstates and eigenvalues, interatomic
    force constants (IFC) matrix C_αβ_st, dynamical matrix D in reciprocal space, perturbed wavefunction
    corrections Δψ_n, density response Δn(r), and the self-consistent perturbed Hamiltonian ΔV_SCF.
  unknown: Phonon frequencies ω(q) at arbitrary wave-vector q, equivalently the eigenvalues of the mass-scaled
    dynamical matrix, plus derived quantities including Born effective charges, dielectric constants,
    elastic constants, and electron-phonon coupling.
  constraints: Acoustic sum rule forces three phonon branches to vanish at q=0. Crystal symmetry reduces
    the number of independent IFC elements. Periodic boundary conditions require special treatment of
    macroscopic electric fields via the position-operator ill-definedness. Self-consistency of the perturbed
    potential must be enforced iteratively.
  objective: Compute the second derivatives of the Born-Oppenheimer total energy with respect to atomic
    displacements (and strains) to obtain phonon dispersions and all related crystal properties from first
    principles within DFT.
  regime: Crystalline solids at zero temperature within density-functional theory, spanning metals, polar
    insulators, and non-polar semiconductors, with plane-wave basis sets and pseudopotentials, across
    the full Brillouin zone.
  invariants: Total crystal symmetry (space group operations) constrains the dynamical matrix structure.
    The acoustic sum rule guarantees translational invariance. Charge neutrality is enforced in macroscopic
    field calculations. The 2n+1 theorem links wavefunction order to energy expansion order.
failed_attempts:
- approach: Frozen-phonon (finite-displacement) method
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Requires constructing large supercells to capture long-wavelength phonons, making the
    computational cost scale with the number of atoms in the supercell rather than the primitive cell,
    which becomes prohibitively expensive for accurate dispersion curves.
  span: s:007
- approach: Molecular-dynamics spectral analysis
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Suffers similar scaling issues to frozen-phonon methods, requiring large supercells and
    long simulation times to resolve phonon frequencies from velocity autocorrelation functions.
  span: s:007
- approach: Standard DFT perturbation theory applied to metals
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: A change in orbital occupation number can occur discontinuously at the Fermi energy upon
    applying an infinitesimal perturbation, creating singular energy denominators that render the standard
    perturbation expansion ill-defined for metallic systems.
  span: s:007
- approach: Periodic-boundary treatment of macroscopic electric fields in polar materials
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The long-wavelength response to macroscopic electric fields is ill-defined in periodic
    boundary conditions because the position operator r is ill-defined in a periodic system, making the
    long-range Coulomb contribution to polar phonons inaccessible by naive perturbation theory.
  span: s:008
- approach: Coupled Hartree-Fock analytic second derivatives extended to DFT
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Second-order energy derivatives were known in quantum chemistry via analytic coupled
    Hartree-Fock methods, but extending these to the DFT self-consistent framework with plane-wave pseudopotentials
    required entirely new formalism for the exchange-correlation response and self-consistent screening.
  span: s:006
operator_interface:
  requires:
  - A well-defined ground-state variational energy functional whose second functional derivative defines
    the target curvature
  - A basis set free of Pulay-type basis-function-derivative errors (e.g., plane waves)
  - Perturbations decomposable into independent wave-vector sectors within a periodic or translational-invariant
    setting
  produces:
  - Second-order energy curvature (Hessian) at arbitrary wave-vector q from primitive-cell-only computation
  - First-order wavefunction corrections without explicit summation over unoccupied states
  - Self-consistent linear response to external perturbations of any multipole order
  conflicts_with:
  - Systems where the ground state is degenerate and the regularization operator Q cannot lift degeneracy
    without biasing the response
  - Non-periodic or finite systems where wave-vector decomposition of perturbations is not available
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'The full Brillouin zone is partitioned into a coarse q-point grid; each
    q-sector is solved independently in the primitive unit cell, then Fourier-interpolated to arbitrary
    q, decoupling computational cost from system size and wavelength.

    '
  abstract_form: 'Replace a global second-order variational derivative computation (requiring large-system
    finite differences) by a set of decoupled first-order self-consistent linear-response equations, each
    solvable in the minimal repeating unit, then reconstruct the full curvature tensor via reciprocal-space
    Fourier synthesis.

    '
  before_state: 'A many-body ground-state energy functional E_0({R_I}) parameterized by external coordinates,
    with no efficient method to compute its Hessian ∂²E/∂R_I∂R_J beyond brute-force finite displacements
    in large supercells.

    '
  obstacle: 'Direct evaluation of second-order energy derivatives requires either (a) large supercells
    whose cost scales with system size and target wavelength, or (b) explicit summation over all unoccupied
    states, which diverges or converges slowly in extended systems; additionally, singular energy denominators
    at degenerate manifolds (e.g., metallic Fermi surfaces) render naive perturbation theory ill-defined.

    '
  transformation: '(1) Introduce an infinitesimal perturbation ΔV(r) decomposable by wave-vector q. (2)
    For each q, solve the self-consistent Sternheimer linear system for first-order wavefunction corrections
    Δψ_n(q) without summing over conduction bands. (3) Apply a regularization operator Q with tunable
    eigenvalues to nonsingularize the linear system at degenerate points. (4) Iterate density-potential
    self-consistency until convergence. (5) Extract second-order energy derivatives from converged first-order
    quantities. (6) Fourier-transform reciprocal-space force constants to real space and back to any desired
    q.

    '
  invariant_exploited: 'Wave-vector orthogonality: perturbations at distinct q-points are decoupled by
    translational symmetry, so each q-sector is an independent linear problem in the primitive cell. Additionally,
    the 2n+1 theorem guarantees that knowing wavefunction corrections to order n yields the energy to
    order 2n+1, avoiding explicit higher-order wavefunction computation.

    '
  cost_paid: 'One self-consistent linear solve per q-point on the coarse grid (cost proportional to primitive-cell
    size, independent of wavelength); dense k-point meshes required for metallic systems to regularize
    Fermi-surface singularities; Fourier interpolation introduces smoothness assumptions on the force-constant
    decay in real space.

    '
  preconditions:
  - The unperturbed ground state is obtainable from a variational energy functional with a complete or
    systematically convergable basis set
  - The system possesses discrete translational symmetry enabling wave-vector decomposition of perturbations
  - A regularization scheme exists to handle degeneracies at the relevant manifold (e.g., smearing for
    metallic Fermi surfaces)
  - The basis set is free of Pulay forces (basis functions independent of nuclear coordinates)
  failure_modes:
  - In metals with vanishing density of states at the Fermi level, the regularization operator Q may fail
    to produce a well-conditioned linear system without unphysically large smearing
  - For long-range Coulomb interactions in polar systems, the q→0 limit of the dynamical matrix is non-analytic
    and requires separate treatment via macroscopic electric field boundary conditions
  - When electronic and ionic contributions to a response property nearly cancel (e.g., piezoelectric
    constants), numerical noise from incomplete k-point convergence or finite cutoff dominates the signal
  - Nonlinear (higher-order) responses beyond the 2n+1 theorem's reach require explicit higher-order wavefunction
    corrections not captured by the first-order Sternheimer equation alone
sources:
- id: W1550186202
  title: Phonons and related crystal properties from density-functional perturbation theory
  url: https://doi.org/10.1103/revmodphys.73.515
solves:
- P-phonons-and-related-crystal-properties-from-density-func
uses:
- self-consistent-linear-response-derivation
- reciprocal-space-decoupling-of-perturbations
breaks_obstacle:
- supercell-scaling-for-long-wavelength-response
- singular-denominators-at-degenerate-manifold
- ill-defined-position-operator-in-periodic-boundary
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 95e61c4a0fa6
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 59.91
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-18
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Density-functional perturbation theory (DFPT) computes phonon frequencies and all related crystal properties by solving first-order perturbed Kohn-Sham equations self-consistently, eliminating the need for large supercells or finite-displacement frozen-phonon calculations [s:001][s:007].
- **The Trick:** Because perturbations of different wave-vectors are decoupled within DFPT, phonon frequencies at arbitrary wave-vector **q** can be obtained with a workload essentially independent of the phonon wavelength, using only the primitive unit cell [s:007].
- **Counterfactual:** Without DFPT, computing phonon dispersion across the full Brillouin zone would require either supercell frozen-phonon methods or molecular-dynamics spectral analysis, both of which scale prohibitively with system size and wavelength [s:007].

## 1. What Was the Problem?
Lattice-dynamical calculations—phonon frequencies, infrared and Raman spectra, specific heats, thermal expansion, electron-phonon coupling—are foundational to understanding solids, yet computing them from first principles within density-functional theory (DFT) was computationally expensive [s:002]. The vibrational frequencies ω are determined by eigenvalues of the Hessian of the Born-Oppenheimer energy surface, scaled by nuclear masses, meaning one must compute second derivatives of the total energy with respect to atomic displacements [s:003]. For crystalline solids, this requires evaluating interatomic force constants (IFCs) across many atomic pairs and unit cells, a task whose cost grows rapidly with supercell size and system complexity [s:013]. The challenge was especially acute for metals, polar insulators requiring macroscopic electric field treatment, and systems where fine Brillouin-zone sampling was needed for dielectric properties [s:007][s:008][s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard alternative to DFPT—frozen-phonon or finite-displacement methods—requires constructing large supercells to capture long-wavelength phonons, making the computational cost scale with the number of atoms in the supercell rather than the primitive cell [s:007]. Molecular-dynamics spectral analysis methods suffer similar scaling issues. Additionally, treating metals within standard DFT perturbation theory is problematic because a change in orbital occupation number can occur at the Fermi energy upon applying an infinitesimal perturbation, requiring special modifications [s:007]. For polar materials, the long-wavelength response to macroscopic electric fields is ill-defined in periodic boundary conditions because the position operator **r** is ill-defined in a periodic system [s:008]. Second-order energy derivatives in quantum chemistry were known via analytic evaluation methods (coupled Hartree-Fock), but extending these to the DFT self-consistent framework with plane-wave pseudopotentials required new formalism [s:006].

## 3. What Solution Worked
DFPT reformulates the second-order energy derivative problem as a set of self-consistent linear equations for the first-order perturbed wavefunctions, analogous to the unperturbed Kohn-Sham equations [s:006]. The key equations—the Sternheimer equation and its self-consistent version—provide the first-order correction to wavefunctions and eigenvalues given a perturbation, without requiring explicit summation over all unoccupied states [s:006]. For metals, de Gironcoli (1995) introduced modifications using smearing techniques and a regularization operator Q to handle the singular energy denominators at the Fermi surface [s:007][s:012]. For macroscopic electric fields, the method treats the long-wavelength limit by working with the electric displacement field and enforcing charge neutrality through a compensating Fermi-energy shift [s:008][s:013]. The entire framework works within the plane-wave pseudopotential method, where the absence of Pulay terms means Hellmann-Feynman expressions for forces and force constants are valid without correction [s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Start from the Kohn-Sham ground-state calculation to obtain unperturbed eigenstates ψ_n and eigenvalues ε_n [s:004].
2. Apply a perturbation ΔV(r) (e.g., atomic displacement or electric field) and write the first-order correction to the KS Hamiltonian as ΔV_SCF, which includes the external perturbation, the Hartree response, and the XC kernel [s:006].
3. Solve the self-consistent Sternheimer equation for the first-order wavefunction corrections Δψ_n, which is a linear system analogous to the unperturbed KS equations [s:006].
4. For metals, introduce a regularization operator Q with eigenvalues α_k chosen to make the linear system nonsingular, using smearing functions (Fermi-Dirac, Gaussian, cold smearing) to handle partial occupations near the Fermi energy [s:011][s:012].
5. Compute the density response Δn(r) from the perturbed wavefunctions, then update the self-consistent potential iteratively until convergence [s:012].
6. For each wave-vector **q** in a coarse Brillouin-zone grid, compute the dynamical matrix by applying the perturbation corresponding to that **q** and extracting the second-order energy derivatives [s:007][s:013].
7. Fourier-transform the dynamical matrices from reciprocal space to real space to obtain interatomic force constants, then back-transform to any desired **q**-point to get phonon frequencies [s:015].
8. For polar materials, compute the Born effective charges Z*, dielectric constant ε_∞, and piezoelectric constants by applying macroscopic electric field perturbations and extracting the long-wavelength response [s:014][s:017].
9. For elastic constants and internal strain, apply strain deformations and compute the mixed second derivatives of energy with respect to strain and atomic displacements [s:016][s:017].
10. The 2n+1 theorem guarantees that if wavefunction corrections are known to order n, the energy can be expanded to order 2n+1, enabling efficient computation of higher-order responses [s:018].

## 5. Concrete Walkthrough / Core Equation
Consider a diatomic chain with two atoms per unit cell (masses M₁, M₂) and nearest-neighbor spring constant κ. The dynamical matrix at **q** = 0 for the optical branch gives ω² = 2κ(1/M₁ + 1/M₂). This is the acoustic sum rule limit of the IFC formalism described in the paper, where the force-constant matrix C_αβ_st connects atoms at sites s and t [s:013][s:015]. The eigenvalue problem det[C/√(MIMJ) − ω²I] = 0 from Eq. (5) reduces to a 2×2 matrix for this minimal case [s:003]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Diatomic chain: M1=2, M2=1, spring constant kappa=3
M1, M2, kappa = 2.0, 1.0, 3.0

# Force constant matrix for optical mode at q=0 (acoustic sum rule: C11=C22=2kappa, C12=C21=-2kappa)
C = np.array([[2*kappa, -2*kappa], [-2*kappa, 2*kappa]])

# Mass-scaled dynamical matrix: D_IJ = C_IJ / sqrt(M_I * M_J)
D = C / np.sqrt(np.outer([M1, M2], [M1, M2]))

# Eigenvalues give omega^2
omega_sq = np.linalg.eigvalsh(D)

# Analytical: omega^2_optical = 2*kappa*(1/M1 + 1/M2) = 2*3*(0.5+1) = 9
omega_sq_analytical = 2*kappa*(1/M1 + 1/M2)

# Acoustic mode should be zero (Goldstone/acoustic sum rule)
assert np.isclose(omega_sq[0], 0.0, atol=1e-10), "Acoustic mode must vanish"
assert np.isclose(omega_sq[1], omega_sq_analytical, atol=1e-10), "Optical mode mismatch"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The method is verified by reproducing known phonon dispersions, elastic constants, and dielectric properties across a range of materials demonstrated in the literature [s:001]. The plane-wave basis ensures no Pulay errors in force calculations, making Hellmann-Feynman expressions exact within the basis-set completeness limit [s:020]. Convergence is checked systematically by increasing the kinetic-energy cutoff [s:020]. However, the method faces challenges with: (1) metals with small gaps requiring very fine **k**-point sampling for dielectric properties, where the number of **k**-points needed can be substantially larger than for unperturbed calculations [s:009]; (2) hard pseudopotentials for transition metals and first-row elements requiring impractically large plane-wave basis sets, motivating ultra-soft pseudopotential approaches [s:021]; (3) nonlinear optical susceptibilities where the energy denominator vanishes for degenerate states, requiring Wannier-representation techniques [s:019]; and (4) piezoelectric constants where electronic and ionic contributions are often of opposite sign and close in absolute value, demanding very high numerical convergence [s:017].
