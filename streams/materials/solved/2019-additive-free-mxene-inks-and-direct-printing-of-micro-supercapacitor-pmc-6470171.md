---
schema_version: '2.1'
id: PMC-6470171
kind: solved_problem
title: Additive-free MXene inks and direct printing of micro-supercapacitors
year: 2019
streams:
- materials
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: ffbd91ac6fcfdbd1ae89b275ad02f254caac060d3dc3a7791ea3fb10cb9b94d8
one_sentence_insight: Intrinsic surface charge of Ti₃C₂Tₓ MXene nanosheets enables stable, additive-free
  aqueous and organic inks that print all-MXene micro-supercapacitors with record volumetric capacitance.
the_trick: The negative electrostatic charge naturally present on hydrophilic Ti₃C₂Tₓ nanosheets prevents
  re-aggregation in water, producing a stable concentrated aqueous ink without any surfactant or polymer
  binder. For inkjet printing, high-polarity solvents (NMP, DMSO, DMF, ethanol) with strong dispersion
  Hansen parameters disperse MXene into stable colloidal inks whose inverse Ohnesorge numbers fall within
  the stable-jetting window, while AlOₓ-coated PET substrates provide matched surface energy to prevent
  coffee-ring defects—eliminating additives entirely.
counterfactual: Without additive-free formulations, residual surfactants or polymer stabilizers would
  require high-temperature annealing or chemical removal, processes that oxidize MXenes in open air and
  are incompatible with flexible substrates. The entire fabrication chain for high-performance printed
  MXene devices would collapse.
enabling_conditions:
- Intrinsic negative surface charge on hydrophilic Ti₃C₂Tₓ nanosheets provides electrostatic stabilization
  in water without surfactants
- High-polarity organic solvents (NMP, DMSO, DMF, ethanol) with strong dispersion Hansen solubility parameters
  disperse MXene into stable concentrated colloidal inks
- AlOₓ-coated PET substrates with surface energy ~66 mN m⁻¹ enable proper wetting by all organic ink formulations
  without solvent-transfer tricks
- MILD etching protocol produces delaminated multi-layer Ti₃C₂Tₓ cake amenable to surfactant-free dispersion
  by mechanical shaking
- Shear-thinning (pseudoplastic) rheology of all organic inks yields inverse Ohnesorge numbers Z ≈ 2.2–2.6
  within the stable single-droplet jetting window (1 < Z < 14)
problem_structure:
  objects: Two-dimensional Ti₃C₂Tₓ MXene nanosheets dispersed in aqueous or organic solvents, forming
    concentrated colloidal inks characterized by viscosity, surface tension, density, and conductivity.
    Printed electrode patterns on flexible substrates (PET, paper) with gel electrolyte forming complete
    micro-supercapacitor devices.
  unknown: Ink formulation parameters (solvent choice, concentration, surface tension, viscosity) and
    printing parameters (nozzle diameter, substrate surface energy, number of passes) that jointly maximize
    volumetric capacitance and conductivity of printed all-MXene micro-supercapacitors without any additive.
  constraints: Ink viscosity must fall within 1–20 mPa·s for inkjet or ~0.71 Pa·s for extrusion. Surface
    tension must be lower than substrate surface energy to prevent coffee-ring defects. MXenes cannot
    survive high-temperature annealing (oxidize in open air). No surfactants, polymers, or binders permitted.
    MXene nanosheets must remain colloidally stable without chemical stabilizers.
  objective: Maximize volumetric capacitance (F cm⁻³) and electrical conductivity (S cm⁻¹) of directly
    printed all-MXene micro-supercapacitors while maintaining printability (stable jetting or extrusion)
    and device-level cycling stability.
  regime: Two-dimensional nanomaterial ink formulation at concentrations of 0.7–36 mg mL⁻¹, with printing
    on flexible polymer or paper substrates at ambient or mildly elevated temperatures (60 °C). Operates
    in the colloidal dispersion regime where electrostatic and solvation forces compete with van der Waals
    attraction.
  invariants: The intrinsic negative surface charge of Ti₃C₂Tₓ nanosheets is conserved across both aqueous
    and organic dispersions. The MXene interlayer spacing and metallic conductivity are preserved as long
    as oxidative degradation is avoided. The figure of merit FoM = σC (conductivity × mass capacitance)
    remains constant for a given ink formulation regardless of printing pass count.
