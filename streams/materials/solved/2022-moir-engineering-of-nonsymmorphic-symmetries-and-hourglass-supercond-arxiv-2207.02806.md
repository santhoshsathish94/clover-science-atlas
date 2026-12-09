---
schema_version: '2.1'
id: ARXIV-2207.02806
kind: solved_problem
title: Moiré Engineering of Nonsymmorphic Symmetries and Hourglass Superconductors
year: 2022
streams:
- materials
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 8e7298478e712be6fa191da0183f23f7d3a2f01cfaf49758f52793f3ffcb04b2
one_sentence_insight: Twisting two orthorhombic SnS monolayers creates a moiré superlattice
  whose nonsymmorphic screw-rotation symmetry protects hourglass band crossings and
  enables unconventional superconductivity [s:037][s:040].
the_trick: The twist angle between two orthorhombic SnS monolayers generates an emergent
  rectangular moiré superlattice that inherits a nonsymmorphic screw-rotation symmetry
  — a half-lattice translation combined with a two-fold rotation — which, together
  with time-reversal symmetry, enforces band crossings forming an hourglass dispersion
  with Weyl nodes [s:040][s:042]. A 13-parameter tight-binding model on a rectangular
  lattice with two sublattice sites per unit cell preserves this nonsymmorphic symmetry
  exactly, with Kane-Mele and Rashba spin-orbit coupling terms fitted to DFT band
  structures [s:007][s:009][s:011].
counterfactual: Without the nonsymmorphic screw-rotation symmetry, the hourglass band
  crossings would be unprotected and could gap out under interactions or disorder,
  destroying the topological Fermi arcs and the associated superconducting pairing
  structure [s:040][s:026].
enabling_conditions:
- Orthorhombic (rectangular) crystal lattice with space group Pmn2_1 supporting nonsymmorphic
  screw-rotation symmetry
- Strong intrinsic spin-orbit coupling from tin atoms enabling Kane-Mele and Rashba
  terms
- High chemical stability and ferroelectric Curie temperature exceeding that of GeS
  for experimental viability
- Twist angle of 12.03 degrees producing a commensurate moiré supercell with negligible
  strain (0.05 percent on b)
- Weak-coupling regime where RPA and FLEX remain valid before density-wave ordering
  destroys the pairing analysis
problem_structure:
  objects: Two orthorhombic SnS monolayers stacked at a twist angle, forming a rectangular
    moiré superlattice with sublattice sites A and B, spinful electrons with Kane-Mele
    and Rashba spin-orbit coupling, and a 13-parameter tight-binding Hamiltonian on
    a 4-site unit cell.
  unknown: The topological band structure (hourglass dispersions and Weyl nodes),
    the correlated phase diagram as a function of filling and interaction strength,
    and the symmetry classification of superconducting order parameters under the
    nonsymmorphic screw-rotation operator.
  constraints: The nonsymmorphic screw-rotation symmetry C2y_tilde = i tau_x sigma_y
    must be enforced exactly in the tight-binding model, requiring same-sublattice
    hoppings to satisfy symmetry-mapping constraints; time-reversal symmetry is preserved;
    the operator must square to minus identity (projective representation); Rashba
    SOC breaks inversion and SU(2) spin-rotation symmetry, mixing spin and charge
    channels.
  objective: Identify topological band crossings protected by nonsymmorphic symmetry,
    map the correlated phase diagram (density-wave vs superconducting), classify superconducting
    order parameters by their transformation under C2y_tilde, and confirm Majorana
    edge modes in the sub-leading pairing channel.
  regime: 2D moiré superlattice regime with weak-to-moderate electron-electron interactions
    (RPA/FLEX valid below critical U); rectangular lattice with lattice constants
    a=4.07 angstrom, b=4.31 angstrom; band crossings near Y and S points in the moiré
    Brillouin zone.
  invariants: The nonsymmorphic screw-rotation symmetry C2y_tilde and its projective
    representation (C2y_tilde squared = -identity) are exact symmetries of the model;
    the hourglass band crossings at Y and S points are topologically protected as
    long as C2y_tilde is preserved; the unitarity of C2y_tilde is maintained throughout
    the tight-binding construction.
