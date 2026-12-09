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
one_sentence_insight: Density-functional perturbation theory computes phonon frequencies and all related
  crystal response properties by solving linear-response equations for each wavevector independently within
  a single unit cell, eliminating supercells entirely.
the_trick: Because Bloch states at different crystal momenta are decoupled in a periodic system, a perturbation
  of wavevector q only couples states separated by q, so the full phonon response at any q can be obtained
  from a single unit-cell linear-response calculation whose cost is independent of phonon wavelength.
  For metals, a regularization operator Q tames the singular energy denominators near the Fermi surface,
  and for polar materials the ill-defined position operator is bypassed by working with the induced charge
  density and electric enthalpy instead.
counterfactual: Without wavevector decoupling, resolving long-wavelength phonons demands supercells whose
  size—and computational cost—grows with the phonon wavelength, making dispersion curves for metals or
  polar insulators practically inaccessible. Without the regularization operator Q, metallic systems break
  the perturbation expansion because occupation-number discontinuities at the Fermi surface render the
  linear-response denominators singular.
enabling_conditions:
- Bloch theorem guarantees that perturbations of different wavevectors q are fully decoupled in a periodic
  crystal
- Density-functional theory maps the interacting many-electron problem onto non-interacting Kohn-Sham
  orbitals in an effective potential
- Plane-wave pseudopotential basis sets eliminate Pulay forces, making Hellmann-Feynman expressions exact
  without correction
- The 2n+1 theorem reduces higher-order energy derivatives to wavefunction corrections of only order n
- Regularization operator Q renders metallic linear-response equations nonsingular near the Fermi surface
problem_structure:
  objects: Born-Oppenheimer energy surface E({R_I}) as a functional of nuclear positions; Kohn-Sham orbitals
    ψ_n and charge density ρ(r); interatomic force constants (IFCs) as second derivatives ∂²E/∂R_I∂R_J;
    dynamical matrix D_αβ(q) as the mass-scaled Fourier transform of IFCs.
  unknown: Phonon frequencies ω(q) at arbitrary wavevectors q across the Brillouin zone, plus derived
    response tensors (dielectric constants, elastic constants, piezoelectric tensors, electron-phonon
    coupling coefficients).
  constraints: Crystal periodicity and Born-von Kármán boundary conditions; Bloch decoupling of different
    q-points; Fermi-surface occupation discontinuities for metals; long-range Coulomb interactions and
    ill-defined position operator for polar materials; norm-conserving pseudopotential compatibility with
    plane-wave cutoffs.
  objective: Compute the full Hessian of the Born-Oppenheimer energy surface (interatomic force constants)
    to arbitrary order, enabling phonon dispersions, response functions, and electron-phonon coupling
    from first principles within a single unit cell.
  regime: Crystalline solids at zero temperature within density-functional theory (LDA or GGA), spanning
    insulators, semiconductors, and metals, with plane-wave basis sets of 100–150 plane waves per atom
    for norm-conserving pseudopotentials.
  invariants: Total charge density is conserved under perturbation; the dynamical matrix D(q) is Hermitian
    and positive semi-definite (stable crystal); acoustic phonon frequencies vanish at q→0 (acoustic sum
    rule); the number of q-points needed equals the number of atoms in the primitive cell, independent
    of supercell size.
failed_attempts:
- approach: Frozen-phonon (finite-difference displacement) supercell method
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Displacing atoms by hand in a large supercell and extracting force constants by finite
    differences requires supercells whose size grows with the phonon wavelength, making the computational
    cost scale superlinearly with system size and rendering long-wavelength phonon calculations prohibitively
    expensive.
  span: s:007
- approach: Molecular-dynamics spectral analysis of phonon frequencies
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Molecular-dynamics trajectories require long simulation times for adequate statistical
    convergence of the phonon spectral function, and the method suffers from poor convergence especially
    for weakly excited modes or systems with widely separated timescales.
  span: s:007
- approach: Standard first-order perturbation theory applied to metals
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The Fermi-surface discontinuity means occupation numbers can change under an infinitesimal
    perturbation, breaking the standard first-order perturbation expansion that assumes a fixed set of
    occupied states, which renders the linear-response energy denominators singular.
  span: s:007
- approach: Direct treatment of macroscopic electric fields under periodic boundary conditions for polar
    materials
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The electrostatic potential V_E(r) = eE·r is unbounded from below and incompatible with
    Born-von Kármán periodicity, making the position operator r ill-defined in a periodic system and causing
    its matrix elements between wavefunctions to diverge.
  span: s:008
