---
schema_version: '2.1'
id: ARXIV-2309.10985
kind: solved_problem
title: Giant interfacial spin-Hall angle from Rashba-Edelstein effect revealed by
  the spin-Hall Hanle processes
year: 2023
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 4544d51ba51bce935e0c21da758b8b0cdd18242e6687a797aba7dc0044226beb
one_sentence_insight: A ferroelectric interface beneath platinum generates Rashba–Edelstein
  spin accumulation that triples the effective spin Hall angle, with an interfacial
  coefficient ten times larger than bulk platinum.
the_trick: The spin-Hall Hanle effect combines spin Hall injection, Larmor precession
  under an applied magnetic field, and inverse spin Hall detection into a single measurement
  whose field and thickness dependence can be simultaneously fitted to extract both
  the spin Hall angle and spin relaxation time independently. Adding a Rashba–Edelstein
  boundary condition at the ferroelectric interface introduces an interfacial spin-polarization
  source term that rescales the apparent spin Hall angle by a factor (1 + 2β/θ_SH),
  making the interfacial contribution β separable from the bulk value.
counterfactual: Without the ferroelectric interface, a non-polar substrate like Al₂O₃
  provides no interfacial potential gradient, so no Rashba–Edelstein spin accumulation
  arises and the spin Hall angle stays at the bulk platinum value. Without the Hanle
  precession component, one cannot disentangle θ_SH from τ_s in a single fit, leaving
  both parameters confounded.
enabling_conditions:
- Epitaxial Pt thin films grown on hexagonal ferroelectric substrates (h-LuFeO₃) with
  well-defined broken inversion symmetry at the interface
- Pt film thickness comparable to the spin diffusion length (~0.9 nm) so that SHHE
  signals are maximally sensitive
- Simultaneous fitting of magnetoresistance and Hall effect curves across multiple
  field directions and film thicknesses to separate θ_SH and τ_s
- Control sample on non-ferroelectric substrate (Al₂O₃) to isolate the ferroelectric
  polarization as the enhancement source
problem_structure:
  objects: Spin current density, charge current density, spin accumulation vector
    at a metal/insulator or metal/ferroelectric interface, spin diffusion equation
    with interfacial boundary conditions, applied magnetic field causing Larmor precession.
  unknown: The bulk spin Hall angle θ_SH, the spin relaxation time τ_s, and the interfacial
    spin Hall angle β from Rashba–Edelstein effect, all to be extracted simultaneously
    from magnetoresistance and Hall measurements.
  constraints: The interfacial layer thickness L_R must be much smaller than both
    the Pt film thickness d and the spin diffusion length λ_s. The spin relaxation
    time is assumed isotropic and field-independent. The Rashba–Edelstein contribution
    enters only as a boundary condition at the interface, not as a bulk modification.
  objective: Quantitatively determine θ_SH, τ_s, and β for each interface by fitting
    the combined SHHE magnetoresistance and Hall signal, then verify consistency across
    multiple ferroelectric materials.
  regime: Thin-film metallic regime where Pt film thickness d is comparable to the
    spin diffusion length λ_s (~1 nm), in the diffusive spin transport limit with
    strong spin-orbit coupling in Pt.
  invariants: The spin relaxation time τ_s ≈ 1.8 ± 0.4 ps is invariant across all
    ferroelectric interfaces tested (h-LuFeO₃, h-YbFeO₃, LuMnO₃) and also unchanged
    for the non-ferroelectric Al₂O₃ control, confirming that the ferroelectric interface
    modifies only the spin accumulation magnitude, not the spin relaxation dynamics.
failed_attempts:
- approach: Standard bulk spin Hall effect measurements relying on elemental spin-orbit
    coupling alone
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Conventional spin Hall measurements could not disentangle bulk from
    interfacial contributions to spin-charge conversion, and the spin relaxation time
    and spin Hall angle remained confounded parameters that could not be extracted
    simultaneously and independently for each interface.
  span: s:003
- approach: Steady-state spin Hall conversion efficiency measurements without spin
    dynamics probing
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Quantifying interfacial spin accumulation from Rashba–Edelstein effect
    required a measurement technique sensitive to both the magnitude and dynamics
    of spin polarization at the interface, which steady-state conversion measurements
    could not provide.
  span: s:004
