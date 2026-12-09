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
one_sentence_insight: A Bingham-plastic gelatin microparticle slurry holds soft hydrogel filaments in
  place during extrusion yet yields locally to the nozzle, enabling freeform 3D printing of materials
  below 500 kPa elastic modulus.
the_trick: The gelatin slurry behaves as a rigid solid below a yield stress but flows as a viscous fluid
  above it, so the printing nozzle locally displaces microparticles and deposits hydrogel while the surrounding
  bath immobilizes every filament against gravity. After printing, warming the bath to 37 °C melts the
  gelatin entirely, releasing the cross-linked structure without mechanical disturbance.
counterfactual: Without the Bingham-plastic support bath, soft hydrogels below 100 kPa elastic modulus
  would slump and deform under their own weight during layer-by-layer deposition, restricting printable
  geometries to simple stacked lattices rather than anatomically faithful femurs, coronary arteries, or
  cortical folds.
enabling_conditions:
- Gelatin microparticles must have a mean Feret diameter near 55 μm, achieved by blending for exactly
  120 s; over-blending dissolves particles and destroys Bingham plasticity.
- The slurry must exhibit a well-defined yield stress separating rigid and fluid regimes, confirmed by
  distinct storage and loss moduli via rheometry.
- Cross-linking chemistry must proceed in situ within the bath (ionic, enzymatic, or pH-driven) so filaments
  solidify before the bath is released.
- Printing must begin within 30 s of needle immersion to avoid premature cross-linking and nozzle clogging.
problem_structure:
  objects: Soft hydrogel precursor inks (alginate, fibrin, collagen) with elastic moduli below 500 kPa,
    a thermoreversible gelatin microparticle slurry support bath, and a syringe-based extrusion nozzle
    of fixed diameter.
  unknown: The three-dimensional spatial arrangement of deposited hydrogel filaments that faithfully reproduces
    a target geometry (derived from medical imaging or design) while maintaining structural integrity
    through deposition and cross-linking.
  constraints: The hydrogel must remain hydrated and cell-compatible throughout; the support bath must
    yield locally under nozzle shear stress yet remain rigid everywhere else; cross-linking must occur
    in situ without removing the filament from the bath; the bath must be fully removable afterward without
    damaging the printed structure.
  objective: Maximize geometric fidelity (dimensional accuracy, inter-layer fusion, feature resolution)
    of freeform 3D structures printed from soft hydrogels while preserving cell viability and material
    biocompatibility.
  regime: Low-elastic-modulus regime (below 500 kPa, often below 100 kPa) where gravitational and capillary
    forces exceed the material's self-supporting capacity, combined with micron-scale feature sizes set
    by nozzle and particle dimensions.
  invariants: The hydrogel volume is conserved during extrusion (incompressible); the bath's Bingham plastic
    rheology (yield stress and plastic viscosity) remains constant at fixed temperature and particle size;
    cross-linking is irreversible once triggered, locking filament geometry permanently.
failed_attempts:
- approach: Syringe-based extrusion printing of PDMS elastomer and alginate into simple ear and aortic
    valve shapes
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Printed geometries remained limited to simple planar or stacked forms because the soft
    material could not support overhanging or freeform features without a temporary support medium, capping
    structural complexity.
  span: s:004
- approach: Direct bioprinting of fibrin, gelatin, and decellularized ECM gels around dissolvable sacrificial
    templates
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Expanding the material palette did not resolve the microstructural fidelity problem;
    printed structures still could not recapitulate the complex internal and external architectures of
    real biological tissues.
  span: s:004
- approach: Layer-by-layer deposition of soft hydrogels without any support bath
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Soft hydrogels with elastic moduli below 100 kPa cannot support themselves during deposition—they
    collapse or deform before cross-linking completes, making freeform, nonplanar, or overhanging geometries
    impossible.
  span: s:005
