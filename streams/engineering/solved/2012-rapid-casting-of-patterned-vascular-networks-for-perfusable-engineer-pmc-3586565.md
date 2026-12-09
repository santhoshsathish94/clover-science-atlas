---
schema_version: '2.1'
id: PMC-3586565
kind: solved_problem
title: Rapid casting of patterned vascular networks for perfusable engineered three-dimensional
  tissues
year: 2012
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 280d322d815e208dc1e516ee8b1dd3e22f2b546db9db240d9cc2fd90a820541b
one_sentence_insight: A rigid carbohydrate glass lattice 3D-printed inside living
  cell-laden hydrogel dissolves away in minutes, leaving behind a seamless, perfusable
  vascular network.
the_trick: A sucrose–glucose–dextran glass is stiff enough (Young's modulus ≈ 1 GPa)
  to self-support an open 3D lattice at room temperature, yet dissolves rapidly in
  aqueous media near 37 °C, so it can be cast into living tissue and washed away in
  minutes without harming cells. A thin PDLGA coating on the printed lattice prevents
  osmotic shock to encapsulated cells during dissolution, bridging the gap between
  mechanical rigidity and biocompatibility.
counterfactual: Without a sacrificial template, dense 3D cell constructs develop a
  necrotic core because diffusion alone cannot sustain physiologic cell densities
  (10–500 million cells/mL) beyond roughly 100–200 µm from any surface. Cells in the
  interior starve of oxygen and nutrients regardless of how the surrounding matrix
  is formulated.
enabling_conditions:
- Carbohydrate glass has Young's modulus ~1 GPa, sufficient to self-support an open
  3D lattice at room temperature
- Glass dissolves in minutes in aqueous media at physiological temperature (~37 °C)
- Glass is optically transparent in 365–550 nm range, avoiding shadowing artifacts
  during photopolymerization
- Glucose prevents sucrose recrystallization; dextran reinforces thermal stability
  of the glass
- PDLGA coating prevents osmotic shock to encapsulated cells during dissolution
- Filament diameter is tunable via nozzle translational velocity following a power-law
  relationship
problem_structure:
  objects: A sacrificial rigid lattice (carbohydrate glass) embedded in a cell-laden
    extracellular matrix (ECM) prepolymer, with tunable filament geometry, junction
    topology, and channel network architecture.
  unknown: A monolithic, interconnected, perfusable channel network with smooth walls
    and branched junctions, formed inside a thick 3D cell-laden hydrogel without seams
    or lamination artifacts.
  constraints: The sacrificial material must be simultaneously mechanically rigid
    (Young's modulus ~1 GPa) to hold an open lattice, biocompatible enough to dissolve
    without harming cells, optically transparent to avoid photopolymerization shadowing,
    and compatible with diverse ECM chemistries and crosslinking mechanisms (photopolymerization,
    enzymatic, ionic, thermal).
  objective: Maximize cell viability and metabolic function in the interior of thick
    3D constructs by ensuring every region is within diffusion distance of a perfusable
    channel, validated by albumin secretion, urea synthesis, and sustained blood perfusion.
  regime: Physiologically relevant cell densities (10–500 million cells/mL) in centimeter-scale
    3D constructs where pure diffusion fails; room-temperature processing with physiological-temperature
    dissolution.
  invariants: Channel network must remain open, smooth-walled, and leak-free under
    both laminar and pulsatile flow; junction topology must support branched flow;
    ECM material identity and crosslinking chemistry must not alter channel integrity
    after dissolution.
failed_attempts:
- approach: Layer-by-layer assembly (molding trenches into individual layers, then
    aligning and laminating)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Iterative lamination introduced seams and structural artifacts throughout
    the construct, constrained material and cell-type choices, and was too slow for
    practical fabrication.
  span: s:004
- approach: Bioprinting (dropwise deposition of cells and matrix)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Bioprinting was a slow serial process with fundamental limitations
    on print resolution, compatible materials, and viable cell types, preventing creation
    of complex interconnected networks.
  span: s:004
- approach: Sacrificial molding with rigid lattices cast into rubber or plastic
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Earlier proof-of-concept sacrificial approaches used materials that
    were not cytocompatible and could not be used in the presence of living cells
    encapsulated in a biologically relevant ECM.
  span: s:004
operator_interface:
  requires:
  - A rigid sacrificial scaffold material whose Young's modulus exceeds the surrounding
    medium's by ≥3 orders of magnitude yet dissolves completely in the solvent compatible
    with the target medium
  - A dissolution-triggering condition (solvent contact, temperature, or pH) that
    is orthogonal to the setting/crosslinking conditions of the surrounding medium
  - A coating or barrier layer that prevents osmotic shock from the dissolving scaffold
    to the surrounding medium during removal
  - A fabrication method capable of depositing the scaffold material in arbitrary
    3D geometries with controlled filament diameter
  produces:
  - A monolithic surrounding medium containing embedded, interconnected, open channels
    of arbitrary topology with smooth walls and seamless junctions
  - Channel network geometry fully specified by the printed scaffold topology, tunable
    via a single velocity-diameter power law
  conflicts_with:
  - Surrounding medium crosslinking conditions (high temperature, aggressive solvents,
    extreme pH) that degrade or prematurely dissolve the sacrificial scaffold
  - Scaffold material that is hygroscopic when ambient storage conditions cannot maintain
    dryness (e.g., humidity control or vacuum required)
  - Target geometries requiring feature sizes below the minimum printable filament
    diameter set by the power-law drawing limit
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: sacrificial_scaffold_dissolution
  abstract_form: 'Embed a rigid, dissolution-labile scaffold of arbitrary 3D topology
    into a deformable medium, then selectively remove the scaffold to leave behind
    a monolithic medium containing open, interconnected void channels conforming to
    the scaffold''s geometry.

    '
  before_state: 'A dense, continuous medium with no internal channels, unable to support
    transport through its interior volume; a separate rigid scaffold material exists
    that can be fabricated into arbitrary 3D lattice geometries but has not yet been
    integrated with the medium.

    '
  obstacle: 'Transport through the interior of a dense medium is limited by passive
    diffusion over distances exceeding a critical threshold, causing functional failure
    in the core; prior channel-creation methods either introduce structural seams
    at layer interfaces or require fabrication conditions incompatible with the medium''s
    composition or biological payload.

    '
  transformation: '(1) Fabricate a rigid scaffold into the desired 3D channel topology
    using a material whose stiffness (E_scaffold ≫ E_medium) supports self-standing
    open lattices at ambient conditions. (2) Encapsulate the scaffold within the medium
    and set the medium around it. (3) Apply a dissolution condition selective for
    the scaffold material but inert to the set medium, optionally mediated by a thin
    barrier coating to prevent osmotic damage during dissolution. (4) The scaffold
    dissolves and flows out, leaving open, interconnected channels with smooth walls
    and seamless junctions within the monolithic medium.

    '
  invariant_exploited: 'Exploits a three-order-of-magnitude gap in elastic modulus
    between scaffold and medium (E_scaffold ~ 1 GPa vs. E_medium ~ kPa–MPa) combined
    with a sharp solubility asymmetry: the scaffold is a non-crystallizing amorphous
    glass that is kinetically stable at ambient temperature but dissolves rapidly
    on contact with aqueous solvent, enabling selective removal without mechanical
    or chemical damage to the surrounding medium.

    '
  cost_paid: 'An additional material (the scaffold) and an additional fabrication
    step (scaffold printing) plus a coating step and a dissolution step; the scaffold
    material must be stored under controlled humidity to prevent premature moisture
    absorption; the medium''s crosslinking conditions must be compatible with the
    scaffold''s stability window; resolution is limited by the minimum printable filament
    diameter governed by a power-law velocity-diameter relationship.

    '
  preconditions:
  - A scaffold material exists with stiffness ≫ surrounding medium yet fully soluble
    in a solvent that does not disrupt the set medium
  - The surrounding medium can be set (crosslinked, gelled, or solidified) under conditions
    that do not degrade or prematurely dissolve the scaffold
  - The desired channel topology is fabricable by the chosen scaffold deposition method
    at the required feature resolution
  - An osmotic barrier coating can be applied to the scaffold without blocking its
    dissolution or altering channel surface properties adversely
  failure_modes:
  - Medium crosslinking conditions (temperature, pH, reactive species) exceed the
    scaffold's stability window, causing premature or incomplete dissolution
  - Scaffold absorbs ambient moisture before encapsulation, losing rigidity and collapsing
    the intended lattice geometry
  - Osmotic pressure differential during dissolution overwhelms the barrier coating,
    causing cell or matrix damage near channel walls
  - Minimum printable filament diameter (set by the power-law drawing limit) is larger
    than the desired channel feature size, limiting resolution
  - Channel topology contains isolated (non-interconnected) voids that cannot be cleared
    by dissolution flow, leaving trapped scaffold residue
sources:
- id: PMC-3586565
  title: Rapid casting of patterned vascular networks for perfusable engineered three-dimensional
    tissues
  url: https://doi.org/10.1038/nmat3357
solves:
- P-rapid-casting-of-patterned-vascular-networks-for-perfusa
uses:
- sacrificial-template-dissolution
breaks_obstacle:
- interior-transport-starvation-in-dense-media
- seam-accumulation-in-layered-fabrication
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4d1a1ec02707
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 66.04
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
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** 3D printing a rigid carbohydrate glass lattice inside a cell-laden ECM and then dissolving it leaves behind a monolithic, perfusable vascular network without seams, laminations, or photolithographic constraints [s:002][s:014].
- **The Trick:** A sucrose–glucose–dextran glass is stiff enough (Young's modulus = 1 GPa) to self-support an open 3D lattice at room temperature yet dissolves rapidly in aqueous media near 37 °C, so it can be cast into living tissue and washed away in minutes [s:005][s:022].
- **Counterfactual:** Without a sacrificial template, dense 3D cell constructs develop a necrotic core because diffusion alone cannot sustain physiologic cell densities (10–500 million cells/mL) [s:002][s:016].

## 1. What Was the Problem?

Living tissues rely on multiscale vascular networks to deliver nutrients and oxygen and to remove metabolic byproducts from every region of the body [s:003]. When cells are packed into a 3D engineered construct at physiologically relevant densities—approximately 10–500 million cells per milliliter—diffusion alone cannot reach the interior, and cells in the core quickly become necrotic [s:002][s:016]. The central challenge was to build a general, rapid method for creating perfusable, interconnected channel networks inside thick, cell-laden hydrogels, regardless of the particular ECM chemistry, crosslinking mechanism, or cell type being used [s:002][s:009]. Without such channels, even primary parenchymal cells such as hepatocytes—which are highly sensitive to hypoxia—cannot maintain metabolic function in the interior of a construct [s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Layer-by-layer assembly required molding a trench into one layer, then aligning and laminating a second layer on top, repeating iteratively to build channels [s:004]. This process was slow and introduced seams and structural artifacts throughout the construct, while simultaneously constraining the choice of materials, channel geometries, and cells that could survive the repeated fabrication steps [s:004]. Bioprinting, which deposits cells and matrix dropwise, was also a slow serial process with limitations on print resolution, compatible materials, and viable cell types [s:004]. Earlier proof-of-concept sacrificial molding attempts cast a rigid lattice into rubber or plastic, but those approaches were not cytocompatible—they could not be used in the presence of living cells encapsulated in a biologically relevant ECM [s:004]. The bottleneck was therefore a material that was simultaneously mechanically rigid enough to hold a 3D open lattice and biocompatible enough to dissolve without harming nearby cells [s:005].

## 3. What Solution Worked

The authors developed a carbohydrate glass from a mixture of 25 g glucose, 53 g sucrose, 10 g dextran (86 kDa), and 50 mL reverse osmosis water, warmed to 165 °C to form a liquid glass [s:018]. This glass is mechanically stiff and brittle at room temperature, with a Young's modulus of 1 GPa, maximum strength of 28 MPa, and maximum strain of 3.25% [s:022]. It is also optically transparent in the 365–550 nm range, so it does not shadow photopolymerized gels [s:022][s:009]. The glass was 3D printed at 110 °C through a steel nozzle on a modified RepRap Mendel printer, with filament diameter controlled by nozzle travel speed following a power law from glass fiber drawing [s:007][s:018]. After printing, the lattice was coated with a thin layer of poly(D-lactide-co-glycolide) (PDLGA) to prevent osmotic damage during dissolution [s:008]. The coated lattice was then encapsulated in cell-laden ECM, crosslinked, and the glass dissolved away in minutes, leaving open, interconnected, perfusable channels [s:008][s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Material formulation.** A sucrose–glucose–dextran mixture was boiled to 165 °C to remove water and form a stable, non-recrystallizing glass; glucose prevented sucrose recrystallization, and dextran reinforced temperature stability [s:006][s:018].
2. **3D printing the sacrificial lattice.** The hot glass was extruded at 110 °C through a 16- or 18-gauge steel nozzle under nitrogen pressure; filament diameter was tuned solely by varying nozzle translational velocity, following a power-law relationship D(v) derived from glass fiber drawing models [s:007][s:018].
3. **Melt-fusion junctions.** Controlling the temperature of the build platform allowed smooth melt fusions at filament intersections, creating intervessel junctions after dissolution [s:007][s:008].
4. **PDLGA coating.** The printed lattice was immersed in a 25 mg/mL PDLGA solution in chloroform for up to 5 min, forming a thin barrier that prevented osmotic shock to encapsulated cells during dissolution [s:008][s:018].
5. **ECM encapsulation and crosslinking.** The coated lattice was suspended in a mold and surrounded by a cell-laden ECM prepolymer (PEGDA, fibrin, Matrigel, or agarose), then crosslinked by the appropriate method (photopolymerization, thrombin, warming, or cooling) [s:009][s:020].
6. **Sacrificial dissolution.** After crosslinking, the construct was immersed in aqueous media; the glass dissolved in minutes and flowed out through channels rather than through the bulk gel, leaving open, smooth-walled cylindrical channels [s:008][s:009].
7. **Endothelialization and perfusion.** HUVECs were injected through a single inlet into the channel network, reached confluence within 1 day, and the endothelialized channels sustained positive-pressure pulsatile flow of human blood with branched flow at junctions [s:011][s:021].
8. **Functional validation.** Perfused constructs of primary rat hepatocytes (24×10⁶ cells/mL) showed substantially higher albumin secretion and urea synthesis after 8 days compared to slab gels without channels [s:013][s:025].

## 5. Concrete Walkthrough / Core Equation

The filament diameter D(v) during 3D printing follows a power law derived from glass fiber drawing: D(v) = A · v^(−n), where A is a constant incorporating nozzle diameter and extrusion flow rate, and v is the nozzle translational velocity [s:007][s:022]. Below is a deterministic numpy check using fixed values to verify the algebraic identity for two nozzle speeds. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Power-law filament drawing: D(v) = A * v**(-n)
A = 1.2          # constant (mm^(1+n) · s^n), illustrative
n = 0.5          # power-law exponent, illustrative

v_slow = 10.0    # mm/s, slow nozzle speed
v_fast = 40.0    # mm/s, fast nozzle speed

D_slow = A * v_slow ** (-n)
D_fast = A * v_fast ** (-n)

# Verify identity: D_slow / D_fast = (v_fast / v_slow)**n
ratio_from_D = D_slow / D_fast
ratio_from_v = (v_fast / v_slow) ** n

assert np.isclose(ratio_from_D, ratio_from_v, atol=1e-10), \
    f"Ratio mismatch: {ratio_from_D} vs {ratio_from_v}"
assert np.isclose(D_slow, 1.2 * 10.0**(-0.5), atol=1e-10), \
    "Slow-speed diameter check failed"
```

## 6. Verification & Where It Breaks

The approach was validated across a wide range of ECM materials—PEG hydrogels, fibrin, Matrigel, alginate, and agarose—each crosslinked by a different mechanism (photopolymerization, enzymatic activity, ionic interaction, protein precipitation, or thermal gelation), with no visible shadowing artifacts in photopolymerized gels [s:009][s:022]. Perfusion of human blood under both laminar and turbulent pulsatile flow confirmed that the monolithic gel with smooth interchannel junctions did not leak [s:011]. Functional assays—destabilized EGFP expression in HEK293T cells, albumin secretion, and urea synthesis in primary hepatocytes—demonstrated that perfused channels rescued metabolic activity in the gel core where slab gels failed [s:012][s:013][s:025]. The carbohydrate glass lattice could be shipped under ambient conditions between laboratories without degradation, enabling distributed fabrication [s:015]. However, the glass is hygroscopic and must be stored at 45 °C or in a vacuum chamber to prevent moisture absorption before use [s:018]. The PDLGA coating, while protecting cells from osmotic shock, adds a processing step that must be completed before ECM casting [s:008]. The method assumes the ECM can be crosslinked without thermally or chemically damaging the glass lattice, which limits compatibility with ECMs requiring very high or very aggressive crosslinking conditions [s:009].