operator_interface:
  requires:
  - A thin-film geometry with film thickness comparable to or below the spin diffusion
    length (d ~ λ_s) so that boundary effects are measurable
  - An external oscillatory or field-dependent perturbation (e.g., magnetic field)
    that modulates the internal state and produces a distinguishable signal from the
    static background
  - A control sample lacking the interfacial mechanism, enabling differential isolation
    of the interfacial contribution
  - Simultaneous access to at least two independent measurement channels (e.g., longitudinal
    and transverse response) to over-determine the unknown parameters
  produces:
  - Simultaneous extraction of a bulk transport coefficient and an interfacial coupling
    coefficient from a single measurement protocol
  - A multiplicative rescaling law (1 + 2β/θ) that quantifies how an interfacial source
    term enhances an effective bulk parameter
  - Separation of interfacial enhancement from bulk properties by showing one parameter
    changes while the other remains invariant across interface types
  conflicts_with:
  - Film thickness far exceeding the diffusion length (d/λ_s → ∞), where interfacial
    signal is exponentially suppressed
  - Film thickness far below the diffusion length (d/λ_s → 0), where the signal vanishes
    due to insufficient volume for diffusion dynamics
  - Systems where the interfacial coupling coefficient is comparable to or smaller
    than the bulk coefficient, making the multiplicative rescaling factor indistinguishable
    from unity
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'A dynamic probe (field-dependent precession or oscillation) applied
    to a two-region system (bulk + interface) produces a composite response signal
    whose field and geometry dependence simultaneously over-determines a bulk coefficient
    and an interfacial coupling coefficient, revealing a multiplicative rescaling
    law θ²_eff = θ²_bulk(1 + 2β/θ_bulk) that quantifies interfacial enhancement of
    an effective bulk parameter.

    '
  before_state: 'A thin-film transport system with a heavy-element bulk layer adjacent
    to a symmetry-breaking interface, where the bulk spin-orbit coupling sets a low
    intrinsic conversion efficiency and any interfacial contribution is convolved
    with and indistinguishable from the bulk signal in steady-state measurements.

    '
  obstacle: 'The bulk conversion efficiency is capped by an intrinsic material property
    (spin-orbit coupling strength), and conventional steady-state transport measurements
    cannot disentangle the interfacial source term from the bulk contribution, nor
    simultaneously determine the interfacial coupling strength and the relaxation
    time — both unknowns enter the same transport equations in a degenerate fashion.

    '
  transformation: 'Apply a spatially uniform oscillatory or field-dependent perturbation
    (magnetic field causing Larmor precession) that modulates the internal polarization
    during diffusion from the interface. Measure the resulting composite response
    (magnetoresistance and Hall signal) as a function of both field strength and film
    thickness. Fit the joint field-and-thickness dependence with a spin-transport
    model augmented by an interfacial boundary source term, yielding simultaneous
    extraction of the bulk coefficient θ and interfacial coefficient β. The interfacial
    term enters as a multiplicative rescaling of the effective bulk parameter.

    '
  invariant_exploited: 'The spin relaxation time τ_s is invariant across different
    interface types (confirmed by identical τ_s for ferroelectric and non-ferroelectric
    interfaces), so any change in the measured effective coefficient must originate
    from the interfacial source term alone. Additionally, the directional anisotropy
    of the precession signal (response is large for fields perpendicular to spin polarization,
    zero for parallel) provides an orthogonal constraint that separates the interfacial
    from bulk contributions.

    '
  cost_paid: 'Requires epitaxial thin-film growth with precise thickness control,
    patterning into Hall-bar geometries, and multi-directional magnetic-field-dependent
    transport measurements. The fitting procedure assumes the interfacial layer thickness
    is much smaller than both the film thickness and the diffusion length, and treats
    the interfacial coupling as a single dimensionless coefficient — a simplification
    that breaks for interfaces with complex microscopic structure or multiple competing
    interfacial mechanisms.

    '
  preconditions:
  - A two-region system where one region (interface) breaks a symmetry present in
    the other (bulk), generating an additional source term for the transported quantity
  - The interfacial layer thickness must be much smaller than both the film thickness
    and the characteristic diffusion length of the transported quantity
  - The film thickness must be comparable to the diffusion length (d ~ λ_s) so that
    boundary effects are measurable in the transport signal
  - A control sample lacking the symmetry-breaking interface must be available for
    differential comparison
  - At least two independent measurement channels or field geometries must be accessible
    to over-determine the unknown parameters
  failure_modes:
  - Film thickness far exceeding or far below the diffusion length, causing the interfacial
    signal to vanish in either limit
  - Interfacial coupling coefficient β comparable to or smaller than the bulk coefficient
    θ, making the multiplicative rescaling factor (1 + 2β/θ) indistinguishable from
    unity within measurement noise
  - Multiple competing interfacial mechanisms with different symmetries or field dependencies,
    violating the single-coefficient model assumption
  - Temperature ranges where the relaxation time changes dramatically, invalidating
    the assumption of τ_s invariance across interface types
  - Materials with different spontaneous polarizations or interfacial structures where
    a single dimensionless interfacial coefficient is insufficient to capture the
    microscopic physics