operator_interface:
  requires:
  - A soft material (elastic modulus below ~500 kPa) that can be loaded as a liquid-phase ink and cross-linked
    in situ via a chemical trigger (ionic, enzymatic, or pH)
  - A thermoreversible support medium whose yield stress exceeds the gravitational and capillary forces
    acting on deposited filaments but whose flow stress under nozzle shear is low enough for extrusion
  - A deposition tool (nozzle diameter) coarser than or comparable to the support-medium particle size
    to ensure local yielding without bulk disturbance
  produces:
  - Freeform 3D geometries with sub-millimeter feature fidelity, arbitrary overhangs, and inter-layer
    fusion, released intact after support melting
  - Structures with mechanical integrity (elastic recovery up to ~40% strain) despite constituent material
    modulus far below the self-supporting threshold
  conflicts_with:
  - Geometries requiring the nozzle to pass through previously deposited material (no re-entry into cross-linked
    filaments)
  - Feature sizes below the support-particle diameter (~55 μm) or nozzle inner diameter (~150 μm)
  - Materials whose cross-linking kinetics are faster than the ~30 s window between nozzle immersion and
    deposition start
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: yield_stress_suspended_deposition
  abstract_form: 'Embed a low-modulus material inside a Bingham-plastic granular medium that locally yields
    under a moving tool to permit deposition while remaining rigid everywhere else, then remove the medium
    by phase transition to release the intact structure.

    '
  before_state: 'A soft material with elastic modulus below the gravitational self-support threshold,
    unable to maintain arbitrary 3D shape during layer-by-layer additive deposition because each new filament
    collapses under its own weight before cross-linking completes.

    '
  obstacle: 'The material''s elastic modulus is too low to resist gravity and capillary forces during
    deposition; any conventional rigid support either cannot conform to freeform geometries or cannot
    be removed without damaging the soft structure.

    '
  transformation: 'Suspend the deposition process inside a thermoreversible granular slurry exhibiting
    Bingham-plastic rheology (rigid below yield stress τ_y, viscous above it). A moving nozzle locally
    exceeds τ_y, displaces particles, and extrudes ink; the surrounding bath remains rigid and holds each
    filament in place. After deposition, a phase transition (thermal melting) liquefies the entire support
    medium uniformly, releasing the cross-linked structure without mechanical intervention.

    '
  invariant_exploited: 'The Bingham-plastic constitutive law τ = τ_y + μ_p·γ̇ creates a sharp mechanical
    dichotomy: zero-flow (rigid solid) below τ_y and finite-flow (viscous fluid) above τ_y. This threshold
    behavior is the invariant exploited—the support medium is simultaneously a solid (supporting filaments)
    and a fluid (yielding to the nozzle) depending only on local stress magnitude, with no intermediate
    regime.

    '
  cost_paid: '(1) Resolution floor set by support-particle diameter (~55 μm) and nozzle inner diameter
    (~150 μm); sub-resolution features are unattainable. (2) Printed elastic modulus is ~9× lower than
    bulk-cast modulus due to infill voids acting as crack initiators. (3) A strict ~30 s temporal window
    between nozzle immersion and deposition start before premature cross-linking clogs the nozzle. (4)
    Over-extended blending (>120 s) dissolves support particles, destroying the Bingham-plastic regime
    entirely. (5) Nozzle cannot re-enter previously deposited cross-linked material, constraining certain
    overhanging or re-entrant geometries.

    '
  preconditions:
  - The ink material must be injectable as a liquid and capable of in-situ cross-linking via a chemical
    trigger compatible with the support-bath environment
  - The support medium must exhibit a well-defined yield stress τ_y high enough to resist gravitational
    collapse of deposited filaments yet low enough to be locally displaced by the extrusion nozzle
  - The support medium must undergo a reversible phase transition (solid↔liquid) at a temperature or condition
    distinct from the ink cross-linking condition
  - The ink's cross-linking timescale must exceed the minimum nozzle-transit time but remain shorter than
    the support-medium stability window
  failure_modes:
  - If the support medium's yield stress is too low, deposited filaments slump before cross-linking, collapsing
    the structure
  - If the support medium's yield stress is too high, the nozzle cannot locally yield, causing excessive
    extrusion force or filament deformation
  - If blending time exceeds the critical threshold, support particles dissolve and the Bingham-plastic
    regime is destroyed (slurry becomes Newtonian)
  - If ink cross-linking kinetics are too fast relative to nozzle transit, premature gelation clogs the
    needle within ~30 s
  - If target feature size approaches or falls below the support-particle diameter, the granular medium
    cannot resolve fine details and features are blurred or lost
  - If geometry requires the nozzle to traverse previously deposited (now cross-linked) material, the
    path is blocked and the structure cannot be completed
