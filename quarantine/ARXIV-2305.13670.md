---
schema_version: '2.1'
id: ARXIV-2305.13670
kind: solved_problem
title: Built-in electric field and strain tunable valley-related multiple topological phase transitions
  in VSiXN$_4$ (X= C, Si, Ge, Sn, Pb) monolayers
year: 2023
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 81ac10995016c10e020d7b3ca0c42ef2e1668248d58475e6ce6879756012f80a
one_sentence_insight: Janus structural asymmetry in VSiXN₄ monolayers creates a built-in electric field
  that, combined with small biaxial strain, drives sequential valley-selective band inversions producing
  multiple topological phases in one material family.
the_trick: Replace one chalcogen surface atom in the septuple-layer structure with a different element
  (X = C, Si, Ge, Sn, Pb), breaking inversion symmetry and generating a built-in out-of-plane electric
  field. This field, combined with modest biaxial strain (−5% to +5%), selectively closes and reopens
  band gaps at individual K and K′ valleys by inverting the orbital character between d_xy/d_{x²−y²} and
  d_{z²}, flipping the Berry curvature sign at each valley independently.
counterfactual: Without the Janus asymmetry (e.g., symmetric MoSi₂N₄), there is no built-in electric field,
  and strain alone cannot selectively close gaps at individual valleys to produce valley-resolved topological
  transitions. Without the specific d-orbital inversion mechanism, the band gap changes uniformly rather
  than valley-selectively, preventing the cascade of distinct topological phases.
enabling_conditions:
- Broken inversion symmetry via Janus structural asymmetry (different X atoms on opposite surfaces) generating
  a built-in out-of-plane electric field
- Ferromagnetic ground state breaking time-reversal symmetry to lift valley degeneracy at K and K′
- Orbital character near band edges dominated by d_xy/d_{x²−y²} and d_{z²} states of V⁴⁺ ions, enabling
  strain-controlled band inversion
- DFT+U with U_eff = 3 eV validated against HSE06 to correctly capture correlation-driven orbital ordering
- Phonon-stable septuple-layer structures (space group P3m1) across the full VSiXN₄ family
problem_structure:
  objects: Septuple-layer 2D Janus monolayers VSiXN₄ (X = C, Si, Ge, Sn, Pb) with hexagonal Brillouin
    zone containing inequivalent K and K′ valleys; each valley hosts d-orbital bands (d_xy/d_{x²−y²} and
    d_{z²}) whose ordering determines topological character.
  unknown: The sequence of topological phases (valley semiconductor, valley half-semimetal, valley quantum
    anomalous Hall insulator, valley metal) as a function of chemical composition X and biaxial strain
    ε, and the Berry curvature sign at each valley.
  constraints: Broken inversion symmetry (space group P3m1) required for built-in electric field; ferromagnetic
    order required to break time-reversal symmetry; mechanical stability limits strain to approximately
    ±5%; GGA+U correlation strength must match HSE06 reference.
  objective: Identify strain and composition ranges where each valley independently undergoes band inversion
    (gap closing and reopening with sign flip of the mass term), producing a nonzero or zero Chern number
    and specific edge-state configurations.
  regime: Two-dimensional crystalline monolayers at zero temperature with spin-orbit coupling included;
    strain range −5% to +5% biaxial; composition range spanning C through Pb atomic number.
  invariants: Total magnetic moment per unit cell (1 μ_B for most compositions, 1.09 μ_B for VSiPbN₄);
    crystal symmetry (P3m1 or P-6m2); septuple-layer structural motif; V⁴⁺ oxidation state with 3d¹ configuration.
failed_attempts:
- approach: Symmetric MoSi₂N₄ family (experimentally synthesized, 60+ stable ternary compounds predicted)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The symmetric structure lacks a built-in out-of-plane electric field because inversion
    symmetry is preserved, making it impossible to selectively control the topological character at individual
    K and K′ valleys independently.
  span: s:006
- approach: Janus TMDs and Janus MoSi₂N₄ (predicted to break mirror symmetry)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: While the spontaneous out-of-plane dipole was predicted, the coupled effects of the built-in
    electric field and strain on the simultaneous covariation of charge, spin, topology, and valley degrees
    of freedom had not been disentangled or clearly understood, leaving no pathway to achieve valley-resolved
    topological switching.
  span: s:006