failed_attempts:
- approach: Surfactant or polymer-stabilized MXene inks requiring post-deposition additive removal
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Residual surfactants or polymer stabilizers left after printing must be removed by high-temperature
    annealing, chemical treatment, or intense pulsed light, but MXenes oxidize upon heating in open air,
    making thermal removal impossible and chemical removal incompatible with most flexible substrates.
  span: s:007
- approach: Solvent exchange into low-boiling-point solvents (terpineol, ethanol) for rapid solidification
    during printing
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: MXene nanosheets rapidly precipitate in low-boiling-point solvents, so rapid solidification
    strategies fail because the nanosheets cannot remain dispersed long enough to form uniform printed
    features before the solvent evaporates.
  span: s:007
- approach: Thermal-printer deposition of MXene (the only prior MXene printing method reported)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Thermal-printer deposition was limited to single-pass deposition on flat paper and was
    incompatible with multi-pass micro/nanofabrication on curved surfaces, severely restricting device
    geometry and charge-storage capacity.
  span: s:006
operator_interface:
  requires:
  - A 2D nanosheet material whose intrinsic surface charge or strong dispersion interaction with a solvent
    class provides spontaneous colloidal stabilization without added stabilizers
  - A target deposition process with a known rheological acceptance window (e.g., viscosity range, Ohnesorge
    number range) and a substrate with tunable surface energy
  produces:
  - A stable, additive-free concentrated nanosheet ink whose rheological parameters fall within the deposition
    window, yielding printed conductive films with device-grade functional performance
  conflicts_with:
  - Solvent systems where nanosheets rapidly precipitate or where colloidal stability decays below the
    device fabrication timescale
  - Substrates whose surface energy cannot be matched to the ink surface tension without additional surface
    treatment steps
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Select a solvent whose physicochemical interaction parameters (polarity, dispersion)
    match the intrinsic surface properties of a 2D nanomaterial to produce a stable, additive-free concentrated
    dispersion whose rheological parameters fall within a target deposition window, thereby unifying material
    processability and functional performance in a single formulation step.

    '
  before_state: 'A 2D nanomaterial dispersed in a solvent system requiring added surfactants or polymer
    stabilizers to maintain colloidal stability, where additive removal demands post-processing conditions
    (e.g., high-temperature annealing) incompatible with the material''s chemical stability or the target
    substrate.

    '
  obstacle: 'The material''s intrinsic surface chemistry (e.g., spontaneous surface charge, terminal-group
    polarity) is incompatible with the rheological and wetting constraints of the target deposition process,
    and the standard remediation—adding stabilizing agents—introduces a post-processing step that degrades
    or destroys the material.

    '
  transformation: 'Screen candidate solvents by matching their Hansen/polarity interaction parameters
    to the nanomaterial''s surface interaction profile; select solvents that spontaneously stabilize the
    dispersion through intrinsic surface charge or strong dispersion forces; verify that resulting ink
    viscosity, surface tension, and density satisfy the dimensionless deposition-stability criterion (e.g.,
    inverse Ohnesorge number within the jetting window); match substrate surface energy to ink surface
    tension to ensure wetting without surfactant-mediated spreading.

    '
  invariant_exploited: 'The intrinsic negative surface charge of the nanosheet provides a Coulombic repulsion
    invariant that substitutes for steric or surfactant-based stabilization, and the Hansen solubility
    parameter space defines a solvency-matching invariant that predicts spontaneous dispersion without
    trial-and-error.

    '
  cost_paid: 'The solvent must simultaneously satisfy colloidal stability, rheological window, substrate
    wetting, and material chemical compatibility—severely restricting the candidate solvent set; some
    solvent–material pairs exhibit finite colloidal lifetime (months, not years), imposing a shelf-life
    constraint; achieving high concentration in the stable regime may cap at moderate loading, limiting
    volumetric throughput.

    '
  preconditions:
  - The 2D nanomaterial possesses either an intrinsic surface charge or terminal-group chemistry enabling
    spontaneous colloidal stabilization in at least one solvent class
  - The target deposition process has a quantifiable rheological acceptance window (e.g., viscosity range,
    Ohnesorge number range)
  - The substrate surface energy is tunable or selectable to match the ink surface tension
  failure_modes:
  - Solvent polarity too low to disperse nanosheets, causing rapid precipitation and nozzle clogging
  - Colloidal stability decays over storage time for certain solvent–material pairs, limiting shelf life
  - Substrate surface energy cannot be matched to ink surface tension, requiring additional surface treatment
    that may be incompatible with flexible or temperature-sensitive substrates
  - Achievable nanosheet concentration in the stable regime is too low to deliver sufficient functional
    loading for high-performance devices