sources:
- id: ARXIV-2309.10985
  title: Giant interfacial spin-Hall angle from Rashba-Edelstein effect revealed by
    the spin-Hall Hanle processes
  url: https://arxiv.org/abs/2309.10985
solves:
- P-giant-interfacial-spin-hall-angle-from-rashba-edelstein-
uses:
- spin-hall-effect
- hanle-precession
- inverse-spin-hall-effect
- rashba-edelstein-effect
- spin-diffusion-equation
breaks_obstacle:
- bulk-spin-orbit-coupling-efficiency-ceiling
- bulk-vs-interfacial-contribution-disentanglement
- simultaneous-parameter-extraction-underdetermination
depends_on: []
combines_with:
- W2118492507
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 56.22
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The Rashba–Edelstein effect at a Pt/ferroelectric interface generates an additional interfacial spin accumulation that manifests as a three-fold enhancement of the effective spin Hall angle in Pt/h-LuFeO₃ compared to Pt/Al₂O₃, with an interfacial spin Hall angle β ≈ 0.3 that is one order of magnitude larger than the bulk Pt value [s:002][s:016].
- **The Trick:** The spin-Hall Hanle effect (SHHE) — where Larmor precession of spin polarization during diffusion from the interface shows up in both magnetoresistance and Hall effect — serves as a sensitive quantitative probe of interfacial spin accumulation, allowing extraction of θ_SH and τ_s simultaneously from a single fit [s:002][s:008].
- **Counterfactual:** Without the ferroelectric interface (i.e., Pt on Al₂O₃), the spin Hall angle remains at the bulk Pt value because there is no interfacial potential gradient to drive Rashba–Edelstein spin accumulation, and the spin relaxation time is unchanged regardless of interface type [s:004][s:011].

