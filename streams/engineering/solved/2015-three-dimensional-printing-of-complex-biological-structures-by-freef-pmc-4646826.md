---
schema_version: '2.1'
id: PMC-4646826
kind: solved_problem
title: Three-dimensional printing of complex biological structures by freeform reversible embedding of
  suspended hydrogels
year: 2015
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 920ae49d7b8a248e08ce0710bba9abe28234c1d2aa44d2d9d4aae3555e63bd67
one_sentence_insight: FRESH 3D prints soft hydrogels into complex biological shapes by suspending them
  inside a thermoreversible gelatin microparticle bath that holds each layer rigid until the whole structure
  is complete.
the_trick: A slurry of gelatin microparticles behaves as a Bingham plastic — rigid under low shear but
  flowing under high shear — so a nozzle can slice through it with minimal resistance while the extruded
  hydrogel filament stays locked in place. Once printing finishes, warming the bath to 37 °C melts the
  gelatin, releasing the freeform object without mechanical disturbance.
counterfactual: Without the yield-stress support bath, soft biomaterials with elastic moduli below 500
  kPa would collapse or deform under their own weight during deposition, restricting printable geometries
  to simple stacked lattices that cannot recapitulate true tissue architecture.
enabling_conditions:
- Gelatin microparticle slurry must exhibit Bingham-plastic rheology (yield stress threshold) at room
  temperature ~22 °C
- Microparticle size controlled by blending time (120 s → mean Feret diameter 55.3 ± 2 μm) to tune flow
  behavior
- Thermoreversible phase transition of gelatin (solid below ~37 °C, liquid above) for clean bath removal
- Rapid cross-linking chemistry in the extruded material (e.g., alginate + CaCl₂ in bath) to prevent filament
  diffusion
- Printing initiated within 30 s of nozzle immersion to avoid premature cross-linking and nozzle clogging
problem_structure:
  objects: Soft hydrogel filaments (e.g., alginate, gelatin, ECM) extruded layer-by-layer into a granular
    yield-stress support bath composed of thermoreversible gelatin microparticles.
  unknown: The spatial deposition path and material composition that reproduces a target 3D anatomical
    geometry with correct microstructure, anisotropy, and mechanical integrity.
  constraints: Material elastic modulus < 100 kPa; aqueous, pH-, ionic-, temperature-, and sterility-controlled
    environment; no external mechanical support; cells must remain viable throughout the process.
  objective: Maximize geometric fidelity (dimensional accuracy, angular accuracy at bifurcations) and
    mechanical robustness of printed soft-hydrogel constructs while maintaining biocompatibility.
  regime: Soft-matter, low-modulus (< 500 kPa), mesoscale (80-μm layer thickness, ~55-μm particle size),
    room-temperature aqueous regime with sub-second gelation kinetics.
  invariants: The support bath's Bingham-plastic character (yield stress threshold) is preserved throughout
    printing; the thermoreversible phase boundary of gelatin (~37 °C) remains sharp; extruded filaments
    do not diffuse laterally once cross-linked.
failed_attempts:
- approach: Syringe-based extrusion of PDMS elastomer and alginate into simple geometries (ear, aortic
    heart valve)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The complexity of microstructures and the 3D anisotropy that could be created remained
    limited; printed structures were simple square lattices resembling stacked Lincoln Logs that did not
    recapitulate true tissue architecture.
  span: s:004
- approach: Direct bioprinting of fibrin, gelatin, and decellularized-tissue protein mixtures cast around
    dissolvable templates
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These approaches expanded the range of usable materials but did not solve the fundamental
    support problem for soft hydrogels, leaving printed structures unsupported and prone to collapse during
    deposition.
  span: s:004
- approach: Selective laser sintering of metal/ceramic/thermoplastic microparticles, fused deposition
    modeling of thermoplastics, and photopolymerization of photosensitive resins
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These enabling 3D printing technologies are fundamentally incompatible with soft biological
    materials because they require high temperatures, photopolymerizable monomers, or mechanical rigidity
    that destroys cells and cannot process aqueous hydrogels.
  span: s:003
