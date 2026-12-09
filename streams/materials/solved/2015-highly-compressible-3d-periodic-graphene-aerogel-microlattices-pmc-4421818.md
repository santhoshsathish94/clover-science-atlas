---
schema_version: '2.1'
id: PMC-4421818
kind: solved_problem
title: Highly compressible 3D periodic graphene aerogel microlattices
year: 2015
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: f2f0eff5a748a2ceb300270868827925bf561611d2e91e127ee14c5b000fbabf
raw_observation:
  what_was_getting_in_the_way: Dilute GO suspensions below 5 mg ml⁻¹ are low-viscosity Newtonian fluids
    that cannot be extruded through fine nozzles or hold shape after deposition, and printing them in
    air causes premature drying and gel collapse from capillary forces [s:006][s:007].
  what_changed: The authors mixed concentrated GO suspensions (20–40 mg ml⁻¹) with fumed silica filler
    and a gelling agent to produce a highly viscous, thixotropic ink, then extruded it into an isooctane
    bath that is less dense than water and immiscible with the aqueous ink [s:007][s:016][s:018].
  what_moved: 3D printed graphene aerogel microlattices achieved supercompressibility with full recovery
    after large strains, surface areas of 700–1,100 m² g⁻¹, and Young's modulus substantially offset above
    bulk aerogel data at the same geometric density [s:010][s:012][s:014].
one_sentence_insight: Adding silica filler to concentrated GO suspension creates a thixotropic printable
  ink, and extruding into an immiscible liquid bath prevents capillary collapse, enabling architected
  3D graphene aerogels.
the_trick: The isooctane bath acts as a temporary liquid environment that keeps the printed GO gel wet
  throughout extrusion and gelation, so supercritical drying can later replace the liquid with air without
  destroying the nanostructure [s:007][s:022]. The silica filler transforms the Newtonian GO suspension
  into a non-Newtonian fluid with a defined yield stress, enabling reliable flow through fine nozzles
  and self-supporting shape integrity after deposition [s:006][s:017]. Together these two modifications—rheological
  control and liquid-bath confinement—decouple the printing step from the drying step, each of which had
  independently caused failure.
counterfactual: Without the immiscible bath, the printed filaments would dry before gelation, and capillary
  forces during subsequent drying would collapse the gel network, making it impossible to produce free-standing
  periodic microlattice geometries [s:007]. Without the silica filler, dilute GO suspensions lack the
  yield stress needed for extrusion through micronozzles and cannot hold deposited shape [s:006].
enabling_conditions:
- Concentrated GO suspension (20–40 mg ml⁻¹) with fumed silica filler to achieve thixotropic, yield-stress
  rheology suitable for extrusion
- Immiscible, less-dense-than-water liquid bath (isooctane) to prevent premature drying and capillary
  collapse during printing
- Supercritical drying to remove liquid without capillary forces destroying the nanostructure
- HF etching to selectively remove silica filler and create hierarchical porosity within the microlattice
  struts
problem_structure:
  objects: Two-dimensional graphene oxide nanosheets (lateral dimensions 150–700 nm) suspended in aqueous
    solution, assembled into macroscopic three-dimensional periodic microlattice architectures with designed
    strut geometry and porosity.
  unknown: A printable ink formulation and deposition environment that simultaneously satisfies extrusion
    rheology requirements and preserves the wet gel network through to aerogel conversion without capillary
    collapse.
  constraints: GO suspensions must remain aqueous and stable; the printing environment must be immiscible
    with water and less dense than water; the gel must survive supercritical drying; the final aerogel
    must retain graphene's intrinsic surface area and mechanical properties at the macro-scale architecture
    level.
  objective: Produce free-standing 3D periodic graphene aerogel microlattices with supercompressibility,
    full elastic recovery, high specific surface area (700–1,100 m² g⁻¹), and Young's modulus exceeding
    bulk aerogel scaling at equivalent geometric density.
  regime: Mesoscale regime bridging nanosheet assembly (sub-micron GO flakes) and macroscopic architected
    solids (millimeter-scale microlattices), operating at low relative densities where cellular-solid
    scaling laws (E ∝ ρ²·⁵) govern mechanical response [s:014].
  invariants: The sp² carbon network of individual graphene oxide sheets is preserved through gelation,
    drying, and etching; the designed microlattice geometry is maintained from printing through final
    aerogel; the thixotropic yield stress of the ink is the invariant rheological property enabling shape
    fidelity.
failed_attempts:
- approach: Direct extrusion of dilute GO suspensions (<5 mg ml⁻¹) through fine nozzles
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Dilute GO suspensions are low-viscosity Newtonian fluids lacking the yield stress and
    shear-thinning behaviour required for extrusion-based 3D printing through fine nozzles, so they cannot
    hold deposited shape [s:006].
  span: s:006