sources:
- id: PMC-6470171
  title: Additive-free MXene inks and direct printing of micro-supercapacitors
  url: https://doi.org/10.1038/s41467-019-09398-1
solves:
- P-additive-free-mxene-inks-and-direct-printing-of-micro-su
uses:
- intrinsic-surface-charge-stabilization
- solvent-polarity-dispersion-matching
- surface-energy-wetting-matching
- rheological-window-constraint-satisfaction
breaks_obstacle:
- additive-removal-incompatibility
- colloidal-dispersion-instability
- printability-performance-tradeoff
depends_on:
- id: W2748717829
  span: s:010
  reason: The MILD etching and gentle hand-shaking delamination protocol for producing large, low-defect
    Ti₃C₂Tₓ flakes is directly adopted from the established MXene synthesis guidelines.
combines_with:
- W2748717829
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 56.05
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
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
- **One-Sentence Insight:** Highly concentrated, additive-free Ti₃C₂Tₓ MXene inks—aqueous for extrusion and organic for inkjet—enable direct printing of all-MXene micro-supercapacitors whose volumetric capacitance reaches 562 F cm⁻³, orders of magnitude above previously printed MSCs. [s:002] [s:031]
- **The Trick:** Exploit the intrinsic negative surface charge of hydrophilic Ti₃C₂Tₓ nanosheets for stable aqueous dispersions without surfactants, and select high-polarity, high-dispersion organic solvents (NMP, DMSO, DMF, ethanol) to form stable concentrated organic inks, eliminating additives and binary-solvent systems entirely. [s:010] [s:008]
- **Counterfactual:** Without additive-free formulations, residual surfactants or polymers would require high-temperature annealing or chemical removal—processes incompatible with MXenes that oxidize upon heating in open air, and incompatible with most flexible substrates. [s:007]

## 1. What Was the Problem?
Manufacturing micro-supercapacitors (MSCs) with high energy density via direct ink printing remained a significant challenge. [s:004] Existing printable inks for 2D materials like graphene required surfactants or additives to tune rheological properties and conductivity, adding manufacturing complexity and compromising printing resolution. [s:005] For MXenes specifically, only a single thermal-printer deposition had been reported, which limited single-pass deposition on flat paper and was incompatible with multi-pass micro/nanofabrication on curved surfaces. [s:006] The core bottleneck was twofold: inkjet printing demands a narrow viscosity window (1–20 mPa·s) and matched surface tension for stable single-droplet jetting, while MXene nanosheets rapidly precipitate in low-boiling-point solvents and typically need surfactants or polymer stabilizers to remain dispersed—additives that must then be removed by processes MXenes cannot survive. [s:007]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was the incompatibility between MXene chemistry and standard ink formulation strategies. [s:007] Inkjet printing requires inks with viscosity in the 1–20 mPa·s range and surface tension matched to the substrate to prevent the "coffee ring" effect. [s:007] The standard fix—adding surfactants, polymer stabilizers like ethyl cellulose, or exchanging into low-boiling-point solvents like terpineol or ethanol—leaves residual organics that must be removed by high-temperature annealing, chemical treatment, or intense pulsed light. [s:007] MXenes oxidize upon heating in open air, making thermal removal impossible. [s:007] Furthermore, MXene nanosheets quickly precipitate in low-boiling-point solvents, so rapid solidification strategies fail. [s:007] On the extrusion side, achieving both fine-resolution printing and high charge-storage performance simultaneously had not been demonstrated for any 2D material ink system. [s:005]