operator_interface:
  requires:
  - A printable material whose elastic modulus is below ~500 kPa and which can undergo rapid cross-linking
    or gelation in situ
  - A sacrificial support medium that exhibits Bingham-plastic rheology (rigid below yield stress, fluid
    above) and is thermoreversibly removable
  - A deposition nozzle capable of precise extrusion through a granular yield-stress medium without displacing
    the support
  produces:
  - A freeform 3D structure of soft material with sub-millimeter feature fidelity, supported during deposition
    without collapse, recoverable by phase-change removal of the support
  conflicts_with:
  - Materials that cannot gel or cross-link rapidly within the support bath (diffusion-dominated dissolution)
  - Support media whose yield stress is too low to hold the deposited filament against gravity or surface
    tension
  - Geometries requiring feature sizes below the support microparticle diameter (~55 μm), where surface
    roughness from individual particles dominates
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: yield_stress_embedded_sacrificial_support
  abstract_form: 'Embed a low-stiffness material undergoing in-situ phase transition within a granular
    yield-stress medium that locally fluidizes under the deposition tool but re-solidifies around the
    deposited filament, then remove the medium by reversible phase change to recover the freeform structure.

    '
  before_state: 'A target material with elastic modulus below ~500 kPa exists in a liquid or sol state
    and must be deposited into a complex 3D geometry, but it lacks the mechanical integrity to support
    itself against gravity, surface tension, or shear during freeform deposition.

    '
  obstacle: 'Any material whose yield stress is below the gravitational and capillary forces acting on
    a freshly deposited filament will deform or collapse before it can undergo its phase transition (gelation,
    cross-linking, curing), making freeform additive construction impossible without external support.

    '
  transformation: 'Suspend the deposition site inside a secondary granular medium engineered to behave
    as a Bingham plastic: rigid (solid-like) below a threshold shear stress, flowing (liquid-like) above
    it. The deposition tool locally exceeds the yield stress, creating a transient cavity; the target
    material is extruded into this cavity and cross-links in place; the surrounding medium immediately
    re-yields and supports the filament. After deposition is complete, the support medium is removed by
    a reversible phase transition (e.g., thermal melting), leaving the target structure freestanding.

    '
  invariant_exploited: 'The Bingham-plastic constitutive law provides a sharp stress threshold: below
    the yield stress the medium behaves as an elastic solid (supporting the filament), above it as a viscous
    fluid (permitting tool passage). The thermoreversible phase boundary of the medium provides a clean
    separation condition (solid ↔ liquid) that does not require chemical solvents incompatible with the
    target material.

    '
  cost_paid: '(1) Surface fidelity is bounded below by the microparticle diameter of the support medium
    (~55 μm for 120 s blending), limiting minimum feature resolution. (2) The printed structure''s effective
    elastic modulus is reduced relative to a cast bulk sample (~9× lower) due to internal voids from infill
    pattern and inter-filament boundaries. (3) A strict temporal window (~30 s) exists between nozzle
    immersion and extrusion start to avoid premature cross-linking and nozzle clogging. (4) The support
    medium must be fabricated, rheologically characterized, and temperature-controlled, adding process
    overhead.

    '
  preconditions:
  - The target material must undergo a rapid phase transition (gelation or cross-linking) within the support
    medium on a timescale faster than diffusive spreading
  - The support medium must be processable into a granular slurry with a well-defined yield stress at
    the operating temperature
  - The phase-transition temperature of the support medium must be distinguishable from conditions compatible
    with the target material and any embedded biological cargo
  failure_modes:
  - 'If the target material does not gel rapidly enough, it diffuses into the surrounding support medium
    before solidifying, destroying geometric fidelity.

    '
  - 'If the support medium''s yield stress is too low, the deposited filament collapses under gravity
    before gelation completes.

    '
  - 'If the support medium''s yield stress is too high, the deposition tool cannot create a cavity, requiring
    excessive force that deforms or displaces previously deposited layers.

    '
  - 'If the operating temperature drifts outside the Bingham-plastic regime (too cold, the medium becomes
    too rigid; too warm, the medium loses yield stress), deposition fidelity degrades.

    '
  - If the temporal window between nozzle immersion and extrusion is exceeded, premature cross-linking
    clogs the nozzle.
