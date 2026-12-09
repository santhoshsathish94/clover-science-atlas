---
schema_version: '2.1'
id: PMC-4786850
kind: solved_problem
title: Three-dimensional printing of continuous-fiber composites by in-nozzle impregnation
year: 2016
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 9f306e6aca4f340552f42b8bdf08f46b879e9a0e069cd18a1d2f391ca7501956
one_sentence_insight: Feeding thermoplastic filament and continuous fibers separately
  into a heated nozzle for in-nozzle impregnation enables 3D printing of high-strength
  continuous-fiber composites without pre-impregnated filament or molds.
the_trick: The molten resin inside the nozzle is pushed out from the solid resin section
  because the filament diameter (1.85 mm) exceeds the nozzle diameter (1.4 mm), generating
  pressure that drives molten resin into the fiber bundles. Fibers are automatically
  supplied by the movement of the resin filament, eliminating the need for any additional
  fiber-feeding device. Preheating the fibers with a nichrome wire before they enter
  the nozzle further enhances permeation and reduces resin viscosity.
counterfactual: Without in-nozzle impregnation, the resin-fiber combination would
  be predetermined at the filament stage, making it impossible to swap resins or reinforcing
  fibers for the same printer. Composites reinforced with short fibers or particles
  mixed into filaments would remain mechanically inferior to continuous-fiber composites,
  capping achievable stiffness and strength far below structural-grade targets.
enabling_conditions:
- Filament diameter (1.85 mm) must exceed nozzle diameter (1.4 mm) to generate impregnation
  pressure from the solid-to-molten resin transition.
- Reinforcing fibers must be preheated (nichrome wire) before entering the nozzle
  to lower resin viscosity and enhance bundle permeation.
- Fiber feeding speed (100 mm/min) must differ from nozzle head speed (60 mm/min)
  to prevent fiber stacking inside the nozzle.
- A heated build table (80 °C) is required to maintain adhesion and layer bonding
  during deposition.
problem_structure:
  objects: Thermoplastic resin filament (PLA), continuous reinforcing fiber tow (carbon
    fiber or twisted jute yarn), heated nozzle with solid-to-molten resin transition
    zone, and a layered deposition substrate.
  unknown: The achievable tensile modulus and tensile strength of the printed continuous-fiber
    composite relative to neat thermoplastic, as a function of fiber volume fraction,
    impregnation quality, and interfacial adhesion.
  constraints: Fibers must remain continuous (not chopped) through the nozzle; resin
    must fully permeate fiber bundles before extrusion; fiber volume fraction is limited
    by nozzle geometry and feeding dynamics; interfacial adhesion between fiber and
    matrix is governed by surface chemistry and wetting.
  objective: Maximize tensile modulus and strength of 3D-printed continuous-fiber
    thermoplastic composites while maintaining mold-free, direct digital fabrication
    with flexible material selection.
  regime: Single-pass extrusion at low printing speeds (60–100 mm/min), low fiber
    volume fractions (~6–7%), and temperatures near the thermoplastic melting point—well
    below autoclave-cure conditions used in conventional composite manufacturing.
  invariants: Fiber continuity is preserved through the nozzle; the resin-fiber mass
    ratio is controlled by independent feed rates; the pressure-driven impregnation
    mechanism depends solely on the geometric mismatch between filament and nozzle
    diameters.
failed_attempts:
- approach: Short-fiber or chopped-fiber composites mixed into thermoplastic filaments
    before printing
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Composites reinforced with short fibers, chopped carbon fibers, or
    nanoparticles mixed into filaments showed poor mechanical properties compared
    to conventionally manufactured continuous-fiber composites, because discontinuous
    fibers cannot transfer load as effectively along the print path.
  span: s:005
- approach: Pre-impregnated carbon-fiber filament loaded into a standard FDM printer
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The resin-fiber combination was predetermined at the filament stage,
    making it impossible to select any other resin or reinforcing fibers for the same
    printer, eliminating material flexibility.
  span: s:006
- approach: Conventional composite fabrication using autoclaves and rigid molds
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Conventional methods required expensive facilities such as autoclaves
    and complex rigid molds, which hindered wide application and prevented the mold-free,
    direct digital fabrication needed for next-generation composite manufacturing.
  span: s:004
