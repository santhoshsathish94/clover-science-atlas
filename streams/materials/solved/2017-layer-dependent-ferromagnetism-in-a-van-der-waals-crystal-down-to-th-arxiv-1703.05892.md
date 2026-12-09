---
schema_version: '2.1'
id: ARXIV-1703.05892
kind: solved_problem
title: Layer-dependent ferromagnetism in a van der Waals crystal down to the monolayer
  limit
year: 2017
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-sa
source_sha256: 9482da207a74e42e42b6f8e9d1f22c02f52d63f7e0c9b1583d01a07773640fa3
one_sentence_insight: Monolayer CrI₃ is a true two-dimensional Ising ferromagnet with
  out-of-plane spins and a 45 K Curie temperature, proving intrinsic magnetic order
  survives at the atomically thin limit.
the_trick: Mechanically exfoliate van der Waals-bonded CrI₃ flakes to monolayer thickness
  on SiO₂/Si and probe them with polar magneto-optical Kerr effect microscopy, exploiting
  the material's intrinsic magnetocrystalline anisotropy—arising from reduced crystal
  symmetry of the honeycomb lattice—to lock spins out-of-plane without any substrate-induced
  symmetry breaking. This anisotropy circumvents the Mermin-Wagner prohibition on
  2D magnetic order by making the system an Ising magnet rather than an isotropic
  Heisenberg magnet.
counterfactual: Without intrinsic magnetocrystalline anisotropy, the easy axis would
  depend on substrate properties and interface quality, so an isolated free-standing
  monolayer would lose its magnetic ground state entirely. Epitaxial growth approaches
  would instead suffer from complex magnetization reorientations driven by lattice
  strain and reconstruction.
enabling_conditions:
- CrI₃ possesses intrinsic magnetocrystalline anisotropy from its reduced crystal
  symmetry (edge-sharing CrI₆ octahedra in a honeycomb lattice), providing an out-of-plane
  easy axis independent of substrate.
- Weak van der Waals interlayer bonding allows clean mechanical exfoliation down to
  monolayer while preserving the single-crystal magnetic ground state.
- Polar MOKE microscopy with dual-frequency lock-in detection (800 Hz chopping, 100.2
  kHz photoelastic modulation) achieves sufficient sensitivity to resolve Kerr rotation
  from atomically thin flakes on a thin-film-interference substrate.
- Quantitative optical contrast fitting via Fresnel multilayer reflection model enables
  reliable layer-number identification of monolayer vs. bilayer vs. trilayer flakes.
problem_structure:
  objects: Layered van der Waals magnetic crystals (CrI₃) with Cr³⁺ ions in edge-sharing
    octahedral coordination forming a 2D honeycomb lattice; few-layer flakes on SiO₂/Si
    substrates; circularly polarized light interacting with the magneto-optical dielectric
    tensor.
  unknown: Whether long-range ferromagnetic order persists in the monolayer limit,
    the orientation of the easy magnetization axis (in-plane vs. out-of-plane), the
    layer-dependent magnetic ground state (ferromagnetic vs. antiferromagnetic interlayer
    coupling), and the Curie temperature as a function of layer number.
  constraints: The Mermin-Wagner theorem forbids long-range magnetic order in a 2D
    isotropic Heisenberg model at finite temperature; magnetic anisotropy is required
    to break this prohibition. The substrate introduces thin-film interference that
    complicates optical readout. The van der Waals interaction with the substrate
    must be weak enough not to alter the intrinsic magnetic ground state.
  objective: Demonstrate and confirm intrinsic ferromagnetic hysteresis with out-of-plane
    Ising character in a true 2D crystal down to the monolayer limit, and map the
    layer-dependent magnetic phase diagram.
  regime: Two-dimensional atomically thin limit (1–3 layers) at cryogenic temperatures
    (15 K measurement base, Curie temperatures 45–61 K); weakly coupled van der Waals
    magnets where interlayer exchange is comparable to intralayer exchange.
  invariants: The intralayer ferromagnetic exchange coupling within each CrI₃ layer
    is preserved regardless of layer number. The out-of-plane magnetocrystalline anisotropy
    is an intrinsic bulk property of the crystal symmetry, not induced by substrate
    or strain. The Cr³⁺ honeycomb lattice geometry and ionic coordination remain unchanged
    upon exfoliation.
failed_attempts:
- approach: Substrate-induced or interface-induced anisotropy in ultrathin metallic
    films
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The easy axis in ultrathin metallic films originates from symmetry
    reduction at the interface or surface, which hinges entirely on substrate properties
    and interface quality; this substrate-dependent anisotropy does not generalize
    to isolated free-standing monolayers and cannot be attributed to intrinsic material
    properties.
  span: s:005
