---
schema_version: '2.1'
id: PMC-6470171
kind: solved_problem
title: Additive-free MXene inks and direct printing of micro-supercapacitors
year: 2019
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: ffbd91ac6fcfdbd1ae89b275ad02f254caac060d3dc3a7791ea3fb10cb9b94d8
one_sentence_insight: Negatively charged Ti3C2Tx MXene nanosheets self-stabilize concentrated
  additive-free inks, enabling direct-printed micro-supercapacitors with volumetric
  capacitance 562 F cm⁻³.
the_trick: The intrinsic negative surface charge on hydrophilic Ti3C2Tx nanosheets
  provides natural electrostatic colloidal stability in water, eliminating any need
  for surfactants or polymer binders. For organic solvents, high-polarity solvents
  with large dispersion Hansen solubility parameters (NMP, DMSO, DMF, ethanol) disperse
  nanosheets into stable colloids without binary-solvent systems. This additive-free
  formulation bypasses the post-deposition removal steps (annealing, chemical treatment)
  that would otherwise oxidize MXenes.
counterfactual: Without additive-free concentrated inks, residual surfactants or polymers
  would require high-temperature annealing or chemical treatment to remove, processes
  that oxidize MXenes in open air and are incompatible with most substrates. Low-concentration
  inks would yield volumetrically poor devices far below the 562 F cm⁻³ achieved here.
enabling_conditions:
- MILD etching protocol producing low-defect multi-layered Ti3C2Tx cake that swells
  readily during delamination
- Negative electrostatic surface charge on hydrophilic Ti3C2Tx nanosheets enabling
  surfactant-free aqueous colloidal stability
- High-polarity organic solvents (NMP, DMSO, DMF, ethanol) with high dispersion Hansen
  solubility parameters for stable organic colloids
- Inverse Ohnesorge number Z within optimal stable-jetting range (1 < Z < 14) for
  inkjet printability
- AlOx-coated PET substrate (~66 mN m⁻¹ surface energy) matching organic ink surface
  tension for coffee-ring-free wetting
- Hydrogen bonding between stacked MXene layers providing strong inter-sheet adhesion
  without polymeric binder
problem_structure:
  objects: Two-dimensional Ti3C2Tx MXene nanosheets (monolayer to few-layer, ~1–2.1
    µm lateral size) dispersed in aqueous or organic carrier solvents, forming concentrated
    colloidal inks with tunable rheology (Newtonian aqueous, shear-thinning organic).
  unknown: Optimal ink formulation (solvent type, concentration, viscosity, surface
    tension) and printing parameters (number of passes N) that jointly maximize volumetric
    capacitance and energy density of printed micro-supercapacitors without additive
    removal.
  constraints: Ink viscosity for inkjet must fall within 1–20 mPa·s; surface tension
    must match substrate surface energy; MXenes oxidize upon heating in open air,
    forbidding high-temperature post-processing; substrate options limited to untreated
    plastic and paper.
  objective: Maximize volumetric capacitance (F cm⁻³) and energy density (µW h cm⁻²)
    of all-MXene printed MSCs while maintaining printability, adhesion, and cycling
    stability without any additive or post-deposition treatment.
  regime: Thin-film printed electronics regime with layer thicknesses in the micrometer
    range, sheet resistances from 35 to 2000 Ω sq⁻¹, and device areal capacitances
    from 1.3 to 12 mF cm⁻²; operates at low power densities (11–158 µW cm⁻²) typical
    of micro-supercapacitors.
  invariants: The negative surface charge density of Ti3C2Tx nanosheets is conserved
    across aqueous and organic dispersions; the intrinsic pseudocapacitive charge-storage
    mechanism of Ti3C2Tx (H⁺ intercalation in H2SO4-PVA electrolyte) remains unchanged
    regardless of printing method; cycling retention stays near 97–100% over repeated
    charge-discharge cycles.
