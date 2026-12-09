---
schema_version: '2.1'
id: PMC-4646826
kind: solved_problem
title: Three-dimensional printing of complex biological structures by freeform reversible
  embedding of suspended hydrogels
year: 2015
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 920ae49d7b8a248e08ce0710bba9abe28234c1d2aa44d2d9d4aae3555e63bd67
one_sentence_insight: FRESH 3D prints soft hydrogels by extruding them into a yield-stress
  gelatin microparticle bath that holds each filament in place until it gels, then
  melts away on heating.
the_trick: 'A slurry of gelatin microparticles behaves as a Bingham plastic: it resists
  low shear like a solid so printed filaments stay put, but flows locally when the
  extrusion needle pushes through at higher stress. Because gelatin is thermoreversible,
  the entire support bath liquefies at 37 °C and drains away, leaving the printed
  structure freestanding without mechanical damage.'
counterfactual: Without the yield-stress support bath, soft hydrogels with elastic
  modulus below 500 kPa would immediately collapse or spread under their own weight
  the moment they are extruded, making freeform 3D geometries impossible to fabricate.
enabling_conditions:
- Gelatin microparticle slurry must exhibit Bingham-plastic rheology with a well-defined
  yield stress (achieved by blending a 4.5% w/v gelatin block for ~120 s and centrifuging
  to remove supernatant).
- The printed hydrogel must gelate rapidly enough (via chemical cross-linking such
  as divalent cations) to hold its shape before the bath can be removed.
- The support bath material (gelatin) must be thermoreversible so it melts cleanly
  at physiological temperature (37 °C) without damaging the printed structure or embedded
  cells.
- A custom syringe-based extruder with fine-gauge needles (e.g., 150 μm stainless
  steel) must be used to achieve sufficient spatial resolution for micro-architectural
  features.
problem_structure:
  objects: Soft biomaterial hydrogels (alginate, collagen, fibrin) with elastic moduli
    <500 kPa, deposited as continuous filaments in a yield-stress granular support
    bath of gelatin microparticles.
  unknown: The three-dimensional spatial arrangement of deposited hydrogel filaments
    that reproduces a target geometry (e.g., from CT or MRI data) while maintaining
    structural fidelity and mechanical integrity.
  constraints: Each filament must be held in place by the bath until cross-linked;
    the extruder cannot pass through previously deposited material; the bath must
    remain solid at deposition temperature and melt cleanly at 37 °C; cells (if present)
    require pH-, ionic-, temperature-, and sterility-controlled aqueous environment.
  objective: Maximize geometric complexity and fidelity of freeform 3D printed soft-hydrogel
    structures while preserving the mechanical and biological functionality of the
    printed material.
  regime: Low-elastic-modulus regime (<500 kPa, often <100 kPa) where gravitational
    and capillary forces dominate over material cohesion, making unsupported deposition
    impossible.
  invariants: The Bingham-plastic character of the support bath (yield stress below
    which it behaves as a rigid body) is invariant throughout the print; the thermoreversible
    phase transition of gelatin (solid below ~30 °C, liquid at 37 °C) is preserved
    across the process.
failed_attempts:
- approach: Syringe-based extrusion printing of PDMS elastomer and alginate hydrogel
    without a support bath
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Syringe-based extrusion without support limited the complexity of
    microstructures and 3D anisotropy that could be achieved, because soft filaments
    collapsed under gravity before cross-linking.
  span: s:004
- approach: Direct bioprinting of fibrin, gelatin, and decellularized-tissue protein
    mixtures, or casting ECM gels around dissolvable templates
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These approaches expanded the range of printable materials only partially
    and still could not produce the complex, freeform 3D architectures needed to recapitulate
    true tissue geometry.
  span: s:004
- approach: Printing soft hydrogels in air without any sacrificial support medium
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Soft materials with elastic modulus below 500 kPa lack the structural
    rigidity to support themselves during freeform deposition and collapse immediately,
    making air-based printing fundamentally infeasible in this regime.
  span: s:007
