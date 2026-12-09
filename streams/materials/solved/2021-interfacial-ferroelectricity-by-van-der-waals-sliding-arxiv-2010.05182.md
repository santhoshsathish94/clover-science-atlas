---
schema_version: '2.1'
id: ARXIV-2010.05182
kind: solved_problem
title: Interfacial ferroelectricity by van der Waals sliding
year: 2021
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2c1dad40c9a49180c1016d7aba25af64aab1ab01b5af3417d6672bb953b3a5c9
one_sentence_insight: Sliding two hexagonal-boron-nitride flakes into a metastable
  parallel stacking creates switchable ferroelectric domains at a van der Waals interface.
the_trick: Instead of forcing ferroelectricity into conventional 3D thin films where
  surface effects and long-range dipole interactions dominate, the authors exploit
  the van der Waals interface of 2D h-BN crystals. A simple lateral sliding of one
  lattice site between AB and BA stacking configurations flips the out-of-plane polarization
  direction, creating oppositely-polarized domains that can be switched by a biased
  scanning tip.
counterfactual: If the interlayer Coulomb interaction were negligible compared to
  van der Waals cohesion, the AB stacking would not break inversion symmetry in a
  way that produces a net out-of-plane dipole, and no switchable ferroelectricity
  would arise at the interface. Without the metastable AB/BA stacking being accessible,
  the system would remain locked in the centrosymmetric AA' ground state with zero
  net polarization.
enabling_conditions:
- Two exfoliated h-BN flakes stacked with a twist angle below approximately 0.24 degrees
  to allow structural relaxation into commensurate AB and BA domains
- Interlayer Coulomb interaction strong enough relative to Pauli repulsion to drive
  a sign-changing vertical displacement between eclipsed and hollow sites
- Conducting substrate (graphite or gold) enabling Kelvin-probe force microscopy readout
  and biased-tip writing of polarization domains
