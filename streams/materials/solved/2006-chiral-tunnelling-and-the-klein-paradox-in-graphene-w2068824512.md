---
schema_version: '2.1'
id: W2068824512
kind: solved_problem
title: Chiral tunnelling and the Klein paradox in graphene
year: 2006
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 43defd9e082d2ca281f3446002f20bea11008a37d5052b5fb101c58d44f9cb07
one_sentence_insight: Graphene's massless Dirac fermions and chiral quasiparticles
  enable a condensed-matter test of the Klein paradox, showing perfect transmission
  at normal incidence through arbitrarily high electrostatic barriers.
the_trick: Graphene's two-sublattice crystal structure produces a conical energy spectrum
  with linear dispersion E = ℏkv_F, making low-energy quasiparticles behave as massless
  Dirac fermions with Fermi velocity v_F ≈ 10⁶ m/s. This Dirac-like dispersion allows
  electrostatic barriers of experimentally accessible heights to mimic the extreme
  relativistic potentials required for Klein tunneling, while the conserved chirality
  (pseudospin locked to momentum direction) enforces perfect transmission at normal
  incidence regardless of barrier height or width.
counterfactual: Without chirality, a non-chiral zero-gap semiconductor would exhibit
  exponentially decaying transmission with barrier width, just like conventional Schrödinger
  tunneling, rather than the perfect transmission at normal incidence. The pseudospin-matching
  condition that enables Klein tunneling in single-layer graphene would be absent,
  making backscattering allowed and destroying the anisotropic transparency.
enabling_conditions:
- Linear (conical) energy dispersion E = ℏkv_F near Brillouin zone edges producing
  massless Dirac fermion behavior
- Two equivalent carbon sublattices A and B generating conserved pseudospin chirality
  locked to momentum direction
- Electrostatic gating capability to create tunable p–n junction barriers in a single
  atomic layer
- Barrier smoothness on the scale of the Fermi wavelength to preserve pseudospin coherence
  across the interface
problem_structure:
  objects: Massless Dirac fermions (quasiparticles) in a two-dimensional honeycomb
    lattice with two-sublattice pseudospin degree of freedom, electrostatic scalar
    potential barriers, and transmission/reflection amplitudes at planar interfaces.
  unknown: Transmission probability T as a function of incidence angle φ, barrier
    height V₀, barrier width D, and Fermi wavelength λ, and its dependence on the
    chirality quantum number of the host material.
  constraints: Pseudospin conservation at the interface enforces strict matching conditions
    on wavefunction continuity; chirality is a topological invariant of the band structure
    (spin-1/2-like for single-layer, spin-1-like for bilayer); backscattering is forbidden
    when pseudospin directions match across the junction.
  objective: Determine the angular dependence of transmission probability through
    high electrostatic barriers and identify the conditions under which perfect transmission
    (T = 1) occurs, distinguishing single-layer from bilayer graphene behavior.
  regime: Low-energy excitations near the Brillouin zone K/K' points in 2D; barrier
    heights V₀ comparable to or exceeding Fermi energy E; barrier widths D on the
    order of or larger than the Fermi wavelength λ ≈ 50 nm; room-temperature condensed-matter
    scale with v_F ≈ 10⁶ m/s replacing the speed of light.
  invariants: Pseudospin chirality (spin-1/2-like in single-layer, spin-1-like in
    bilayer) is conserved during transport; the conical dispersion relation is preserved
    near the Dirac points; the minimal conductivity ≈ e²/h is a chirality-protected
    invariant in disordered single-layer graphene.
failed_attempts:
- approach: Direct experimental tests of the Klein paradox using elementary particles
    in high-energy physics
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The required barrier heights—exceeding twice the electron rest energy
    (2mc²)—could not be realized in conventional particle physics experiments, making
    direct observation of the paradox experimentally impossible.
  span: s:001