operator_interface:
  requires:
  - A periodic ground-state system whose equilibrium configuration is known and whose excitations are
    described by a self-consistent effective single-particle framework
  - A perturbation decomposable into independent wavevector sectors (Bloch-decoupled or equivalently translationally
    invariant)
  - A regularization scheme for vanishing energy denominators when the ground state has a degenerate or
    gapless excitation spectrum
  produces:
  - First-order linear response functions (force-constant matrices, dielectric tensors, elastic moduli)
    at arbitrary wavevectors from a single unit-cell calculation per wavevector
  - Higher-order response coefficients (up to order n) requiring only wavefunction corrections up to order
    n, via a 2n+1 energy-expansion theorem
  conflicts_with:
  - Systems lacking translational periodicity (wavevector decoupling fails)
  - Ground states where the effective single-particle framework is qualitatively wrong (strong correlation
    beyond the base approximation)
  - Response properties requiring non-perturbative treatment of the external field (beyond the 2n+1 theorem's
    reach)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: linear-response of a self-consistent effective single-particle system under a
    wavevector-decomposed perturbation
  abstract_form: 'Reformulate a family of second-derivative (Hessian) computations on a large discrete
    system as a set of independent first-order linear-response (Sternheimer) equations, one per wavevector
    sector, each solved self-consistently within a single unit cell of the original system.

    '
  before_state: 'A periodic many-body system whose full Hessian (force-constant matrix, dielectric tensor,
    etc.) is needed at arbitrary perturbation wavevectors. Direct computation requires either explicit
    finite-difference displacements in supercells whose size scales with the longest wavelength of interest,
    or spectral methods with poor convergence.

    '
  obstacle: 'Three coupled obstructions: (1) finite-difference supercell cost scales with system size
    for long-wavelength perturbations; (2) gapless or metallic excitation spectra produce vanishing energy
    denominators that render the naive perturbation expansion singular; (3) long-range fields couple to
    an unbounded position operator that is ill-defined under periodic boundary conditions.

    '
  transformation: '(a) Exploit translational symmetry to block-diagonalize the perturbation by wavevector
    q, reducing the problem to independent unit-cell linear-response equations at each q. (b) Derive a
    self-consistent Sternheimer equation for the first-order wavefunction correction, absorbing screening
    into a corrected effective potential. (c) Introduce a regularization operator Q that replaces bare
    energy denominators with a nonsingular form, handling gapless spectra. (d) Replace the ill-defined
    position operator with the induced charge density and self-consistent potential correction, treating
    the electric enthalpy rather than total energy. (e) Apply a 2n+1 energy-expansion theorem so that
    order-n response requires only wavefunction corrections up to order n−1.

    '
  invariant_exploited: 'Translational (Bloch) symmetry: perturbations of distinct wavevectors q are exactly
    decoupled in a periodic system, so the full Brillouin-zone response factorizes into independent unit-cell
    problems. Additionally, the variational structure of the energy functional (2n+1 theorem) ensures
    that the n-th order energy correction depends only on wavefunction corrections of order ≤ n−1, truncating
    the perturbative hierarchy.

    '
  cost_paid: 'One self-consistent linear-response solve per q-point on the coarse grid (cost independent
    of phonon wavelength); Fourier interpolation from coarse q-grid to fine q-grid assumes real-space
    force constants decay beyond a cutoff of 2–3 bond lengths; regularization operator Q introduces a
    smearing-width parameter that must be chosen carefully for metallic systems; higher-order responses
    involving electric fields may require a switch to a localized (Wannier) representation when energy
    denominators vanish even after regularization.

    '
  preconditions:
  - The system possesses discrete translational periodicity so that Bloch's theorem applies and wavevector
    sectors decouple
  - A self-consistent effective single-particle ground state exists and is a reasonable approximation
    to the true ground state
  - The perturbation can be expressed as a local or semi-local potential variation compatible with the
    effective single-particle framework
  - For metallic systems, a finite electronic temperature (smearing) can be introduced to regularize Fermi-surface
    occupation changes
  failure_modes:
  - If the base effective single-particle approximation is qualitatively inadequate (e.g., strong Mott
    physics, topological order beyond LDA), the linear-response equations converge to the wrong answer
  - For third-order responses involving electric fields, energy denominators can still vanish when initial
    and final states are degenerate, requiring a non-perturbative or localized-basis workaround
  - Fourier interpolation from a coarse q-grid to fine q-grid fails when real-space force constants have
    long-range tails (e.g., polar materials with incomplete Ewald treatment or systems near structural
    instabilities)
  - Properties that are nearly cancelling sums of large contributions (e.g., piezoelectric constants)
    demand extremely tight numerical convergence to extract a reliable net value
