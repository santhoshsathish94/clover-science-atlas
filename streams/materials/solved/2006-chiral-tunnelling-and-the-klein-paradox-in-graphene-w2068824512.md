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
one_sentence_insight: Graphene's chiral massless Dirac fermions allow normally incident electrons to tunnel
  through arbitrarily high barriers with perfect transmission, realizing the Klein paradox at accessible
  energy scales.
the_trick: Graphene's two-sublattice crystal structure produces a conical energy spectrum with linear
  dispersion, so charge carriers obey a massless Dirac equation whose pseudospin is locked parallel to
  momentum. This chirality forces the pseudospin of incoming electrons to match that of transmitted holes
  at a p-n junction, yielding perfect transmission at normal incidence regardless of barrier height or
  width.
counterfactual: Without chirality—such as in a conventional Schrödinger electron gas or a non-chiral zero-gap
  semiconductor—transmission probability decays exponentially with barrier width even when electronic
  states exist inside the barrier, eliminating the Klein paradox entirely. Backscattering remains allowed
  and perfect transmission cannot occur.
enabling_conditions:
- Two-sublattice crystal structure producing linear (conical) energy dispersion E = hbar*k*v_F
- Pseudospin locked parallel to momentum (chirality) enforcing spin-conservation matching at interfaces
- Electrostatic p-n junctions fabricable via local gates at meV energy scales
- Barriers smooth on the atomic scale to avoid disorder-induced backscattering
problem_structure:
  objects: Massless Dirac fermions (single-layer) or massive chiral fermions (bilayer) described by a
    two-component spinor wavefunction with sublattice pseudospin, propagating through an electrostatic
    scalar potential barrier of height V0 and width D.
  unknown: Transmission probability T as a function of incident angle phi, barrier height V0, barrier
    width D, and Fermi energy E.
  constraints: Continuity of the two-component spinor wavefunction across the p-n interface; conservation
    of transverse momentum; pseudospin direction locked to momentum direction (chirality constraint);
    barrier must be smooth on the atomic scale.
  objective: Determine the angular and energy dependence of transmission probability T, identifying conditions
    for perfect transmission (T = 1) and the role of chirality in enabling or suppressing Klein tunneling.
  regime: Two-dimensional massless (or massive) Dirac fermion regime at meV energy scales; barriers of
    arbitrary height and width; single-layer graphene (chirality ±1/2) versus bilayer graphene (chirality
    ±1).
  invariants: Transverse momentum k_y is conserved across the interface; chirality (projection of pseudospin
    onto momentum direction) is a conserved quantum number on each spectral branch; the Dirac equation
    structure (linear dispersion) is preserved throughout the barrier region.
failed_attempts:
- approach: Direct particle-physics tests of the Klein paradox using relativistic elementary particles
    through supercritical potential barriers
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Testing the Klein paradox with elementary particles required potential barriers exceeding
    2mc^2, energies far beyond what particle accelerators could produce in controlled tunneling geometries,
    making direct experimental verification impossible.
  span: s:001
- approach: Nonrelativistic quantum tunneling through conventional potential barriers in standard materials
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Conventional nonrelativistic tunneling showed exponential decay of transmission probability
    with increasing barrier height V0, making the relativistic effect of unimpeded penetration through
    high barriers completely invisible.
  span: s:002
- approach: Using normal two-dimensional electron systems (2DES) to simulate Dirac-fermion tunneling
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Normal 2D electron systems obey the Schrödinger equation rather than the Dirac equation,
    so they lack the charge-conjugation symmetry essential for Klein tunneling; without massless Dirac
    fermions whose pseudospin aligns with momentum, wavefunction matching across a barrier cannot produce
    perfect transmission and backscattering remains allowed.
  span: s:003