operator_interface:
  requires:
  - A printable material whose elastic modulus is below ~500 kPa and which can undergo
    rapid cross-linking (e.g., ionic, thermal, or enzymatic gelation) within the residence
    time in the support bath
  - A sacrificial support material that exhibits Bingham-plastic rheology (finite
    yield stress τ_y below which it behaves as a rigid body) and is thermoreversibly
    removable (solid at processing temperature, liquid at release temperature)
  - A deposition system capable of precise syringe-based extrusion through a sub-millimeter
    nozzle into a granular yield-stress medium
  produces:
  - A freeform 3D solid structure of soft material with preserved geometry, capable
    of withstanding elastic strain up to ~40% and recovering, with feature fidelity
    (length/width variation <15%, angular deviation ≤3°)
  - A clean release of the printed structure from the support bath via phase-transition
    melting, leaving no residual support material
  conflicts_with:
  - Materials that cannot gel rapidly enough in the bath will diffuse before cross-linking,
    destroying spatial fidelity
  - Support bath blend times exceeding ~120 s cause gelatin microparticles to fully
    dissolve, eliminating the yield-stress regime
  - Structures requiring sub-100 μm feature resolution may exceed the ~55 μm mean
    particle diameter of the support bath, limiting resolution
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: yield_stress_embedded_freeform_deposition
  abstract_form: 'A granular yield-stress medium (Bingham plastic) is embedded around
    a target volume; a nozzle

    extrudes a liquid-phase material into the medium, which locally yields to admit
    the filament and

    then re-solidifies around it, immobilizing the material in freeform 3D space until
    cross-linking

    locks the geometry; the medium is subsequently removed by a reversible phase transition,
    releasing

    the solid structure without mechanical disturbance.

    '
  before_state: 'A soft, low-modulus (<500 kPa) liquid-phase material that must be
    shaped into a complex 3D

    geometry but cannot self-support under gravity or surface tension when deposited
    in free space.

    '
  obstacle: 'Any material whose elastic modulus is below the threshold for self-supporting
    extrusion will

    collapse or deform under its own weight when printed without external mechanical
    support, and

    conventional rigid scaffolds cannot be removed without damaging the soft structure.

    '
  transformation: 'Embed the deposition volume in a Bingham-plastic granular slurry
    whose yield stress τ_y exceeds

    the gravitational and capillary forces acting on the extruded filament (so the
    filament is held

    in place), while the nozzle''s local shear stress exceeds τ_y (so the nozzle can
    penetrate and

    deposit). After cross-linking locks the filament network, apply a reversible phase
    transition

    (thermal melting) to liquefy and drain the support medium, releasing the freeform
    solid.

    '
  invariant_exploited: 'The Bingham-plastic constitutive law τ = τ_y + μ_p·γ̇ creates
    a sharp rheological dichotomy:

    below τ_y the medium acts as a rigid solid (immobilizing the filament), above
    τ_y it flows as a

    viscous fluid (admitting the nozzle). The thermoreversible sol-gel transition
    of the support

    material provides a clean, residue-free release pathway orthogonal to the cross-linking
    chemistry

    of the printed material.

    '
  cost_paid: 'Resolution is bounded below by the mean particle diameter of the support
    bath (~55 μm), limiting

    minimum feature size. Blend-time control is critical: over-processing dissolves
    microparticles and

    destroys the yield-stress regime. Wall thickness must be increased relative to
    the digital model

    to ensure structural integrity post-release, introducing a systematic geometric
    bias. The support

    bath must be maintained at a temperature below its gelation point throughout printing,
    requiring

    thermal management infrastructure.

    '
  preconditions:
  - The printed material must undergo rapid cross-linking (ionic, enzymatic, or thermal)
    within the residence time in the support bath to prevent diffusion-driven shape
    loss
  - The support bath material must exhibit a well-defined yield stress τ_y and a thermoreversible
    phase transition at a temperature accessible without degrading the printed structure
  - The nozzle extrusion force must locally exceed τ_y to penetrate the bath while
    the bulk bath remains below τ_y to immobilize the deposited filament
  failure_modes:
  - If the printed material's gelation kinetics are too slow relative to Brownian
    diffusion in the bath, the filament disperses and spatial fidelity is lost
  - If the support bath is over-blended (beyond ~120 s), microparticles dissolve into
    solution, eliminating the yield-stress plateau and causing the bath to behave
    as a Newtonian fluid
  - If the printed structure's wall thickness is below the structural integrity threshold,
    post-release handling causes mechanical failure
  - If the release temperature degrades the printed material (e.g., thermal denaturation
    of protein-based hydrogels), the structure is damaged during support removal