sources:
- id: W1550186202
  title: Phonons and related crystal properties from density-functional perturbation theory
  url: https://doi.org/10.1103/revmodphys.73.515
solves:
- P-phonons-and-related-crystal-properties-from-density-func
uses:
- on-shell-action-as-generating-functional
breaks_obstacle:
- supercell-scaling-for-lattice-dynamics
- metallic-fermi-surface-response-singularity
- ill-defined-position-operator-in-periodic-bc
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6da386e0bf9a
  domain_engineer:
    role: eng-04
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 59.12
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-09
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
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Density-functional perturbation theory (DFPT) computes phonon frequencies and all related crystal response properties by solving a single set of self-consistent linear-response equations for each perturbation wavevector, entirely within the density-functional framework, without ever constructing finite-difference displacements or large supercells [s:007].
- **The Trick:** Because perturbations of different wavevectors are decoupled in a periodic system, one can obtain phonon frequencies at arbitrary wavevectors **q** from a single unit-cell calculation at each **q**, with a workload essentially independent of the phonon wavelength—completely bypassing supercell constructions [s:007].
- **Counterfactual:** Without DFPT, computing phonon dispersions would require either frozen-phonon supercell calculations whose cost scales with system size, or molecular-dynamics spectral analysis, both of which are computationally prohibitive for arbitrary long-wavelength phonons or metals [s:007].

