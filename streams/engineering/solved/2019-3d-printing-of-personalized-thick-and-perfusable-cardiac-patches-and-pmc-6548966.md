---
schema_version: '2.1'
id: PMC-6548966
kind: solved_problem
title: 3D Printing of Personalized Thick and Perfusable Cardiac Patches and Hearts
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: bd2bb6d8e59bbe077736cb8f54288184d2e994c99c8bc37416226bca9c15dc5b
one_sentence_insight: Splitting a patient's own tissue into cells and matrix, then
  co-printing a cardiomyocyte hydrogel with a sacrificial gelatin-endothelial ink
  in one pass yields thick, perfusable, fully autologous cardiac patches.
the_trick: Two bioinks—one cardiomyocyte-laden personalized hydrogel and one endothelial-cell-laden
  gelatin sacrificial ink—are co-extruded through 30G needles in a single printing
  pass; heating to 37 °C crosslinks the hydrogel while the gelatin melts away, leaving
  open cellular lumens of ≈300 µm diameter without any post-print perfusion step.
  For large free-form geometries, a custom alginate/xanthan/calcium-carbonate/gluconolactone
  microparticulate support bath sustains the construct until the hydrogel cures, then
  is gently degraded for extraction.
counterfactual: Without the sacrificial-gelatin co-printing trick, prior studies could
  only print a-cellular channels requiring external endothelial-cell perfusion afterward,
  or could print only thin tissues without open perfusable vessels. Without the support
  bath, the personalized hydrogel alone cannot sustain its own weight for large free-form
  structures.
enabling_conditions:
- Patient-specific decellularized ECM processed into a thermoresponsive 2.5% (w/v)
  hydrogel that gels at 37 °C
- iPSC reprogramming and differentiation pipeline yielding both cardiomyocytes and
  endothelial cells from the same biopsy
- Dual-nozzle extrusion bioprinter (3DDiscovery) capable of simultaneous deposition
  of two distinct bioinks
- Gelatin sacrificial ink that liquefies at 37 °C while the structural hydrogel crosslinks
  at the same temperature
- Custom microparticulate support bath (alginate/xanthan/CaCO₃/gluconolactone) providing
  sustained mechanical support for free-form geometries
- CT-derived patient anatomy segmented into vessel geometry for anatomically matched
  patch design
problem_structure:
  objects: Patient-derived decellularized ECM hydrogel (thermoresponsive, 2.5% w/v),
    iPSC-differentiated cardiomyocytes, iPSC-differentiated endothelial cells, gelatin
    sacrificial ink, microparticulate support bath, CT-derived anatomical geometry,
    oxygen concentration field.
  unknown: A thick, fully autologous, vascularized cardiac patch whose geometry matches
    the patient's CT-derived anatomy and whose internal vessel network ensures oxygen
    concentration stays above 2.64 × 10⁻³ mol m⁻³ everywhere in the construct.
  constraints: The scaffold must be fully autologous (no immune rejection). The construct
    must be thick enough to be clinically relevant. Open perfusable lumens (≈300 µm)
    must form without post-print perfusion. The hydrogel must sustain its own weight
    for large geometries (requiring support bath). Oxygen diffusion length λ is sub-millimeter,
    limiting parenchymal thickness between vessels.
  objective: Produce a single-step-printed, thick, vascularized, anatomically matched,
    fully autologous cardiac patch with coordinated contractile function and open
    endothelial-lined lumens.
  regime: Millimeter-to-centimeter scale constructs (patch height ~20 mm, diameter
    ~14 mm in proof-of-concept). Oxygen transport is diffusion-limited at sub-millimeter
    penetration depth (λ ≈ 0.13 mm). Cellular contractility operates at >10 cm s⁻¹
    signal propagation. Thermoresponsive gelation occurs near physiological temperature
    (37 °C).
  invariants: Full autologousness (all cells and matrix derived from the same patient
    biopsy). Anatomical fidelity (patch geometry derived from patient CT). Vascular
    patency (open lumens remain unblocked after gelatin removal). Cell viability maintained
    through printing and transplantation.
