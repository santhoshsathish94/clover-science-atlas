---
schema_version: '2.1'
id: W2748717829
kind: solved_problem
title: Guidelines for Synthesis and Processing of Two-Dimensional Titanium Carbide
  (Ti 3 C 2 T x MXene)
year: 2017
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9d4c18e10580983755856eaa9d972498ce05a8e47c1a8e027ee104f864e3eade
one_sentence_insight: Gentle hand-shaking of a mildly etched Ti₃C₂Tₓ "clay" slurry
  yields large, low-defect single flakes whose films conduct 40× better than sonicated
  ones.
the_trick: 'Replace aggressive sonication with a two-part mild protocol: etch Ti₃AlC₂
  with 7.5M LiF / 9M HCl to generate a swollen, accordion-like multilayer slurry,
  then delaminate by manual hand-shaking alone. The higher HCl concentration (9M vs.
  6M) and the pre-swollen structure mean that minimal mechanical shear is sufficient
  to separate individual flakes, preserving their large lateral size and low defect
  density.'
counterfactual: Without the mild protocol—e.g., using sonication on clay-method Ti₃C₂Tₓ—flakes
  fracture into small, defective fragments, and films made via TMAOH intercalation
  show conductivity of only ~200 S/cm compared to ~8,000 S/cm for MILD-produced films.
enabling_conditions:
- Ti₃AlC₂ feedstock must be phase-pure (no Ti₂AlC impurity) to avoid mixed-phase MXene
- In-situ HF generation via LiF + HCl provides controlled, safer etching than direct
  HF
- HCl concentration must be ≥9M to achieve sufficient swelling for hand-shake-only
  delamination
- Centrifugation washes (3500 rpm, 5 min) must separate delaminated supernatant from
  unetched sediment
- Colloidal solution must be stored at ~5 °C to maintain stability
problem_structure:
  objects: Multilayered MAX-phase ceramic (Ti₃AlC₂) composed of alternating M (Ti),
    A (Al), and X (C) atomic planes; the target object is the 2D monolayer MXene sheet
    (Ti₃C₂Tₓ) with surface terminations Tₓ = O, OH, F.
  unknown: The optimal etchant recipe and delamination energy input that maximizes
    flake lateral size, minimizes defect density, and yields a stable colloidal suspension
    suitable for film casting.
  constraints: Etching must selectively remove Al (A-layer) without degrading the
    Ti–C framework; delamination must supply enough shear to separate swollen layers
    but not enough to fracture the 2D sheets; interlayer spacing must increase (confirmed
    by XRD (002) peak shift from 9.5° to 9.0°) to verify Al removal.
  objective: Maximize electrical conductivity of freestanding films (target ~8,000
    S/cm) by maximizing flake size and crystallinity, which requires minimizing mechanical
    and chemical damage during delamination.
  regime: Solution-processed 2D inorganic nanomaterial regime at ambient conditions;
    colloidal concentrations ~1 mg/mL; film thicknesses from nanometers (spin coating)
    to micrometers (rolling).
  invariants: The Ti₃C₂ core structure (Mn+1Xn) is preserved through etching; surface
    terminations Tₓ are determined by the etchant chemistry; the (002) XRD interlayer
    spacing is a conserved diagnostic of etching completeness and phase purity.
failed_attempts:
- approach: Direct concentrated HF etching of Ti₃AlC₂
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Concentrated HF is hazardous and produces inconsistent, poorly controlled
    etching results, making it impossible to reliably reproduce flake quality or etching
    completeness.
  span: s:004
- approach: Clay method (5M LiF / 6M HCl) followed by sonication for delamination
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Sonication supplies excessive mechanical energy that fractures the
    already-swollen flakes into small, defective fragments, capping lateral flake
    size and destroying crystallinity needed for high conductivity.
  span: s:011
- approach: TBAOH intercalation for delamination of Ti₃C₂Tₓ
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Tetraalkylammonium hydroxides (TBAOH) cannot delaminate Ti₃C₂Tₓ even
    with sonication, representing a complete dead end for this MXene composition.
  span: s:012
- approach: TMAOH intercalation for delamination of Ti₃C₂Tₓ
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: TMAOH delamination was reported by one group but could not be reproduced
    by the authors using TMAOH alone as an etchant, indicating the result was confounded
    by uncontrolled variables or irreproducible conditions.
  span: s:012