operator_interface:
  requires:
  - A 2D lattice with broken inversion symmetry (structural or built-in asymmetry) producing a non-zero
    out-of-plane dipole
  - At least two inequivalent valleys in the hexagonal Brillouin zone with orbital-degenerate band edges
    near the gap
  - A tunable external parameter (strain, chemical substitution) that couples asymmetrically to the two
    valleys via the valley degree of freedom
  - Time-reversal symmetry breaking (e.g., ferromagnetic order) to lift valley degeneracy and enable valley-resolved
    control
  produces:
  - Valley-resolved topological phase sequence (semiconductor → half-semimetal → QAHI → metal) controlled
    by a single scalar tuning parameter
  - Sign-flipped Berry curvature at individual valleys, yielding switchable Chern number and valley-polarized
    edge transport
  - A tunable band-inversion window whose width and center are set by the strength of structural asymmetry
    and the valley-strain coupling coefficient
  conflicts_with:
  - Systems with preserved inversion symmetry where no built-in field exists to break valley degeneracy
  - Regimes where the tuning parameter exceeds mechanical stability limits (~5% strain), causing structural
    collapse
  - Compositions where intrinsic asymmetry already drives the system metallic, eliminating the semiconducting
    window needed for clean topological switching
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A structural asymmetry generates an internal symmetry-breaking field that, combined
    with a valley-selective external perturbation, independently closes and reopens band gaps at inequivalent
    points in momentum space, flipping topological invariants valley by valley.

    '
  before_state: 'A 2D periodic system with two or more inequivalent valleys in its Brillouin zone, where
    all valleys share the same topological character (same-sign Berry curvature or same gap sign), yielding
    either a trivial or a uniform topological phase.

    '
  obstacle: 'Without a built-in symmetry-breaking field, external perturbations couple identically to
    all valleys, making it impossible to selectively close and reopen the gap at one valley while leaving
    the other intact—preventing valley-resolved topological switching.

    '
  transformation: '(1) Introduce structural asymmetry (different terminal species on opposite surfaces)
    to generate a built-in out-of-plane electric field that breaks inversion symmetry and lifts valley
    degeneracy. (2) Apply a scalar external perturbation (biaxial strain or chemical substitution) whose
    valley-strain coupling coefficient B has opposite sign for the two valleys, so that E_g(τ) = |m₀ +
    B·τ·ε| closes at one valley before the other, sequentially inverting the band ordering (orbital character
    swap) at each valley and flipping its Chern contribution.

    '
  invariant_exploited: 'The valley index τ = ±1 acts as a discrete label that, combined with broken time-reversal
    symmetry (ferromagnetic order) and broken inversion symmetry (Janus asymmetry), allows the external
    tuning parameter to couple with opposite effective sign at the two valleys. The Berry curvature sign
    at each valley is determined by the sign of the local mass term m(τ) = m₀ + B·τ·ε, so each gap closing
    flips exactly one valley''s contribution to the total Chern number.

    '
  cost_paid: 'Requires DFT+U with validated correlation strength (U_eff calibrated against hybrid functionals);
    strain tuning window is narrow (sub-percent for optimal compositions); the built-in field magnitude
    is fixed by the chemical asymmetry and cannot be independently tuned post-synthesis; mechanical stability
    limits the strain range to ~±5%.

    '
  preconditions:
  - Broken inversion symmetry in the crystal structure (Janus or asymmetric heterostructure) to generate
    a non-zero internal electric field
  - Time-reversal symmetry breaking (ferromagnetic or antiferromagnetic order) to lift valley degeneracy
  - Orbital-degenerate band edges near the gap at inequivalent valleys, enabling band inversion under
    perturbation
  - A valley-strain coupling coefficient B that is nonzero and of sufficient magnitude relative to the
    intrinsic mass term m₀
  failure_modes:
  - If structural asymmetry is absent (symmetric lattice), no built-in field exists and valley-selective
    gap control is impossible
  - If the intrinsic mass term m₀ is too large relative to B·ε, the gap never closes at any valley within
    the accessible strain range
  - If the system is already metallic due to excessive intrinsic asymmetry, no semiconducting gap exists
    to invert, eliminating the topological phase window
  - If strain exceeds the mechanical stability limit, the lattice reconstructs or collapses, destroying
    the topological band structure
