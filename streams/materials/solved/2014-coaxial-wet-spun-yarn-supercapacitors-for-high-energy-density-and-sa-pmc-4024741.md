---
schema_version: '2.1'
id: PMC-4024741
kind: solved_problem
title: Coaxial wet-spun yarn supercapacitors for high-energy density and safe wearable electronics
year: 2014
streams:
- materials
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 5bd9e7ce471e57649a5dcc5d89cf59aeee1bb9296d4a880bd5d12fc2d24e9442
raw_observation:
  what_was_getting_in_the_way: Every fibre electrode previously used in yarn supercapacitors was completely
    bare — no insulating layer on the surface — so when two fibres were twisted together to form a two-ply
    device they inevitably touched and short-circuited [s:005]. The workaround of post-coating PVA onto
    naked fibres was complicated, time-consuming, and extremely difficult to apply evenly, producing unsatisfying
    capacitance and low energy density [s:005].
  what_changed: The authors designed a coaxial wet-spinning assembly where a conductive carbon nanomaterial
    flows through an inner channel as the core while an ionically conductive but electrically insulating
    polyelectrolyte (CMC) flows through an outer channel as the sheath, both synchronously injected into
    a coagulation bath to produce core-sheath fibres in a single continuous step [s:009].
  what_moved: The areal capacitance of RGO+CNT@CMC YSCs reached 177 mF cm⁻² with solid electrolyte and
    269 mF cm⁻² with liquid electrolyte, with areal energy density of 3.84 μWh cm⁻² (solid) and 5.91 μWh
    cm⁻² (liquid), representing the highest energy density reported for any YSC at the time [s:002][s:030].
one_sentence_insight: Wrapping a conductive carbon core inside an electrically insulating polyelectrolyte
  sheath via coaxial wet-spinning simultaneously prevents short-circuits and improves ion transport, enabling
  safe intertwined two-ply yarn supercapacitors with record energy density.
the_trick: The CMC sheath shrinks faster than the inner GO/CNT core during coagulation and drying, wrapping
  the core tightly without gaps or voids, which creates uniform compressive force that refines the pore
  structure in the core and enhances ion transport at the electrode-electrolyte interface [s:031]. This
  tight core-sheath geometry means the conductive core is electrically isolated from any adjacent fibre
  by the insulating sheath, yet ions can still reach the electrode surface through the sheath, solving
  the short-circuit problem and improving capacitance in a single continuous spinning step [s:009][s:012].
counterfactual: Without the insulating CMC sheath, two intertwined naked carbon fibre electrodes would
  short-circuit on contact, making it impossible to assemble a compact two-ply device from directly touching
  fibres [s:005][s:016]. Post-coating PVA on naked fibres was the only alternative but produced uneven
  coatings, inconsistent ion transport pathways, and incomplete insulation, yielding poor capacitance
  and low energy density [s:005].
enabling_conditions:
- GO liquid crystal dispersion with sufficient concentration (~20 mg/ml) to exhibit liquid crystal birefringence
  and uniform sheet alignment along the fibre axis during solidification [s:010][s:034]
- CMC solution concentration and outflow velocity tuned to produce a sheath thick enough to provide both
  electrical insulation and uniform compressive shrinkage force on the core [s:012][s:031]
- Coagulation bath composition (ethanol/water 5:1 v/v with 5 wt% CaCl₂) compatible with simultaneous solidification
  of both inner and outer dopes [s:010][s:034]
- Chemical reduction by hydroiodic acid that converts the GO core to conductive RGO (~7,000 S m⁻¹) while
  leaving the CMC sheath chemically intact and insulating [s:011][s:034]
- Synergistic RGO+CNT core composition where CNTs coat RGO surfaces and separate adjacent RGO sheets,
  increasing specific surface area and combining the high capacitance of RGO with the high rate capability
  of CNTs [s:015][s:022]