failed_attempts:
- approach: Surfactant- or polymer-stabilized inks with post-deposition annealing
    or chemical treatment for additive removal
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Residual surfactants and polymers require removal through high-temperature
    annealing, chemical treatment, or intense pulsed light, but MXenes oxidize upon
    heating in open air, making these post-processing steps incompatible with MXene
    electrodes and most substrates.
  span: s:007
- approach: Low-boiling-point solvent exchange (e.g., terpineol, ethanol) to rapidly
    solidify printed MXene patterns
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: MXene nanosheets suffer from quick precipitation in low-boiling-point
    solvents, causing ink instability and uncontrolled solidification that breaks
    the printing regime before stable droplet deposition is achieved.
  span: s:007
- approach: Thermal HP printer deposition of MXene on blank paper
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The thermal HP printer limits deposition to a single pass on blank
    paper, which is incompatible with most micro- or nanofabrication procedures requiring
    multiple passes or deposits on curved surfaces, capping achievable capacitance
    and geometric flexibility.
  span: s:006
- approach: Printed graphene micro-supercapacitors as alternative to MXene
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Printed graphene MSCs display good areal capacitances but fairly
    low volumetric capacitances (typically below 100 F cm⁻³) because graphene lacks
    the ultrahigh volumetric capacitance (~1500 F cm⁻³) intrinsic to Ti3C2Tx hydrogel
    films, and the figure of merit FoM = σC for graphene inks reaches only 6000 S
    cm⁻¹·mg mL⁻¹, far below MXene inks.
  span: s:025
operator_interface:
  requires:
  - A nanoscale building block bearing a high intrinsic surface charge density or
    strong dispersion-matched solvent affinity enabling spontaneous colloidal stabilization
    without extrinsic surfactants
  - A substrate whose surface energy exceeds the ink surface tension to ensure wetting
    without contact-line pinning
  produces:
  - A concentrated, additive-free colloidal ink with tunable viscosity and stable
    jetting/extrusion rheology
  - A directly printed, binder-free, current-collector-free conductive film with high
    volumetric loading
  conflicts_with:
  - Building blocks lacking sufficient surface charge or solvent-matching affinity,
    requiring surfactants whose removal degrades the material
  - Substrates with surface energy below the ink surface tension, causing dewetting
    and pattern failure
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: intrinsic_surface_charge_colloidal_stabilization
  abstract_form: 'Exploit a building block''s intrinsic surface charge or solvent-matched
    dispersion affinity to formulate a concentrated, additive-free colloidal ink,
    then deposit it directly into a functional device without post-deposition additive
    removal.

    '
  before_state: 'A functional nanoscale building block whose surface chemistry demands
    extrinsic stabilizers (surfactants, polymers) to maintain colloidal dispersion,
    where those stabilizers must be removed by thermal or chemical treatment that
    degrades the building block.

    '
  obstacle: 'Extrinsic stabilizers required for ink processability leave residues
    that demand post-processing (annealing, chemical treatment) incompatible with
    the building block''s material stability, and low-concentration additive-laden
    inks yield volumetrically poor devices.

    '
  transformation: 'Identify that the building block''s own surface charge (or high-polarity
    solvent with matched dispersion Hansen parameters) provides sufficient electrostatic
    or steric stabilization for a concentrated colloidal ink, eliminating all extrinsic
    additives and enabling direct deposition onto untreated substrates with matched
    surface energy.

    '
  invariant_exploited: 'The intrinsic negative surface charge density of the nanosheet
    (or equivalently, the high dispersion-component Hansen solubility parameter of
    the solvent matching the nanosheet) provides a repulsive colloidal barrier that
    substitutes for all extrinsic surfactant or polymer stabilizers, preserving the
    building block''s intrinsic volumetric performance metric.

    '
  cost_paid: 'Restriction to building blocks with sufficiently high intrinsic surface
    charge or strong solvent-matching affinity; oxidative degradation of the printed
    film over extended ambient exposure (conductivity drops ~5× over 6 months); limited
    shelf-life for certain solvent formulations (precipitation after ~6 months for
    DMSO-based ink).

    '
  preconditions:
  - The building block must possess a high intrinsic surface charge density or a solvent
    system with dispersion Hansen parameters closely matching the building block surface
    energy
  - The substrate surface energy must exceed the ink surface tension to ensure spontaneous
    wetting without pattern distortion
  - The building block must retain its functional volumetric performance metric (e.g.,
    capacitance, conductivity) without post-deposition densification or annealing
  failure_modes:
  - Building blocks lacking sufficient intrinsic surface charge or solvent-matching
    affinity require surfactants whose removal degrades the material, reverting to
    the original bottleneck
  - Substrates with surface energy below the ink surface tension cause dewetting,
    coffee-ring artifacts, and pattern failure
  - Extended ambient exposure causes oxidative degradation of the printed film, reducing
    conductivity by ~5× over 6 months
  - Certain solvent formulations exhibit limited colloidal shelf-life (precipitation
    after ~6 months), restricting manufacturability windows