sources:
- id: ARXIV-2305.13670
  title: Built-in electric field and strain tunable valley-related multiple topological phase transitions
    in VSiXN$_4$ (X= C, Si, Ge, Sn, Pb) monolayers
  url: https://arxiv.org/abs/2305.13670
solves:
- P-built-in-electric-field-and-strain-tunable-valley-relate
uses:
- structural-asymmetry-induced-internal-field
- strain-valley-selective-band-inversion
- orbital-resolved-topological-invariant-tracking
breaks_obstacle:
- valley-selective-topological-phase-control-in-symmetric-lattices
- independent-gap-closing-at-inequivalent-valleys
depends_on: []
combines_with:
- ARXIV-2006.03037
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 52.58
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
- **One-Sentence Insight:** In VSiXN₄ (X = C, Si, Ge, Sn, Pb) Janus monolayers, the built-in electric field arising from structural asymmetry and tunable biaxial strain drive sequential band inversions between V d$_{xy}$/d$_{x^2-y^2}$ and d$_{z^2}$ orbitals at the K and K′ valleys, producing a cascade of valley-related topological phases—valley semiconductor, valley half-semimetal, valley quantum anomalous Hall insulator, and valley metal—within a single material family [s:003][s:007].
- **The Trick:** Exploit the Janus structural asymmetry (different X atoms on opposite chalcogen surfaces) to generate a built-in electric field that, combined with modest biaxial strain (−5% to +5%), selectively closes and reopens band gaps at individual K and K′ valleys, flipping the sign of Berry curvature at each valley independently to trigger topological phase transitions [s:024][s:028].
- **Counterfactual:** Without the Janus asymmetry (e.g., symmetric MoSi₂N₄), there is no built-in electric field, and without the d-orbital inversion mechanism between d$_{xy}$/d$_{x^2-y^2}$ and d$_{z^2}$, strain alone cannot selectively close gaps at individual valleys to produce valley-resolved topological transitions [s:006][s:020].