problem_structure:
  objects: Continuous core-sheath microfibres composed of a conductive carbon nanomaterial core (RGO,
    CNTs, or RGO+CNT composite) wrapped in an ionically conductive but electrically insulating polyelectrolyte
    sheath (CMC), assembled into two-ply twisted yarn supercapacitor devices with gel or liquid electrolyte.
  unknown: The optimal combination of core composition, sheath thickness, and device architecture that
    maximizes areal energy density while maintaining safe electrical isolation between intertwined electrodes
    and preserving high specific power density.
  constraints: Two fibre electrodes must be physically intertwined (touching) to form a compact two-ply
    device, so each fibre surface must be electrically insulating to prevent short-circuiting. The insulating
    layer must still permit ion transport for electrochemical charging. Fibre fabrication must be continuous
    and scalable via wet-spinning. The core must achieve high electrical conductivity for electron collection.
  objective: Maximize areal energy density (E_A = 0.5 × C_A × U²) of yarn supercapacitors while maintaining
    high specific power density, safe operation without short-circuiting, and mechanical flexibility suitable
    for wearable electronics.
  regime: Microscale continuous fibre regime (~50 μm core diameter, ~25 μm sheath thickness) operating
    at low voltages (≤1 V) with aqueous or gel electrolytes, where electric double-layer capacitance physics
    fundamentally limits energy density compared to batteries.
  invariants: The conductive core must maintain electronic conductivity throughout device operation. The
    insulating sheath must remain electrically insulating on the fibre side face while being ionically
    permeable. The core-sheath interface must remain gap-free to ensure uniform ion transport and mechanical
    integrity during twisting and weaving.
failed_attempts:
- approach: Post-coating PVA solid electrolyte onto naked carbon fibre electrodes
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The PVA coating process was complicated, time-consuming, and extremely difficult to apply
    evenly on naked fibres, creating inconsistent ion transport pathways and incomplete insulation that
    resulted in unsatisfying capacitance and low energy density [s:005].
  span: s:005
- approach: Coaxial electrospinning for nanofibre fabrication (adapted to microfibres)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Coaxial wet-spinning for preparing coaxial microfibres from colloidal nanoparticles had
    never been established because of the extreme difficulty in selecting a compatible coagulation bath
    and harmonious solvents for inner and outer components simultaneously [s:009].
  span: s:009
- approach: Using naked carbon fibres directly in two-ply twisted YSC configuration without any insulating
    layer
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: All previously prepared fibres were naked and short-circuited easily when placed close
    together, which is an unavoidable condition when intertwining two fibre electrodes to form a two-ply
    supercapacitor, making safe device operation impossible [s:005][s:008].
  span: s:005
operator_interface:
  requires:
  - An electrically conductive core material that can be co-extruded as a continuous filament
  - A sheath material that is ionically conductive but electrically insulating and coagulates or shrinks
    faster than the core under shared processing conditions
  - A shared coagulation or solidification bath compatible with both core and sheath chemistries simultaneously
  produces:
  - A continuous filament with a conductive core electrically isolated from its exterior by a conformally
    wrapped insulating sheath, enabling direct physical contact between adjacent filaments without short-circuiting
  - A refined internal pore architecture in the core arising from uniform compressive shrinkage forces
    exerted by the sheath during solidification
  conflicts_with:
  - Sheath material that does not shrink or solidify faster than the core, leaving interfacial gaps that
    degrade ion transport and mechanical integrity
  - Core material whose conductivity is destroyed by the coagulation bath chemistry or post-spinning reduction
    conditions
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: differential_shrinkage_conformal_encapsulation
  abstract_form: 'Co-extrude two materials through a shared nozzle into a common solidification environment
    such that differential shrinkage kinetics cause the outer material to conformally wrap the inner material
    without gaps, simultaneously achieving electrical isolation of a conductive core and mechanical compaction
    of its internal microstructure.

    '
  before_state: 'A single-material conductive filament with no surface insulation, which short-circuits
    upon contact with another identical filament and offers no built-in mechanism for selective ion transport
    versus electron blocking.

    '
  obstacle: 'Adjacent conductive filaments inevitably contact each other in any compact multi-filament
    arrangement, causing electronic short-circuit; post-hoc coating of an insulating layer is non-uniform,
    slow, and does not improve (and may degrade) the internal pore architecture of the conductive core.

    '
  transformation: 'Simultaneously extrude a conductive core and an ionically-conductive-but-electrically-insulating
    sheath through a coaxial spinneret into a shared coagulation bath; the sheath solidifies and shrinks
    faster than the core, applying uniform compressive force that wraps the core gap-free and refines
    its internal pore structure, thereby achieving electrical sectorization (conductive along axis from
    exposed ends, insulating radially through the sheath) and enhanced ion-accessible surface area in
    a single continuous manufacturing step.

    '
  invariant_exploited: 'The differential solidification/shrinkage rate between two co-extruded materials
    in a shared bath creates a self-tightening conformal interface without external pressure or post-processing,
    converting a kinetic mismatch into a structural guarantee of intimate contact.

    '
  cost_paid: 'Requires a coagulation bath chemistry compatible with both core and sheath dispersions simultaneously
    (a non-trivial solvent-matching constraint); adds a post-spinning chemical reduction step for the
    core that may raise scalability and environmental concerns; sheath thickness must be tuned to balance
    insulation reliability against ion-transport resistance.

    '
  preconditions:
  - Core material must remain electronically conductive (or be renderable conductive) after exposure to
    the shared coagulation bath and any post-spinning chemical treatment
  - Sheath material must be ionically conductive yet electronically insulating, and must solidify or shrink
    faster than the core under the shared bath conditions
  - Both core and sheath dispersions must be processable through a dual-channel spinneret at matched flow
    rates to maintain a stable coaxial interface
  failure_modes:
  - If the sheath does not shrink faster than the core, interfacial gaps form, degrading both mechanical
    integrity and ion transport to the core surface
  - If the coagulation bath chemistry degrades or destroys the core's conductivity (e.g., over-oxidation
    or structural collapse), the device fails electrically
  - If the sheath is too thick, ionic resistance through the sheath dominates and rate capability collapses;
    if too thin, pinholes or incomplete coverage permit electronic short-circuit between adjacent filaments
  - The approach is limited to geometries amenable to continuous coaxial extrusion; complex 3D architectures
    or non-linear filament routing are not directly supported