sources:
- id: PMC-6470171
  title: Additive-free MXene inks and direct printing of micro-supercapacitors
  url: https://doi.org/10.1038/s41467-019-09398-1
solves:
- P-additive-free-mxene-inks-and-direct-printing-of-micro-su
uses:
- intrinsic-surface-charge-colloidal-stabilization
- hansen-solubility-matching-dispersion
breaks_obstacle:
- additive-residue-requires-oxidative-removal
- low-concentration-ink-limits-volumetric-capacitance
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b81205f030e0
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 60.58
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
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
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Highly concentrated, additive-free Ti3C2Tx MXene inks—aqueous for extrusion and organic for inkjet—enable direct printing of all-MXene micro-supercapacitors whose volumetric capacitance reaches 562 F cm⁻³ and energy density reaches 0.32 µW h cm⁻², orders of magnitude above prior printed active materials [s:002][s:031].
- **The Trick:** The negative electrostatic charge on hydrophilic Ti3C2Tx nanosheets naturally stabilizes concentrated aqueous inks without surfactants, while high-polarity organic solvents (NMP, DMSO, DMF, ethanol) with high dispersion Hansen solubility parameters disperse nanosheets into stable organic colloids, eliminating any additive or binary-solvent system [s:010][s:002].
- **Counterfactual:** Without additive-free concentrated inks, residual surfactants/polymers would require high-temperature annealing or chemical treatment to remove, processes incompatible with MXenes that oxidize upon heating in open air, and low ink concentrations would yield volumetrically poor devices [s:007][s:006].