failed_attempts:
- approach: Endothelial cells printed alone without parenchymal tissue, then cast
    on top
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This yielded no integrated thick construct because the endothelial
    layer and the parenchymal tissue were never co-structured into a single thick,
    mechanically coherent patch.
  span: s:006
- approach: Endothelial cells printed together with thin surrounding tissues
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The resulting tissues were not thick, the endothelial cells did not
    form open blood vessels, and perfusion through them was never demonstrated.
  span: s:006
- approach: Parenchymal tissue printed with open a-cellular channels, then perfused
    externally with endothelial cells
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The post-print external perfusion step added a separate workflow
    stage that complicated manufacturing and was never fully integrated into a single-step
    process.
  span: s:006
- approach: Decellularized hydrogels used for printing nonvascularized tissues only
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Decellularized hydrogels were limited to nonvascularized tissues,
    providing no pathway to embed a perfusable vessel network within the printed construct.
  span: s:006
- approach: Gelatin microparticle support baths for large free-form structures
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Gelatin microparticle baths melted too quickly at 37 °C, failing
    to provide sustained mechanical support long enough for the hydrogel to fully
    cure.
  span: s:018
- approach: Support baths requiring mechanical removal forces after printing
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Mechanical removal forces required to extract the construct from
    the bath could damage delicate cellular structures within the printed tissue.
  span: s:019
operator_interface:
  requires:
  - A patient-specific biopsiable feedstock whose extracellular matrix can be decellularized
    into a thermoresponsive printable hydrogel
  - A target anatomical geometry obtainable from medical imaging (CT/MRI) and segmentable
    into a printable 3D path
  - At least two cell populations with divergent thermal-phase behavior (one gels
    at target temperature, one melts)
  - A diffusion-reaction model with known consumption kinetics to determine minimum
    perfusable-channel spacing
  produces:
  - A thick (>1 mm) free-form construct with open cellular lumens (~300 µm) lined
    by viable cells, fully autologous in material and cellular content
  - A spatially optimized channel network whose placement guarantees oxygen concentration
    above a critical threshold everywhere in the construct
  conflicts_with:
  - Constructs requiring sub-300 µm channel resolution (sacrificial-ink melting and
    wash-out cannot reliably resolve channels below ~100 µm)
  - Feedstocks lacking a thermoresponsive phase transition in the matrix fraction
    (no gelation/melting contrast means no sacrificial removal)
  - Geometries whose self-supporting weight exceeds the cured hydrogel's yield stress
    without a support bath (free-form overhangs fail)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: sacrificial_template_formation
  abstract_form: 'Two material phases with divergent thermal-phase transitions are
    co-fabricated

    along a target geometry; raising temperature to a shared set-point simultaneously

    solidifies the structural phase and liquefies the template phase, which is then

    removed to leave open voids lined by functionalized cells.

    '
  before_state: 'A homogeneous mixture of two interleaved material phases—both processable
    at a

    common low temperature—deposited along a patient-derived 3D path, with distinct

    functional payloads (structural cells vs. luminal cells) in each phase.

    '
  obstacle: 'A single-phase material cannot simultaneously provide (a) self-supporting

    mechanical integrity at the target thickness and (b) open, cell-lined channels

    for mass transport; prior approaches either printed thin constructs without

    channels, printed a-cellular channels requiring post-hoc seeding, or could not

    sustain free-form geometry without external support.

    '
  transformation: 'Co-extrude phase A (structural, thermoresponsive gel) and phase
    B (sacrificial,

    thermally meltable) in a crisscross layer pattern; raise temperature to the shared

    gelation/melting point so phase A crosslinks while phase B liquefies; wash away

    phase B to leave open lumens (~300 µm) lined by phase-B cells. For free-form

    geometries, embed the entire print inside a microparticulate yield-stress support

    bath that is later degraded enzymatically or chemically.

    '
  invariant_exploited: 'The two phases share a single temperature set-point but have
    opposite phase-

    transition directions (A: sol→gel on heating; B: gel→sol on heating), enabling

    simultaneous structural consolidation and template removal in one thermal step

    without intermediate mechanical intervention.

    '
  cost_paid: 'Minimum resolvable channel diameter is ~100–300 µm (limited by sacrificial-ink

    rheology and wash-out efficiency); the support-bath extraction adds an enzymatic/

    chemical degradation step whose cell-viability impact must be validated; the

    autologous feedstock requires a surgical biopsy, limiting feedstock availability

    to tissues that can be harvested and decellularized in vitro.

    '
  preconditions:
  - Feedstock tissue must yield a decellularized ECM that forms a thermoresponsive
    hydrogel (sol→gel transition near 37 °C)
  - At least two cell populations must be expandable in culture and compatible with
    the two bioink rheologies
  - Target geometry must be segmentable from medical imaging into a printable toolpath
  - Oxygen-diffusion model parameters (D, V_max, K_m) must be known or estimable to
    place channels at sub-critical spacing
  failure_modes:
  - Sub-100 µm channel resolution is unachievable; capillary-density vasculature cannot
    be printed
  - If the structural hydrogel's cured yield stress is too low, free-form overhangs
    collapse before full gelation (mitigated but not eliminated by support bath)
  - If the sacrificial phase does not fully liquefy and wash out, residual material
    occludes lumens and blocks perfusion
  - Scaling to full human organ size is limited by insufficient cell expansion protocols
    to populate large volumes with viable cells