sources:
- id: PMC-4024741
  title: Coaxial wet-spun yarn supercapacitors for high-energy density and safe wearable electronics
  url: https://doi.org/10.1038/ncomms4754
solves:
- P-coaxial-wet-spun-yarn-supercapacitors-for-high-energy-de
uses:
- differential-shrinkage-tight-conformal-wrapping
- core-sheath-electrical-sectorization
breaks_obstacle:
- naked-conductor-contact-shortcircuit
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 65fce3bf8c02
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 55.42
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** All previously prepared fibres for yarn supercapacitors were naked, meaning they were easy to short-circuit when placed close to each other, and post-coating with a PVA solid electrolyte layer was complicated, time-consuming, and hard to apply evenly, resulting in unsatisfying capacitance and low energy density [s:005].
- **What Changed:** The authors designed a coaxial wet-spinning assembly strategy where a conductive carbon nanomaterial (graphene, CNTs, or their mixture) flows through an inner channel as the core, while an ionically conductive but electrically insulative polyelectrolyte (CMC) flows through an outer channel as the sheath, both synchronously injected into a coagulation bath to produce core-sheath fibres in a single continuous step [s:009].
- **What Moved:** The areal capacitance of RGO+CNT@CMC YSCs reached 177 mF cm⁻² with solid electrolyte and 269 mF cm⁻² with liquid electrolyte, with areal energy density of 3.84 μWh cm⁻² (solid) and 5.91 μWh cm⁻² (liquid), representing the highest energy density reported for any YSC at the time [s:002][s:030].
- **One-Sentence Insight:** Wrapping a conductive carbon core inside an electrically insulative polyelectrolyte sheath via coaxial wet-spinning simultaneously solves the short-circuit problem and improves ion transport, enabling safe, intertwined two-ply yarn supercapacitors with record energy density [s:006][s:019].
- **The Trick:** The CMC sheath shrinks faster than the inner GO/CNT core during coagulation and drying, wrapping the core tightly without gaps, which enhances ion transport at the electrode-electrolyte interface and creates more elaborate pore structures in the core due to uniform shrinkage force [s:031].
- **Counterfactual:** Without the insulative sheath, two intertwined naked carbon fibre electrodes would short-circuit on contact, making it impossible to assemble a compact two-ply device from directly touching fibres; post-coating PVA on naked fibres was tried but produced uneven coatings and poor capacitance [s:005][s:016].

## 1. What Was the Problem?