## 1. What Was the Problem?
Manufacturing micro-supercapacitors (MSCs) with high energy density and long lifetime remains a significant challenge, and elaborate patterning techniques such as lithography, spray-masking, and laser-scribing involve sophisticated processing and inefficient material utilization that limit large-scale production [s:004]. Direct ink writing techniques offer digital, additive patterning with reduced waste and scalable production, but only limited success has been reported in achieving both fine-resolution printing and high-charge-storage MSC performance simultaneously [s:005]. Printable inks typically require surfactants or polymer stabilizers to tune rheological properties and improve conductivity, leaving residual additives that must be removed through high-temperature annealing, chemical treatment, or intense pulsed light treatments [s:007]. These post-processing steps are incompatible with most substrates and especially impractical for MXenes, which may oxidize upon heating in open air [s:007]. The only previously reported MXene printing was achieved on a thermal HP printer, which limits deposition to a single pass on blank paper and is incompatible with most micro- or nanofabrication procedures requiring multiple passes or deposits on curved surfaces [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was the incompatibility between MXene ink formulation requirements and additive-free processing. Inkjet printing demands a high ink viscosity within a narrow range (1–20 mPa·s) and suitable surface tension for stable single-droplet jetting, while surface tension must also match the substrate surface energy and texture for good wetting [s:007]. To overcome the "coffee ring" issue, inks are usually mixed with surfactants or polymer stabilizers such as ethyl cellulose, and/or exchanged with low-boiling-point solvents like terpineol or ethanol to rapidly solidify materials [s:007]. However, MXene nanosheets suffer from quick precipitation in low-boiling-point solvents, and residual surfactants/polymers require removal through processes that oxidize MXenes [s:007][s:010]. On the other hand, printed graphene MSCs display good areal capacitances but fairly low volumetric capacitances, typically below 100 F cm⁻³, because graphene lacks the ultrahigh volumetric capacitance (~1500 F cm⁻³) intrinsic to Ti3C2Tx hydrogel films [s:006][s:029]. The figure of merit FoM = σC for graphene inks reaches only 6000 S cm⁻¹·mg mL⁻¹, far below what is needed for compact, high-capacitance printed devices [s:025].

## 3. What Solution Worked
Two types of additive-free Ti3C2Tx MXene inks were formulated: a concentrated aqueous ink (~36 mg mL⁻¹, apparent viscosity ~0.71 Pa·s) for extrusion printing, and concentrated organic inks (up to 12.5 mg mL⁻¹ in NMP) for inkjet printing [s:023][s:016]. The aqueous ink exploits the negative electrostatic charge on hydrophilic Ti3C2Tx nanosheets for natural colloidal stability without any surfactant, while organic inks use high-polarity solvents with high dispersion Hansen solubility parameters to form stable colloidal dispersions [s:010]. All-MXene-printed MSCs were fabricated on untreated plastic and paper substrates using H2SO4-PVA gel electrolyte, achieving volumetric capacitance up to 562 F cm⁻³ (inkjet-printed, <N> = 25) and energy density as high as 0.32 µW h cm⁻² at a power density of 11.4 µW cm⁻² (extrusion-printed, <N> = 5) [s:029][s:031]. The record-high FoM of 66,996 S cm⁻¹·mg mL⁻¹ in MXene inks—more than 11 times that of graphene inks—enables both high-resolution printing and excellent charge-storage performance [s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. A less aggressive etching method (MILD) produces multi-layered Ti3C2Tx "cake" that swells after multiple washes, minimizing defects on the nanosheets [s:010].
2. For aqueous inks, vigorous manual shaking or bath sonication in water delaminates the cake into single- or few-layered nanosheets; the negative electrostatic charge on hydrophilic Ti3C2Tx nanosheets leads to stable aqueous inks without surfactants [s:010][s:032].
3. For organic inks, a solvent-transfer strategy disperses Ti3C2Tx into high-polarity solvents (NMP, DMSO, DMF, ethanol) with high dispersion interaction strength, yielding stable colloidal solutions of monolayer to few-layer nanosheets with mean lateral dimensions of ~1–2.1 µm [s:010][s:013][s:033].
4. Organic inks exhibit non-Newtonian shear-thinning behaviour; the inverse Ohnesorge number Z falls within the optimal stable-jetting range (1 < Z < 14), with Z ≈ 2.6 for ethanol, Z ≈ 2.5 for DMSO, and Z ≈ 2.2 for NMP inks [s:015].
5. Inkjet printing uses an AlOx-coated PET substrate (~66 mN m⁻¹ surface energy) to solve the substrate wetting issue for all organic inks, enabling high-resolution lines without coffee-ring effects [s:016].
6. Line thickness and sheet resistance are tuned by adjusting the number of printing passes (<N>): thickness increases linearly, and Rs drops from 445 Ω/sq (<N> = 1) to 35 Ω/sq (<N> = 50) [s:018].
7. Aqueous inks (~36 mg mL⁻¹, ~0.71 Pa·s) are extrusion-printed through a 200 µm nozzle onto paper at 60 °C; increasing <N> from 1 to 5 exponentially decays Rs from 2000 to 10 Ω sq⁻¹ [s:023][s:024][s:036].
8. Strong adhesion of stacked MXene sheets due to hydrogen bonds between layers eliminates the need for polymeric binder, while metallic conductivity eliminates the need for additional current collectors [s:024].
9. H2SO4-PVA gel electrolyte is coated onto as-printed patterns and naturally dried, forming all-MXene solid-state MSCs with pseudocapacitive behaviour and capacitance retention of ~97% (extrusion) and ~100% (inkjet) over cycling [s:009][s:030][s:038].

## 5. Concrete Walkthrough / Core Equation
The figure of merit FoM = σ × C combines electronic conductivity (σ) and nanosheet concentration (C) to predict how efficiently an ink delivers electrode conductivity per unit mass loaded [s:025]. For the MXene ink, σ and C combine to yield a record-high FoM of 66,996 S cm⁻¹·mg mL⁻¹, compared to 6000 S cm⁻¹·mg mL⁻¹ for graphene inks [s:025]. We can verify the FoM ratio and back-calculate the implied σ·C product for each material using fixed values from the paper [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# FoM values reported in [s:025]
fom_mxene = 66996.0    # S cm^-1 * mg mL^-1
fom_graphene = 6000.0  # S cm^-1 * mg mL^-1

# Ratio of MXene to graphene FoM
ratio = fom_mxene / fom_graphene
assert np.isclose(ratio, 11.166, atol=0.01), f"Ratio mismatch: {ratio}"

# Verify that FoM = sigma * C is consistent with a plausible decomposition
# MXene ink: C = 36 mg/mL [s:023], so sigma = FoM / C
sigma_mxene = fom_mxene / 36.0  # S cm^-1
assert np.isclose(sigma_mxene, 1861.0, atol=1.0), f"Sigma mismatch: {sigma_mxene}"

# Graphene ink: if C = 1 mg/mL, sigma = 6000 S cm^-1
sigma_graphene = fom_graphene / 1.0
assert np.isclose(sigma_graphene, 6000.0), f"Sigma graphene mismatch: {sigma_graphene}"

# Verify FoM reconstruction
assert np.isclose(sigma_mxene * 36.0, fom_mxene), "FoM reconstruction fails for MXene"
assert np.isclose(sigma_graphene * 1.0, fom_graphene), "FoM reconstruction fails for graphene"
print(f"MXene FoM: {fom_mxene}, Graphene FoM: {fom_graphene}, Ratio: {ratio:.2f}x")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The inkjet-printed MSCs achieve an areal capacitance of 1.3 mF cm⁻² at <N> = 2 and 12 mF cm⁻² at <N> = 25, with volumetric capacitance reaching 562 F cm⁻³ [s:029]. The extrusion-printed MSC (<N> = 5) reaches an energy density of 0.32 µW h cm⁻² at 11.4 µW cm⁻² power density, and 0.11 µW h cm⁻² is maintained at 158 µW cm⁻² [s:029]. Printed lines show ohmic I-V characteristics with line resistivity of 0.27, 0.21, and 0.12 Ω µm⁻¹ for <N> = 1, 2, and 10, respectively [s:020]. Conductivity of printed lines reaches 2770 S cm⁻¹ initially but decreases to 510 S cm⁻¹ after 6 months in ambient air, and to 1093 S cm⁻¹ after 1000 bending cycles, indicating oxidative and mechanical degradation limits [s:019]. The DMSO-based organic ink precipitated after 6 months of refrigerated storage, limiting its shelf-life compared to NMP and ethanol inks which remained stable for 12 months [s:014]. The ethanol ink concentration is fairly low at 0.7 mg mL⁻¹, limiting its volumetric capacitance contribution compared to NMP ink at up to 12.5 mg mL⁻¹ [s:016].