- approach: Higher-concentration GO suspensions (10–20 mg ml⁻¹) with gelation under basic conditions or
    organic sol–gel crosslinking
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These formulations required gelation under basic conditions or organic sol–gel crosslinking
    and had not been adapted for extrusion-based printing, so they remained incompatible with direct ink
    writing [s:006].
  span: s:006
- approach: Template-guided methods such as chemical vapour deposition on metallic foams
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Template-guided methods are not scalable and produce materials that are generally brittle
    under low compression, limiting both manufacturing throughput and mechanical performance [s:003].
  span: s:003
- approach: Photopolymer waveguide prototyping or projection micro-stereolithography for ultralight cellular
    materials
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior additive manufacturing techniques for ultralight cellular materials had limitations
    in scaling and material diversity, restricting their applicability to graphene-based aerogel architectures
    [s:004].
  span: s:004
operator_interface:
  requires:
  - A material suspension that is a low-viscosity Newtonian fluid at the target concentration
  - A sacrificial secondary phase removable by selective etching or sublimation without damaging the primary
    phase
  - A surrounding liquid bath that is immiscible with and less dense than the carrier liquid of the suspension
  - A gelling or crosslinking mechanism activatable after deposition but before bath evaporation
  produces:
  - A free-standing 3D architected porous solid preserving the nanostructure of the primary phase
  - A temporary porosity channel network (from the removed secondary phase) superimposed on the intrinsic
    porosity of the primary phase
  conflicts_with:
  - When the primary phase degrades under the etching conditions used to remove the secondary phase
  - When the target architecture requires feature sizes below the nozzle diameter or below the particle
    size of the secondary phase
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: sacrificial_phase_casting_with_rheological_lock
  abstract_form: 'A low-viscosity functional suspension is rheologically locked into a yield-stress ink
    via a secondary filler phase, extruded into an immiscible support bath that prevents premature evaporation
    and capillary collapse, then the secondary phase is selectively removed to leave a porous architected
    solid of the primary phase.

    '
  before_state: 'A functional material exists only as a dilute Newtonian suspension that cannot hold a
    deposited shape, and any attempt to dry it in air causes capillary forces to collapse its nanostructure.

    '
  obstacle: 'Two simultaneous barriers: (1) the suspension lacks a yield stress, so it flows through and
    after deposition rather than holding geometry; (2) even if shape were held, capillary pressure during
    liquid removal exceeds the mechanical strength of the nanostructure, causing irreversible densification.

    '
  transformation: 'Step 1 — Add a secondary particulate filler to the concentrated suspension to induce
    thixotropy and a finite yield stress (rheological lock). Step 2 — Extrude the locked ink into an immiscible,
    less-dense liquid bath that maintains a wet environment and eliminates the air–liquid interface (capillary
    shielding). Step 3 — Activate a gelation or crosslinking mechanism to fix the deposited geometry.
    Step 4 — Selectively etch or sublime the secondary phase, leaving behind a hierarchically porous solid
    whose macro-architecture is set by the extrusion path and whose micro-porosity is set by the primary
    phase''s intrinsic nanostructure.

    '
  invariant_exploited: 'The primary phase''s intrinsic nanostructure (e.g., sheet-like building blocks
    with high specific surface area) is preserved throughout all processing steps because it is never
    subjected to capillary forces (shielded by the immiscible bath) and is never required to flow (locked
    by the yield stress). The architecture is encoded geometrically by the extrusion path, not by any
    thermodynamic self-assembly.

    '
  cost_paid: 'A post-processing etching step to remove the secondary phase (adds a chemical processing
    step and potential waste); the yield-stress filler must be fully removable without residue; the immiscible
    bath adds a containment and handling constraint; the gelation step requires thermal or chemical activation
    that may partially degrade the primary phase.

    '
  preconditions:
  - The primary phase must be processable as a concentrated suspension (not requiring molecular dissolution)
  - A secondary phase must exist that is removable by selective chemistry or sublimation without attacking
    the primary phase
  - An immiscible liquid bath must be available that is less dense than the carrier liquid and chemically
    inert to both phases
  - A gelation or crosslinking mechanism must be activatable post-deposition under conditions compatible
    with the primary phase
  failure_modes:
  - If the secondary filler cannot be fully removed, residual inclusions degrade the primary phase's functional
    properties
  - If the yield stress is too low, the extruded filament slumps before gelation activates, destroying
    the intended architecture
  - If the gelation kinetics are too slow relative to diffusion into or out of the bath, the structure
    loses shape fidelity
  - If the primary phase is chemically vulnerable to the etchant used for the secondary phase, the final
    structure is destroyed
  - If the immiscible bath partially mixes with the carrier liquid, capillary shielding fails and collapse
    occurs during drying