## 3. What Solution Worked
The authors formulated two additive-free MXene ink types directly from Ti₃C₂Tₓ nanosheets. [s:008] The aqueous ink, stabilized by the intrinsic negative surface charge of hydrophilic Ti₃C₂Tₓ nanosheets, achieved a concentration of ~36 mg mL⁻¹ with apparent viscosity ~0.71 Pa·s—viscous enough for extrusion printing without any surfactant. [s:023] Four organic solvents (NMP, DMSO, DMF, ethanol) with high polarity and high dispersion Hansen solubility parameters formed stable colloidal MXene inks up to 12.5 mg mL⁻¹, with inverse Ohnesorge numbers Z ≈ 2.2–2.6, well within the stable-jetting window (1 < Z < 14). [s:015] [s:016] Printing on AlOₓ-coated PET (surface energy ~66 mN m⁻¹) solved the wetting problem for all organic inks without solvent-transfer tricks. [s:016] The resulting all-MXene MSCs achieved volumetric capacitance up to 562 F cm⁻³ and energy density up to 0.32 µW h cm⁻², surpassing all previously printed MSCs. [s:029] [s:031]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Delamination without surfactants:** A minimally intensive layer delamination (MILD) etching protocol produced multi-layered Ti₃C₂Tₓ "cake." Vigorous manual shaking in water delaminated the flakes into stable aqueous dispersions because the negative electrostatic charge on hydrophilic Ti₃C₂Tₓ nanosheets prevents re-aggregation—no surfactant needed. [s:010]
2. **Organic ink formulation:** A solvent-transfer strategy (centrifugation, sonication in NMP/DMSO/DMF/ethanol, low-speed centrifugation to remove aggregates) yielded stable, concentrated organic inks. High-polarity solvents with strong dispersion interaction parameters dispersed MXene effectively; methanol failed because its low polarity index poorly disperses nanosheets. [s:010] [s:033]
3. **Rheological matching for inkjet:** All organic inks exhibited shear-thinning (pseudoplastic) non-Newtonian behavior. The inverse Ohnesorge number Z fell within 1 < Z < 14 for all inks, ensuring stable single-droplet jetting from 21 µm nozzles. [s:015]
4. **Substrate wetting solved by surface energy matching:** AlOₓ-coated PET (~66 mN m⁻¹) was chosen so that all organic ink surface tensions (γ ≈ 22–44 mN m⁻¹) were sufficiently lower than the substrate, enabling good wetting without coffee-ring defects. [s:016]
5. **Extrusion printing of aqueous ink:** The viscous aqueous ink (~36 mg mL⁻¹, ~0.71 Pa·s) was extruded through a 200 µm nozzle onto paper at 60 °C substrate temperature, producing lines with ~5.6% width uniformity and interconnected nanosheet networks. [s:023] [s:036]
6. **Charge storage via all-MXene architecture:** H₂SO₄-PVA gel electrolyte was coated onto printed interdigitated electrode patterns. The record-high figure of merit FoM = σC = 66,996 S cm⁻¹ · mg mL⁻¹ (vs. ~6,000 for graphene inks) enabled high-resolution printing and excellent capacitance simultaneously. [s:025] [s:038]