operator_interface:
  requires:
  - A continuous reinforcing element (fiber tow or yarn) with bundle-level permeability
    to a molten matrix phase
  - A thermoplastic matrix whose melt viscosity can be reduced below a threshold permitting
    bundle infiltration under moderate pressure
  - A geometric constraint where feedstock diameter exceeds orifice diameter, generating
    back-pressure at the melt front
  - Independent supply paths for matrix and reinforcement upstream of a shared heated
    zone
  produces:
  - A continuous composite filament with in-situ matrix impregnation of reinforcement
    bundles, deposited layer-by-layer without pre-impregnated feedstock
  - Decoupled selection of matrix and reinforcement materials at the point of fabrication
  conflicts_with:
  - Reinforcement elements with zero bundle permeability (e.g., solid monolithic rods)
    that cannot admit matrix infiltration
  - Matrix viscosities too high at the operating temperature for pressure-driven infiltration
    through tight fiber bundles
  - Feedstock geometries where feed diameter ≤ orifice diameter, eliminating the pressure-differential
    mechanism
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: pressure_differential_in_situ_composite_formation
  abstract_form: 'Two distinct material streams are independently fed into a shared
    confined orifice where a geometric diameter mismatch (feed > orifice) generates
    a pressure differential that drives one molten phase into the interstitial and
    capillary spaces of the other continuous phase, producing a composite at the point
    of deposition rather than at the feedstock stage.

    '
  before_state: 'Two separate material streams (a thermoplastic matrix and a continuous
    reinforcing element) exist as independent feedstocks with no pre-existing material
    interface between them; any composite formation would require a separate upstream
    impregnation step or pre-impregnated feedstock.

    '
  obstacle: 'Pre-impregnated feedstock locks the matrix–reinforcement pairing at manufacturing
    time, preventing on-demand material selection; alternatively, short-fiber or particle
    additives mixed into the matrix yield composites whose mechanical properties are
    fundamentally capped below the continuous-fiber limit.

    '
  transformation: 'The feedstock diameter is made larger than the orifice diameter
    so that the molten matrix is compressed against a solid upstream plug, generating
    hydrostatic pressure at the melt front. This pressure, combined with upstream
    preheating of the reinforcement to reduce local viscosity and enhance bundle permeation,
    forces the molten matrix into the capillary spaces between and within the reinforcement
    bundles inside the confined orifice. The reinforcement is passively drawn forward
    by friction with the moving matrix, eliminating the need for an independent feed
    mechanism.

    '
  invariant_exploited: 'The geometric constraint (feed diameter > orifice diameter)
    guarantees a non-zero pressure differential at the solid–melt interface, converting
    mechanical feed force into hydrostatic impregnation pressure without any external
    pump or auxiliary actuator.

    '
  cost_paid: 'Low fiber volume fraction (~6.6% for carbon fiber) due to limited residence
    time and pressure in the nozzle; insufficient interfacial adhesion between matrix
    and reinforcement (evidenced by fiber pullout), requiring downstream surface treatment;
    void formation between deposited filaments inherent to layer-by-layer extrusion;
    reduced strain-to-failure compared to neat matrix due to brittle reinforcement.

    '
  preconditions:
  - Feedstock diameter must exceed orifice diameter to generate the pressure differential
  - Reinforcement must be continuous (tow or yarn) with inter-bundle capillary pathways
    accessible to the molten matrix
  - Matrix melt viscosity at operating temperature must be low enough for pressure-driven
    infiltration within the nozzle residence time
  - Feed speed of matrix must exceed orifice-exit speed to maintain tension and prevent
    reinforcement buckling or stacking inside the orifice
  - Reinforcement preheating must be sufficient to reduce thermal shock and local
    viscosity spike at the matrix–reinforcement interface
  failure_modes:
  - If feed diameter ≤ orifice diameter, no pressure differential develops and impregnation
    fails
  - If reinforcement has no inter-bundle permeability (monolithic rod), capillary
    infiltration cannot occur regardless of pressure
  - If matrix viscosity is too high at operating temperature, infiltration is incomplete
    and dry fiber regions persist
  - If feed-speed ratio is poorly tuned, reinforcement stacks or buckles inside the
    nozzle, causing clogging
  - Without tension on the reinforcement supply, non-uniform fiber configuration creates
    weak points in the deposited composite