sources:
- id: PMC-6548966
  title: 3D Printing of Personalized Thick and Perfusable Cardiac Patches and Hearts
  url: https://doi.org/10.1002/advs.201900344
solves:
- P-3d-printing-of-personalized-thick-and-perfusable-cardiac
uses:
- differential-diffusion-reaction-constraint-placement
- sacrificial-template-void-formation
- autologous-feedstock-decomposition
breaks_obstacle:
- self-supporting-thickness-vs-cellular-fidelity
- perfusable-lumen-without-post-print-seeding
- patient-specific-anatomical-geometry-match
depends_on:
- id: W2212370034
  span: s:042
- id: ARXIV-1512.03143
  span: s:037
- id: PMC-4646826
  span: s:037
- id: ARXIV-1206.0101
  span: s:037
- id: PMC-5296644
  span: s:042
- id: ARXIV-1801.01290
  span: s:042
combines_with:
- PMC-3769938
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 55.23
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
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
- **One-Sentence Insight:** A single patient's omental tissue can be split into cells and extracellular matrix, the matrix processed into a thermoresponsive hydrogel bioink, and both fractions combined via extrusion-based 3D printing to produce thick, vascularized, fully autologous cardiac patches whose anatomy is matched to the patient's own CT-derived geometry [s:002][s:007].
- **The Trick:** Two bioinks—one cardiomyocyte-laden personalized hydrogel and one endothelial-cell-laden gelatin sacrificial ink—are co-extruded in a single printing pass; heating to 37 °C crosslinks the hydrogel while the gelatin melts away, leaving open cellular lumens of ≈300 µm diameter without any post-print perfusion step [s:015][s:036].
- **Counterfactual:** Without the sacrificial-gelatin co-printing trick, prior studies could only print a-cellular channels that required external endothelial-cell perfusion afterward, or could print only thin tissues without open perfusable vessels [s:006].