failed_attempts:
- approach: Hexagonal moiré platforms (twisted bilayer graphene and TMD multilayers)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: All existing moiré platforms relied on hexagonal lattice symmetry,
    which does not support nonsymmorphic screw-rotation symmetries that enforce hourglass
    band crossings, making it impossible to engineer 2D hourglass fermions in those
    systems [s:039][s:042].
  span: s:039
- approach: 3D nonsymmorphic crystals hosting hourglass fermions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Hourglass fermions had been identified in certain 3D nonsymmorphic
    crystals, but no one had demonstrated how to engineer them in a tunable 2D moiré
    system, leaving the dimensional reduction and moiré tunability unexplored [s:040].
  span: s:040
- approach: Simple hexagonal low-energy models with decoupled spin channels
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Constructing an accurate low-energy model for a moiré system with
    strong spin-orbit coupling and broken SU(2) symmetry requires going beyond simple
    hexagonal models; Rashba SOC completely breaks inversion and spin-rotation symmetry,
    making spin and charge excitations mix and requiring a multi-orbital treatment
    beyond decoupled longitudinal and transverse fluctuations [s:014][s:009].
  span: s:014
operator_interface:
  requires:
  - A lattice whose point-group symmetry is incompatible with the desired nonsymmorphic
    space-group symmetry (forcing twist or strain engineering)
  - Strong spin-orbit coupling that breaks SU(2) spin-rotation symmetry, necessitating
    a multi-orbital treatment
  - A tight-binding basis in which the nonsymmorphic operator is represented exactly
    (not approximately) as a matrix constraint on hopping parameters
  produces:
  - Symmetry-protected band crossings (hourglass dispersion) with topological Fermi
    arcs guaranteed by the projective representation of the nonsymmorphic operator
  - A symmetry-classified superconducting order-parameter phase diagram with even/odd
    parity sectors under the screw-rotation operator
  - Majorana zero-energy edge modes in sub-leading pairing channels, confirmed by
    BdG slab and inverse participation ratio
  conflicts_with:
  - Strong coupling regime (U > U_c) where the particle-hole channel diverges and
    the weak-coupling RPA/FLEX pairing analysis breaks down
  - Lattices whose point group already contains the nonsymmorphic symmetry intrinsically,
    making twist engineering redundant
  - Systems where Rashba SOC is negligible, since the spin-charge mixing that necessitates
    multi-orbital RPA disappears
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'A geometric twist between two identical anisotropic layers generates
    a moiré superlattice whose emergent nonsymmorphic space-group symmetry — a fractional
    translation composed with a point-group rotation — enforces a projective representation
    on the Bloch Hamiltonian, producing symmetry-protected band crossings that cannot
    gap without breaking the symmetry.

    '
  before_state: 'Two identical anisotropic (non-hexagonal) layers stacked with a relative
    twist angle, yielding a moiré superlattice whose point-group symmetry is insufficient
    to protect topological band crossings; the low-energy bands are generically gappable.

    '
  obstacle: 'The native lattice symmetry (hexagonal or otherwise lacking the required
    nonsymmorphic element) cannot enforce the projective representation $\widetilde{C}^2
    = -\mathcal{T}$ needed to guarantee protected band crossings, so any crossing
    is accidental and fragile under perturbations.

    '
  transformation: 'Apply a twist angle between two orthorhombic monolayers to generate
    a rectangular moiré supercell that inherits a nonsymmorphic screw-rotation symmetry
    $\widetilde{\mathcal{C}}_{2y} = i\tau_x\sigma_y$ (half-lattice translation $\otimes$
    two-fold rotation). Construct a tight-binding model on the rectangular moiré lattice
    with hopping parameters constrained to satisfy $\widetilde{\mathcal{C}}_{2y}$
    exactly, then perform multi-orbital RPA/FLEX to classify superconducting pairing
    channels by their parity under $\widetilde{\mathcal{C}}_{2y}$.

    '
  invariant_exploited: 'The nonsymmorphic screw-rotation operator satisfies $\widetilde{\mathcal{C}}_{2y}^2
    = -\mathbb{1}$ (projective representation), which — combined with time-reversal
    symmetry $\mathcal{T}$ — enforces a Kramers-like degeneracy at specific momenta,
    producing an hourglass band crossing that is topologically protected as long as
    $\widetilde{\mathcal{C}}_{2y}$ is preserved.

    '
  cost_paid: 'Large supercell DFT (twisted bilayer with ~12° twist requiring hundreds
    of atoms per unit cell); 13-parameter tight-binding fit to DFT bands; weak-coupling
    RPA/FLEX approximation that breaks down for $U > U_c$; numerical compensation
    of momentum-dependent phase factors when sublattice-mixing pairing components
    are present.

    '
  preconditions:
  - The constituent monolayer must have an orthorhombic (or otherwise non-hexagonal)
    unit cell with strong intrinsic spin-orbit coupling and sufficient chemical stability
    for exfoliation or growth.
  - The twist angle must be chosen to yield a commensurate or near-commensurate moiré
    supercell with lattice mismatch small enough (< ~0.1% strain) to preserve the
    nonsymmorphic symmetry.
  - Spin-orbit coupling must be strong enough to break SU(2) spin-rotation symmetry,
    making spin and charge fluctuations coupled and requiring a multi-orbital (not
    spin-decoupled) treatment.
  failure_modes:
  - If the twist angle or lattice mismatch is too large, the moiré supercell becomes
    incommensurate and the nonsymmorphic symmetry is broken by the incommensurability,
    allowing band crossings to gap out.
  - In the strong-coupling regime ($U > U_c$), the particle-hole channel diverges,
    signaling density-wave order that competes with or destroys superconductivity,
    and the FLEX pairing vertex becomes unreliable.
  - If the material's point group is changed (e.g., by strain or substrate symmetry
    breaking) such that $\widetilde{\mathcal{C}}_{2y}$ is no longer a symmetry of
    the Hamiltonian, the hourglass crossings become unprotected and the topological
    Fermi arcs vanish.