sources:
- id: PMC-4421818
  title: Highly compressible 3D periodic graphene aerogel microlattices
  url: https://doi.org/10.1038/ncomms7962
solves:
- P-highly-compressible-3d-periodic-graphene-aerogel-microla
uses:
- sacrificial-porogen-template
- thixotropic-yield-stress-rheology
- immiscible-bath-capillary-shielding
breaks_obstacle:
- low-viscosity-fluid-cannot-hold-shape
- capillary-collapse-during-drying
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 9502f20fd5cc
  domain_engineer:
    role: eng-05
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 65.1
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Dilute GO suspensions (<5 mg ml⁻¹) are low-viscosity Newtonian fluids that cannot be extruded through fine nozzles or hold shape after deposition, and printing them in air causes premature drying and gel collapse from capillary forces [s:006][s:007].
- **What Changed:** The authors mixed concentrated GO suspensions (20–40 mg ml⁻¹) with fumed silica filler and a gelling agent ((NH₄)₂CO₃ or resorcinol–formaldehyde) to produce a highly viscous, thixotropic ink, then extruded it into an isooctane bath that is less dense than water and immiscible with the aqueous ink [s:007][s:016][s:018].
- **What Moved:** 3D printed graphene aerogel microlattices achieved supercompressibility with full recovery after large strains, surface areas of 700–1,100 m² g⁻¹, and Young's modulus substantially offset above bulk aerogel data at the same geometric density [s:010][s:012][s:014].
- **One-Sentence Insight:** Adding silica filler to a concentrated GO suspension converts it into a thixotropic printable ink, and printing into an immiscible liquid bath prevents capillary collapse, together enabling architected 3D graphene aerogels that retain or exceed bulk aerogel properties [s:005][s:015].
- **The Trick:** The isooctane bath acts as a temporary liquid environment that keeps the printed GO gel wet throughout extrusion and gelation, so supercritical drying can later replace the liquid with air without destroying the nanostructure [s:007][s:022].
- **Counterfactual:** Without the immiscible bath, the printed filaments would dry before gelation, and capillary forces during subsequent drying would collapse the gel network, making it impossible to produce free-standing periodic microlattice geometries [s:007].

## 1. What Was the Problem?
Graphene's intrinsic properties—high specific surface area, superior elasticity, chemical stability, and high electrical and thermal conductivity—make it attractive for nanoelectronics, sensors, catalysis, composites, energy storage, and biomedical scaffolds [s:003]. However, transferring these properties into macroscopic 3D structures requires controlled large-scale assembly of 2D graphene building blocks [s:003]. Template-guided methods, such as chemical vapour deposition on metallic foams, are not scalable and produce materials that are generally brittle under low compression [s:003]. Template-free approaches for scalable synthesis of 3D graphene macro-assemblies were still needed [s:003]. The specific challenge was to create 3D graphene aerogels with designed macroscopic architectures—periodic microlattices—while maintaining the intrinsic physicochemical properties of individual graphene sheets in the final 3D printed structure [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Two key challenges blocked prior work. First, most GO-based graphene aerogels begin with fairly dilute precursor GO suspensions (<5 mg ml⁻¹) that are low-viscosity Newtonian fluids lacking the rheological behaviour required for 3D printing through fine nozzles [s:006]. Higher-concentration GO suspensions (10–20 mg ml⁻¹) had been reported but required gelation under basic conditions or organic sol–gel crosslinking, and these formulations had not been adapted for extrusion-based printing [s:006]. Second, even with a printable ink, converting the 3D printed GO structure into an aerogel requires the ink to remain wet through printing and gelation so that liquid can be removed via supercritical or freeze-drying to avoid gel collapse due to capillary forces [s:007]. This necessitates printing into a bath of liquid that is less dense than water and immiscible with the aqueous GO ink—a process constraint that had not been addressed [s:007]. Prior additive manufacturing techniques for ultralight cellular materials, such as photopolymer waveguide prototyping or projection micro-stereolithography, had limitations in scaling and material diversity [s:004].

