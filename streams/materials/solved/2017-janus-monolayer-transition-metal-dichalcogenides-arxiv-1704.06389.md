---
schema_version: '2.1'
id: ARXIV-1704.06389
kind: solved_problem
title: Janus Monolayer Transition-Metal Dichalcogenides
year: 2017
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7f66505dd3889a309a0190328cea96eab3082ccba98a2944c063c79fb061dcc4
one_sentence_insight: Selective top-layer sulfurization of monolayer MoSe₂ at 800
  °C creates an asymmetric Janus S-Mo-Se structure that breaks inversion symmetry
  and activates the catalytically inert basal plane for hydrogen evolution.
the_trick: Gaseous sulfur molecules can only reach the top chalcogenide layer exposed
  to atmosphere; substituting the bottom Se layer requires slow diffusion through
  the Van der Waals gap, creating a natural kinetic asymmetry. By heating to exactly
  800 °C—above the threshold for top-layer substitution but below the threshold for
  bottom-layer or complete conversion—the team selectively replaced only the top Se
  atoms, producing a structurally asymmetric S-Mo-Se tri-layer with an intrinsic out-of-plane
  electric field.
counterfactual: Without the asymmetric Janus structure, the basal plane of conventional
  TMDs remains catalytically inert with ΔG_H ≈ 2 eV, far from the thermoneutral optimum
  of 0 eV needed for efficient HER. Random alloys or transferred heterojunctions fail
  to produce the intrinsic symmetry breaking required to activate basal-plane catalysis
  within a single monolayer.
enabling_conditions:
- Narrow temperature window between 750 °C (no substitution) and 850 °C (complete
  conversion to MoS₂)
- Kinetic barrier of Van der Waals gap diffusion protecting the bottom chalcogenide
  layer
- CVD-grown monolayer MoSe₂ providing atomically thin, uniform starting substrate
- Controlled sulfur vapor delivery via argon carrier gas at defined flow and duration
problem_structure:
  objects: Two-dimensional transition-metal dichalcogenide monolayers (MoSe₂, MoS₂,
    Janus SMoSe) with hexagonal 2H crystal symmetry, chalcogenide top/bottom layers,
    and a central Mo plane.
  unknown: The precise temperature and kinetic conditions that selectively substitute
    only the top chalcogenide layer while preserving the bottom layer, yielding a
    stable asymmetric Janus configuration.
  constraints: Out-of-plane inversion symmetry must be broken within a single monolayer;
    bottom-layer Se is kinetically shielded by the Van der Waals gap; temperature
    must remain in a narrow window to avoid zero substitution or complete conversion.
  objective: Synthesize a structurally asymmetric S-Mo-Se monolayer whose basal plane
    achieves near-thermoneutral ΔG_H (≈ 0 eV) for HER without requiring edge sites
    or external strain.
  regime: Monolayer two-dimensional limit at moderate temperatures (750–850 °C), CVD
    growth regime, with surface-limited reaction kinetics dominating over bulk diffusion.
  invariants: The 2H crystal structure and Mo oxidation state are preserved; the S:Mo:Se
    stoichiometry remains 1:1:1; the top-to-bottom elemental ordering (S-Mo-Se) is
    fixed by the synthesis direction.
failed_attempts:
- approach: Random alloy synthesis producing MoSₓSe₂₋ₓ with statistically distributed
    S and Se
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Random alloys exhibited Raman spectra that were merely superpositions
    of MoS₂ and MoSe₂ peaks, lacking any signature of ordered asymmetric structure,
    making it impossible to distinguish a true Janus configuration from a statistical
    mixture.
  span: s:009
- approach: Out-of-plane or in-plane heterojunctions assembled by transferring separate
    monolayers of distinct TMDs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Heterojunctions required transfer methods that introduced extrinsic
    interfaces and strain unrelated to intrinsic symmetry breaking within a single
    layer, failing to produce the clean asymmetric structure needed for fundamental
    property exploration.
  span: s:004