- approach: Conventional nonrelativistic quantum tunneling through Schrödinger-equation
    barriers
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: In conventional nonrelativistic tunneling, transmission probability
    T decays exponentially with increasing barrier height V₀, making high-barrier
    penetration essentially unobservable and preventing any analogue of the paradoxical
    perfect transmission.
  span: s:002
- approach: Search for a condensed-matter system with massless Dirac fermion dispersion
    and chiral quasiparticles
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: No condensed-matter system with the requisite massless Dirac fermion
    dispersion and chiral quasiparticles had been identified prior to graphene, leaving
    a gap between theoretical prediction and experimental accessibility.
  span: s:003
operator_interface:
  requires:
  - A two-component (or multi-component) wave equation with linear dispersion and
    conserved discrete internal quantum number (pseudospin/chirality)
  - A potential barrier whose height exceeds the carrier energy, creating an electron-to-hole
    conversion region
  - Interfaces smooth on the scale of the carrier wavelength (atomic-scale or gentler)
  produces:
  - Angle-resolved transmission probability T(phi) with perfect transmission at normal
    incidence for spin-1/2-like chirality
  - Complete suppression of backscattering in disordered smooth-potential regions
  - A minimal conductivity floor of order e^2/h independent of disorder strength
  conflicts_with:
  - Systems with spin-1-like (or higher) chirality where pseudospin continuity cannot
    be satisfied at normal incidence, yielding T = 0 for wide barriers
  - Barriers with roughness on the scale of the carrier wavelength, which break pseudospin
    conservation and restore backscattering
  - Device applications requiring high on/off current ratio, since perfect transmission
    at normal incidence prevents electrostatic confinement
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: chirality_protected_transmission
  abstract_form: 'A conserved discrete internal quantum number (pseudospin) tied to
    the direction of motion in a linear-dispersion wave equation enforces perfect
    transmission through a high potential barrier at normal incidence by requiring
    only that the internal state be continuous across the interface, bypassing the
    exponential decay that governs scalar-particle tunneling.

    '
  before_state: 'A scalar wave (or particle) encounters a potential barrier of height
    V₀ > E, where conventional tunneling probability decays exponentially with barrier
    width and height, making high-barrier penetration negligible.

    '
  obstacle: 'The exponential suppression of transmission through high or wide barriers
    is a consequence of the scalar Schrödinger equation lacking an internal degree
    of freedom that can be matched across the interface; no amount of barrier tuning
    circumvents this decay for a single-component wave function.

    '
  transformation: 'Map the scalar tunneling problem onto a two-component (spinor)
    wave equation with linear dispersion, where each component carries a pseudospin
    locked parallel (or antiparallel) to momentum. At the barrier interface, the pseudospin
    of the incoming electron state is matched to the transmitted hole state by continuity
    of the spinor, yielding a transmission amplitude that equals unity at normal incidence
    regardless of barrier height or width.

    '
  invariant_exploited: 'Conservation of pseudospin (chirality) — the discrete internal
    quantum number rigidly tied to the ratio of spinor components to the direction
    of propagation — is preserved across the interface for normally incident particles,
    making the transmission matrix element independent of barrier parameters.

    '
  cost_paid: 'Anisotropy of transmission: T drops below unity for any oblique incidence
    angle, with T = cos²φ / [1 − cos²(q_xD) sin²φ]; the perfect-transmission guarantee
    holds only at exactly normal incidence, so any angular spread or disorder-induced
    scattering off the normal direction reduces the average transmission.

    '
  preconditions:
  - The quasiparticle dispersion must be linear (conical) so that group velocity is
    locked to pseudospin direction
  - The barrier interface must be smooth on the scale of the carrier wavelength to
    preserve pseudospin continuity
  - The system must support both electron-like and hole-like branches of the spectrum
    so that the pseudospin can be matched across the barrier
  failure_modes:
  - Higher-chirality systems (spin-1-like) cannot satisfy pseudospin continuity at
    normal incidence, yielding T = 0 for wide barriers instead of T = 1
  - Atomic-scale roughness or short-wavelength disorder breaks pseudospin conservation,
    restoring backscattering and exponential localization
  - Device applications requiring carrier confinement (high on/off ratio) are fundamentally
    limited because smooth barriers cannot localize normally incident carriers