sources:
- id: ARXIV-2207.02806
  title: Moiré Engineering of Nonsymmorphic Symmetries and Hourglass Superconductors
  url: https://arxiv.org/abs/2207.02806
solves:
- P-moir-engineering-of-nonsymmorphic-symmetries-and-hourgla
uses:
- nonsymmorphic_symmetry_protection
- twist_angle_moire_engineering
- multi_orbital_rpa_flex_pairing
- tight_binding_symmetry_enforcement
breaks_obstacle:
- hexagonal_lattice_blocks_nonsymmorphic_hourglass
- rashba_soc_breaks_spin_rotation_symmetry
- sublattice_mixing_complicates_sc_classification
depends_on: []
combines_with:
- ARXIV-1903.02560
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 51.92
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
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Twisted bilayer SnS forms a rectangular moiré lattice whose nonsymmorphic screw-rotation symmetry $\widetilde{\mathcal{C}}_{2y}$ protects 2D hourglass fermions connected by topological Fermi arcs, and weak electron-electron interactions give rise to unconventional superconducting phases that preserve those arcs [s:037][s:040].
- **The Trick:** The twist angle between two orthorhombic SnS monolayers generates an emergent rectangular moiré superlattice that inherits a nonsymmorphic screw-rotation symmetry — a half-lattice translation combined with a two-fold rotation — which, together with time-reversal symmetry $\mathcal{T}$, enforces band crossings forming an hourglass dispersion with Weyl nodes [s:040][s:042].
- **Counterfactual:** Without the nonsymmorphic screw-rotation symmetry $\widetilde{\mathcal{C}}_{2y}$, the hourglass band crossings would be unprotected and could gap out under interactions or disorder, destroying the topological Fermi arcs and the associated superconducting pairing structure [s:040][s:026].