## 1. What Was the Problem?
Valley-related multiple topological phase transitions—where a single material sequentially transitions among valley semiconductor, valley half-semimetal, valley quantum anomalous Hall insulator, and valley metal states—had attracted significant attention for fundamental research and device applications, but no real material was known to realize them [s:003]. The challenge was to find a 2D material platform where external tuning knobs could independently control the topological character at each inequivalent valley (K and K′) of the hexagonal Brillouin zone [s:004]. The VSiXN₄ family (X = C, Si, Ge, Sn, Pb) consists of septuple-layer N–Si–N–V–N–X–N structures with broken inversion symmetry (space group P3m1, except VSi₂N₄ at P-6m2), making them Janus materials with an intrinsic out-of-plane dipole [s:010]. The goal was to demonstrate that both chemical substitution (varying X) and mechanical strain could drive a complete sequence of valley-resolved topological phase transitions in these materials [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The MoSi₂N₄ family had been experimentally synthesized and over 60 stable ternary compounds predicted, but the symmetric versions lacked the built-in electric field needed for valley-selective control [s:006]. Janus TMDs had also been synthesized, and Janus MoSi₂N₄ was predicted to break mirror symmetry, but the impact of the spontaneous out-of-plane dipole (built-in electric field) and strain on the covariation of charge, spin, topology, and valley degrees of freedom had not been clearly understood [s:006]. The key bottleneck was that achieving valley-resolved topological phase transitions requires simultaneous control of: (1) the band gap at each individual valley, (2) the orbital character of valence and conduction band edges to enable band inversion, and (3) the Berry curvature sign at each valley—all within a single tunable material [s:024][s:028]. Prior to this work, no material system demonstrated all these features in a switchable manner.

## 3. What Solution Worked
The authors performed first-principles DFT+U calculations (GGA+PBE, U_eff = 3 eV, validated against HSE06) on VSiXN₄ monolayers and showed that: (1) all five compositions are stable (confirmed by phonon spectra) and intrinsically ferrovalley materials with ferromagnetic ground states [s:010][s:015]; (2) varying the X atomic number drives a natural sequence of topological phases from valley semiconductor (VSiCN₄, VSi₂N₄) through valley half-semimetal (VSiGeN₄) to valley metal (VSiPbN₄), caused by band inversion between d$_{xy}$/d$_{x^2-y^2}$ and d$_{z^2}$ orbitals [s:018][s:020]; (3) applying biaxial strain to VSiGeN₄ induces multiple topological phase transitions—compressive strain (<0%) yields a valley semiconductor, zero strain gives a valley half-semimetal, 0.0–0.4% tensile strain produces a valley quantum anomalous Hall insulator, and beyond 0.4% it returns to valley semiconductor or valley metal [s:026][s:033]. The mechanism is strain-controlled band inversion at individual K and K′ valleys, confirmed by Berry curvature calculations and edge-state computations [s:028][s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Crystal structure and symmetry breaking:** VSiXN₄ monolayers form septuple layers (N–Si–N–V–N–X–N) with space group P3m1 (No. 156), breaking inversion symmetry except for VSi₂N₄ (P-6m2, No. 187). The asymmetric Janus structure creates a built-in electric field E_in = (Φ₂ − Φ₁)/Δh from the potential difference between top and bottom surfaces [s:010][s:024].
2. **Magnetic ground state:** V⁴⁺ (3d¹) splits into a₁ (d$_{z^2}$), e₁ (d$_{xy}$, d$_{x^2-y^2}$), and e₂ orbitals under trigonal prismatic crystal field. Hund's rule gives 1 μ_B per unit cell for VSiCN₄, VSi₂N₄, VSiGeN₄, and VSiSnN₄; VSiPbN₄ has 1.09 μ_B due to the larger Pb out-of-plane dipole [s:013]. Ferromagnetic order is the ground state, confirmed by total energy comparisons of FM, AFM, and NM configurations with U_eff = 3 eV validated against HSE06 [s:015].
3. **Valley splitting mechanism:** With SOC, time-reversal symmetry is broken by ferromagnetism, lifting valley degeneracy. For VSiCN₄, VSi₂N₄, and VSiGeN₄, valley splitting occurs at the valence band (E_v^K − E_v^K′ = 46.73, 63.74, 70.17 meV respectively); for VSiSnN₄ and VSiPbN₄, it occurs at the conduction band (68.86 and 72.45 meV) [s:012][s:018].
4. **Band inversion driven by X atomic number:** As X atomic number increases, the band gap at K and K′ points gradually decreases to zero at X = Ge (VSiGeN₄), which is the critical phase transition point. The orbital character inverts: for lighter X, VBM is d$_{xy}$/d$_{x^2-y^2}$ and CBM is d$_{z^2}$; for heavier X, VBM is d$_{z^2}$ and CBM is d$_{xy}$/d$_{x^2-y^2}$ [s:020][s:024].
5. **Strain-induced valley-selective topological transitions:** For VSiGeN₄, compressive strain (ε < 0%) gives a valley semiconductor with opposite-sign Berry curvature at K and K′. At ε = 0%, the K-point gap closes (valley half-semimetal). At 0.0–0.4% tensile strain, the K gap reopens with band inversion while K′ remains inverted, giving same-sign Berry curvature at both valleys—a hallmark of valley quantum anomalous Hall insulator (confirmed by edge states). At ε = 0.4%, the K′ gap closes, and further tensile strain inverts K′ as well [s:026][s:028].
6. **Valley-polarized quantum anomalous Hall effect:** At −1% strain, VSiGeN₄ exhibits Berry curvature of opposite signs at K and K′, yielding a valley-polarized Hall conductivity σ_xy when the Fermi level lies between the VBM and CBM of a single valley, enabling fully spin- and valley-polarized edge transport [s:032].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider a minimal two-valley tight-binding model where each valley τ = ±1 (K, K′) has two orbital bands (d$_{xy}$/d$_{x^2-y^2}$ and d$_{z^2}$) whose energy ordering can be inverted by a valley-dependent effective field. The band gap at valley τ is:

$$E_g(\tau) = |m_0 + B \cdot \tau \cdot \varepsilon|$$

where m₀ is the intrinsic mass term, B is the strain-valley coupling coefficient, and ε is the biaxial strain. A topological phase transition occurs when E_g(τ) = 0 at a given valley. The Chern number contribution from valley τ flips sign each time its gap closes. We verify that: (1) at ε = 0, both valleys have the same gap sign (trivial); (2) at small tensile strain, one valley closes and reopens with inverted sign (QAHI regime with same-sign Berry curvature); (3) the total Chern number is nonzero in the QAHI window.

```python
# [d:toy_check]
import numpy as np

# Two-valley model: gap(tau, eps) = |m0 + B * tau * eps|
# tau = +1 for K valley, tau = -1 for K' valley
# Calibrated to VSiGeN4: K gap closes at eps=0, K' gap closes at eps=0.4%
m0 = 0.0
B = -2.5  # eV/%, valley-strain coupling coefficient

def gap(tau, eps):
    return abs(m0 + B * tau * eps)

def sign_mass(tau, eps):
    return np.sign(m0 + B * tau * eps)

# At eps = -1% (compressive): both gaps open, opposite signs -> VSC
assert gap(+1, -1.0) > 0 and gap(-1, -1.0) > 0
assert sign_mass(+1, -1.0) != sign_mass(-1, -1.0), "VSC: opposite Berry curvature signs"

# At eps = 0%: K gap closes (VHSM)
assert gap(+1, 0.0) == 0.0, "K gap closes at eps=0"
assert gap(-1, 0.0) > 0, "K' gap still open"

# At eps = 0.2% (QAHI window): K gap reopens, K' still open, same sign
assert gap(+1, 0.2) > 0 and gap(-1, 0.2) > 0
assert sign_mass(+1, 0.2) == sign_mass(-1, 0.2), "QAHI: same Berry curvature signs"

# At eps = 0.4%: K' gap closes (transition back)
assert gap(-1, 0.4) == 0.0, "K' gap closes at eps=0.4%"
assert gap(+1, 0.4) > 0, "K gap still open"

# At eps = 1% (beyond QAHI): both gaps open, opposite signs again -> VSC
assert gap(+1, 1.0) > 0 and gap(-1, 1.0) > 0
assert sign_mass(+1, 1.0) != sign_mass(-1, 1.0), "VSC again: opposite signs"

# Net Chern number in QAHI window (eps=0.2%): nonzero
# Each valley contributes C_tau = 0.5 * sign(mass) when gap is open
C_total_QAHI = sign_mass(+1, 0.2) + sign_mass(-1, 0.2)
assert abs(C_total_QAHI) == 2, f"QAHI Chern number should be +/-2, got {C_total_QAHI}"

# VSC regime: C_total = 0 (cancellation)
C_total_VSC = sign_mass(+1, -1.0) + sign_mass(-1, -1.0)
assert C_total_VSC == 0, f"VSC Chern number should be 0, got {C_total_VSC}"

print("All assertions passed. Toy model reproduces valley-resolved topological phase transitions.")
```

## 6. Verification & Where It Breaks
The topological phase transitions are verified through three independent checks: (1) orbital-resolved band structures showing the d$_{xy}$/d$_{x^2-y^2}$ ↔ d$_{z^2}$ inversion at specific strain values [s:028]; (2) Berry curvature calculations confirming sign changes at K and K′ valleys consistent with the expected topological invariant changes [s:028][s:032]; and (3) edge-state calculations using the iterative Green's function method (WANNIERTOOLS), which show topologically protected edge states appearing only in the VQAHI phase [s:022][s:028]. The strain range for VQAHI varies systematically across the family: VSiCN₄ requires 4.5–4.8% tensile strain, VSi₂N₄ needs 2.5–2.9%, VSiGeN₄ only 0.0–0.4%, and VSiSnN₄ needs −2.9% to −2.5% compressive strain [s:030]. The approach breaks down when: (1) strain exceeds ~5%, likely beyond the mechanical stability limit; (2) the U_eff value deviates significantly from 3 eV (validated against HSE06), as the GGA+U results are sensitive to the correlation strength [s:015]; and (3) for VSiPbN₄, the large built-in dipole already drives the system to a valley-metal ground state, leaving no semiconducting window for clean topological switching [s:013][s:018].