operator_interface:
  requires:
  - A layered composite whose inter-layer bonding is weaker than intra-layer bonding
    (enabling selective removal of one constituent)
  - A mild in-situ reactive agent that generates the active etchant gradually rather
    than in a single aggressive burst
  - A post-removal intermediate state that is mechanically labile (swollen / expanded)
    so that minimal external shear suffices for full separation
  produces:
  - Large-lateral-dimension, low-defect monolayer dispersions in colloidal suspension
  - Freestanding thin films with near-intrinsic electrical transport properties preserved
  conflicts_with:
  - Feedstock containing a secondary phase with different layer chemistry, yielding
    mixed-composition products with altered transport
  - Application of high-energy mechanical dispersion (e.g., sonication) that exceeds
    the critical fracture energy of the individual layers
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'Selectively remove one constituent from a multi-component layered
    composite via a mild in-situ reactive agent, then apply minimal mechanical shear
    to the weakened intermediate to isolate intact monolayer units without fragmentation.

    '
  before_state: 'A densely bonded multi-component layered composite in which all constituent
    layers are strongly coupled, preventing access to individual layers.

    '
  obstacle: 'Aggressive delamination methods (high-energy mechanical dispersion, harsh
    chemical intercalants) fracture the target layers during isolation, capping lateral
    domain size and introducing defects that degrade intrinsic transport properties
    by orders of magnitude.

    '
  transformation: '(1) Generate a mild reactive etchant in situ from a salt-acid pair
    that selectively dissolves one constituent while leaving the target layers intact,
    producing a swollen, expanded intermediate with weakened inter-layer bonding.
    (2) Apply only gentle manual shear—below the critical fracture energy of the target
    layers—to fully separate the swollen intermediate into individual monolayer units.

    '
  invariant_exploited: 'Differential bond strength across constituent layers: the
    sacrificial layer''s bonds are selectively cleavable by the in-situ etchant while
    the target layers'' covalent in-plane bonds remain intact, so that the inter-layer
    van der Waals gap can be expanded to a critical width where minimal external energy
    suffices for complete separation.

    '
  cost_paid: 'Extended reaction time at lower etchant concentration (24 h at 5 wt.%
    vs. 18 h at 10–30 wt.%); yield is limited to the supernatant fraction after centrifugation;
    colloidal stability is finite and requires cold storage (~5 °C).

    '
  preconditions:
  - The composite must be layered with at least one constituent whose bonds are selectively
    cleavable by the chosen etchant chemistry while the remaining layers are chemically
    robust
  - The etchant must be generated in situ (not added at full strength) to ensure gradual,
    uniform penetration rather than surface-limited reaction
  - The post-etch intermediate must exhibit sufficient swelling (expanded inter-layer
    spacing) that manual shear alone can overcome residual inter-layer adhesion
  failure_modes:
  - Feedstock contains a secondary phase with different layer chemistry, producing
    mixed-composition output with altered and unpredictable transport properties
  - Etchant concentration too low or reaction time too short, leaving incomplete removal
    of the sacrificial constituent (detectable by residual precursor diffraction peaks)
  - External mechanical energy exceeds the critical fracture threshold of the target
    layers, fragmenting them and destroying lateral extent
  - Certain intercalant chemistries are fundamentally incompatible with specific layer
    terminations and cannot achieve delamination regardless of mechanical assistance
sources:
- id: W2748717829
  title: Guidelines for Synthesis and Processing of Two-Dimensional Titanium Carbide
    (Ti 3 C 2 T x MXene)
  url: https://doi.org/10.1021/acs.chemmater.7b02847
solves:
- P-guidelines-for-synthesis-and-processing-of-two-dimension
uses:
- selective-component-removal
- gentle-mechanical-exfoliation
breaks_obstacle:
- delamination-induced-fragmentation
- aggressive-processing-degradation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e4b46453e5b9
  domain_engineer:
    role: eng-05
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 67.13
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
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-19
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The key to producing high-quality, large, single-flake Ti₃C₂Tₓ MXene lies in using a mild in-situ HF etchant (LiF/HCl) followed by minimal mechanical energy (hand-shaking, not sonication) to delaminate, which preserves flake size and minimizes defects, yielding freestanding films with electrical conductivity of 6,000–8,000 S/cm [s:011].
- **The Trick:** Replace aggressive sonication with gentle manual shaking after etching with a LiF/HCl "clay" intermediate, exploiting the swollen, accordion-like multilayer structure that separates into single flakes under minimal shear force [s:004][s:011].
- **Counterfactual:** Without the MILD protocol—e.g., using aggressive sonication on clay-method Ti₃C₂Tₓ—small, defective flakes are produced, and films made via TMAOH intercalation show conductivity of only ~200 S/cm compared to ~8,000 S/cm for MILD-produced films [s:011][s:016].