sources:
- id: W2068824512
  title: Chiral tunnelling and the Klein paradox in graphene
  url: https://doi.org/10.1038/nphys384
solves:
- P-chiral-tunnelling-and-the-klein-paradox-in-graphene
uses:
- chirality-protected-transmission
- sublattice-pseudospin-matching
breaks_obstacle:
- exponential-tunneling-suppression
- relativistic-barrier-inaccessibility
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: df71392bc604
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 66.11
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The Klein paradox—unimpeded penetration of relativistic particles through high and wide potential barriers—can be tested in a condensed-matter experiment using electrostatic barriers in single-layer graphene, where the chiral nature of quasiparticles makes quantum tunneling highly anisotropic [s:001].
- **The Trick:** Graphene's crystal structure with two equivalent carbon sublattices A and B produces a conical energy spectrum with linear dispersion E = ℏkv_F, making quasiparticles behave as massless Dirac fermions with a Fermi velocity v_F ≈ 10⁶ ms⁻¹, enabling a direct analogue of the Klein tunneling experiment [s:003].
- **Counterfactual:** Without chirality, a non-chiral zero-gap semiconductor would show exponentially decaying transmission with barrier width, just like conventional Schrödinger tunneling, rather than the perfect transmission at normal incidence observed in single-layer graphene [s:010].

## 1. What Was the Problem?
The Klein paradox is a counterintuitive relativistic process in which an incoming electron penetrates through a potential barrier when its height V₀ exceeds twice the electron's rest energy mc², with transmission probability T depending only weakly on barrier height and approaching perfect transparency for very high barriers [s:002]. This phenomenon, a consequence of quantum electrodynamics, had been discussed in particle, nuclear, and astrophysics contexts, but direct tests using elementary particles had proved impossible [s:001]. The essential feature of QED responsible for the effect is that a sufficiently strong potential, being repulsive for electrons, is attractive for positrons, creating positron states inside the barrier that align in energy with electron continuum states outside [s:002]. Without a condensed-matter analogue, this fundamental prediction remained experimentally untested.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Direct tests of the Klein paradox using elementary particles in high-energy physics had proved impossible because the required barrier heights—exceeding twice the electron rest energy—could not be realized in conventional particle physics experiments [s:001]. In conventional nonrelativistic tunneling, transmission probability T decays exponentially with increasing barrier height V₀, making high-barrier penetration essentially unobservable [s:002]. The bottleneck was the absence of a physical system where charge carriers obey a Dirac-like equation rather than the Schrödinger equation, which would allow electrostatic barriers of experimentally accessible heights to mimic the extreme potentials needed for Klein tunneling [s:003]. No condensed-matter system with the requisite massless Dirac fermion dispersion and chiral quasiparticles had been identified to bridge this gap.