sources:
- id: PMC-4646826
  title: Three-dimensional printing of complex biological structures by freeform reversible
    embedding of suspended hydrogels
  url: https://doi.org/10.1126/sciadv.1500758
solves:
- P-three-dimensional-printing-of-complex-biological-structu
uses:
- bingham-plastic-yield-stress-support
- thermoreversible-phase-transition-release
breaks_obstacle:
- unsupported-soft-material-collapse
- extrusion-fidelity-under-gravity
depends_on: []
combines_with:
- PMC-6548966
provenance:
  memory_snapshot_sha: e71dd9a14667
  domain_engineer:
    role: eng-06
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 54.2
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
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
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Freeform reversible embedding of suspended hydrogels (FRESH) enables three-dimensional printing of soft extracellular matrix biopolymers in biomimetic structures by embedding the printed hydrogel within a secondary hydrogel that serves as a temporary, thermoreversible, and biocompatible support [s:001][s:002].
- **The Trick:** The support bath is composed of gelatin microparticles that act like a Bingham plastic during the print process, behaving as a rigid body at low shear stresses but flowing as a viscous fluid at higher shear stresses, so the nozzle moves through with little mechanical resistance while the extruded hydrogel is held in place [s:007].
- **Counterfactual:** Without this thermoreversible support bath, soft hydrated materials with an elastic modulus <500 kPa would collapse or deform during printing, since such structures are challenging or impossible to create using traditional fabrication approaches [s:002][s:005][s:007].