## 1. What Was the Problem?
Moiré heterostructures had already demonstrated correlated insulators, superconductivity, and generalized Wigner crystals in twisted graphene and TMD multilayers, but all of those platforms relied on hexagonal lattices [s:039]. The problem was to expand the realm of topological 2D semimetals into moiré engineering by finding a van der Waals material whose moiré superlattice would host a qualitatively new topological feature — specifically, 2D hourglass fermions protected by a nonsymmorphic symmetry [s:042][s:040]. The challenge required a material with a rectangular (orthorhombic) unit cell, strong intrinsic spin-orbit coupling, chemical stability, and a sufficiently high ferroelectric Curie temperature to be experimentally viable [s:042].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing moiré platforms — twisted bilayer graphene and TMD multilayers — all possess hexagonal lattice symmetry, which does not support nonsymmorphic screw-rotation symmetries that enforce hourglass band crossings [s:039][s:042]. Hourglass fermions had been identified in certain 3D nonsymmorphic crystals, but no one had demonstrated how to engineer them in a tunable 2D moiré system [s:040]. Additionally, constructing an accurate low-energy model for a moiré system with strong spin-orbit coupling and broken $SU(2)$ symmetry requires going beyond simple hexagonal models — one must account for Rashba SOC that completely breaks inversion and spin-rotation symmetry, making spin and charge excitations mix and requiring a multi-orbital treatment beyond decoupled longitudinal and transverse fluctuations [s:014][s:009].