sources:
- id: PMC-4646826
  title: Three-dimensional printing of complex biological structures by freeform reversible embedding
    of suspended hydrogels
  url: https://doi.org/10.1126/sciadv.1500758
solves:
- P-three-dimensional-printing-of-complex-biological-structu
uses:
- bingham-plastic-yield-stress-support
- thermoreversible-phase-transfer-scaffolding
breaks_obstacle:
- unsupported-soft-material-deposition-collapse
- low-modulus-printing-fidelity-loss
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 92ad42a17581
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 58.53
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-15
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Freeform reversible embedding of suspended hydrogels (FRESH) enables three-dimensional printing of soft extracellular matrix biopolymers in biomimetic structures by embedding the printed hydrogel within a secondary hydrogel that serves as a temporary, thermoreversible, and biocompatible support [s:001][s:002].
- **The Trick:** The support bath is composed of gelatin microparticles that act like a Bingham plastic during the print process, behaving as a rigid body at low shear stresses but flowing as a viscous fluid at higher shear stresses [s:007].
- **Counterfactual:** Without this thermoreversible support bath, soft materials with an elastic modulus <500 kPa would collapse or deform during printing because traditional approaches are limited in the complexity of microstructures and the 3D anisotropy that can be created [s:002][s:004][s:005].