sources:
- id: PMC-4786850
  title: Three-dimensional printing of continuous-fiber composites by in-nozzle impregnation
  url: https://doi.org/10.1038/srep23058
solves:
- P-three-dimensional-printing-of-continuous-fiber-composite
uses:
- pressure-driven-confinement-impregnation
breaks_obstacle:
- preimpregnated-feedstock-lock-in
- short-fiber-mechanical-ceiling
depends_on: []
combines_with:
- PMC-4646826
provenance:
  memory_snapshot_sha: f2cedf28fb4a
  domain_engineer:
    role: eng-06
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 66.31
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Continuous fiber-reinforced thermoplastics can be 3D-printed by separately feeding a thermoplastic filament and continuous fibers into a heated nozzle where impregnation occurs in-nozzle immediately before deposition, eliminating the need for pre-impregnated filament or expensive molds [s:002].
- **The Trick:** The resin filament diameter (1.85 mm) exceeds the nozzle diameter (1.4 mm), so molten resin is pushed out from the solid resin section, and the resulting pressure facilitates impregnation of molten resin into the fiber bundles within the heated nozzle—no additional fiber-feeding devices are required because the fibers are automatically supplied by the movement of the resin filament [s:009][s:010].
- **Counterfactual:** Without in-nozzle impregnation, the resin-fiber combination would be predetermined at the filament stage, making it impossible to select different resins or reinforcing fibers for the same printer, and composites reinforced with short fibers or particles would remain mechanically inferior to continuous-fiber composites [s:006][s:005].