operator_interface:
  requires:
  - A two-component quantum system with linear (conical) dispersion near a band-crossing point
  - A conserved pseudospin (or sublattice) degree of freedom locked to momentum direction (chirality)
  - Ability to fabricate electrostatic potential barriers on the system with controlled height and width
  - Barrier smoothness on the scale of the Fermi wavelength (no atomic-scale disorder localization)
  produces:
  - Angle-resolved transmission probability T(phi) for quasiparticles crossing a potential barrier
  - Perfect transmission T=1 at normal incidence for spin-1/2 chiral fermions regardless of barrier height
    or width
  - Complete suppression T=0 at normal incidence for spin-1 chiral fermions (bilayer) above a critical
    barrier width
  - Resonant transmission peaks at specific off-normal angles satisfying constructive Fabry-Perot condition
  conflicts_with:
  - Systems lacking charge-conjugation symmetry between electron and hole branches (e.g., Schrödinger
    2DEGs)
  - Barriers with atomic-scale roughness that induce intervalley scattering and break pseudospin conservation
  - Regimes where the linear dispersion approximation fails (energies far from the band-crossing point)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: chiral_symmetry_transmission_control
  abstract_form: 'A conserved directional quantum number (chirality) locked to momentum in a linear-dispersion
    two-component

    system enforces perfect wave-transmission through a potential barrier at normal incidence by aligning
    the

    internal degrees of freedom of incident and transmitted states, eliminating backscattering.

    '
  before_state: 'A two-component wave system with a conical (linear) energy spectrum where quasiparticle
    pseudospin is

    rigidly locked parallel (or antiparallel) to momentum direction, and where a potential barrier separates

    two regions with inverted carrier type (electron-like outside, hole-like inside).

    '
  obstacle: 'In conventional (non-chiral) quantum systems, wave transmission through a high potential
    barrier decays

    exponentially with barrier width because the internal degrees of freedom of incident and transmitted
    states

    are mismatched, forcing backscattering; no symmetry aligns the two regions'' quantum numbers to permit

    unimpeded passage.

    '
  transformation: 'Exploit the chirality constraint (projection of pseudospin onto momentum direction)
    as a selection rule at

    the barrier interface: at normal incidence the pseudospin directions of incident electron and transmitted

    hole states match exactly, yielding unit transmission regardless of barrier height or width; at oblique

    incidence the mismatch introduces a cos^2(phi) suppression factor, producing strong angular anisotropy.

    '
  invariant_exploited: 'Chirality (the projection of pseudospin onto the direction of motion) is conserved
    across the barrier

    interface because the barrier potential is scalar (diagonal in sublattice/pseudospin space) and does
    not

    couple the two components; this conservation acts as an exact selection rule that forbids backscattering

    at normal incidence.

    '
  cost_paid: 'Perfect transmission is restricted to a single incidence angle (normal); all off-normal
    angles suffer

    suppressed transmission scaling as cos^2(phi), so the operator trades isotropic transparency for extreme

    angular selectivity. Additionally, the effect requires barriers smooth on the scale of the Fermi wavelength;

    atomic-scale disorder breaks sublattice symmetry and destroys the chirality selection rule.

    '
  preconditions:
  - Linear (conical) energy dispersion with a two-component pseudospin locked to momentum (massless Dirac
    fermions)
  - Scalar (pseudospin-diagonal) barrier potential that preserves sublattice/chirality quantum number
  - Barrier smoothness on the scale of the Fermi wavelength to prevent intervalley scattering
  - Charge-conjugation symmetry between electron and hole branches of the spectrum
  failure_modes:
  - In bilayer graphene (spin-1 chirality), normal-incidence transmission vanishes (T=0) instead of being
    perfect, inverting the effect
  - Atomic-scale disorder or sharp barriers break sublattice symmetry, enabling intervalley scattering
    and destroying chirality conservation
  - At energies far from the band-crossing point where the linear dispersion approximation fails, the
    Dirac-like matching breaks down
  - In systems without charge-conjugation symmetry (e.g., Schrödinger electrons), the electron-hole matching
    at the interface is impossible and transmission decays exponentially