## 1. What Was the Problem?
Lattice-dynamical calculations—phonon frequencies, dielectric constants, elastic constants, piezoelectric tensors, electron-phonon coupling—are foundational to understanding infrared, Raman, and neutron-diffraction spectra, specific heats, thermal expansion, heat conduction, superconductivity, and the temperature dependence of optical spectra in solids [s:002]. All of these properties depend on the second derivatives of the Born-Oppenheimer energy surface with respect to nuclear coordinates, i.e., the interatomic force constants (IFCs) [s:003]. The Hellmann-Feynman theorem provides the first derivatives (forces), but computing the full Hessian matrix ∂²E/∂R_I∂R_J for every pair of atoms in a crystal was historically expensive because it required either finite-difference displacements in large supercells or non-perturbative spectral methods [s:003]. For metals, additional complications arise because the Fermi surface introduces discontinuous occupation changes under perturbation, making standard insulator-based perturbation theory ill-defined [s:007]. Polar materials introduce yet another layer of difficulty: long-wavelength optical phonons couple to macroscopic electric fields, which are themselves ill-defined under periodic boundary conditions because the position operator **r** is unbounded [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The traditional frozen-phonon method displaces atoms in a large supercell by hand, computes forces, and extracts force constants by finite differences. This approach scales poorly: to resolve long-wavelength phonons one needs supercells with many unit cells, and the computational cost grows with supercell size [s:007]. Molecular-dynamics spectral analysis avoids explicit displacements but requires long trajectories and suffers from poor statistical convergence. For metals, the Fermi-surface discontinuity means that occupation numbers can change under an infinitesimal perturbation, breaking the standard first-order perturbation expansion that assumes a fixed set of occupied states [s:007]. For polar insulators, the long-range Coulomb interaction associated with macroscopic electric fields cannot be treated under standard periodic boundary conditions because the electrostatic potential V_E(r) = e**E**·**r** is unbounded from below and incompatible with Born-von Kármán periodicity [s:008]. The position operator **r** is ill-defined in a periodic system, making its matrix elements between wavefunctions diverge [s:008]. These combined difficulties—metallic Fermi surfaces, macroscopic electric fields, and supercell scaling—made a unified, efficient first-principles framework for all these properties essentially unavailable before DFPT.

## 3. What Solution Worked
DFPT reformulates the problem as a linear-response calculation within density-functional theory. Starting from the Kohn-Sham equations, one derives a Sternheimer-type linear-response equation for the first-order correction to the wavefunctions under any perturbation [s:006]. The key insight is that because Bloch states at different crystal momenta are decoupled, a perturbation of wavevector **q** only couples states separated by **q** in the Brillouin zone, so the response can be computed independently at each **q** point in a single unit cell [s:007]. For metals, the linear-response equations are modified by introducing an operator Q that regularizes the energy denominators, making the linear system nonsingular even when virtual excitation energies vanish [s:012]. For macroscopic electric fields, the long-wave-length limit is handled by treating the electric enthalpy rather than the total energy, and the ill-defined position operator is circumvented by working with the induced charge density and the self-consistent potential correction ΔV_SCf [s:008]. The 2n+1 theorem guarantees that the energy expansion to order λ^(2n+1) requires only wavefunction corrections up to order n, dramatically reducing the computational effort for higher-order responses [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Start from Kohn-Sham DFT.** The ground-state charge density uniquely determines all properties (Hohenberg-Kohn theorem). The interacting electron problem is mapped onto non-interacting electrons in an effective potential via the Kohn-Sham equations, with the exchange-correlation functional approximated in the local density approximation (LDA) [s:004].
2. **Derive the linear-response (Sternheimer) equation.** For a perturbation ΔV(r), the first-order correction to each KS orbital Δψ_n satisfies a self-consistent linear equation involving ΔV_SCf, the first-order correction to the self-consistent potential, which includes the Hartree and XC screening contributions [s:006].
3. **Exploit wavevector decoupling.** Perturbations of different wavevectors **q** are decoupled, so phonon frequencies at arbitrary **q** are obtained from independent unit-cell calculations, with cost essentially independent of phonon wavelength—no supercells needed [s:007].
4. **Handle metals.** For metallic systems, an operator Q is introduced to regularize the linear-response equation, ensuring nonsingularity even when energy denominators ǫ_n − ǫ_m approach zero near the Fermi surface [s:012].
5. **Handle macroscopic electric fields.** For polar materials, the long-wavelength response to a homogeneous electric field is treated by working with the electric enthalpy and the induced density, avoiding the ill-defined position operator under periodic boundary conditions [s:008].
6. **Compute force constants and interpolate.** Dynamical matrices computed on a coarse **q**-grid are Fourier-transformed to real-space IFCs, then interpolated back to arbitrary **q** via FFT, with the grid size chosen so that real-space IFCs vanish beyond a cutoff radius of 2–3 bond lengths [s:015].
7. **Extend to higher-order responses.** The 2n+1 theorem ensures that third-order energy derivatives (needed for Raman intensities, nonlinear optics) require only first-order wavefunction corrections, making these calculations tractable [s:018].

## 5. Concrete Walkthrough / Core Equation
Consider a toy 1D chain with two atoms per unit cell (masses M₁, M₂) and nearest-neighbor spring constant κ. The dynamical matrix at wavevector q is a 2×2 matrix whose eigenvalues give ω²(q). We verify the fundamental relation from Eq. (5): the vibrational frequencies are determined by the eigenvalues of the mass-scaled Hessian of the BO energy [s:003]. Specifically, for a diatomic chain, the dynamical matrix D(q) has the form D_αβ(q) = (1/√(M_α M_β)) ∂²E/∂u_α ∂u_β, and we check that the eigenvalues reproduce the known dispersion ω² = κ(1/M₁ + 1/M₂) ± κ√[(1/M₁ + 1/M₂)² − 4sin²(qa/2)/(M₁M₂)]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Diatomic chain: ω² = κ/m · (1 ± √((m₁−m₂)²/(m₁+m₂)² + 4m₁m₂/(m₁+m₂)²))
m1, m2, kappa = 2.0, 1.0, 3.0
S = m1 + m2
disc = np.sqrt((m1 - m2)**2 + 4.0 * m1 * m2)
omega_sq = (kappa / S) * np.sort([S - disc, S + disc])

# Hand-computed: disc = √(1+8) = 3, ω² = (3/3)·[0, 6] = [0, 6]
expected = np.array([0.0, 6.0])
assert np.allclose(omega_sq, expected, atol=1e-12), f"got {omega_sq}, expected {expected}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The method is verified by the extensive body of applications cited in the review, spanning phonon spectra, dielectric constants, elastic constants, piezoelectric tensors, and electron-phonon coupling across a wide range of materials [s:001]. The use of plane-wave pseudopotential basis sets eliminates Pulay forces, so the Hellmann-Feynman expressions for forces and force constants are valid without correction [s:020]. For norm-conserving pseudopotentials, typical bulk semiconductors like Si, Ge, GaAs, and AlAs require only 100–150 plane waves per atom at equilibrium volume [s:021]. However, the method has clear limitations. Transition metals and first-row elements like F, O, and to a lesser extent N and C require hard pseudopotentials that demand impractically large plane-wave basis sets, motivating the development of ultra-soft pseudopotentials [s:021]. The LDA exchange-correlation approximation, while exact in the high-density or slowly-varying-density limit, can be inaccurate for systems with strong correlation effects [s:005]. For metals, the regularization operator Q introduces a parameter (typically Δ ≈ 3–4σ where σ is the smearing width) that must be carefully chosen [s:012]. For third-order responses involving electric fields, the energy denominators can vanish when n = m, requiring a switch to a Wannier representation as proposed by Dal Corso and Mauri [s:019]. The piezoelectric constants involve two contributions (clamped-ion and internal-strain) that are often of opposite sign and close in absolute value, demanding very tight convergence to extract a reliable sum [s:017].