sources:
- id: PMC-4646826
  title: Three-dimensional printing of complex biological structures by freeform reversible embedding
    of suspended hydrogels
  url: https://doi.org/10.1126/sciadv.1500758
solves:
- P-three-dimensional-printing-of-complex-biological-structu
uses:
- bingham-plastic-yield-stress-rheology
- thermoreversible-phase-transition-support
- in-situ-chemical-crosslinking
- syringe-extrusion-deposition
breaks_obstacle:
- soft-material-self-weight-collapse-during-deposition
- support-medium-removal-without-damage
depends_on: []
combines_with:
- PMC-3642868
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 53.66
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Embedding a soft hydrogel inside a thermoreversible gelatin microparticle slurry that behaves as a Bingham plastic lets you freeform-print hydrated materials with elastic moduli below 500 kPa into complex 3D shapes that would otherwise collapse under their own weight [s:002][s:007].
- **The Trick:** The gelatin slurry acts as a rigid body at low shear stresses but flows as a viscous fluid at higher shear stresses, so the nozzle pushes through and leaves material behind while the surrounding bath holds every deposited filament in place until it cross-links [s:007][s:009].
- **Counterfactual:** Without the Bingham-plastic support bath, soft hydrogels with elastic moduli below 100 kPa would simply slump and deform during deposition, limiting printable structures to simple stacked lattices rather than anatomically faithful femurs, coronary arteries, trabeculated hearts, or brains [s:004][s:005].