sources:
- id: W2068824512
  title: Chiral tunnelling and the Klein paradox in graphene
  url: https://doi.org/10.1038/nphys384
solves:
- P-chiral-tunnelling-and-the-klein-paradox-in-graphene
uses:
- linear-dispersion-dirac-fermion-mapping
- pseudospin-momentum-chirality-locking
- electrostatic-potential-barrier-engineering
breaks_obstacle:
- relativistic-barrier-tunneling-energy-scale-inaccessibility
- charge-conjugation-symmetry-absence-in-nonrelativistic-systems
- exponential-transmission-suppression-in-schrodinger-tunneling
depends_on: []
combines_with:
- W2119882629
- W2136334331
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 61.22
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The Klein paradox—unimpeded penetration of relativistic particles through high and wide potential barriers—can be tested in a condensed-matter experiment using electrostatic barriers in single- and bi-layer graphene, where the chiral nature of quasiparticles makes quantum tunneling highly anisotropic [s:001].
- **The Trick:** Graphene's crystal structure (two equivalent carbon sublattices A and B) produces a conical energy spectrum with linear dispersion $E = \hbar k v_F$, so quasiparticles behave as massless Dirac fermions whose pseudospin is locked to momentum direction, enabling perfect transmission at normal incidence regardless of barrier height [s:003][s:005].
- **Counterfactual:** Without chirality (e.g., in a non-chiral zero-gap semiconductor), transmission probability decays exponentially with barrier width even when electronic states exist inside the barrier, eliminating the Klein paradox entirely [s:010].

## 1. What Was the Problem?
The Klein paradox describes a counterintuitive relativistic process where an incoming electron penetrates a potential barrier when its height $V_0$ exceeds twice the electron's rest energy $mc^2$, with transmission probability $T$ depending only weakly on barrier height and approaching perfect transparency for very high barriers [s:002]. This phenomenon arises because a sufficiently strong potential, repulsive for electrons, becomes attractive for positrons, creating positron states inside the barrier that align in energy with electron continuum states outside [s:002]. Direct tests of the Klein paradox using elementary particles had proved impossible due to the extreme energies required [s:001]. The bottleneck was finding a physical system where quasiparticles accurately mimic Dirac fermions at experimentally accessible energy scales, allowing electrostatic barriers to be fabricated and measured [s:001][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Particle-physics tests of the Klein paradox required potential barriers exceeding $2mc^2$, energies far beyond what accelerators could produce in controlled tunneling geometries [s:001][s:002]. Conventional nonrelativistic tunneling showed exponential decay of $T$ with increasing $V_0$, making the relativistic effect invisible [s:002]. In condensed matter, normal 2D electron systems obey the Schrödinger equation rather than the Dirac equation, so they lack the charge-conjugation symmetry essential for Klein tunneling [s:003][s:012]. Without massless Dirac fermions whose pseudospin aligns with momentum, wavefunction matching across a barrier cannot produce perfect transmission, and backscattering remains allowed [s:012][s:013].