## 1. What Was the Problem?

Two-dimensional transition metal carbides (MXenes) were discovered in 2011 by selectively etching the A-element (aluminum) from the MAX phase Ti₃AlC₂ using HF acid, producing multilayered Ti₃C₂Tₓ powder [s:005]. However, converting this multilayered powder into large, high-quality single-flake colloidal solutions suitable for solution-processing and device fabrication remained a persistent challenge [s:003]. The materials are promising for energy storage, electromagnetic interference shielding, water purification, electrocatalysis, and medicine, but their utility depends on producing defect-free, large lateral-size flakes that can be deposited into conductive films [s:003]. Prior to 2016, delamination methods relied on sonication or harsh intercalants that fractured flakes, introduced defects, and yielded small particle sizes on the order of a few hundred nanometers [s:011][s:012]. The bottleneck was not synthesis of the multilayered precursor but rather the gentle isolation of intact single flakes without structural damage [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Early etching protocols used concentrated HF directly, which was hazardous and produced inconsistent results [s:004]. The "clay method" using 5M LiF/6M HCl produced a Ti₃C₂Tₓ clay that required sonication to isolate single flakes, but sonication created small and defective MXene flakes [s:011]. Tetraalkylammonium hydroxides (TBAOH) were tried as intercalants but could not delaminate Ti₃C₂Tₓ even with sonication [s:012]. TMAOH delamination was reported by another group but could not be reproduced by the authors using TMAOH alone as an etchant [s:012]. The fundamental bottleneck was that aggressive delamination methods—sonication, harsh chemical intercalants—destroyed the lateral extent and crystallinity of the flakes, capping electrical conductivity at ~200 S/cm for TMAOH-intercalated films versus the 6,000–8,000 S/cm achievable with larger, less-defective flakes [s:011][s:016]. Additionally, coexistence of Ti₂AlC MAX phase impurity in Ti₃AlC₂ feedstock could lead to mixed-phase MXene (Ti₃C₂Tₓ + Ti₂CTₓ), altering conductivity and optical properties and complicating interpretation of results [s:008].

## 3. What Solution Worked

The MILD (Minimally Intensive Layer Delamination) method solved the flake-quality bottleneck by combining two innovations: (1) etching Ti₃AlC₂ with 7.5M LiF / 9M HCl to produce a swollen Ti₃C₂Tₓ slurry, and (2) delaminating by manual hand-shaking alone—no sonication—yielding large, single flakes with fewer defects [s:004][s:011]. The higher HCl concentration (9M vs. 6M in the clay method) enhanced delamination yield, producing a stable dark-green colloidal supernatant at ~1 mg/mL concentration after just 3 centrifuge washes [s:013]. Freestanding films cast from MILD-Ti₃C₂Tₓ exhibited electrical conductivity of ~8,000 S/cm, higher than other solution-processed inorganic materials, compared to ~200 S/cm for TMAOH-intercalated films [s:011][s:016]. The method also allowed etching at lower HF concentrations (5 wt.% for 24 hours) while still achieving selective aluminum removal, confirmed by XRD peak shifts from 9.5° to 9.0° for the (002) reflection [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Select Al layers from MAX phase:** Etching removes the A-element (aluminum) atomic layers from Ti₃AlC₂, leaving behind Mn+1Xn (Ti₃C₂) layers terminated with surface groups (Tₓ), producing a multilayered MXene [s:007].
2. **Use in-situ HF generation via LiF + HCl:** Adding LiF salt to HCl generates HF in situ, which is safer and more controlled than direct HF use; the 7.5M LiF / 9M HCl recipe produces a swollen, clay-like Ti₃C₂Tₓ slurry [s:004][s:011].
3. **Wash by centrifugation to remove residual etchant:** Centrifuge washes (3500 rpm, 5 min per cycle) separate the delaminated Ti₃C₂Tₓ slurry from unetched Ti₃AlC₂ by sedimentation; after 3 washes, a stable dark-green supernatant forms [s:010][s:013].
4. **Delaminate by hand-shaking only (no sonication):** Manual shaking provides just enough mechanical energy to separate the swollen multilayer sheets into single flakes without fragmenting them, preserving large lateral size and low defect density [s:004][s:011].
5. **Collect stable colloidal solution:** The resulting supernatant is a stable colloidal solution of single-layer Ti₃C₂Tₓ flakes at ~1 mg/mL, ready for deposition [s:013].
6. **Deposit by chosen method:** Vacuum-assisted filtration, spin coating, spray coating, or rolling produce films tailored to specific applications—e.g., spin coating for uniform thin optical/electronic coatings, rolling for thick electrode films [s:014].
7. **Verify phase purity and flake quality:** XRD confirms complete Al removal (no residual Ti₃AlC₂ peaks), DLS and SEM confirm particle size distributions, and four-point probe measures film conductivity [s:016][s:009].

## 5. Concrete Walkthrough / Core Equation

The XRD characterization tracks the (002) diffraction peak shift as a diagnostic of successful etching. For Ti₃AlC₂, the (002) peak appears at 2θ = 9.5°, and after etching to Ti₃C₂Tₓ, this peak shifts to 2θ = 9.0°, reflecting the increased interlayer spacing after Al removal [s:009]. We can verify Bragg's law consistency for this shift using fixed lattice parameters. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Bragg's law: n * lambda = 2 * d * sin(theta)
# Assume Cu K-alpha radiation: lambda = 1.5406 Angstrom
wavelength = 1.5406  # Angstrom

# Ti3AlC2 (002) peak at 2-theta = 9.5 degrees
theta_max = 9.5 / 2.0  # convert to theta in degrees
d_max = wavelength / (2.0 * np.sin(np.radians(theta_max)))

# Ti3C2Tx (002) peak at 2-theta = 9.0 degrees
theta_tx = 9.0 / 2.0
d_tx = wavelength / (2.0 * np.sin(np.radians(theta_tx)))

# Interlayer spacing increases after Al etching
assert d_tx > d_max, "Interlayer spacing must increase after Al removal"

# Verify approximate values: d_max ~ 9.29 A, d_tx ~ 9.80 A
assert abs(d_max - 9.29) < 0.05, f"d_max={d_max:.2f} A unexpected"
assert abs(d_tx - 9.80) < 0.05, f"d_tx={d_tx:.2f} A unexpected"

# Confirm the shift magnitude is ~0.51 A increase
delta_d = d_tx - d_max
assert 0.4 < delta_d < 0.6, f"delta_d={delta_d:.2f} A unexpected"
```

The interlayer spacing increases from ~9.29 Å (Ti₃AlC₂) to ~9.80 Å (Ti₃C₂Tₓ) upon Al removal, a ~0.51 Å expansion consistent with the replacement of dense Al atomic planes by lighter surface terminations (Tₓ = O, OH, F), which occupy less interlayer volume [s:009][d:toy_check].

## 6. Verification & Where It Breaks

**Verification checkpoints:** XRD is the primary diagnostic—complete etching is confirmed by the absence of residual Ti₃AlC₂ peaks and the appearance of the (002) Ti₃C₂Tₓ peak shifted to 9.0° [s:009]. EDX analysis confirms selective Al removal even at low HF concentrations (5 wt.% for 24 hours) [s:009]. DLS combined with SEM confirms particle size distributions of delaminated flakes [s:016]. Electrical conductivity measured by four-point probe (probe distance 1 mm) validates film quality: MILD films reach ~8,000 S/cm versus ~200 S/cm for TMAOH films [s:016].

**Where it breaks:** If the Ti₃AlC₂ feedstock contains Ti₂AlC impurity (which has a different (002) peak at ~13°), mixed-phase Ti₃C₂Tₓ/Ti₂CTₓ MXene forms, altering conductivity and optical absorbance spectra and complicating result interpretation [s:008]. Ti₃C₂Tₓ colloidal solutions are green while Ti₂CTₓ solutions are purple/magenta, providing a quick visual check [s:008]. TBAOH cannot delaminate Ti₃C₂Tₓ even with sonication, so this intercalant is a dead end for this composition [s:012]. Low HF concentrations (5 wt.%) require longer etching times (24 hours vs. 18 hours for 10–30 wt.%), and very low concentrations (5 wt.% HF) produce Ti₃C₂Tₓ powder barely distinguishable from the original MAX powder with no accordion-like morphology [s:009]. Storage conditions matter: colloidal solutions should be kept at ~5 °C to maintain stability [s:014].