- approach: Uncontrolled or off-window temperature sulfurization (below 750 °C or
    above 850 °C)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Below 750 °C sulfur lacked sufficient thermal driving force to substitute
    any Se atoms, while above 850 °C complete substitution to MoS₂ occurred, leaving
    no intermediate regime accessible without identifying the precise kinetic window
    for selective top-layer exchange.
  span: s:007
operator_interface:
  requires:
  - A layered structure with at least two distinct faces exposed to different chemical
    environments
  - A kinetic barrier that differentially protects one face from reagent access (e.g.,
    substrate-side diffusion barrier)
  - A narrow temperature window where substitution rate is sufficient on the exposed
    face but negligible on the protected face
  produces:
  - A single-layer structure with chemically distinct top and bottom faces, breaking
    out-of-plane inversion symmetry
  - An intrinsic out-of-plane electric field and activation of symmetry-forbidden
    modes
  - Modified electronic band structure (direct-to-indirect or vice versa) and activated
    catalytic basal-plane sites
  conflicts_with:
  - Temperatures outside the narrow kinetic window cause either no substitution or
    complete conversion, destroying the asymmetric intermediate
  - Reagents that contact both faces simultaneously (e.g., liquid-phase etching) produce
    random alloys rather than ordered Janus structures
  - Substrates that eliminate the diffusion barrier on the bottom face (e.g., suspended
    membranes) prevent asymmetric substitution
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: selective_face_asymmetric_substitution
  abstract_form: 'A kinetically gated, face-selective substitution that replaces chemical
    species on one side of a layered structure while preserving the opposite side,
    thereby breaking inversion symmetry of the original structure without altering
    its in-plane topology.

    '
  before_state: 'A layered structure with identical chemical species on both faces,
    possessing out-of-plane inversion symmetry and a symmetric electronic/catalytic
    response on both surfaces.

    '
  obstacle: 'Both faces are chemically identical, so any substitution process that
    reaches one face also reaches the other, producing either no net change (both
    sides substituted equally) or a random alloy (statistical mixing). No external
    field or template exists to differentiate the two faces.

    '
  transformation: 'Exploit a kinetic asymmetry—where one face is directly accessible
    to a gaseous reagent while the opposite face is shielded by a diffusion barrier
    (e.g., a Van der Waals gap or substrate interface)—combined with a narrow thermodynamic
    window (temperature) where the substitution rate is finite on the exposed face
    but negligible on the shielded face. This yields a single-step, ordered replacement
    on one face only, producing a tri-layer A-B-A'' structure with A ≠ A''.

    '
  invariant_exploited: 'The out-of-plane inversion symmetry of the original structure
    is deliberately broken by exploiting the spatial asymmetry of reagent access (top
    face exposed, bottom face shielded). The in-plane translational symmetry and crystal
    registry are preserved, so the transformation activates symmetry-forbidden modes
    (e.g., B₁₂g Raman) and generates a built-in dipole without introducing in-plane
    defects.

    '
  cost_paid: 'A narrow processing temperature window (here ~750–850 °C) must be precisely
    controlled; deviation in either direction destroys the asymmetric product. The
    method is demonstrated for one specific material family (MoSe₂ → SMoSe) and may
    not generalize without re-optimization of the kinetic window for other layered
    systems. Residual oxygen during high-temperature treatment introduces vacancies
    that degrade charge transport (FET mobility ~6.2×10⁻² cm²V⁻¹s⁻¹).

    '
  preconditions:
  - The layered structure must have a face-selective kinetic barrier (one face accessible,
    one face shielded by substrate or interlayer gap)
  - A gaseous or mobile reagent must exist that can substitute one chalcogen/species
    but not the other at the chosen temperature
  - The substitution must be thermodynamically favorable on the exposed face but kinetically
    blocked on the shielded face within the same temperature range
  failure_modes:
  - Temperature too low → no substitution on either face (kinetic freeze)
  - Temperature too high → complete substitution on both faces (loss of asymmetry,
    full conversion to uniform phase)
  - Reagent contacts both faces (e.g., liquid-phase or suspended geometry) → random
    alloy instead of ordered Janus structure
  - Substrate eliminates the diffusion barrier → both faces substituted equally, no
    symmetry breaking
  - Extended reaction time beyond the kinetic window → gradual bottom-face substitution
    erodes the asymmetry