## 3. What Solution Worked
The authors proposed twisted bilayer SnS as the platform. SnS is an orthorhombic group-IV monochalcogenide with space group $Pmn2_1$, a rectangular unit cell, high chemical stability, and a ferroelectric Curie temperature higher than that of GeS [s:042]. DFT calculations with PBE-GGA and PAW pseudopotentials (350 eV plane-wave cutoff) on a twisted bilayer with a 12.03° twist angle revealed a moiré semimetal hosting hourglass band crossings near the $Y$ and $S$ points, protected by $\widetilde{\mathcal{C}}_{2y}$ and $\mathcal{T}$ [s:002][s:005][s:040]. A 13-parameter tight-binding model was constructed on a rectangular lattice with two sublattice sites per unit cell, preserving the nonsymmorphic symmetry exactly, with Kane-Mele and Rashba SOC terms fitted to DFT band structures [s:007][s:009][s:011]. A multi-orbital RPA analysis of the correlated phase diagram as a function of filling $\nu$ and interaction $U$ revealed spin/charge density wave and unconventional superconducting phases, with superconducting order parameters classified by their transformation under $\widetilde{\mathcal{C}}_{2y}$ [s:041][s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Material selection:** Orthorhombic SnS monolayers are chosen for their rectangular lattice, chemical stability, and high ferroelectric Curie temperature, enabling construction of a twisted bilayer supercell with experimental lattice constants $a=4.07$ Å, $b=4.31$ Å and a negligible 0.05% strain on $b$ for commensurate periodicity [s:042][s:002].
2. **DFT band structure:** VASP/PBE-GGA calculations with SOC reveal band crossings near $Y$ and $S$ points protected by the screw-rotation symmetry $\widetilde{\mathcal{C}}_{2y}$, forming the hourglass dispersion [s:002][s:005].
3. **Symmetry analysis of stacking domains:** The unit cell contains 4 stacking domains per type; the screw rotation $\widetilde{\mathcal{C}}_{2y}$ maps atoms in "+" domains to "−" domains, yielding either zigzag or linearly alternating arrangements along $y$ [s:003][s:004].
4. **Tight-binding construction:** A rectangular lattice with sublattices A at $(\frac{3}{4},\frac{1}{4})$ and B at $(\frac{1}{4},\frac{3}{4})$ is adopted; 13 hopping parameters (up to 5th nearest-neighbor) including Kane-Mele and Rashba SOC are fitted to DFT, with the nonsymmorphic symmetry $\widetilde{\mathcal{C}}_{2y}=i\tau_x\sigma_y$ enforced by constraining same-sublattice hoppings to be equal under the symmetry mapping [s:007][s:008][s:009][s:011].
5. **RPA and FLEX analysis:** The multi-orbital RPA captures spin/charge density wave tendencies; the fluctuation-exchange (FLEX) correction provides the effective pairing vertex $\Gamma^{\text{PP}}$ in the particle-particle channel, from which the linearized gap equation is solved as a non-Hermitian eigenvalue problem [s:014][s:018][s:019][s:024].
6. **Symmetry classification of SC order:** Solutions $\Delta(\mathbf{k})$ are classified as even or odd under $\widetilde{\mathcal{C}}_{2y}$ via $U^{\dagger}(\mathbf{k})\Delta(\mathbf{k})U(\mathbf{k})=\pm\Delta(\mathbf{k})$ with $U(\mathbf{k})=i\tau_x\sigma_y e^{ik_y/2}\mathcal{R}_{k_x\to -k_x}$ [s:026].
7. **Topological superconductivity:** The sub-leading SC solution $\Delta_u$ hosts Majorana zero-energy edge modes localized at open boundaries, confirmed by BdG slab calculations and inverse participation ratio analysis [s:028][s:029].

## 5. Concrete Walkthrough / Core Equation
We verify the key symmetry constraint: the nonsymmorphic operator $\widetilde{\mathcal{C}}_{2y}=i\tau_x\sigma_y$ exchanges sublattices $A\leftrightarrow B$ and must square to $-1$ (since it is a screw rotation with a half-lattice translation, giving $\widetilde{\mathcal{C}}_{2y}^2 = -\mathcal{T}$ in spinful systems). We construct the $4\times4$ operator acting on the spinor basis $\{A\!\uparrow, B\!\uparrow, A\!\downarrow, B\!\downarrow\}$ and check that $\widetilde{\mathcal{C}}_{2y}^2 = -\mathbb{1}$, confirming the nonsymmorphic projective representation. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Pauli matrices
sigma_x = np.array([[0, 1], [1, 0]], dtype=complex)
sigma_y = np.array([[0, -1j], [1j, 0]], dtype=complex)
tau_x = np.array([[0, 1], [1, 0]], dtype=complex)
tau_0 = np.eye(2, dtype=complex)

# Nonsymmorphic operator C2y_tilde = i * tau_x (x) sigma_y
# acting on spinor basis {A_up, B_up, A_down, B_down}
C2y_tilde = 1j * np.kron(tau_x, sigma_y)

# Check: C2y_tilde^2 should equal -Identity (projective rep of screw rotation)
C2y_sq = C2y_tilde @ C2y_tilde
identity4 = np.eye(4, dtype=complex)

assert np.allclose(C2y_sq, -identity4), f"C2y^2 = {C2y_sq}, expected -I"

# Check: C2y_tilde exchanges sublattices (A <-> B)
# Apply to |A_up> = (1,0,0,0) -> should map to +/- |B_up> or similar
state_A_up = np.array([1, 0, 0, 0], dtype=complex)
result = C2y_tilde @ state_A_up
# Result should have support only on B sublattice (indices 1,3)
assert abs(result[0]) < 1e-12 and abs(result[2]) < 1e-12, "Sublattice exchange failed"

# Check: C2y_tilde is anti-unitary-free (unitary part), verify unitarity
assert np.allclose(C2y_tilde @ C2y_tilde.conj().T, identity4), "Not unitary"

print("All checks passed: nonsymmorphic screw rotation verified.")
```

## 6. Verification & Where It Breaks
The tight-binding model reproduces the DFT band structure with good agreement, preserving the hourglass crossing point exactly because the nonsymmorphic symmetry $\widetilde{\mathcal{C}}_{2y}$ is enforced as an exact symmetry of the model [s:010]. The 13-parameter fit captures both band sets I and II separately, with the residual coupling between them being negligible as confirmed by DFT wave-function profiles [s:007][s:011]. The RPA phase diagram is valid only in the weak-coupling regime; for $U > U_c$ the particle-hole channel diverges signaling density-wave order, and the FLEX pairing analysis breaks down [s:019]. The classification of superconducting order parameters under $\widetilde{\mathcal{C}}_{2y}$ requires careful handling of phase factors $\phi(\bar{\mathbf{k}})$ when sublattice-mixing components are involved, because $\mathcal{C}_{2y}$ maps bonds within one unit cell to bonds in different unit cells, introducing momentum-dependent phases that must be compensated numerically [s:027]. The Majorana edge modes appear only in the sub-leading SC channel $\Delta_u$ and are sensitive to open boundary conditions in the $x$ direction [s:029].