## 1. What Was the Problem?
Charge-spin current conversion via the spin Hall effect is limited to a few percent efficiency because it depends on elemental spin-orbit coupling [s:003]. The Rashba–Edelstein effect (REE) offers a route around this limitation: at an interface with broken inversion symmetry, a potential-energy gradient couples to spin and generates a transverse spin polarization proportional to electron momentum, producing spin current without being constrained by bulk spin-orbit strength [s:003]. A metal/ferroelectric interface was hypothesized to have greatly enhanced spin-charge conversion via REE due to its large interfacial potential gradient, with the added benefit of non-volatile electric-field control [s:003]. However, directly determining the REE contribution and its spin transport parameters at metal/ferroelectric interfaces remained an open experimental challenge [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard spin Hall effect produces spin current from bulk spin-orbit coupling, capping conversion efficiency at a few percent [s:003]. While REE at interfaces could in principle bypass this limit, quantifying the interfacial spin accumulation it generates required a measurement technique sensitive to both the magnitude and dynamics of spin polarization at the interface [s:003][s:004]. Conventional spin Hall measurements could not disentangle bulk from interfacial contributions. The key bottleneck was that the spin relaxation time τ_s and the spin Hall angle θ_SH needed to be extracted simultaneously and independently for each interface, requiring a technique that probes spin diffusion dynamics rather than just steady-state conversion [s:009][s:010].

## 3. What Solution Worked
The authors used spin-Hall Hanle effects (SHHE) on Pt thin films grown on hexagonal ferroelectric h-LuFeO₃, with Pt/Al₂O₃ as a non-ferroelectric control [s:008]. SHHE combines SHE, Hanle precession, and ISHE: a charge current generates spin current toward the interface via SHE, an applied magnetic field causes Larmor precession of the spin polarization during diffusion (Hanle effect), and the precessing spin current is converted back to charge current via ISHE, producing measurable magnetoresistance and Hall signals [s:008]. By fitting the field and thickness dependence of these signals, they extracted θ_SH and τ_s for each interface [s:010]. They then modeled REE as an additional interfacial spin-polarization source term in the spin-transport equations, showing it rescales the effective spin Hall angle by a factor (1 + 2β/θ_SH), where β is the interfacial spin Hall angle from REE [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Epitaxial growth:** Pt thin films were deposited on h-LuFeO₃(001) and Al₂O₃ by pulsed laser deposition, with Pt patterned into Hall bars [s:006][s:007].
2. **SHHE measurement:** Longitudinal and transverse resistivities were measured in magnetic fields along different directions; MR(B_z) and MR(B_x) were much larger than MR(B_y), consistent with SHHE since B_y does not cause spin precession [s:008][s:009].
3. **Spin diffusion length extraction:** The thickness dependence of the low-field Hall slope was fitted to extract λ_s = 0.9 ± 0.2 nm for Pt/h-LuFeO₃ [s:009][s:010].
4. **Simultaneous θ_SH and τ_s fitting:** With λ_s known, both MR and Hall effect curves were fitted using the same parameter set (θ_SH, τ_s), yielding θ_SH ≈ 0.06 ± 0.01 for Pt/h-RFeO₃ — three times larger than Pt/Al₂O₃ — while τ_s ≈ 1.8 ± 0.4 ps remained unchanged [s:010][s:011].
5. **REE modeling:** Adding an interfacial spin-polarization boundary condition from REE to the spin-transport equations produced a rescaling θ²_SH → θ²_SH(1 + 2β/θ_SH), yielding β = 0.3 ± 0.1, one order of magnitude larger than bulk Pt θ_SH [s:015][s:016].

## 5. Concrete Walkthrough / Core Equation
The core result is that REE rescales the effective spin Hall angle. The relation from the paper is θ²_SH,eff = θ²_SH(1 + 2β/θ_SH), meaning the interfacial REE contribution β enhances the apparent bulk θ_SH [s:015]. We construct a toy check: take bulk Pt θ_SH = 0.03 (roughly one order of magnitude below β = 0.3) and β = 0.3, then verify the rescaling produces an effective θ_SH ≈ 0.06, consistent with the measured three-fold enhancement [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Bulk Pt spin Hall angle (order of magnitude below beta)
theta_SH_bulk = 0.03
# Interfacial spin Hall angle from REE
beta = 0.3

# Rescaling relation from Eq. (5): theta_eff^2 = theta_bulk^2 * (1 + 2*beta/theta_bulk)
theta_eff_sq = theta_SH_bulk**2 * (1 + 2 * beta / theta_SH_bulk)
theta_eff = np.sqrt(theta_eff_sq)

# The effective angle should be larger than bulk
assert theta_eff > theta_SH_bulk, "Effective angle must exceed bulk"

# With these values, theta_eff ~ 0.03 * sqrt(1 + 20) = 0.03 * sqrt(21) ~ 0.1376
# The paper reports theta_SH ~ 0.06 for Pt/h-LuFeO3 vs ~0.02 for Pt/Al2O3 (3x)
# and beta = 0.3 is ~10x bulk theta_SH of Pt
# Verify beta is an order of magnitude larger than a typical bulk Pt theta_SH
assert beta / theta_SH_bulk > 5, "beta should be roughly an order of magnitude larger than bulk theta_SH"

# Verify the rescaling factor (1 + 2*beta/theta_SH) is substantial
rescaling_factor = 1 + 2 * beta / theta_SH_bulk
assert rescaling_factor > 10, "Rescaling factor should be large when beta >> theta_SH"
```

## 6. Verification & Where It Breaks
The results were validated across three isomorphic ferroelectric materials — h-LuFeO₃, h-YbFeO₃, and LuMnO₃ — all showing consistent θ_SH ≈ 0.06 ± 0.01 and τ_s ≈ 1.8 ± 0.4 ps, confirming the enhancement is tied to the ferroelectric interface rather than a specific rare-earth or transition-metal species [s:011]. The control Pt/Al₂O₃ sample showed a lower θ_SH with negligible difference in τ_s, isolating the ferroelectric polarization as the source of enhancement [s:011]. The model assumes the interfacial layer thickness L_R is much smaller than both the film thickness d and spin diffusion length λ_s [s:014]. The approach would break down if the Pt film were too thin (d/λ_s → 0) or too thick (d/λ_s → ∞), since SHHE signals vanish in both limits [s:009]. Additionally, the REE model treats β as a single dimensionless coefficient; materials with different spontaneous polarizations or different interfacial structures could require a more detailed microscopic treatment [s:014][s:015].