## 3. What Solution Worked
Graphene's crystal structure—two equivalent carbon sublattices A and B—produces quantum mechanical hopping that forms two cosine-like energy bands intersecting near Brillouin zone edges, yielding a conical energy spectrum with linear dispersion $E = \hbar k v_F$ [s:003]. Charge carriers are described by a Dirac-like Hamiltonian $H_0 = \hbar v_F (\sigma \cdot \mathbf{k})$ with Pauli matrices $\sigma$, accurately mimicking massless Dirac fermions [s:003]. The pseudospin $\sigma$ points parallel to momentum for electrons and antiparallel for holes on the same spectral branch, introducing chirality as the projection of pseudospin onto the direction of motion [s:005]. By fabricating electrostatic $p$-$n$ junctions via local gates, tunneling experiments analogous to Klein's original analysis become feasible at meV energy scales [s:001][s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Graphene's two-sublattice crystal structure produces a linear energy spectrum $E = \hbar k v_F$ with $v_F \approx 10^6$ ms$^{-1}$, making quasiparticles behave as massless relativistic particles [s:003].
2. The Dirac-like Hamiltonian $H_0 = \hbar v_F (\sigma \cdot \mathbf{k})$ governs charge carriers, with pseudospin $\sigma$ locked parallel to momentum for electrons and antiparallel for holes on the same spectral branch [s:003][s:005].
3. Chirality—defined as the projection of pseudospin onto the direction of motion—is positive for electrons and negative for holes, creating a built-in symmetry between electron and hole parts of the spectrum [s:005].
4. At a $p$-$n$ junction with barrier height $V_0$, electrons outside transform into holes inside the barrier; pseudospin conservation requires matching directions of $\sigma$ across the interface [s:005][s:007].
5. For normally incident electrons ($\phi = 0$), the pseudospin directions match perfectly, yielding perfect transmission $T = 1$ regardless of barrier height—a direct manifestation of the Klein paradox [s:007][s:011].
6. The transmission probability for high barriers simplifies to $T = \cos^2\phi / [1 - \sin^2\phi \cos^2(q_x D)]$, showing strong angular anisotropy with perfect transmission only at normal incidence [s:006].
7. In bilayer graphene with massive chiral fermions (chirality resembling spin 1), normally incident electrons are completely reflected ($T = 0$), providing a dramatic contrast that confirms the role of chirality [s:011][s:012].

## 5. Concrete Walkthrough / Core Equation
Consider normally incident electrons ($\phi = 0$) through a high barrier ($V_0 \gg E$) in single-layer graphene. The transmission probability formula from Eq. (5) is $T = \cos^2\phi / [1 - \sin^2\phi \cos^2(q_x D)]$ [s:006]. At normal incidence, $\phi = 0$, so $\cos^2\phi = 1$ and $\sin^2\phi = 0$, giving $T = 1/[1 - 0] = 1$ regardless of barrier width $D$ or height $V_0$ [d:toy_check]. This perfect transmission is the Klein paradox in graphene.

```python
# [d:toy_check]
import numpy as np

# Test normal incidence transmission for single-layer graphene
# Formula: T = cos^2(phi) / [1 - sin^2(phi) * cos^2(q_x * D)]
phi = 0.0  # normal incidence
q_x_D = 5.0  # arbitrary phase (barrier width × wavevector)

T = np.cos(phi)**2 / (1 - np.sin(phi)**2 * np.cos(q_x_D)**2)

# Verify perfect transmission at normal incidence
assert np.isclose(T, 1.0), f"Expected T=1.0, got {T}"

# Test off-normal incidence shows suppression
phi_off = np.pi/6  # 30 degrees
T_off = np.cos(phi_off)**2 / (1 - np.sin(phi_off)**2 * np.cos(q_x_D)**2)
assert T_off < 1.0, f"Off-normal transmission should be < 1, got {T_off}"
```

## 6. Verification & Where It Breaks
The theoretical predictions are verified experimentally through graphene's crystal structure producing the linear spectrum, confirmed by measuring energy-dependent cyclotron mass and observing the relativistic analogue of the integer quantum Hall effect [s:003]. The angular dependence of transmission shows pronounced resonances at specific incident angles where $T$ approaches unity, with perfect transmission at normal incidence for single-layer graphene [s:007]. However, perfect transmission breaks down for bilayer graphene, where massive chiral fermions with spin-1-like chirality exhibit complete reflection ($T = 0$) at normal incidence for sufficiently wide barriers $D > \lambda$ [s:011][s:012]. The effect also requires barriers smooth on the atomic scale; disorder-induced electron and hole puddles percolate rather than localize, suppressing localization and contributing to minimal conductivity $\approx e^2/h$ observed experimentally [s:013]. For bilayer graphene FETs, the exponential decay of tunneling current with barrier width offers a route to higher on-off ratios compared to single-layer graphene, where the conducting channel cannot be pinched off [s:014].