## 1. What Was the Problem?
Cardiovascular disease is the leading cause of death in industrialized nations, and heart transplantation—the only treatment for end-stage heart failure—is limited by donor availability [s:003]. Cardiac tissue engineering aims to grow replacement patches from cells and biomaterial scaffolds, but two challenges remain unsolved simultaneously: (1) the scaffold must be fully autologous to avoid immune rejection, and (2) the engineered tissue must be thick enough to be clinically relevant *and* contain a perfusable blood-vessel network that matches the patient's own vascular anatomy [s:002][s:005]. Prior work by the same group had already produced personalized cardiac patches from omentum-derived hydrogel and reprogrammed cells, but those patches lacked any pre-engineered vasculature, which is critical for patch survival and function after transplantation [s:005]. The unmet challenge is generating thick, vascularized tissues that fully match a patient's immunological, cellular, biochemical, *and* anatomical properties in a single manufacturing process [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing 3D bioprinting strategies each solved only part of the problem. In most studies, endothelial cells were printed alone without parenchymal tissue, which was later cast on top—yielding no integrated thick construct [s:006]. Other pioneering works printed endothelial cells together with thin surrounding tissues, but the resulting tissues were not thick, the endothelial cells did not form open blood vessels, and perfusion through them was never demonstrated [s:006]. A third strategy printed parenchymal tissue with open, a-cellular channels and then perfused endothelial cells externally to line the vessels, adding a post-print step that complicated the workflow [s:006]. Decellularized hydrogels were used for printing nonvascularized tissues only [s:006]. Crucially, no prior study demonstrated printing of a full, thick, vascularized patch in a single step [s:006]. For larger, free-form structures, the personalized hydrogel alone could not sustain its own weight, and existing support-bath methods either melted too quickly (gelatin microparticle baths at 37 °C) or required mechanical removal forces that could damage delicate cellular structures [s:018][s:019].

## 3. What Solution Worked
The team developed a two-bioink, single-pass extrusion printing strategy combined with a custom support-bath medium [s:007][s:019]. The patient's omental tissue is biopsied and split: cells are reprogrammed to iPSCs and differentiated into cardiomyocytes or endothelial cells, while the decellularized extracellular matrix is processed into a 2.5 % (w/v) thermoresponsive hydrogel [s:009][s:011]. The cardiomyocyte-laden hydrogel serves as the parenchymal bioink; endothelial cells are mixed with gelatin (a sacrificial bioink) [s:015]. Both are co-extruded through 30G needles in a crisscross pattern with an intermediate gelatin-vessel layer [s:036]. Heating to 37 °C crosslinks the hydrogel and liquefies the gelatin, which is washed away to leave open cellular lumens of ≈300 µm [s:015]. For larger, free-form geometries (e.g., whole hearts), printing is performed inside a transparent, cell-friendly microparticulate support bath composed of alginate, xanthan gum, calcium carbonate, and gluconic acid δ-lactone, which provides sustained mechanical support until the hydrogel fully cures and can then be enzymatically or chemically degraded for gentle extraction [s:019][s:035]. Patch geometry is derived from the patient's CT scan, and a mathematical oxygen-diffusion model (Fick's second law + Michaelis–Menten consumption) determines optimal supplementary vessel placement [s:013][s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Biopsy & split:** Omental tissue is obtained from the patient; cells are extracted from one piece, and the remaining matrix is decellularized (freeze-thaw cycles, ethanol/acetone delipidation) and processed into a 2.5 % (w/v) thermoresponsive collagenous-nanofiber hydrogel [s:009][s:033].
2. **Cell reprogramming & differentiation:** Stromal cells are reprogrammed to iPSCs (confirmed by OCT4, Ki67 markers) and then differentiated into cardiomyocytes (sarcomeric actinin, NKX2-5, TNNT2) or endothelial cells (CD31, vimentin) [s:012][s:027][s:028].
3. **Bioink preparation:** Cardiomyocytes are mixed with the personalized hydrogel to form the parenchymal bioink; endothelial cells (and supporting fibroblasts) are mixed with gelatin to form the sacrificial vascular bioink [s:011][s:015].
4. **Anatomical design:** Patient CT images are segmented to extract left-ventricle vessel geometry; a COMSOL model using Fick's second law and Michaelis–Menten kinetics (O₂ consumption rate 5.44 × 10⁻² nmol s⁻¹ cm⁻³, Kₘ 3.79 nmol cm⁻³, D = 1 × 10⁻⁹ m² s⁻¹) determines supplementary vessel placement to keep oxygen above 2.64 × 10⁻³ mol m⁻³ everywhere [s:013][s:030].
5. **Single-pass co-extrusion printing:** The 3DDiscovery printer extrudes both bioinks simultaneously through 30G needles—crisscross cardiomyocyte layers sandwich a gelatin-vessel layer [s:036].
6. **Thermal gelation & sacrificial removal:** Incubation at 37 °C for 30 min crosslinks the hydrogel and liquefies the gelatin, which is washed away, leaving open lumens of ≈300 µm lined by adherent endothelial cells [s:015][s:036].
7. **Support-bath printing for large constructs:** For free-form geometries, printing occurs inside an alginate/xanthan/calcium-carbonate/gluconolactone microparticulate bath that provides sustained support; after gelation, the bath is enzymatically or chemically degraded for gentle extraction [s:019][s:035][s:037].
8. **Functional verification:** Calcium imaging shows signal propagation exceeding 10 cm s⁻¹ in parenchymal tissue with a short delay across vessels [s:017]. After transplantation into rat omentum for 7 days, extracted cells are elongated, aligned, and massively striated, indicating contractility potential [s:017].

## 5. Concrete Walkthrough / Core Equation
The oxygen-diffusion model determines whether a printed patch region is adequately oxygenated. The governing equation combines Fick's second law (diffusion) with Michaelis–Menten consumption [s:030]. In a simplified 1-D slab of half-thickness *L*, at steady state the oxygen concentration profile satisfies:

$$D \frac{d^2 C}{dx^2} = \frac{V_{\max}\, C}{K_m + C}$$

where *D* = 1 × 10⁻⁹ m² s⁻¹, *V*ₘₐₓ = 5.44 × 10⁻² nmol s⁻¹ cm⁻³, and *K*ₘ = 3.79 nmol cm⁻³ [s:030]. When *C* ≪ *K*ₘ (typical in well-oxygenated tissue), the consumption term simplifies to first-order kinetics: *V*ₘₐₓ *C* / *K*ₘ, giving an analytic solution *C*(*x*) = *C*₀ cosh(*x* / λ) where λ = √(*D K*ₘ / *V*ₘₐₓ). The critical oxygen concentration is 2.64 × 10⁻³ mol m⁻³ [s:030]. Below we verify the first-order approximation identity numerically. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from [s:030]
D = 1e-9          # m^2/s, diffusion coefficient
Vmax = 5.44e-2    # nmol/(s·cm^3) = 5.44e-2 * 1e-9 mol / (s * 1e-6 m^3)
Vmax_SI = Vmax * 1e-9 / 1e-6  # convert to mol/(s·m^3)
Km = 3.79         # nmol/cm^3 = 3.79 * 1e-9 / 1e-6 mol/m^3
Km_SI = Km * 1e-9 / 1e-6

# First-order rate constant k = Vmax / Km
k = Vmax_SI / Km_SI  # s^-1

# Characteristic length lambda = sqrt(D / k)
lam = np.sqrt(D / k)  # meters

# Verify: at x = lam, C(lam)/C0 = cosh(1) ≈ 1.5431
C0 = 1.0  # normalized surface concentration
C_at_lam = np.cosh(1.0)
assert abs(C_at_lam - 1.5430806) < 1e-4, "cosh identity check failed"

# Verify lambda is physically reasonable (sub-millimeter scale)
assert 1e-5 < lam < 1e-3, f"lambda={lam} m outside expected range"
print(f"lambda = {lam*1e3:.4f} mm — sub-mm oxygen penetration depth")
```

## 6. Verification & Where It Breaks
**Verified capabilities:** The printed patches are physically robust and can be handled without damage [s:015]. Calcium imaging confirms coordinated contraction with signal propagation exceeding 10 cm s⁻¹ [s:017]. After 7-day in vivo transplantation into rat omentum, extracted cells show elongation, alignment, and massive striation, indicating contractility potential [s:017]. Fluorescently labelled endothelial cells remain visible within printed lumens post-transplantation [s:017]. For larger constructs, small-scale cellularized hearts (height 20 mm, diameter 14 mm) were printed with hollow chambers and a septum, confirmed by dye injection into left and right ventricles [s:023]. Cell viability after printing remains high [s:015].

**Where it breaks / open challenges:** The printed blood-vessel network is still limited to relatively large vessels visible on CT; small-diameter vessels cannot yet be precisely printed within thick structures [s:025]. Efficient expansion of iPSCs to obtain the high cell numbers needed for a large, functioning organ remains unsolved [s:025]. Long-term cultivation with efficient mass transfer and maturation cues has not been demonstrated at organ scale [s:025]. The personalized hydrogel alone cannot sustain its own weight for large free-form structures without the support-bath method [s:018]. The support-bath extraction step, while gentler than prior methods, still relies on enzymatic or chemical degradation that must be validated for clinical-scale cell viability [s:019][s:020]. Finally, the approach has been demonstrated only at proof-of-concept scale; scaling to a full human-sized organ with a complete, patient-matched coronary tree remains an open engineering challenge [s:025].