## 3. What Solution Worked
The authors developed a direct ink writing strategy using a modified GO ink composed of a concentrated GO suspension (20 or 40 mg ml⁻¹), fumed silica (EH-5, Cabot), and a gelling agent—either ammonium carbonate ((NH₄)₂CO₃, 0.3 wt%) for native-functionality gels or a resorcinol–formaldehyde (R–F) sol–gel mixture (R:F mole ratio 1:2, R:C mole ratio 200:1, 11 wt% R–F solids) for crosslinked gels [s:016]. The ink was extruded through a 250 μm inner diameter nozzle into an isooctane (2,2,4-trimethylpentane) bath [s:018]. After printing, structures were cured at 85 °C, washed in acetone, supercritically dried, and the silica filler was etched using HF acid [s:018][s:022]. The resulting 3D printed graphene aerogel microlattices exhibited surface areas of 700–1,100 m² g⁻¹, large mesopore volumes of 2–4 cm³ g⁻¹, low density, high electrical conductivity, and supercompressibility with full recovery after large strains [s:010][s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Ink formulation:** Raw single-layer GO powder (Hummer method, lateral dimensions 300–700 nm) was sonicated to 150–400 nm lateral dimensions at concentrations of 20 or 40 mg ml⁻¹ [s:016]. Fumed silica was added to create a homogeneous, highly viscous, thixotropic ink suitable for extrusion through micronozzles [s:007][s:016].
2. **Rheological tuning:** The silica filler transformed the Newtonian GO suspension into a non-Newtonian fluid with a defined yield stress (τ_y), enabling reliable flow through fine nozzles and self-supporting shape integrity after deposition [s:006][s:017].
3. **Immersion printing:** The GO ink was extruded into an isooctane bath (less dense than water, immiscible with aqueous GO ink) to prevent premature drying during printing [s:007][s:018]. A three-axis positioning stage deposited filaments in a meanderline-like pattern with each successive layer orthogonal to the previous one, building woodpile or honeycomb microlattice geometries [s:018].
4. **Gelation and drying:** Printed structures were cured at 85 °C in sealed vials, washed in acetone, then supercritically dried to remove liquid without capillary collapse [s:018][s:022].
5. **Silica removal and carbonization:** The silica filler was etched away using HF acid, leaving random large pores distributed in the graphene aerogel microlattice [s:008][s:022].
6. **Mechanical performance:** R–F crosslinked aerogels showed three distinct stress–strain regions (Hookean at 5%<ε<10%, plateau at 10%<ε<40%, densification at ε>40%) with full recovery after large strains, while native-functionality aerogels showed linear elastic behaviour [s:012][s:011]. Young's modulus scaled with density as E ∝ ρ²·⁵ for both bulk and printed aerogels, but printed aerogel data were substantially offset above the known bulk curve [s:014].

## 5. Concrete Walkthrough / Core Equation
The paper reports that Young's modulus scales with geometric density following a power law E ∝ ρ²·⁵ for both bulk and printed graphene aerogels [s:014]. This is a classic cellular-solid scaling relationship. We can verify this algebraically with a toy check: if we pick two density values and a known modulus at one density, we can predict the modulus at the other using the power-law exponent. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Power-law scaling: E = C * rho^n, with n = 2.5 as reported in [s:014]
n = 2.5

# Toy densities (mg/cm^3) and a reference modulus
rho1 = 10.0   # mg/cm^3
rho2 = 50.0   # mg/cm^3
E1 = 1.0      # arbitrary reference modulus at rho1

# Compute E2 from the power law
C = E1 / rho1**n
E2_predicted = C * rho2**n

# Verify: E2/E1 should equal (rho2/rho1)^n
ratio_density = rho2 / rho1
ratio_modulus = E2_predicted / E1
assert np.isclose(ratio_modulus, ratio_density**n), "Power-law scaling check failed"
# ratio_density = 5, so ratio_modulus should be 5^2.5 ≈ 55.9
assert np.isclose(ratio_modulus, 5**2.5), "Numerical value mismatch"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The mechanical properties were verified through in-plane compression tests using a universal testing machine (Instron 5943) with a 1,000 N load cell at 5 μm s⁻¹, measuring stress–strain curves over five stepped compression cycles at strain amplitudes of 10, 20, 30, 40, and 50% [s:011][s:019]. Cyclic compression at 50% strain for 10 cycles showed the energy loss coefficient decreasing from 60 to 30% in the first three cycles and then remaining fairly constant, with electrical resistance showing only a slight decrease after multiple compression events [s:013]. Microstructural integrity was confirmed by Raman spectroscopy (strong D at 1,350 cm⁻¹ and G at 1,582 cm⁻¹ bands), XRD (weak, broad features indicative of single- and few-layer graphene), and EDS (C:O ratio rising to >20) [s:009]. Surface area and pore volume were characterized by nitrogen porosimetry [s:010]. The approach breaks down when the ink formulation cannot maintain thixotropic behaviour—dilute GO suspensions without silica filler lack the yield stress needed for extrusion [s:006]. Additionally, the supercompressibility with full recovery is specific to R–F crosslinked formulations; native-functionality GO aerogels without R–F show linear elastic behaviour but not the same extraordinary supercompressibility [s:011][s:012].