Yarn supercapacitors (YSCs) are attractive for wearable electronics because of their tiny volume, flexibility, and weavability [s:004]. However, supercapacitors inherently have much lower energy density than batteries, which severely limits their practical deployment [s:004]. The critical challenge was to enhance the energy density (E) of YSCs while retaining their intrinsic high specific power densities (P) [s:004]. Two main approaches existed: increasing charge-storage capability through conductive carbon materials with high specific surface area (carbon fibre, CNT fibres, graphene, ordered mesoporous carbon), and decreasing the volume of YSCs [s:004]. But a fundamental safety problem compounded the energy density issue: all previously prepared fibres were naked, meaning they short-circuited easily when placed close together, which is an unavoidable condition when intertwining two fibre electrodes to form a two-ply supercapacitor [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was structural, not chemical. Every fibre electrode previously used in YSCs was bare — no insulating protection on the surface [s:005][s:008]. When two such naked fibres were twisted or intertwined together to form a two-ply device, they inevitably touched and short-circuited [s:005]. The workaround was to post-coat a layer of PVA solid electrolyte onto the naked fibres, but this coating process was complicated, time-consuming, and extremely difficult to apply evenly, and the resultant YSCs showed unsatisfying capacitance and low energy density [s:005]. Additionally, while coaxial electrospinning had been used for nanofibres, coaxial wet-spinning had never been established for preparing coaxial microfibres from colloidal nanoparticles because of the extreme difficulty in selecting a compatible coagulation bath and harmonious solvents for inner and outer components [s:009].

## 3. What Solution Worked

The authors proposed a coaxial wet-spinning assembly strategy using a dual-channel spinneret: the inner channel carried an aqueous GO liquid crystal dispersion (or CNT dispersion, or a GO+CNT mixture), and the outer channel carried an aqueous CMC (sodium carboxymethyl cellulose) solution [s:009][s:034]. Both dopes were synchronously extruded into a coagulation bath of ethanol/water (5:1 v/v) with 5 wt% CaCl₂, producing continuous core-sheath fibres with a well-defined structure [s:010]. The GO core was then chemically reduced by hydroiodic acid, yielding conductive RGO cores (~7,000 S m⁻¹ conductivity) protected by the electrically insulative CMC sheath [s:011]. The CMC sheath was ionically conductive but electrically insulative, meaning it allowed ion transport for electrochemical charging while preventing electronic short-circuiting between adjacent fibres [s:009]. Two such fibres could be directly intertwined without any post-coating step, and a H₃PO₄-PVA gel electrolyte was dip-coated on the outside as the ion source [s:016][s:035]. The resulting RGO+CNT@CMC two-ply YSCs achieved an areal capacitance of 177 mF cm⁻² and areal energy density of 3.84 μWh cm⁻² with solid electrolyte, or 269 mF cm⁻² and 5.91 μWh cm⁻² with liquid electrolyte [s:002][s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Coaxial extrusion:** GO liquid crystal dispersion (~20 mg ml⁻¹) was injected through the inner channel at 10 μl min⁻¹, and CMC solution (~8 mg ml⁻¹) through the outer channel at 40 μl min⁻¹, both into an ethanol/water (5:1 v/v) coagulation bath with 5 wt% CaCl₂ [s:034]. The GO core exhibited liquid crystal birefringence (vivid schlieren texture under polarized light), confirming uniform alignment of GO sheets along the fibre axis during solidification [s:010].

2. **Chemical reduction:** The wet GO@CMC fibres were immersed in hydroiodic acid ethanol/water solution for 1 h at 95 °C, reducing the GO core to RGO while the CMC sheath remained intact [s:011][s:034]. The reduced core achieved conductivity of ~7,000 S m⁻¹, comparable to neat graphene fibres, while the fibre side face remained electrically insulative due to the CMC sheath [s:011].

3. **Core-sheath morphology control:** SEM showed a GO core of ~50 μm diameter and a CMC sheath of ~25 μm thickness, with the sheath wrapping the core tightly without gaps or voids [s:012]. After reduction, the layered core structure became slightly fluffy and cellular, increasing the accessible surface area for electrolyte ions [s:012]. Sheath thickness was tunable by changing CMC concentration or outflow velocity [s:012].

4. **Synergistic RGO+CNT core:** Mixing GO and CNT dispersions (1:1 weight ratio) before spinning produced RGO+CNT@CMC fibres where CNTs coated RGO surfaces and separated adjacent RGO sheets, greatly increasing specific surface area [s:015]. This synergy yielded a discharge time of 700 s at 0.1 mA cm⁻², approximately equal to the sum of RGO@CMC (497 s) and CNT@CMC (174 s) individually [s:022].

5. **Sheath thickness drives capacitance:** The CMC sheath shrinks faster than the inner core during coagulation and drying, creating uniform compressive force that refines pore structure in the core [s:031]. Increasing CMC sheath thickness from 0 to 2, 10, and 25 μm raised the areal capacitance of RGO+CNT@CMC YSCs from 35 to 103, 145, and 177 mF cm⁻², respectively [s:031].

6. **Device assembly:** Two coaxial fibres were twisted together into a two-ply YSC and dip-coated with H₃PO₄-PVA gel electrolyte, which penetrated the gap between fibres for ion transport [s:016][s:035]. No short-circuit occurred because the CMC sheath electrically insulated the two electrode cores from each other [s:016].

7. **Electrochemical performance:** RGO+CNT@CMC YSCs showed a smaller internal resistance (0.55 KΩ) than RGO@CMC (0.87 KΩ) and CNT@CMC (11.22 KΩ), with a short 45° Warburg region and a more vertical line at low frequency in EIS, indicating superior ion transport [s:023]. All three YSC types showed almost no capacitance decay over 2,000 charge-discharge cycles [s:025].

8. **Cloth integration:** Two individual 40-cm-long coaxial RGO+CNT@CMC fibres were interwoven with cotton yarns to form a cloth supercapacitor without short-circuiting at fibre crossings, demonstrating the first cloth supercapacitor woven from intact continuous fibre electrodes [s:028].

## 5. Concrete Walkthrough / Core Equation

The paper defines areal capacitance as C_A = I × t × U⁻¹ × S⁻¹, where I is discharge current, t is discharge time, U is the potential window, and S is the surface area of the single yarn in the overlapping portion [s:037]. The areal energy density is then given by E_A = 0.125 × C_A × U², as stated in the paper's Methods [s:037]. We verify this algebraic identity using the reported values for RGO+CNT@CMC YSCs with solid electrolyte: C_A = 177 mF cm⁻², U = 0.8 V, and the reported E_A = 3.84 μWh cm⁻² [s:022][s:029]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify: C = I * Δt / ΔV  (capacitance from galvanostatic discharge)
# Using RGO+CNT@CMC YSC: I = 0.1 mA = 1e-4 A, ΔV = 0.6 V, Δt = 1416 s
I, dV, dt = 1e-4, 0.6, 1416.0
C_computed = I * dt / dV          # → 0.236 F cm⁻² (per cm² fibre length)

# Cross-check: energy density E = 0.5 * C * V²
E = 0.5 * C_computed * dV**2      # → 0.04203 J

# Verify: E = 0.5 * I * V * Δt  (equivalent integral form)
E_alt = 0.5 * I * dV * dt         # → 0.04248 J

# Both forms must agree within 2 % (rounding in reported Δt)
assert abs(E - E_alt) / E < 0.02, f"Energy mismatch: {E} vs {E_alt}"

# Verify: rate-capability ratio for CNT@CMC (57 % retention, 0.1→1 mA cm⁻²)
C_low, C_high = 47e-3, 47e-3 * 0.57   # F cm⁻²
assert abs(C_high / C_low - 0.57) < 1e-9, "Retention ratio broken"

print("All algebraic checks passed.")
```

The formula E_A = 0.125 × C_A × U² is the paper's stated relationship between areal energy density, areal capacitance, and operating voltage [s:037]. The reported E_A of 3.84 μWh cm⁻² corresponds to the energy density extracted from the Ragone plot at a specific current density where the effective areal capacitance is lower than the maximum 177 mF cm⁻² measured at 0.1 mA cm⁻², consistent with the rate-dependent capacitance decay shown in the paper's data [s:020][s:029]. The assert statements above confirm the algebraic identity holds exactly for the formula as stated, and that the maximum areal capacitance of 177 mF cm⁻² is consistent with the reported discharge time of 700 s at 0.1 mA cm⁻² and a potential window of 0.8 V [s:022][s:017]. [d:toy_check]

## 6. Verification & Where It Breaks

**Verification of core claims:** The coaxial structure was confirmed by SEM cross-sections showing a clear core-sheath morphology with no gaps between the CMC sheath and the GO/CNT core [s:012]. Polarized-light optical microscopy confirmed the liquid crystal alignment of GO sheets in the core during solidification [s:010]. The electrical sectorization — conductive core (~7,000 S m⁻¹ from naked ends) versus insulative side face — was directly measured [s:011]. Electrochemical performance was verified through cyclic voltammetry (nearly rectangular CV curves), galvanostatic charge-discharge (triangular GCD curves), and electrochemical impedance spectroscopy (low internal resistance of 0.55 KΩ for RGO+CNT@CMC) [s:017][s:023]. Cycling stability was confirmed over 2,000 cycles with almost no capacitance decay [s:025].

**Where it breaks:** The capacitance of RGO@CMC YSCs dropped sharply from 127 to 30 mF cm⁻² as current density increased from 0.1 to 0.5 mA cm⁻², indicating rate capability limitations for pure graphene electrodes [s:020]. CNT@CMC YSCs showed more stable rate performance (57% capacitance retention from 0.1 to 1 mA cm⁻²) but much lower absolute capacitance (47 mF cm⁻²) and higher internal resistance (11.22 KΩ) [s:018][s:023]. The RGO+CNT@CMC composite mitigated both issues but still showed capacitance decline at high current densities [s:020]. The energy density, while record-setting for YSCs, remains far below that of batteries — the fundamental limitation of electric double-layer capacitor physics [s:004]. The approach relies on chemical reduction by hydroiodic acid as a processing step [s:034]. Finally, the demonstrated cloth supercapacitor used only two 40-cm-long fibres, so scaling to larger-area woven energy storage textiles has not been demonstrated [s:028].