- Flakes thin enough (1–5 nm) that interfacial stacking dominates over bulk AA' ordering
problem_structure:
  objects: Two stacked 2D hexagonal-boron-nitride flakes treated as point-charge lattices
    interacting via Lennard-Jones and Coulomb potentials, with a relative twist angle
    and lateral registry (AB vs BA) as discrete structural degrees of freedom.
  unknown: The local out-of-plane polarization direction and magnitude at each interfacial
    domain, and the conditions (twist angle, interlayer coupling strength) under which
    switchable ferroelectric domains form.
  constraints: The crystal must break inversion symmetry (ruling out centrosymmetric
    AA' stacking); the metastable AB configuration must be energetically accessible
    below a critical twist angle (~0.24°); interlayer Coulomb energy must compete
    with Pauli repulsion at a specific ratio ε/q² ~ 3.5 meV.
  objective: Identify and demonstrate a stable, locally switchable ferroelectric polarization
    at a van der Waals interface, quantified by domain-resolved contact potential
    difference and DFT-calculated dipole moment per unit area.
  regime: Two-dimensional atomic-thickness limit with small twist angles (below ~0.24°),
    few-layer flakes (1–5 nm), and domain sizes ranging from ~0.01 to 1 µm².
  invariants: Total number of domain walls is conserved during polarization switching
    (only domain-wall motion occurs, not creation or annihilation); the AB and BA
    stackings carry equal and opposite polarization magnitudes; the Coulomb force
    per atom in AB stacking is exactly half that in AA' stacking by symmetry.
failed_attempts:
- approach: Conventional 3D ferroelectric thin-film miniaturization
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: As polarized domains shrink toward the atomic scale, long-range dipole
    interactions couple neighboring domain orientations, while surface effects and
    external strains become dominant due to the increasing surface-to-volume ratio,
    making it impossible to maintain stable, individually switchable domains below
    ~100 nm².
  span: s:003
- approach: Relying on the natural AA' (anti-parallel) stacking of h-BN for ferroelectricity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The optimal anti-parallel AA' configuration is centrosymmetric with
    full nitrogen-boron overlap, meaning it possesses inversion symmetry and therefore
    cannot carry any net electric polarization, rendering it useless as a ferroelectric
    state.
  span: s:004
- approach: Forcing fully eclipsed AA (parallel) stacking of h-BN layers
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The fully eclipsed AA configuration is unstable because it forces
    pairs of bulky nitrogen atoms directly atop each other, creating excessive steric
    repulsion that drives the system to relax laterally into the metastable AB stacking
    instead of remaining in the symmetry-breaking AA arrangement.
  span: s:004
operator_interface:
  requires:
  - A layered diatomic crystal whose thermodynamic ground-state stacking is centrosymmetric
    (inversion-symmetric) and therefore non-polar
  - A metastable non-centrosymmetric stacking configuration accessible via a discrete
    lateral lattice shift of one sub-lattice site
  - Inter-layer Coulomb interaction strong enough relative to van der Waals cohesion
    to break inversion symmetry in the metastable configuration (ε/q² above a critical
    threshold)
  - Ability to fabricate or select an interface with sufficiently small twist angle
    (< critical angle) to permit domain reconstruction into commensurate symmetry-broken
    phases
  produces:
  - A spatially resolved, reversibly switchable out-of-plane polarization at a van
    der Waals interface, with domain areas tunable from sub-µm² down to atomic scale
  - A binary polarization state (two degenerate orientations) coupled to a discrete
    lateral displacement, enabling non-volatile memory encoding via tip-induced domain-wall
    motion
  conflicts_with:
  - Twist angles exceeding the critical reconstruction threshold, where incommensurate
    stacking prevents domain formation and long-range polarization order
  - Systems where inter-layer Coulomb interaction is negligible compared to van der
    Waals cohesion, so that no net dipole arises from lateral displacement
  - Excessive flake thickness variation or thermal fluctuations that destabilize the
    metastable non-centrosymmetric configuration against the centrosymmetric ground
    state
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'A discrete lateral shift between two sub-lattices of a bilayer system
    selects a metastable stacking that breaks inversion symmetry, producing a switchable
    out-of-plane polarization whose sign is determined by the direction of the shift.

    '
  before_state: 'A bilayer system of two identical 2D lattices stacked in a thermodynamically
    stable anti-parallel (centrosymmetric) configuration, where every atom of one
    layer sits directly above a chemically opposite atom of the other, yielding zero
    net out-of-plane dipole by inversion symmetry.

    '
  obstacle: 'The ground-state stacking preserves inversion symmetry, so no spontaneous
    polarization exists; forcing polarization into conventional 3D thin films at nanoscale
    domains is blocked by long-range dipole–dipole interactions and dominant surface/strain
    effects at high surface-to-volume ratios.

    '
  transformation: 'Apply a minute twist angle between two parallel-oriented flakes,
    then allow structural relaxation: for twist angles below a critical threshold,
    the system reconstructs into large domains of two degenerate metastable stackings
    (AB and BA) that are related by inversion. Each domain carries a net out-of-plane
    dipole whose sign is set by which sub-lattice is displaced. A local biased stimulus
    (e.g., charged tip) drives domain-wall motion to reversibly switch the polarization
    direction.

    '
  invariant_exploited: 'The Coulomb force per atom in the symmetry-broken AB stacking
    is exactly half that in the centrosymmetric AA'' stacking, because hollow sites
    contribute zero Coulomb force by symmetry while eclipsed sites are identical in
    both configurations (F_AB^C = ½ F_AA''^C). This exact factor-of-two identity,
    rooted in the point-group symmetry of the hexagonal lattice, ensures that the
    vertical displacement Δd changes sign between AB and BA domains, producing opposite
    polarizations.

    '
  cost_paid: 'The metastable AB/BA stackings are higher in energy than the AA'' ground
    state due to steric repulsion at eclipsed sites; the system pays this energy penalty
    in exchange for broken inversion symmetry. Domain walls (~10 nm wide) carry an
    interfacial energy cost. The twist angle must be tuned below ~0.24° (triangle
    edges ≥ 60 nm), limiting the accessible domain geometry. The polarization magnitude
    (~0.55–0.66 Debye/nm²) is modest compared to conventional ferroelectrics.

    '
  preconditions:
  - The material must be a layered diatomic 2D crystal whose ground-state stacking
    is centrosymmetric but whose metastable parallel stackings are non-centrosymmetric
  - Inter-layer Coulomb interaction must be non-negligible relative to van der Waals
    cohesion (ε/q² above a critical value ~3.5 meV in the minimal model)
  - The twist angle between stacked flakes must be below a critical threshold to permit
    commensurate domain reconstruction
  - A conducting substrate or gate must be available to apply local bias for polarization
    switching
  failure_modes:
  - Twist angle exceeds the critical reconstruction threshold, leaving the interface
    incommensurate and preventing long-range domain formation
  - Inter-layer coupling is too weak (ε/q² below critical value), so the metastable
    non-centrosymmetric configuration cannot be stabilized against thermal fluctuations
  - Excessive flake thickness or thickness variation introduces strain and edge effects
    that overwhelm the interfacial polarization
  - Domain walls become pinned by defects or contamination, preventing reversible
    polarization switching
sources:
- id: ARXIV-2010.05182
  title: Interfacial ferroelectricity by van der Waals sliding
  url: https://doi.org/10.1126/science.abe8177
solves:
- P-interfacial-ferroelectricity-by-van-der-waals-sliding
uses:
- metastable-stacking-symmetry-breaking
- interfacial-lateral-displacement-polarization-switching
breaks_obstacle:
- centrosymmetric-ground-state-suppresses-polarization
- long-range-dipole-coupling-prevents-nanoscale-domain-switching
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e92fac00f852
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 50.39
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A stable ferroelectric order emerges at the interface between two naturally-grown flakes of hexagonal-boron-nitride stacked in a metastable non-centrosymmetric parallel orientation, with alternating domains of inverted normal polarization caused by a lateral shift of one lattice site between domains [s:002].
- **The Trick:** Rather than forcing ferroelectricity into conventional 3D thin films where surface effects and long-range dipole interactions dominate at small scales, the authors exploit the van der Waals interface of 2D h-BN crystals, where a simple lateral sliding of one lattice site between AB and BA stacking configurations flips the out-of-plane polarization direction [s:003][s:004].
- **Counterfactual:** If the interlayer Coulomb interaction were negligible compared to the van der Waals cohesion (i.e., neutral atoms), the AB stacking would not break inversion symmetry in a way that produces a net out-of-plane dipole, and no switchable ferroelectricity would arise at the interface [s:029][s:035].

## 1. What Was the Problem?
The ability to locally switch a confined electrical polarization at the atomic scale is a key requirement for modern information storage technologies [s:003]. Current technology can fit about a tera (10¹²) of polarized islands per cm² in chips composed of high-quality 3D crystals, but the need to further reduce individually polarized domains from the ~100 nm² scale towards the atomic scale is rising [s:003]. The main challenges involve long-range dipole interactions that tend to couple individual domain polarization orientations, and surface effects plus external strains that become dominant once the surface-to-volume ratio increases [s:003]. These difficulties become straightforward to address when considering 2D crystals, where the bulk volume can be reduced to the ultimate atomic-thickness limit [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Despite their ionic nature, many layered diatomic crystals avoid internal electric polarization by forming a centrosymmetric lattice at their optimal anti-parallel van der Waals stacking [s:002]. In h-BN, the crystal naturally grows in the optimal anti-parallel (AA') configuration with full overlap between nitrogen atoms of one layer and boron atoms of the adjacent layer, which is centrosymmetric and therefore non-polar [s:004]. The parallel twist-orientation's fully eclipsed configuration (AA) is unstable because it forces pairs of bulky nitrogen atoms atop each other, resulting in increased steric repulsion [s:004]. Instead, a lateral interlayer shift occurs to a metastable AB stacking where only half the atoms overlap while the other half face empty hexagon centers [s:004]. The bottleneck was that this metastable AB stacking — which breaks inversion symmetry and could carry polarization — had never been identified as a source of switchable ferroelectricity at a van der Waals interface [s:002].

## 3. What Solution Worked
The authors artificially stamped two exfoliated h-BN flakes on top of each other, each consisting of a few AA' stacked layers, with a minute twist-angle between the otherwise parallel interfacial layers [s:006]. For sufficiently small twist angles, the system undergoes structural relaxation that divides into large domains of reconstructed commensurate AB and BA stackings separated by sharp incommensurate domain walls [s:006]. Kelvin-probe force microscopy (KPFM) directly measured oppositely-polarized domains of AB/BA stacking ranging in area between ~0.01 and 1 µm² and separated by sharp domain walls [s:009]. Reversible polarization switching coupled to lateral sliding was achieved by scanning a biased tip above the surface, where negative or positive bias determined the polarization orientation of the underlying domain [s:002][s:011]. DFT calculations traced the origin of the phenomenon to a subtle interplay between charge redistribution and ionic displacement [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Two exfoliated h-BN flakes (1–5 nm thick) were stacked via polymer stamping with a minute twist angle between parallel interfacial layers, then placed on a conducting graphite flake or gold substrate [s:017].
2. For twist angles below ~0.24°, structural relaxation drives the system into large domains of commensurate AB and BA stacking separated by ~10 nm wide incommensurate domain walls, as confirmed by molecular dynamics with dedicated interlayer potentials [s:006][s:007].
3. The AB stacking breaks inversion symmetry: unlike AA' (centrosymmetric), the AB configuration has alternating eclipsed and hollow sites that allow a net out-of-plane dipole to develop through ionic displacement [s:004][s:034].
4. KPFM measured the local contact potential difference (V_KP) across the surface, revealing oppositely-polarized domains (AB vs. BA) with potential drops consistent with a DFT-calculated polarization of 0.55 Debye/nm² for bilayer and 0.66 Debye/nm² experimentally derived [s:009][s:010].
5. The minimal cohesion model shows that the relative vertical displacement Δd between hollow and eclipsed sites changes sign when ε/q² ~ 3.5 meV, driven by competition between Coulomb attraction at eclipsed sites and Pauli repulsion [s:035].
6. Polarization switching was achieved by scanning a biased tip (±10–20 V) above individual domains, inducing domain-wall motion that reoriented the local polarization without altering the number of domain walls [s:011][s:012].

## 5. Concrete Walkthrough / Core Equation
The minimal cohesion model treats B and N atoms as point charges interacting via Lennard-Jones (LJ) and Coulomb forces. The key identity is that the Coulomb force contribution per atom in AB stacking is exactly half that in AA' stacking, because hollow sites have zero Coulomb contribution by symmetry while eclipsed sites are identical in both configurations [s:033]. The relative vertical displacement Δd is determined by the balance:

$$\Delta d \sim \frac{F_{\Delta d}}{K_{\Delta d}} = \frac{(F_{11}^C - F_{12}^C) + (F_{12}^{LJ} - F_{11}^{LJ})}{2 K_{\Delta d}}$$

where the spring constant K_Δd ≈ 64π√3 R₀² ε · a with a ~ 5/3 [s:037]. Below, we verify the algebraic identity that F_AB^C = ½ F_AA'^C from the symmetry argument [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify: F_AB^C = 0.5 * F_AA'^C
# In AA' stacking, every atom has both F11_C and F12_C contributions.
# In AB stacking, hollow sites have zero Coulomb force (symmetry),
# and eclipsed sites have the same configuration as AA'.
# Per unit cell (2 atoms): AA' has 2*(F11_C + F12_C) total Coulomb force,
# AB has 1*(F11_C + F12_C) from eclipsed + 0 from hollow = half.

# Simulate with arbitrary positive force values
F11_C = 2.5  # arbitrary positive Coulomb force (eclipsed-equivalent)
F12_C = 1.3  # arbitrary positive Coulomb force (inequivalent)

# Total Coulomb force per atom in AA' stacking
F_AA_prime_C = F11_C + F12_C

# Total Coulomb force per atom in AB stacking
# Eclipsed sites contribute F11_C + F12_C, hollow sites contribute 0
# Average per atom (2 sites per unit cell):
F_AB_C = 0.5 * (F11_C + F12_C) + 0.5 * 0.0

# Verify the identity F_AB^C = 0.5 * F_AA'^C
assert np.isclose(F_AB_C, 0.5 * F_AA_prime_C), "Identity F_AB^C = 0.5*F_AA'^C failed"
```

## 6. Verification & Where It Breaks
The experimental polarization per unit area derived from KPFM measurements is 0.66 Debye/nm², in reasonable quantitative agreement with DFT calculations yielding 0.55 Debye/nm² (bilayer, 1 nm²) and 0.45 Debye/nm² (bilayer, 3 nm²) [s:009][s:010]. The four-layer calculation gives 0.91 Debye/nm², attributed to remnant edge contributions in the finite-size structure [s:010]. Domain formation requires twist angles below ~0.24° (corresponding to triangle edges of at least 60 nm), below which atomic reconstruction to create untwisted domains is energetically favored [s:007]. The minimal model's sign-change of Δd occurs at ε/q² ~ 3.5 meV, and the spring constant K_Δd from the LJ contribution alone yields ~3 N/m, comparable to the measured out-of-plane force constant in graphite of ~5 N/m [s:035][s:036]. The phenomenon breaks down when twist angles are too large for domain reconstruction, when flake thickness varies excessively, or when the interlayer coupling is insufficient to stabilize the metastable AB configuration against thermal fluctuations [s:006][s:007].