- approach: Epitaxial growth of magnetic thin films on crystalline substrates
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Epitaxial lattice reconstruction and strain at the film-substrate
    interface induce complex, discontinuous magnetization reorientations that obscure
    whether the magnetic ground state is intrinsic to the material or an artifact
    of the growth template.
  span: s:005
- approach: General exploration of 2D materials for electronic properties without
    targeting intrinsic magnetism
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior to this work, extensive exploration of 2D materials (spin-valley
    semiconductors, Ising superconductors, Mott insulators, topological semi-metals)
    had been conducted, but no 2D crystal with intrinsic magnetism had been identified
    or demonstrated, leaving the key observable—long-range ferromagnetic order in
    a 2D crystal—unmeasured.
  span: s:004
operator_interface:
  requires:
  - A layered crystal whose reduced in-plane symmetry at the monolayer limit generates
    intrinsic magnetocrystalline anisotropy (or equivalent symmetry-breaking order
    parameter) strong enough to defeat thermal-fluctuation destruction of long-range
    order
  - A substrate with known optical constants enabling quantitative Fresnel-based layer
    identification of exfoliated flakes
  - A magneto-optical or equivalent symmetry-sensitive probe capable of resolving
    hysteresis in atomically thin samples on a thin-film-interference background
  produces:
  - Confirmed layer-resolved long-range ordered phase (ferromagnetic or otherwise)
    persisting to the monolayer limit, with quantified critical temperature and coercive
    field
  - A layer-dependent phase diagram (e.g., FM/AFM interlayer coupling as a function
    of layer parity) extractable from the same optical probe
  conflicts_with:
  - Materials lacking intrinsic magnetocrystalline anisotropy, where the easy axis
    is substrate- or interface-dependent and does not survive isolation as a free-standing
    monolayer
  - Systems where epitaxial strain or lattice reconstruction induces competing magnetic
    anisotropy reorientations that mask the intrinsic ground state
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Confining a long-range-ordered many-body system from bulk to its
    atomically thin limit preserves the ordered phase by exploiting intrinsic symmetry
    reduction at the reduced-dimensionality boundary, which supplies an anisotropy
    term that defeats the thermal-fluctuation theorem forbidding order in the isotropic
    low-dimensional limit.

    '
  before_state: 'A three-dimensionally ordered many-body system whose long-range order
    is destroyed in the isotropic two-dimensional limit by thermal fluctuations (Mermin-Wagner-type
    obstruction), with no known material exhibiting intrinsic order at the monolayer
    limit.

    '
  obstacle: 'A fundamental no-go theorem prohibits spontaneous symmetry breaking in
    the isotropic 2D limit; prior approaches relied on substrate- or interface-induced
    symmetry breaking that does not generalize to isolated free-standing monolayers
    and is sensitive to interface quality and epitaxial strain.

    '
  transformation: 'Mechanically isolate the material to its atomically thin limit,
    where the reduced crystal symmetry of the layered structure generates an intrinsic
    anisotropy energy that lifts the continuous-symmetry degeneracy, reducing the
    effective order-parameter space to a discrete (Ising-like) manifold that is immune
    to the thermal-fluctuation no-go theorem; then detect the resulting ordered phase
    via a symmetry-sensitive optical probe calibrated against a quantitative thin-film
    interference model for layer identification.

    '
  invariant_exploited: 'The discrete symmetry of the order parameter (Ising up-down
    degeneracy) is preserved under dimensional confinement because the intrinsic magnetocrystalline
    anisotropy—rooted in the crystal-field symmetry of the reduced-dimensional lattice—scales
    favorably relative to thermal energy as thickness decreases, unlike interface-induced
    anisotropy which vanishes upon isolation.

    '
  cost_paid: 'The critical temperature is reduced relative to the bulk (45 K vs 61
    K for monolayer vs bulk), reflecting the reduced phase-space for ordering; the
    optical signal is weak (milliradian-scale Kerr rotation) requiring high-stability
    dual-frequency lock-in detection; and the thin-film interference model is only
    qualitative, not quantitative, for layer-dependent magnetization.

    '
  preconditions:
  - The material must be layered with weak van der Waals interlayer coupling, enabling
    mechanical isolation to the monolayer limit without bond scission
  - The crystal structure at the monolayer limit must possess a point-group symmetry
    that generates a nonzero magnetocrystalline (or equivalent) anisotropy constant
  - A non-destructive, symmetry-sensitive probe with sufficient signal-to-noise to
    resolve hysteresis in atomically thin samples on a known substrate must be available
  failure_modes:
  - If the material lacks intrinsic magnetocrystalline anisotropy at the monolayer
    limit, the easy axis becomes substrate-dependent and the ordered phase is not
    intrinsic to the isolated layer
  - If epitaxial strain or lattice reconstruction from growth on a substrate induces
    competing anisotropy, the measured ordered phase may reflect the substrate-constrained
    state rather than the intrinsic monolayer ground state
  - If the anisotropy energy is too weak relative to thermal energy even in the Ising
    limit, the critical temperature drops to zero and no long-range order survives
    at any finite temperature