## 1. What Was the Problem?
Conventional FDM 3D printing produces parts with inherently poor mechanical properties because of the thermoplastic resins used, limiting 3D printing primarily to trial products or toys rather than structural components for aerospace or automotive applications [s:003]. Fiber-reinforced thermoplastic composites offer high strength and stiffness, but conventional fabrication methods require expensive facilities such as autoclaves and complex rigid molds, hindering wide application [s:004]. The challenge was to enable direct 3D fabrication of continuous-fiber composites without molds, which could become the standard next-generation composite fabrication methodology ("Composites 2.0") [s:002][s:006]. Prior 3D-printed composites using short fibers, chopped carbon fibers, or nanoparticles mixed into filaments showed poor mechanical properties compared to conventionally manufactured continuous-fiber composites [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was that composites reinforced with short fibers or particles are mechanically inferior to composites reinforced with continuous fibers, yet all prior 3D printing approaches mixed additives into thermoplastic filaments before loading them into the printer [s:005]. One existing 3D printer used a plastic filament pre-impregnated with carbon fibers, but this predetermined the resin-fiber combination, making it impossible to select any other resin or reinforcing fibers [s:006]. Conventional composite fabrication required expensive autoclaves and complex rigid molds [s:004]. The gap was clear: a printer capable of fabricating continuous fiber-reinforced plastics with flexible material selection was much in demand but had not been realized [s:006].

## 3. What Solution Worked
The solution was in-nozzle impregnation based on FDM printing: a thermoplastic resin filament and reinforcing fibers (carbon fiber tow or twisted jute-fiber yarn) are separately supplied to the printer head, where the fibers are impregnated with molten resin within the heated nozzle immediately before printing [s:002][s:009]. The reinforcing fibers are preheated using a nichrome wire before entering the nozzle to enhance permeation of fiber bundles with thermoplastic resin [s:009]. The resin filament diameter (1.85 mm) exceeds the nozzle diameter (1.4 mm), so molten resin is pushed out from the solid resin, and the resulting pressure facilitates impregnation into the fiber bundles [s:010]. This approach achieved tensile modulus and strength of 3D-printed CFRTP at 19.5 (±2.08) GPa and 185.2 (±24.6) MPa—599% and 435% of neat PLA values, respectively [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. A thermoplastic filament (PLA, 1.85 mm diameter) and continuous reinforcing fibers (carbon fiber tow or jute yarn) are separately supplied to the modified FDM printer head [s:009].
2. The reinforcing fibers are preheated by a nichrome wire before entering the nozzle, which enhances permeation of the fiber bundles with thermoplastic resin and decreases PLA viscosity [s:009].
3. The resin filament is melted by the heater inside the printer head; because the filament diameter (1.85 mm) exceeds the nozzle diameter (1.4 mm), molten resin is pushed from the solid section, generating pressure that drives impregnation into the fiber bundles [s:010].
4. No additional fiber-feeding devices are needed—the fibers are automatically supplied to the head by the movement of the resin filament [s:009].
5. The resin-reinforced fibers are extruded from the nozzle and laminated onto a hot table (80 °C) for layer-by-layer fabrication [s:009][s:011].
6. The fiber/filament feeding speed was 100 mm/min and nozzle head speed was 60 mm/min; this speed difference prevented fiber stacking within the nozzle [s:011].
7. The resulting fiber volume fractions were 6.6% for CFRTP and 6.1% for JFRTP, confirmed by optical examination of cross-sections via scanning electron microscopy [s:011].
8. Cross-sectional examination confirmed that PLA resin successfully impregnated the fiber bundles, with elliptical cross-sections resulting from compression against the hot table [s:012].

## 5. Concrete Walkthrough / Core Equation
The paper reports that CFRTP tensile modulus (19.5 GPa) is 599% of neat PLA modulus, and CFRTP tensile strength (185.2 MPa) is 435% of neat PLA strength [s:014]. We can verify these percentage relationships algebraically by back-calculating PLA properties and cross-checking against the JFRTP ratios reported as 157% and 134% of PLA [s:015]. If both reinforcement types reference the same PLA baseline, the back-calculated PLA values must agree within rounding tolerance [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verbatim values from paper [s:014][s:015]
E_cfrtp = 19.5       # GPa, tensile modulus CFRTP
sigma_cfrtp = 185.2  # MPa, tensile strength CFRTP
E_jfrtp = 5.11       # GPa, tensile modulus JFRTP
sigma_jfrtp = 57.1   # MPa, tensile strength JFRTP

# Verbatim percentage multipliers from paper
pct_E_cfrtp = 5.99       # 599% of PLA
pct_sigma_cfrtp = 4.35   # 435% of PLA
pct_E_jfrtp = 1.57       # 157% of PLA
pct_sigma_jfrtp = 1.34   # 134% of PLA

# Back-calculate PLA properties from CFRTP ratios
E_pla_from_cfrtp = E_cfrtp / pct_E_cfrtp
sigma_pla_from_cfrtp = sigma_cfrtp / pct_sigma_cfrtp

# Cross-check: JFRTP ratios should yield consistent PLA values
E_pla_from_jfrtp = E_jfrtp / pct_E_jfrtp
sigma_pla_from_jfrtp = sigma_jfrtp / pct_sigma_jfrtp

# Verify consistency within rounding tolerance
assert abs(E_pla_from_cfrtp - E_pla_from_jfrtp) / E_pla_from_cfrtp < 0.05, \
    "Modulus PLA back-calc inconsistent"
assert abs(sigma_pla_from_cfrtp - sigma_pla_from_jfrtp) / sigma_pla_from_cfrtp < 0.05, \
    "Strength PLA back-calc inconsistent"
print(f"PLA modulus ~ {E_pla_from_cfrtp:.2f} GPa, PLA strength ~ {sigma_pla_from_cfrtp:.2f} MPa")
```
[d:toy_check]

## 6. Verification & Where It Breaks
Tensile testing was performed on CFRTP, JFRTP, and PLA specimens using a universal tester (AG-IS 150 kN, Shimadzu) at a crosshead speed of 1.0 mm/min with strain gages attached to specimen surfaces [s:022]. Four specimens each were tested per material [s:022]. The CFRTP showed linear stress-strain behavior before fracture, with tensile modulus of 19.5 (±2.08) GPa and tensile strength of 185.2 (±24.6) MPa [s:014]. However, the tensile strain-to-failure decreased to 0.95 (±0.0873)% from 1.45 (±0.0945)% for neat PLA, due to the low strain-to-failure characteristics of carbon fibers [s:014]. SEM analysis revealed fiber pullout in both CFRTP and JFRTP specimens, indicating insufficient adhesion between fibers and thermoplastic resin—surface treatment of fibers is required for further enhancement [s:017]. Voids between filaments were also observed, common in FDM-type printing [s:017]. For JFRTP, the lack of tension applied to the twisted jute yarn during feeding created non-uniform fiber configuration and weak points; appropriate tension and torsional moment must be applied during printing [s:016]. The fiber volume fraction was low (6.6% for CFRTP), and the Young's modulus can be improved by increasing fiber content [s:019].