sources:
- id: ARXIV-1704.06389
  title: Janus Monolayer Transition-Metal Dichalcogenides
  url: https://doi.org/10.1021/acsnano.7b03186
solves:
- P-janus-monolayer-transition-metal-dichalcogenides
uses:
- selective-top-face-substitution
- kinetic-depth-discrimination
- symmetry-breaking-via-asymmetric-functionalization
breaks_obstacle:
- symmetric-basal-plane-inertness
- random-alloy-statistical-mixing
- heterojunction-interface-artifacts
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2378ba650344
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 61.15
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A novel crystal configuration of sandwiched S-Mo-Se structure (Janus SMoSe) at the monolayer limit has been synthesized by controlled sulfurization of monolayer MoSe₂, breaking out-of-plane symmetry and activating basal-plane HER catalysis [s:002].
- **The Trick:** Selective substitution of only the top-layer Se atoms by S while leaving the bottom Se layer intact, creating a structurally asymmetric S-Mo-Se tri-layer that breaks inversion symmetry and generates an intrinsic electric field perpendicular to the plane [s:007][s:019].
- **Counterfactual:** Without the asymmetric Janus structure, the basal plane of TMDs remains catalytically inert with ΔG_H ≈ 2 eV on pristine MoS₂ surfaces without vacancies, far from the optimal 0 eV for HER [s:017][s:030].