sources:
- id: ARXIV-1703.05892
  title: Layer-dependent ferromagnetism in a van der Waals crystal down to the monolayer
    limit
  url: https://doi.org/10.1038/nature22391
solves:
- P-layer-dependent-ferromagnetism-in-a-van-der-waals-crysta
uses:
- magneto-optical-probe-of-ordered-phase
- mechanical-exfoliation-to-atomically-thin-limit
- optical-contrast-layer-identification
breaks_obstacle:
- absence-of-intrinsic-2d-magnetism
- substrate-dependent-anisotropy-instability
- thin-film-interference-complicates-optical-detection
depends_on: []
combines_with:
- W2017871657
- W2136334331
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 56.13
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-19
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Monolayer CrI₃ is an Ising ferromagnet with out-of-plane spin orientation and a Curie temperature of 45 K, demonstrating that intrinsic long-range magnetic order survives in a true two-dimensional van der Waals crystal [s:004].
- **The Trick:** Use magneto-optical Kerr effect (MOKE) microscopy on mechanically exfoliated few-layer CrI₃ flakes on SiO₂/Si, where intrinsic magnetocrystalline anisotropy from the reduced crystal symmetry of the layered structure provides an out-of-plane easy axis without requiring substrate-induced symmetry breaking [s:005][s:006].
- **Counterfactual:** Without intrinsic magnetocrystalline anisotropy—relying instead on interface-induced anisotropy in ultrathin metallic films—the monolayer would lose its magnetic ground state because the easy axis would depend on substrate properties and interface quality [s:005].