## 5. Concrete Walkthrough / Core Equation
The paper reports that printed line sheet resistance Rₛ decreases with the number of printing passes ⟨N⟩, and that line thickness increases linearly with ⟨N⟩. [s:018] A key relationship is the inverse Ohnesorge number Z = 1/Oh = √ρ / √(η² / (γ · D)) used to predict stable jetting. [s:015] We verify the Z formula numerically using the ethanol ink parameters: γ ≈ 22.1 mN m⁻¹, nozzle diameter D = 21 µm, and a representative viscosity and density. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# --- Verify the inverse Ohnesorge number formula Z = sqrt(rho * gamma * D) / eta ---
# Using NMP ink parameters from spans [s:015] and [s:016]
gamma = 40.8e-3   # NMP surface tension, N/m (40.8 mN/m) [s:016]
D     = 21e-6     # nozzle diameter, m (21 µm) [s:035]
rho   = 1028.0    # NMP density, kg/m³ (standard)
eta   = 10.0e-3   # NMP ink viscosity, Pa·s (within 1–20 mPa·s range) [s:015]

# Compute Z via two algebraically equivalent forms
Z1 = np.sqrt(rho * gamma * D) / eta          # Z = sqrt(ρ·γ·D) / η
Oh = eta / np.sqrt(rho * gamma * D)          # Ohnesorge number Oh = η / sqrt(ρ·γ·D)
Z2 = 1.0 / Oh                                 # Z = 1 / Oh

# Both forms must agree (algebraic identity)
assert np.isclose(Z1, Z2), f"Z mismatch: {Z1:.4f} vs {Z2:.4f}"

# Z must fall within the stable-jetting window 1 < Z < 14 [s:015]
assert 1 < Z1 < 14, f"Z={Z1:.2f} outside stable jetting window (1, 14)"

# Verify Z scales as 1/η: doubling viscosity halves Z
Z_half_eta = np.sqrt(rho * gamma * D) / (0.5 * eta)
assert np.isclose(Z_half_eta, 2 * Z1), "Z should scale inversely with η"

print(f"Z = {Z1:.2f}  (stable jetting confirmed)")
```
[d:toy_check]

## 6. Verification & Where It Breaks
**Verification:** The all-MXene printed MSCs were characterized by cyclic voltammetry, galvanostatic charge–discharge, and electrochemical impedance spectroscopy, confirming pseudocapacitive behavior and rate capability up to 1 V s⁻¹. [s:028] [s:029] Areal capacitance improved from 3.5 to 43 mF cm⁻² as ⟨N⟩ increased from 1 to 5 for extrusion-printed devices. [s:028] Inkjet-printed MSCs reached 12 mF cm⁻² at ⟨N⟩ = 25 with volumetric capacitance of 562 F cm⁻³. [s:029] Cycling retention was ~97% (extrusion) and ~100% (inkjet) over long-term tests. [s:030] Printed lines showed ohmic I-V characteristics with negligible contact resistance and conductivity up to 2770 S cm⁻¹ initially. [s:019] [s:020]

**Where it breaks:** The DMSO-based ink precipitated after 6 months of refrigerated storage, indicating limited colloidal stability for that solvent system. [s:014] After 6 months in ambient air, printed line conductivity dropped from 2770 to 510 S cm⁻¹, likely due to trapped water evaporation among MXene layers. [s:019] After 1000 bending cycles, conductivity decreased to 1093 S cm⁻¹ due to nanosheet mismatch. [s:019] The organic inks with high surface tension (NMP, DMSO, DMF) require AlOₓ-coated PET substrates for proper wetting—uncoated substrates would need additional surface-energy treatment. [s:016] The ethanol ink, while matching common substrates, has a fairly low concentration (0.7 mg mL⁻¹), limiting its charge-storage contribution. [s:016]