## 3. What Solution Worked
The authors showed that single-layer graphene provides a testbed for the Klein paradox because its quasiparticles are described by a Dirac-like Hamiltonian with linear dispersion E = ℏkv_F, accurately mimicking massless relativistic particles [s:003]. The crystal structure consisting of two equivalent carbon sublattices A and B leads to quantum mechanical hopping that forms two cosine-like energy bands whose intersection near the Brillouin zone edges yields the conical spectrum [s:003]. By setting up electrostatic barriers in graphene, the team demonstrated that quantum tunneling becomes highly anisotropic due to the chiral nature of quasiparticles, with perfect transmission at normal incidence for single-layer graphene [s:001]. For bilayer graphene, which hosts massive chiral fermions with spin-1-like chirality, the opposite behavior emerges: normally incident electrons are completely reflected (T = 0) for sufficiently wide barriers [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Graphene's two-sublattice crystal structure produces a linear energy spectrum E = ℏkv_F near the Brillouin zone edges, making quasiparticles behave as massless Dirac fermions with Fermi velocity v_F ≈ 10⁶ ms⁻¹ [s:003].
2. The pseudospin σ of quasiparticles is parallel to the direction of motion for electrons and antiparallel for holes on the same branch of the spectrum, defining a chirality that is conserved during transport [s:005].
3. At a p–n junction in single-layer graphene, electrons outside the barrier transform into holes inside it; because pseudospin directions match across the interface for normally incident particles, perfect transmission (T = 1) occurs regardless of barrier height [s:007].
4. The transmission probability for high barriers in single-layer graphene is given by T = cos²φ / [1 − cos²(q_xD) sin²φ], which equals unity at normal incidence (φ = 0) for any barrier height or width [s:006].
5. In bilayer graphene, quasiparticles have spin-1-like chirality from four sublattices, so normally incident electrons cannot match pseudospin across the barrier, yielding T = 0 for wide barriers (D > λ) and exponentially decaying transmission [s:010][s:011].
6. The conservation of pseudospin strictly forbids backscattering in single-layer graphene, making disordered regions always completely transparent and explaining the minimal conductivity ≈ e²/h observed experimentally [s:013].

## 5. Concrete Walkthrough / Core Equation
We verify the high-barrier transmission formula for single-layer graphene: T = cos²φ / [1 − cos²(q_xD) sin²φ] [s:006]. At normal incidence (φ = 0), this must yield T = 1 regardless of barrier parameters. At oblique incidence, T drops below unity, demonstrating the anisotropic Klein tunneling. We use the parameters from Fig. 2: electron concentration n = 0.5 × 10¹² cm⁻², barrier width D = 100 nm, Fermi energy E ≈ 80 meV, giving λ ≈ 50 nm [s:007].

```python
# [d:toy_check]
import numpy as np

# Parameters from paper: n = 0.5e12 cm^-2, E ~ 80 meV, lambda ~ 50 nm
lam = 50.0  # nm, wavelength
D = 100.0   # nm, barrier width
kF = 2.0 * np.pi / lam  # Fermi wavevector in rad/nm

# q_x depends on barrier height V0; for high barrier, q_x ~ kF
# Use V0 = 200 meV, E = 80 meV => q_x = sqrt((E-V0)^2/(hbar*vF)^2 - ky^2)
# Simplified: q_x*D for normal incidence with V0 >> E
qxD = kF * D  # q_x ~ kF for high barrier at normal incidence

# Test normal incidence: phi = 0
phi = 0.0
T_normal = np.cos(phi)**2 / (1.0 - np.cos(qxD * np.sin(phi))**2 * np.sin(phi)**2)
assert abs(T_normal - 1.0) < 1e-10, f"Normal incidence T={T_normal}, expected 1.0"

# Test oblique incidence: phi = 60 degrees
phi_60 = np.radians(60.0)
T_60 = np.cos(phi_60)**2 / (1.0 - np.cos(qxD * np.sin(phi_60))**2 * np.sin(phi_60)**2)
assert T_60 < 1.0, f"Oblique incidence T={T_60}, expected < 1.0"
print(f"T(normal)={T_normal:.4f}, T(60°)={T_60:.4f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The theoretical predictions were verified by the dramatic contrast between single-layer and bilayer graphene: single-layer shows perfect transmission at normal incidence (T = 1) for any barrier, while bilayer graphene shows complete reflection (T = 0) for wide barriers D > λ [s:012]. This difference is essentially due to different chiralities—spin-1/2-like for single-layer and spin-1-like for bilayer—rather than any other feature of the materials [s:012]. The chiral tunneling effect breaks down for bilayer graphene because the pseudospin matching that enables perfect transmission in single-layer graphene is absent; bilayer quasiparticles cannot satisfy the continuity conditions at normal incidence, leading to exponential decay of transmission with barrier width [s:010]. The phenomenon also implies that charge carriers in single-layer graphene cannot be confined by potential barriers smooth on the atomic scale, which severely limits achievable on-off ratios for single-layer graphene FETs [s:014].