## 1. What Was the Problem?
Additive manufacturing of soft biological hydrogels—materials like alginate, collagen, and fibrin with elastic moduli below 500 kPa—had no reliable way to produce complex, freeform 3D structures [s:002]. Existing 3D printing technologies (selective laser sintering, fused deposition modeling, photopolymerization) work well for thermoplastics and resins but cannot handle hydrated, soft biopolymers [s:003]. The core challenge was fivefold: (i) depositing and cross-linking soft biomaterials with elastic moduli below 100 kPa, (ii) supporting those soft structures during printing so they do not collapse, (iii) depositing material anisotropically to match real tissue microstructure, (iv) removing any support material afterward, and (v) keeping cells alive throughout in controlled aqueous environments [s:005]. Prior bioprinting efforts produced only simple square lattices—"stacked Lincoln Logs"—that failed to recapitulate the complex internal and external architectures found in real biological tissues [s:004]. The field needed a method that could print arbitrary 3D geometries from medical imaging data using biologically relevant soft hydrogels at high fidelity and low cost [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Syringe-based extrusion had been used to print PDMS elastomer and alginate into structures like ears and aortic heart valves, but the printed geometries remained limited in complexity and 3D anisotropy [s:004]. Direct bioprinting of fibrin, gelatin, and decellularized ECM gels around dissolvable templates expanded the material palette but still could not achieve the microstructural fidelity needed for anatomically complex organs [s:004]. The fundamental bottleneck was mechanical: soft hydrogels with elastic moduli below 100 kPa cannot support themselves during layer-by-layer deposition—they collapse or deform before cross-linking completes [s:005]. Without a support medium that yields locally to the moving nozzle yet holds firm everywhere else, there was no way to print freeform, nonplanar, or overhanging geometries in these materials [s:007]. Existing commercial bioprinters from Organovo and EnvisionTEC improved accessibility but did not solve the structural fidelity problem [s:004]. The gap was not in materials chemistry or imaging—it was in the absence of a temporary, removable support that could conform around arbitrarily shaped soft filaments during printing.

## 3. What Solution Worked
The solution is freeform reversible embedding of suspended hydrogels (FRESH): a 3D printing method in which hydrogel precursor ink is extruded into a thermoreversible gelatin microparticle slurry support bath [s:007]. The bath is prepared by blending a solid gelatin block into microparticles (mean Feret diameter 55.3 ± 2 μm after 120 s of blending), centrifuging to remove soluble gelatin, and resuspending in 11 mM CaCl₂ at ~22 °C [s:011][s:032]. This slurry exhibits Bingham plastic rheology: it behaves as a rigid body below a threshold shear stress and flows as a viscous fluid above it [s:011]. The printer is a MakerBot Replicator modified with a custom syringe-based extruder driven by the original NEMA-17 stepper motor, using a 150-μm-diameter stainless steel needle [s:010][s:030]. As the needle moves through the bath, it locally displaces microparticles and deposits hydrogel; the surrounding bath holds the filament in place [s:007]. Cross-linking occurs in situ via mechanisms specific to each material—divalent cations for alginate, thrombin for fibrin, pH neutralization for collagen [s:013][s:036][s:037]. After printing, the bath is warmed to 37 °C, melting the gelatin and releasing the intact structure [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Prepare the support bath.** Blend a 4.5% (w/v) gelatin block in 11 mM CaCl₂ for 120 s to produce microparticles with a mean Feret diameter of 55.3 ± 2 μm, then centrifuge to remove soluble gelatin and resuspend in CaCl₂ at 4 °C [s:032]. The resulting slurry exhibits Bingham plastic behavior—rigid below a yield stress, fluid above it—confirmed by rheometry showing distinct storage (G′) and loss (G″) moduli [s:011][s:034].
2. **Load the hydrogel ink into a syringe extruder.** A 150-μm-ID stainless steel needle is mounted on a custom syringe pump extruder attached to a modified MakerBot Replicator, driven by the stock NEMA-17 stepper motor [s:010][s:030].
3. **Position the needle inside the bath.** The needle tip is placed near the bottom center of the bath in x, y, and z before executing G-code, within 30 s of loading to avoid premature cross-linking and nozzle clogging [s:040].
4. **Deposit and cross-link layer by layer.** As the needle moves through the Bingham-plastic bath, it locally yields and extrudes hydrogel; the surrounding microparticles hold the filament in place [s:007]. Cross-linking occurs in situ: Ca²⁺ diffuses from the bath into alginate, thrombin in the bath triggers fibrin polymerization, or HEPES neutralizes acetic acid to gel collagen [s:013][s:036][s:037].
5. **Build complex geometries.** Filaments fuse into solid or infilled structures with interconnectivity in x, y, and z axes, verified by confocal imaging of square and octagonal infill patterns [s:016]. Freeform, nonplanar paths (e.g., helices) are possible as long as the extruder does not pass through previously deposited material [s:017].
6. **Release the print.** Warm the bath to 37 °C; the gelatin melts and the cross-linked hydrogel structure is released intact [s:009].
7. **Validate mechanically.** Printed alginate femurs withstand ~40% uniaxial strain with elastic recovery and fail at an oblique angle (not by layer delamination), confirming inter-layer fusion [s:019].

## 5. Concrete Walkthrough / Core Equation
The key rheological property enabling FRESH is Bingham plastic behavior: the gelatin slurry does not flow until the applied shear stress exceeds a yield stress τ_y, after which it flows with a plastic viscosity μ_p [s:011]. The constitutive law is:

$$\tau = \tau_y + \mu_p \, \dot{\gamma}$$

where τ is the applied shear stress, $\dot{\gamma}$ is the shear rate, τ_y is the yield stress, and μ_p is the plastic viscosity. Below τ_y the material behaves as a rigid body (G′ dominates); above τ_y it flows as a viscous fluid (G″ dominates) [s:009][s:011].

**Toy check [d:toy_check]:** Suppose we model the gelatin slurry with a yield stress τ_y = 10 Pa and plastic viscosity μ_p = 5 Pa·s. We can verify that (a) at zero shear rate the stress equals exactly τ_y (rigid regime), and (b) at a nonzero shear rate the stress equals τ_y + μ_p · $\dot{\gamma}$.

```python
# [d:toy_check]
import numpy as np

# Bingham plastic parameters (illustrative values)
tau_y = 10.0   # yield stress in Pa
mu_p  = 5.0    # plastic viscosity in Pa·s

# Case 1: zero shear rate -> stress equals yield stress exactly
gamma_dot_zero = 0.0
tau_zero = tau_y + mu_p * gamma_dot_zero
assert np.isclose(tau_zero, 10.0), "Stress at zero shear rate must equal yield stress"

# Case 2: shear rate = 2 s^-1 -> stress = 10 + 5*2 = 20 Pa
gamma_dot_2 = 2.0
tau_2 = tau_y + mu_p * gamma_dot_2
assert np.isclose(tau_2, 20.0), "Stress at shear rate 2 must be 20 Pa"

# Case 3: verify superlinearity — doubling shear rate adds exactly mu_p * delta
gamma_dot_5 = 5.0
tau_5 = tau_y + mu_p * gamma_dot_5
assert np.isclose(tau_5 - tau_2, mu_p * (gamma_dot_5 - gamma_dot_2)), \
    "Incremental stress must equal mu_p times incremental shear rate"

print("All Bingham plastic checks passed.")
```

This linear relationship above the yield point is what allows the nozzle to cut through the bath with relatively low force while the undisturbed bath remains rigid enough to support printed filaments [s:011].

## 6. Verification & Where It Breaks
**Verification.** The method was validated across three distinct hydrogel chemistries—alginate (ionic cross-linking with Ca²⁺), fibrin (thrombin-triggered polymerization), and collagen (pH-driven gelation)—each producing intact, mechanically robust structures after bath release [s:028][s:036][s:037]. Printed alginate femurs endured ~40% uniaxial strain with elastic recovery and failed at an oblique fracture angle rather than by inter-layer delamination, confirming strong filament fusion [s:019]. A perfusable coronary arterial tree with wall thickness <1 mm and lumen diameters of 1–3 mm was printed from MRI data with <15% variation in overall length and width and bifurcation angles within ≤3° of the source model [s:023]. Complex internal trabeculation from a day-5 embryonic chick heart and intricate cortical folds from a human brain MRI were both faithfully reproduced [s:024][s:027]. Cell viability was confirmed via LIVE/DEAD assay on C2C12 myoblast constructs printed with a multicomponent ECM ink [s:038][s:042].

**Where it breaks.** The printed alginate elastic modulus (51 ± 14 kPa raw, ~102 ± 14 kPa normalized for 50% infill) was roughly nine times lower than cast alginate (446 ± 72 kPa), partly because infill voids act as crack initiators [s:022]. Resolution is limited by needle diameter (150 μm) and gelatin particle size (55.3 ± 2 μm); finer features require smaller particles and needles [s:028]. The extruder must begin printing within 30 s of entering the bath to avoid premature cross-linking and nozzle clogging [s:040]. Blend times beyond 120 s cause gelatin particles to dissolve entirely, destroying the Bingham plastic behavior [s:033]. The method also cannot print through previously deposited material in freeform mode, constraining certain overhanging geometries [s:017].