## 1. What Was the Problem?
Despite the rapid growth of two-dimensional materials encompassing spin-valley coupled semiconductors, Ising superconductors, possible Mott insulators, and topological semi-metals, there was no 2D crystal with intrinsic magnetism [s:004]. Intrinsic 2D magnetism would enable technologies such as sensing, information processing, and data storage [s:004]. The theoretical obstacle is the Mermin-Wagner theorem, which prohibits magnetic order in the 2D isotropic Heisenberg model at finite temperatures [s:004]. Magnetic anisotropy removes this restriction and enables, for instance, the occurrence of 2D Ising ferromagnetism [s:004]. The challenge was to identify a layered material whose reduced crystal symmetry provides sufficient magnetocrystalline anisotropy to sustain ferromagnetic ordering down to the monolayer limit, and to detect and confirm that ordering experimentally [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
In ultrathin metallic films, an easy-axis can originate from symmetry reduction at the interface or surface, but this hinges on substrate properties and interface quality [s:005]. Such substrate-dependent anisotropy does not generalize to isolated free-standing monolayers. Epitaxial growth approaches suffer from complex magnetization reorientations induced by epitaxial lattice reconstruction and strain [s:005]. Prior to this work, no 2D crystal with intrinsic magnetism had been demonstrated, despite extensive exploration of 2D materials for electronic properties [s:004]. The bottleneck was twofold: (1) identifying a layered material with intrinsic magnetocrystalline anisotropy strong enough to overcome Mermin-Wagner fluctuations in the monolayer limit, and (2) developing a measurement technique sensitive enough to detect ferromagnetic hysteresis in atomically thin flakes on a substrate where thin-film interference complicates the optical signal [s:006][s:007].

## 3. What Solution Worked
The authors used chromium triiodide (CrI₃), a layered van der Waals magnet whose Cr³⁺ ions are coordinated to six I⁻ ions forming edge-sharing octahedra arranged in a hexagonal honeycomb lattice [s:013]. Bulk CrI₃ crystals were grown by vapor transport in a sealed ampoule over 7 days [s:009]. Few-layer flakes were mechanically exfoliated onto SiO₂/Si substrates and identified by quantitative optical contrast fitting using Fresnel equations [s:024][s:027]. Polar MOKE microscopy at 15 K in Faraday geometry detected ferromagnetic hysteresis loops with nonzero remanent Kerr rotation in monolayer CrI₃, confirming out-of-plane Ising ferromagnetism [s:006][s:014]. The Curie temperature of monolayer CrI₃ was measured at 45 K, only slightly lower than the 61 K of bulk [s:004][s:022]. Bilayer CrI₃ showed an antiferromagnetic ground state with compensation of out-of-plane magnetization, while trilayer returned to ferromagnetic behavior [s:007][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Crystal growth:** Cr and I₂ in a 1:3 ratio were sealed under vacuum in a silica ampoule and grown over 7 days in a three-zone furnace (source at 650 °C, middle at 550 °C, third zone at 600 °C), yielding lustrous hexagonal platelets [s:009].
2. **Exfoliation and layer identification:** Flakes were mechanically exfoliated onto 285 nm SiO₂/Si. Layer number was determined by fitting optical contrast at 631 nm illumination to a Fresnel multilayer reflection model using the complex refractive index of CrI₃ derived from Kramers-Kronig analysis of reflectivity data [s:024][s:025][s:027].
3. **MOKE measurement setup:** A 633 nm HeNe laser, mechanically chopped at 800 Hz and modulated by a photoelastic modulator at 100.2 kHz, illuminated the sample in a 7 T superconducting magnet at 15 K. Lock-in detection at both frequencies extracted the Kerr rotation θK normalized to laser intensity [s:010][s:019].
4. **Monolayer ferromagnetism confirmed:** Twelve monolayer samples showed consistent remanent θK of about 5 ± 2 mrad at zero field, with coercive fields around 50 mT, confirming out-of-plane Ising ferromagnetism [s:006].
5. **Layer-dependent magnetic ordering:** Bilayer CrI₃ showed suppressed Kerr signal at zero field (antiferromagnetic interlayer coupling), with a sharp jump to a ferromagnetic state above ±0.65 T where saturation θK reached 40 ± 10 mrad [s:007]. Trilayer recovered ferromagnetic behavior with a larger remanent signal than monolayer [s:015][s:020].
6. **Substrate independence verified:** The weak layer dependence of Tc implied negligible substrate effects, confirming that exfoliated CrI₃ flakes behave as isolated single crystals [s:007].

## 5. Concrete Walkthrough / Core Equation
The Kerr rotation θK arises from circular birefringence: linearly polarized light decomposes into right-circularly polarized (RCP) and left-circularly polarized (LCP) components, and a phase difference between them rotates the polarization axis [s:028]. For a magnetic material with out-of-plane magnetization M, the dielectric tensor has off-diagonal elements proportional to the Voigt constant Q times M [s:030]. The eigenvalues for RCP and LCP are ñ± = √(ε̃ₓₓ ± QM) [s:030]. The Kerr rotation is θK = arg(r̃₊) − arg(r̃₋), where r̃± are the Fresnel reflection coefficients for circular polarizations [s:029]. Below we verify the eigenvalue relation numerically. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Complex dielectric tensor for out-of-plane magnetized CrI3
# From Eq. (6) and (7) in the paper [s:030]
eps_xx = 4.0 + 0.5j          # complex diagonal component (n^2 - kappa^2 - 2ikn)
QM = 0.3 + 0.05j              # complex Voigt constant times magnetization M

# Eigenvalues of the dielectric tensor for RCP and LCP
n_plus = np.sqrt(eps_xx + QM)   # Eq. (7): n_+ = sqrt(eps_xx + QM)
n_minus = np.sqrt(eps_xx - QM)  # Eq. (7): n_- = sqrt(eps_xx - QM)

# Verify: n_+^2 - n_-^2 should equal 2*QM
lhs = n_plus**2 - n_minus**2
rhs = 2.0 * QM
assert np.isclose(lhs, rhs), f"Eigenvalue identity failed: {lhs} vs {rhs}"

# Verify: n_+^2 + n_-^2 should equal 2*eps_xx
lhs2 = n_plus**2 + n_minus**2
rhs2 = 2.0 * eps_xx
assert np.isclose(lhs2, rhs2), f"Sum identity failed: {lhs2} vs {rhs2}"
```

[d:toy_check]

## 6. Verification & Where It Breaks
The ferromagnetic hysteresis in monolayer CrI₃ was verified across 12 independent samples with consistent remanent Kerr rotation of about 5 ± 2 mrad [s:006]. The bulk Curie temperature of 61 K was confirmed by SQUID magnetometry with a criticality fit yielding Ising universality class (β = 0.125) [s:022]. The layer assignment was cross-checked by AFM step heights (1.5 nm for bilayer, 2.2 nm for trilayer) [s:018] and by graphite encapsulation preserving the MOKE signal [s:018]. The thin-film interference model for Kerr rotation qualitatively describes the large increase in θK from monolayer to trilayer and the negative θK at positive field for bulk, but does not incorporate layer-dependent magnetization quantitatively [s:031]. The bilayer antiferromagnetic ground state was confirmed across all ten bilayer samples measured [s:007]. The approach breaks down for materials lacking intrinsic magnetocrystalline anisotropy, where substrate-induced effects would dominate and the weak van der Waals interaction with the substrate would not suffice to isolate the intrinsic magnetic ground state [s:005].