## 1. What Was the Problem?
Two-dimensional transition metal dichalcogenides (TMDs) had been widely studied for their electrical and optical properties, but all existing structures were either symmetric monolayers (MoS₂, MoSe₂) or heterojunctions assembled by transfer or CVD growth of distinct regions [s:004]. No method existed to create a single monolayer with chemically distinct top and bottom chalcogenide layers—an asymmetric "Janus" configuration that would break out-of-plane symmetry and unlock new electronic and catalytic properties [s:004]. The basal plane of conventional TMDs like MoS₂ was known to be catalytically inert for the hydrogen evolution reaction (HER), with edge sites contributing most activity while basal plane sites remained inactive [s:016]. Creating a monolayer with intrinsic structural asymmetry would open a pathway to activate the basal plane for catalysis without requiring edge sites or external strain engineering [s:016][s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior synthesis of mixed-chalcogenide TMDs produced either random alloys (MoSₓSe₂₋ₓ) where S and Se were statistically distributed, or out-of-plane/in-plane heterojunctions assembled by transferring separate monolayers [s:004]. Random alloys exhibited Raman spectra that were simply superpositions of MoS₂ and MoSe₂ peaks, lacking any signature of ordered asymmetric structure [s:009]. Heterojunctions required transfer methods that introduced interfaces and strain unrelated to intrinsic symmetry breaking within a single layer [s:004]. The fundamental bottleneck was kinetic: gaseous sulfur molecules could readily contact and substitute top-layer Se atoms exposed to atmosphere, but substituting bottom-layer Se atoms required diffusion into the Van der Waals gap—a much slower rate-limiting step [s:007]. Below 750 °C, sulfur lacked sufficient thermal driving force to substitute Se; above 850 °C, complete substitution to MoS₂ occurred [s:007]. No intermediate temperature window had been identified to selectively sulfurize only the top layer.

## 3. What Solution Worked
The team developed a controlled sulfurization process: monolayer MoSe₂ grown by CVD at 800 °C was placed in a CVD furnace, heated to 800 °C, and exposed to sulfur vapor generated by heating sulfur powder to 150 °C, carried by ultra-high purity argon for 30 minutes before natural cooling [s:005][s:006]. This temperature window allowed top-layer Se substitution while the bottom Se layer remained intact due to the kinetic barrier of Van der Waals gap diffusion [s:007]. The resulting Janus SMoSe monolayer was confirmed by Raman spectroscopy showing a new out-of-plane S-Mo-Se vibration mode at 290 cm⁻¹ and an in-plane mode at 350.8 cm⁻¹, distinct from both MoS₂ and MoSe₂ [s:009]. XPS confirmed the 1:1:1 stoichiometric ratio of S:Mo:Se, and TOF-SIMS depth profiling revealed the S-Mo-Se knockout sequence from top to bottom, excluding any alloy structure [s:011][s:015]. DFT calculations confirmed the Janus SMoSe is an indirect band gap semiconductor (Γ→K, 1.558 eV) with a broken-symmetry B₁₂g Raman mode at 427.8 cm⁻¹ active only in the asymmetric structure [s:012][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Monolayer MoSe₂ growth by CVD:** MoO₃ powder placed in the heating zone center, sulfur powder upstream, crystallization at ~800 °C on SiO₂/Si substrate under ultra-high purity argon, yielding monolayer MoSe₂ with typical Raman A₁g (240 cm⁻¹) and E¹₂g (287 cm⁻¹) peaks [s:005][s:009].
2. **Controlled top-layer sulfurization:** The MoSe₂ sample heated to 800 °C with sulfur powder at 150 °C; gaseous S₈ (possibly pyrolyzed to smaller molecules) contacts only the top Se layer exposed to atmosphere, substituting it while the bottom Se layer is protected by the Van der Waals gap diffusion barrier [s:005][s:007].
3. **Temperature window control:** Below 750 °C, Raman peaks remain similar to MoSe₂ (no substitution); above 850 °C, peaks resemble MoS₂ (complete substitution); at 800 °C, the intermediate Janus SMoSe forms with distinct Raman signatures [s:007].
4. **Symmetry breaking mechanism:** The S-Mo-Se tri-layer breaks out-of-plane inversion symmetry, activating the B₁₂g Raman mode (427.8 cm⁻¹ calculated, 436.4 cm⁻¹ observed) that is forbidden in symmetric MoS₂ or MoSe₂ [s:012][s:035].
5. **Electronic structure transformation:** DFT shows the Janus structure converts from direct band gap (K→K in MoS₂/MoSe₂) to indirect band gap (Γ→K, 1.558 eV), with K→K transition at 1.568 eV slightly higher, explaining quenched but observable PL [s:013][s:014].
6. **Basal-plane HER activation:** The intrinsic structural strain and defects in the Janus configuration synergistically activate basal-plane HER catalysis, with ΔG_H = 0.060 eV for SMoSe (S-vacancy) and −0.007 eV for SeMoS (Se-vacancy), far below the ~2 eV of pristine MoS₂ [s:017].

## 5. Concrete Walkthrough / Core Equation

The core catalytic descriptor is the hydrogen adsorption free energy ΔG_H, defined as ΔG_H = ΔE_H + ΔE_ZPE − TΔS, where ΔE_H is the differential adsorption energy, ΔE_ZPE is the zero-point energy difference, and TΔS accounts for entropy [s:030][s:031]. The optimal catalyst has ΔG_H ≈ 0 eV (thermally neutral). We verify the algebraic decomposition using the paper's reported values: for SeMoS with a single Se-vacancy, ΔG_H = −0.007 eV; for SMoSe with S-vacancy, ΔG_H = 0.060 eV; for MoS₂ with S-vacancy, ΔG_H = 0.161 eV; and for pristine MoS₂ without vacancies, ΔG_H ≈ 2 eV [s:017]. The entropy term uses S(H₂) = 130.68 J·mol⁻¹·K⁻¹ at 300 K, giving TΔS = −(1/2)·T·S(H₂) [s:031].

```python
# [d:toy_check]
import numpy as np

# Entropy term from [s:031]: ΔS = -(1/2) * S(H2), T = 300 K
S_H2 = 130.68  # J/(mol·K)
T = 300        # K
delta_S = -0.5 * S_H2  # J/(mol·K)
T_delta_S = T * delta_S / 1000.0  # convert to kJ/mol then to eV? No—keep in eV context
# Paper reports ΔG_H in eV; TΔS contribution:
# TΔS = 300 * (-0.5 * 130.68) J/mol = -19602 J/mol
# Convert: 1 eV = 96.485 kJ/mol
T_delta_S_eV = -19602.0 / 96485.0  # ≈ -0.2032 eV

# Verify ΔG_H decomposition for SeMoS: ΔG_H = ΔE_H + ΔE_ZPE - TΔS = -0.007 eV
# So ΔE_H + ΔE_ZPE = ΔG_H + TΔS = -0.007 + (-0.2032) = -0.2102 eV
# (This is the adsorption energy + ZPE sum; paper doesn't split them individually)
# Verify ordering: SeMoS < SMoSe < MoS2(vac) < MoS2(pristine)
delta_G = {"SeMoS": -0.007, "SMoSe": 0.060, "MoS2_vac": 0.161, "MoS2_pristine": 2.0}
assert delta_G["SeMoS"] < delta_G["SMoSe"] < delta_G["MoS2_vac"] < delta_G["MoS2_pristine"]
# Verify TΔS magnitude
assert abs(T_delta_S_eV - (-0.2032)) < 0.001
# Verify SeMoS is closest to optimal (0 eV)
assert abs(delta_G["SeMoS"]) < abs(delta_G["SMoSe"]) < abs(delta_G["MoS2_vac"])
```
[d:toy_check]

## 6. Verification & Where It Breaks

**Verification chain:** The Janus SMoSe structure was confirmed by multiple independent techniques. Raman spectroscopy showed three distinct peaks (A₁g at 290 cm⁻¹, E¹₂g at 350.8 cm⁻¹, B₁₂g at 436.4 cm⁻¹) that match DFT predictions (283.1, 341.5, 427.8 cm⁻¹) and are distinguishable from MoS₂, MoSe₂, and random MoSₓSe₂₋ₓ alloys [s:009][s:012][s:037]. XPS confirmed S 2p peaks at 161.3/162.5 eV, Se 3d at 54.6/53.8 eV, Mo 3d at 231.6/228.5 eV, with atomic ratio S:Mo:Se = 1.02:1.05:1, consistent with 1:1:1 stoichiometry [s:010][s:011]. TOF-SIMS depth profiling showed the S-Mo-Se knockout sequence from top to bottom, definitively excluding an alloy structure [s:015]. HRTEM and SAED confirmed the 2H crystal structure was preserved with no significant lattice distortion [s:011]. PL measurements showed blue-shifted and quenched emission consistent with the predicted direct-to-indirect band gap transition [s:014].

**Where it breaks:** The sulfurization process is temperature-sensitive—below 750 °C no substitution occurs, above 850 °C complete conversion to MoS₂ takes place, leaving a narrow processing window [s:007]. The FET mobility of the Janus SMoSe was only 6.2×10⁻² cm²V⁻¹s⁻¹ with on/off ratio of 10², attributed to residual oxygen creating vacancies during heat treatment [s:028]. The HER activity depends on intrinsic defects (single S- or Se-vacancies) rather than the perfect Janus surface; pristine MoS₂ without vacancies has ΔG_H ≈ 2 eV, suggesting defect engineering is essential for catalytic performance [s:017]. The method was demonstrated for MoSe₂→SMoSe and WSe₂→SWSe, but the temperature window and sulfurization kinetics may differ for other TMD combinations [s:034].