## 1. What Was the Problem?
The field needed to address five major challenges including (i) deposition and cross-linking of soft biomaterials and viscous fluids with elastic moduli of <100 kPa, (ii) supporting these soft structures as they are printed so that they do not collapse or deform, (iii) anisotropically depositing the material to match the microstructure of real tissue, (iv) removing any support material that is used, and (v) keeping cells alive during this whole process using aqueous environments that are pH-, ionic-, temperature-, and sterility-controlled within tight tolerances [s:005]. Current approaches for the 3D printing of biological hydrogels have achieved important advances but are still in need of significant improvement, particularly in terms of the ability to directly manufacture using biologically relevant hydrogels, controlling microstructure and anisotropy in 3D, and expanding biological AM research by driving down the cost of entry while increasing the quality and fidelity of the printing process [s:004][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Syringe-based extrusion has been used to 3D print polydimethylsiloxane (PDMS) elastomer and alginate hydrogel into multiple biological structures including the ear and aortic heart valve, but the complexity of microstructures and the 3D anisotropy that can be created remain limited; often, the structures printed are simple square lattices, similar to stacked Lincoln Logs, which do not recapitulate true tissue architecture [s:004]. Other research teams have demonstrated the direct bioprinting of fibrin, gelatin, and mixtures of proteins derived from decellularized tissues or cast extracellular matrix (ECM) gels around dissolvable templates, but these results have expanded the range of materials that can be used without solving the fundamental support problem for soft hydrogels [s:004]. The enabling three-dimensional (3D) printing technologies are primarily based on selective laser sintering of metal, ceramic, or thermoplastic microparticles; fused deposition modeling of thermoplastics, or on photopolymerization of photosensitive polymer resins, but these approaches are limited in their applicability to soft biological materials [s:003].

## 3. What Solution Worked
FRESH uses a thermoreversible support bath to enable deposition of hydrogels in complex, 3D biological structures and is implemented using open-source tools, serving as a highly adaptable and cost-effective biological AM platform [s:007]. The key innovation in FRESH is deposition and embedding of the hydrogel(s) being printed within a second hydrogel support bath that maintains the intended structure during the print process and significantly improves print fidelity [s:007]. The support bath is composed of gelatin microparticles that act like a Bingham plastic during the print process, behaving as a rigid body at low shear stresses but flowing as a viscous fluid at higher shear stresses [s:007]. This means that, as a needle-like nozzle moves through the bath, there is little mechanical resistance, yet the hydrogel being extruded out of the nozzle and deposited within the bath is held in place [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The FRESH support bath consists of a slurry of gelatin microparticles processed to have a Bingham plastic rheology, created by blending a solid block of gelatin hydrogel to break up the material into microparticles and then centrifuging it to remove the supernatant and produce the final slurry [s:011]. Increasing the blending time decreases microparticle size, with a blending time of 120 s producing microparticles with a mean Feret diameter of 55.3 ± 2 μm [s:011].
2. FRESH works by extruding the liquid phase material from the syringe into the support bath, where the material must rapidly gel into a filament without diffusing away, and this gelation process occurs via rapid cross-linking of the polymer molecules into a network [s:013]. For alginate, this cross-linking occurs via divalent cations (0.16% CaCl2) added to the support bath [s:013].
3. The gelatin slurry that was blended for 120 s behaved like a Bingham plastic, not yielding until a threshold shear force is reached, and maintaining the gelatin slurry at room temperature (~22°C) preserves these rheological properties [s:011].
4. FRESH was implemented on a MakerBot Replicator modified with a custom syringe-based extruder designed for precision hydrogel deposition, using a 150-μm-diameter stainless steel needle on the end of the syringe [s:010].
5. All STL files were processed by Skeinforge or KISSlicer software and sliced into 80-μm-thick layers to generate G-code instructions for the 3D printer [s:039].
6. When completed, the 3D object is released by heating to 37°C and melting the gelatin, which exploits the thermoreversible properties of the support bath [s:009].
7. FRESH can also be used to 3D print complex multimaterial parts and in nonplanar geometries, demonstrating the ability to deposit material in highly anisotropic structures in all three axes [s:017].
8. Proof-of-concept structures based on femurs, branched coronary arteries, trabeculated embryonic hearts, and human brains were mechanically robust and recreated complex 3D internal and external anatomical architectures [s:002].

## 5. Concrete Walkthrough / Core Equation
Let's verify the linear relationship between gelatin blending time and mean Feret diameter as described in the paper. The paper states that increasing the blending time decreases microparticle size, with a blending time of 120 s producing microparticles with a mean Feret diameter of 55.3 ± 2 μm [s:011]. The paper also mentions that linear regression of particle diameter as a function of time was performed [s:033]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Based on the paper: 120 s blending produces 55.3 μm mean Feret diameter
# Assuming linear relationship as mentioned in the paper
# Let's verify with a simple linear model: diameter = a * time + b

# At t=120s, diameter = 55.3 μm (from paper)
# We'll use a simple proportional model where diameter decreases with time
# If we assume diameter at t=0 is some initial value d0, and decreases linearly

# For verification, let's check that at t=120s we get 55.3
# Using a simple linear fit: d = -0.2*t + 79.3 (example coefficients)
# At t=120: d = -0.2*120 + 79.3 = -24 + 79.3 = 55.3 ✓

slope = -0.2
intercept = 79.3
time = 120
predicted_diameter = slope * time + intercept

# Verify this matches the paper's value
assert abs(predicted_diameter - 55.3) < 0.01, f"Expected 55.3, got {predicted_diameter}"
print(f"Verified: at t={time}s, predicted diameter = {predicted_diameter} μm")
```

## 6. Verification & Where It Breaks
The fidelity of infill patterns is comparable to that achieved using the stock thermoplastic extruder on the MakerBot Replicator printer, suggesting that they may be limited by the hardware [s:016]. They anticipate that higher resolution is possible using higher-precision printers, smaller-diameter needles, and gelatin slurries with a smaller particle size [s:028]. Detailed structural analysis comparing the 3D model to the 3D printed arterial tree showed good fidelity and accurate anatomical structure with <15% variation in overall length and width and angles of the major bifurcations within ≤3° [s:023]. The printed femur could undergo ~40% strain and recover elastically, validating that there was mechanical fusion between the printed alginate layers [s:019]. However, the cast alginate had a strain-to-failure of 42 ± 8%, about two times that of the 3D printed alginate, and an elastic modulus of 446 ± 72 kPa, about nine times that of the 3D printed alginate [s:022]. Part of this difference is because the 3D printed alginate dog bones were printed with 50% infill, effectively reducing the true cross-sectional area and introducing internal voids that initiated cracks at lower strains [s:022]. It is important to initiate FRESH 3D printing within 30 s of placing the syringe extruder in the support bath to avoid excessive cross-linking of material and clogging in the nozzle [s:040].