## 1. What Was the Problem?
The problem was the inability to directly manufacture complex three-dimensional (3D) biological structures using soft protein and polysaccharide hydrogels that are challenging or impossible to create using traditional fabrication approaches [s:002]. Specifically, significant improvements were needed in the ability to deposit and cross-link soft biomaterials and viscous fluids with elastic moduli of <100 kPa [s:005]. Furthermore, these soft structures needed to be supported as they are printed so that they do not collapse or deform, and any support material used had to be removable [s:005]. Current approaches for 3D printing of biological hydrogels achieved advances but remained in need of significant improvement regarding the complexity of microstructures and 3D anisotropy that can be created [s:004]. Often, structures printed were simple square lattices, similar to stacked Lincoln Logs, which do not recapitulate true tissue architecture [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches were limited because syringe-based extrusion used for materials like polydimethylsiloxane (PDMS) elastomer and alginate hydrogel resulted in limited complexity of microstructures and 3D anisotropy [s:004]. Other research teams demonstrated direct bioprinting of fibrin, gelatin, and mixtures of proteins derived from decellularized tissues or cast extracellular matrix (ECM) gels around dissolvable templates, but these results expanded the range of materials only partially [s:004]. The primary bottleneck was that soft materials would collapse if printed without support, and existing methods could not support these soft structures during the print process to maintain intended geometry [s:007]. Additionally, keeping cells alive during the whole process using aqueous environments that are pH-, ionic-, temperature-, and sterility-controlled within tight tolerances remained a challenge [s:005].

## 3. What Solution Worked
The solution was FRESH, which uses a thermoreversible support bath to enable deposition of hydrogels in complex, 3D biological structures [s:007]. The key innovation is deposition and embedding of the hydrogel(s) being printed within a second hydrogel support bath that maintains the intended structure during the print process and significantly improves print fidelity [s:007]. The support bath is composed of gelatin microparticles processed to have a Bingham plastic rheology, created by blending a solid block of gelatin hydrogel to break up the material into microparticles and then centrifuging it to remove the supernatant [s:011]. This process enables 3D printing of hydrated materials with an elastic modulus <500 kPa including alginate, collagen, and fibrin [s:002]. The technique was implemented using open-source tools, serving as a highly adaptable and cost-effective biological AM platform [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Preparation of Support Bath:** A slurry of gelatin microparticles is prepared by blending a solid block of gelatin hydrogel for 120 s to produce microparticles with a mean Feret diameter of 55.3 ± 2 μm [s:011]. This slurry behaves like a Bingham plastic, not yielding until a threshold shear force is reached [s:011].
2.  **Hardware Modification:** A MakerBot Replicator is modified with a custom syringe-based extruder designed for precision hydrogel deposition, using a 150-μm-diameter stainless steel needle on the end of the syringe [s:010][s:030].
3.  **Deposition Process:** The liquid phase material is extruded from the syringe into the support bath, where the material must rapidly gel into a filament without diffusing away [s:013]. As the needle moves through the bath, there is little mechanical resistance, yet the hydrogel being extruded is held in place by the bath [s:007].
4.  **Cross-linking:** Gelation occurs via rapid cross-linking of polymer molecules into a network, depending on the hydrogel being printed, such as alginate cross-linked by divalent cations (0.16% CaCl2) added to the support bath [s:013].
5.  **Structure Formation:** Complex structures are built layer by layer or in freeform 3D space, as long as the extruder does not pass through previously deposited material [s:017]. For example, a human femur from CT data was printed in alginate, capable of undergoing ~40% strain and recovering elastically [s:019].
6.  **Release:** When completed, the 3D object is released by heating to 37°C and melting the gelatin support, which relies on the thermoreversible properties of the gelatin [s:009].

## 5. Concrete Walkthrough / Core Equation
The core mechanism relies on the Bingham plastic behavior of the gelatin support bath, which behaves as a rigid body at low shear stresses but flows as a viscous fluid at higher shear stresses [s:007][s:011]. The Bingham plastic constitutive law states that the shear stress τ equals the yield stress τ_y plus the product of plastic viscosity μ_p and shear rate γ̇, i.e. τ = τ_y + μ_p·γ̇ [d:toy_check]. Below the yield stress the bath does not flow, which is why the extruded hydrogel filament is held in place while the nozzle passes through [s:007][s:011]. To verify this identity deterministically, we substitute fixed values τ_y = 10.0, μ_p = 0.5, and γ̇ = 2.0, which must give τ = 11.0, and we also confirm that at zero shear rate the stress equals exactly the yield stress [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Bingham plastic constitutive law: tau = tau_y + mu_p * gamma_dot
tau_y = 10.0      # yield stress (Pa)
mu_p = 0.5        # plastic viscosity (Pa*s)
gamma_dot = 2.0   # shear rate (1/s)

# Case 1: flowing regime, tau must equal tau_y + mu_p * gamma_dot
tau_flowing = tau_y + mu_p * gamma_dot
assert np.isclose(tau_flowing, 11.0), f"flowing regime failed: {tau_flowing}"

# Case 2: zero shear rate, stress must equal exactly the yield stress
tau_static = tau_y + mu_p * 0.0
assert np.isclose(tau_static, tau_y), f"static regime failed: {tau_static}"

# Case 3: linearity check, doubling shear rate adds mu_p * gamma_dot
tau_double = tau_y + mu_p * (2.0 * gamma_dot)
assert np.isclose(tau_double - tau_y, 2.0 * (tau_flowing - tau_y)), "linearity failed"
```
[d:toy_check]

## 6. Verification & Where It Breaks
Verification of the FRESH technique involved printing complex biological structures based on medical imaging data, such as a human femur, branched coronary arteries, trabeculated embryonic hearts, and human brains [s:002]. The printed femur underwent uniaxial strain showing it could undergo ~40% strain and recover elastically, validating mechanical fusion between printed alginate layers [s:019]. The arterial trees printed showed good fidelity with <15% variation in overall length and width and angles of major bifurcations within ≤3° [s:023]. However, the process has limitations; for instance, blend times longer than 120 s for the gelatin support bath were not used because the gelatin particles began to entirely dissolve into the solution [s:033]. Additionally, while the printed structures were mechanically robust, the printed wall thickness was increased and lumen diameter decreased compared to the model to ensure structural integrity [s:023].
