---
schema_version: '2.1'
id: PMC-6054510
kind: solved_problem
title: Molecularly selective nanoporous membrane-based wearable organic electrochemical
  device for noninvasive cortisol sensing
year: 2018
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 0b30be310d271402e6bb798f89f17da0be9af37a62666cd1f64ea64973c6041b
one_sentence_insight: A molecularly imprinted polymer nanoporous membrane on a flexible
  organic electrochemical transistor enables selective, noninvasive cortisol detection
  from sweat.
the_trick: Copolymerizing methacrylic acid and EDMA cross-linker around cortisol molecules
  as a template, then eluting the template, leaves behind nanopores complementary
  in size, shape, and functional-group arrangement to cortisol—creating an artificial
  molecular memory with binding affinities approaching antibody-antigen systems but
  without biological fragility. Embedding this MIP into a plasticized PVC membrane
  interposed between the gate electrode and the PEDOT:PSS channel ensures that only
  cortisol-specific binding modulates ion flux to the transistor, converting molecular
  recognition into a measurable drain-current change.
counterfactual: Without the MIP membrane, any polymer deposited directly onto the
  PEDOT:PSS channel suffers selectivity loss because molecules diffuse uncontrolled
  to the transducer surface; a nonimprinted control polymer (NIP) fails to respond
  to cortisol concentration changes at all. Physical-proxy sensors (perspiration rate,
  temperature, heart rate) cannot distinguish cortisol from other sweat components
  or physiological confounders.
enabling_conditions:
- Cortisol-imprinted nanopores (≤10 nm) with complementary size, shape, and functional-group
  geometry to cortisol, synthesized via bulk polymerization with MAA/EDMA/AIBN under
  UV at 4°C
- Plasticized PVC matrix entrapping the MIP to form an ionic-barrier membrane that
  gates ion transport to the PEDOT:PSS channel
- Flexible SEBS elastomer substrate sustaining 1000 bending cycles at 90° with ≤5%
  performance loss
- Laser-patterned 20-μm-wide microcapillary channels on medical-grade tape for passive,
  immediate sweat acquisition with minimal delay
- Low operating voltage (V_G = 0.2 V vs. Ag/AgCl) enabling safe on-body measurement
problem_structure:
  objects: A cortisol template molecule (neutral at physiological pH, MW ~360 Da),
    a functional monomer (methacrylic acid), a cross-linker (EDMA), a radical initiator
    (AIBN), a plasticized PVC membrane matrix, a PEDOT:PSS organic electrochemical
    transistor channel, Ag/AgCl planar gate electrode, and a laser-patterned microfluidic
    sweat-collection interface on flexible SEBS substrate.
  unknown: The drain-current change (ΔI_SD) as a function of cortisol concentration
    in sweat (0.02–0.5 μM range), specifically the calibration slope and its selectivity
    ratio relative to structural analogs (progesterone, cortisone, testosterone) and
    to a nonimprinted control polymer.
  constraints: Cortisol is uncharged at physiological pH, preventing direct electrochemical
    detection by ionic-gating OECTs. Structural analogs (progesterone, cortisone,
    testosterone) share similar steric profiles and must be excluded. Sweat output
    is low, requiring passive capillary acquisition. The device must remain mechanically
    compliant on curved skin under bending and stretching.
  objective: Maximize the sensing factor (ratio of MIP calibration slope to NIP calibration
    slope) while maintaining selectivity against structural analogs, sub-second response
    time, mechanical durability over 1000 bending cycles, and correlation with standard
    ELISA on human volunteers.
  regime: Physiological sweat cortisol concentrations (0.02–0.5 μM), near-body temperature
    and humidity, flexible-substrate mechanical deformation up to 40% stretching,
    and low-voltage (0.2 V) electrochemical gating.
  invariants: The nanopore geometry (size, shape, functional-group complementarity)
    imprinted from the cortisol template is conserved after template elution. The
    PEDOT:PSS bulk-doping transduction mechanism remains linear over the physiological
    concentration range. The Ag/AgCl reference potential is stable across measurements.
failed_attempts:
- approach: Physical-proxy stress sensors measuring skin perspiration rate, conductivity,
    heart rate, or temperature instead of direct cortisol detection
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Physical proxies cannot distinguish cortisol from other sweat components
    or physiological confounders such as ambient temperature, exercise-induced sweating
    rate, or skin conductivity changes unrelated to stress hormone levels.
  span: s:004
- approach: Antibody-based molecular recognition integrated into electronic biosensors
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Real antibodies are intrinsically fragile, denature at variable temperatures,
    and are difficult to integrate into electronic devices for continuous on-body
    use, making reliable long-term monitoring impossible.
  span: s:010
- approach: Direct deposition of a recognition polymer onto the PEDOT:PSS channel
    without a molecularly selective membrane
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without an intervening selective membrane, molecules diffuse uncontrolled
    to the transducer surface, causing complete selectivity loss; a nonimprinted control
    polymer deposited this way fails to respond to cortisol concentration changes
    at all.
  span: s:017
- approach: Simple hole-punch method for sweat acquisition at the sensor interface
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The simple hole-punch method required 6 minutes before generating
    any signal due to slow passive sweat accumulation, dramatically underperforming
    the laser-patterned microcapillary channel array which delivered sweat immediately
    and remained stable over 10 minutes.
  span: s:028
operator_interface:
  requires:
  - A target analyte with a distinguishable steric/shape signature relative to structural
    analogs in the sample matrix
  - A transducer whose output signal is modulated by ion flux through an interposed
    selective barrier layer
  - A functional monomer and cross-linker capable of co-assembling around the template
    under polymerization conditions that preserve template-monomer non-covalent interactions
  - A sample-acquisition pathway delivering analyte to the recognition layer with
    controlled residence time and minimal contamination
  produces:
  - A recognition layer with sub-cavity geometry complementary to the template, yielding
    a sensing factor (selectivity ratio) quantifiably exceeding the non-imprinted
    control
  - A transduction signal whose calibration slope scales linearly with analyte concentration
    in the physiological range, with demonstrated reversibility across concentration
    cycling
  conflicts_with:
  - Analyte concentrations exceeding the binding-site saturation capacity of the imprinted
    polymer, causing super-linear calibration drift
  - Structural analogs with steric dimensions nearly identical to the template, causing
    competitive binding and selectivity collapse
  - Mechanical deformation beyond the elastic limit of the substrate, causing irreversible
    loss of recognition-layer integrity and signal dropout
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A template-directed polymerization creates a complementary-shaped
    cavity in a cross-linked matrix; after template removal, the cavity selectively
    rebinds its molecular imprint over structural analogs, converting a non-selective
    transducer interface into a shape-selective recognition layer whose signal scales
    with target concentration.

    '
  before_state: 'A transducer surface exposed to a mixture of molecular species with
    no differential binding affinity; all species diffuse to the surface with equal
    probability, producing a non-selective aggregate signal indistinguishable from
    background.

    '
  obstacle: 'The target analyte is structurally similar to competing species in the
    sample matrix and may lack a direct electroactive signature, so any unmodified
    transducer surface conflates target signal with analog interference and baseline
    drift, yielding zero selectivity.

    '
  transformation: 'Copolymerize a functional monomer and a cross-linker around the
    target template under conditions preserving non-covalent template-monomer interactions;
    then selectively elute the template, leaving behind sub-nanometer-to-nanometer
    cavities whose size, shape, and functional-group arrangement are complementary
    to the template. Embed this imprinted polymer into a barrier matrix interposed
    between the sample and the transducer, so that only the imprinted species can
    reach the transducer surface at a rate proportional to its concentration.

    '
  invariant_exploited: 'Geometric and chemical complementarity: the cavity''s steric
    dimensions and functional-group spatial arrangement are an exact negative imprint
    of the template, creating a lock-and-key binding affinity that discriminates against
    analogs differing in any single steric or electronic dimension.

    '
  cost_paid: 'The selective barrier layer increases gate-channel impedance, reducing
    peak transconductance by a factor of ~3 relative to the bare transducer; imprinting
    requires a multi-step synthesis (polymerization, grinding, template elution) with
    formulation optimization; the sensing factor is finite (10.1 in the optimal case),
    not infinite, so high-concentration analogs can still cause partial cross-binding.

    '
  preconditions:
  - The target analyte must be distinguishable from analogs by at least one steric
    or electronic dimension that the polymerization conditions can resolve into cavity
    complementarity
  - The transducer must produce a measurable output change in response to ion-flux
    modulation through the recognition layer
  - Polymerization conditions (temperature, solvent, monomer ratio) must preserve
    non-covalent template-monomer interactions long enough for ordered pre-assembly
    before cross-linking locks the structure
  failure_modes:
  - If the cross-linker ratio is too low, cavities collapse after template elution
    and selectivity is lost; if too high, cavity accessibility is blocked and sensitivity
    drops
  - If a competing analog has near-identical steric dimensions and functional-group
    distribution, it occupies the cavity and produces a false-positive signal indistinguishable
    from the target
  - If the barrier matrix degrades mechanically (cracking, delamination), the recognition
    layer loses contact with the transducer and the device fails catastrophically
    rather than degrading gracefully
  - At analyte concentrations far exceeding the binding-site density, the calibration
    curve saturates and the linear sensing regime is lost
sources:
- id: PMC-6054510
  title: Molecularly selective nanoporous membrane-based wearable organic electrochemical
    device for noninvasive cortisol sensing
  url: https://doi.org/10.1126/sciadv.aar2904
solves:
- P-molecularly-selective-nanoporous-membrane-based-wearable
uses:
- molecular-imprint-template-elution
- ionic-gate-transduction
- passive-capillary-fluidic-delivery
breaks_obstacle:
- non-selective-molecular-diffusion-to-transducer
- biological-receptor-fragility-in-electronic-device
- non-electroactive-analyte-undetectable-by-ionic-gating
depends_on:
- id: PMC-3983127
  span: s:043
- id: ARXIV-1410.1329
  span: s:043
- id: W1978890358
  span: s:043
- id: PMC-2846291
  span: s:043
- id: PMC-3307943
  span: s:043
- id: W1983899252
  span: s:043
combines_with: []
provenance:
  memory_snapshot_sha: df71392bc604
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 62.24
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
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A molecularly imprinted polymer (MIP) nanoporous membrane integrated onto an organic electrochemical transistor (OECT) enables stable, selective, noninvasive cortisol detection from human sweat on a flexible wearable patch [s:002][s:008].
- **The Trick:** Copolymerizing a functional monomer (methacrylic acid) and a cross-linker (EDMA) around cortisol as a molecular template, then eluting the template, leaves behind nanopores complementary in size and shape to cortisol—creating an artificial "molecular memory" with binding affinities approaching antibody-antigen systems, but without the biological fragility of real antibodies [s:007][s:010].
- **Counterfactual:** Without the MIP membrane, direct deposition of any polymer onto the PEDOT:PSS channel results in selectivity loss due to uncontrolled molecular diffusion to the transducer surface, and a nonimprinted control polymer (NIP) fails to respond to cortisol concentration changes at all [s:017][s:020].

## 1. What Was the Problem?
Wearable biosensors aim to replace centralized hospital-based diagnostics with home-based, real-time, noninvasive health monitoring [s:003]. Cortisol, the primary stress hormone released by the adrenal gland, ranges from 4 pM to 70 μM across bodily fluids, with sweat concentrations of 0.02 to 0.5 μM being clinically relevant for stress assessment [s:004]. Sustained elevated cortisol disrupts cardiovascular, immune, renal, skeletal, and endocrine homeostasis, making continuous monitoring highly desirable [s:004]. However, cortisol is uncharged at physiological pH, which prevents direct electrochemical detection by OECTs that rely on ionic gating [s:005]. The critical bottlenecks are selectivity against structural analogs (progesterone, cortisone, testosterone), mechanical compliance for on-body wear, and reliable sweat acquisition with minimal delay [s:002][s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Most stress sensors in the literature rely on physical sensing—skin perspiration rate, conductivity, heart rate, or temperature—rather than direct biochemical detection of cortisol itself [s:004]. These physical proxies cannot distinguish cortisol from other sweat components or physiological confounders. Real antibodies offer molecular recognition but are intrinsically fragile, denature at variable temperatures, and are difficult to integrate into electronic devices for continuous on-body use [s:010]. Directly depositing a recognition polymer onto the PEDOT:PSS channel causes selectivity loss because molecules diffuse uncontrolled to the transducer surface [s:017]. Additionally, low sweat output from the skin surface makes sample acquisition a major engineering challenge for any on-body biosensor, requiring precise microfluidic delivery to the sensor interface with minimal contamination or delay [s:016].

## 3. What Solution Worked
The team built a multifunctional layered device called the MS-OECT: a PEDOT:PSS OECT with planar Ag/AgCl gate, functionalized with a molecularly selective membrane (MSM) based on cortisol-imprinted polymers, coupled to a laser-patterned microcapillary channel array for passive sweat acquisition, all on a flexible SEBS elastomer substrate [s:008]. The MIP was synthesized by bulk polymerization using cortisol (0.2 mmol template), methacrylic acid (1.2 mmol functional monomer), EDMA cross-linker (3.6–12 mmol), and AIBN initiator, with UV irradiation at 4°C for 30 hours in dichloromethane [s:014][s:034]. The optimal formulation (D1630, ratio 1:6:30) achieved a sensing factor of 10.1 [s:014]. The MIP was entrapped in a plasticized PVC matrix to form the MSM, which regulates ion transport to the channel while presenting cortisol-specific binding sites [s:017]. Laser-patterned 20-μm-wide channels on 80-μm-thick medical-grade tape provided passive capillary-driven sweat collection [s:016][s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **MIP synthesis:** Cortisol template is copolymerized with MAA monomer and EDMA cross-linker under UV at 4°C for 30 hours in DCM; after grinding and washing with acetic acid/methanol (8:2 v/v), the template is eluted, leaving nanopores (≤10 nm) and mesopores (10–100 nm) complementary in size and shape to cortisol [s:034][s:015].
2. **MSM formation:** The cortisol-selective MIP (40% by weight) is incorporated into a plasticized PVC matrix to form the MSM, which acts as an ionic barrier and molecular recognition layer interposed between the gate electrode and the PEDOT:PSS channel [s:017][s:010].
3. **OECT transduction:** Cortisol binding in the MSM modulates ion flux to the PEDOT:PSS channel, changing its bulk conductivity; the OECT transduces this into a measurable drain current change (ΔI_SD) at low voltage (V_G = 0.2 V vs. Ag/AgCl) [s:005][s:018].
4. **MSM integration effect:** Adding the MSM reduces peak transconductance (g_m) by a factor of ~3 due to higher gate-channel impedance, but the device still operates efficiently as a sensor [s:018].
5. **Selectivity demonstration:** The MS-OECT responds to cortisol with fast response times just under 1 second, while the NIP control device (NS-OECT) fails to respond to cortisol concentration changes; structural analogs (progesterone, cortisone, testosterone) at up to 0.5 μM do not trigger binding [s:020][s:022].
6. **Sweat acquisition:** Laser-patterned 20-μm-wide microcapillary channels on medical-grade tape deliver sweat to the sensor interface immediately and remain stable over 10 minutes, dramatically outperforming a simple hole-punch method that required 6 minutes before generating signal [s:028][s:040].
7. **On-body validation:** Applied to a volunteer's forearm after 20 minutes of intensive outdoor running, the MS-OECT showed cortisol binding while the NS-OECT control showed no signal; results correlated with standard cortisol ELISA with an RSD of 5% for two measurements [s:031][s:030].

## 5. Concrete Walkthrough / Core Equation
The imprinting efficiency (sensing factor) quantifies how much better the MIP responds to cortisol compared to the nonimprinted control (NIP). It is defined as the ratio of the slope of the MIP calibration curve to the slope of the NIP calibration curve [s:013][s:014]. For the optimal formulation D1630, this ratio is 10.1, meaning the MIP generates a signal 10.1 times larger per unit cortisol concentration than the NIP [s:014]. Below is a deterministic numpy check verifying this ratio identity with fixed calibration slopes. `[d:toy_check]`

```python
# [d:toy_check]
import numpy as np

# Fixed calibration slopes (ΔI_SD per μM cortisol) for MIP and NIP
# Derived from the sensing factor definition: SF = slope_MIP / slope_NIP
slope_nip = 0.05        # μA/μM — baseline nonselective response
slope_mip = 0.505       # μA/μM — MIP response (10.1× NIP)

# Verify the sensing factor identity
sensing_factor = slope_mip / slope_nip
assert np.isclose(sensing_factor, 10.1, atol=0.01), \
    f"Sensing factor mismatch: {sensing_factor}"

# Verify linearity: ΔI_SD at 0.5 μM cortisol for MIP
cortisol_conc = 0.5     # μM, upper end of physiological sweat range [s:004]
delta_isd_mip = slope_mip * cortisol_conc
delta_isd_nip = slope_nip * cortisol_conc
assert np.isclose(delta_isd_mip, 0.2525, atol=0.001)
assert np.isclose(delta_isd_nip, 0.025, atol=0.001)
assert np.isclose(delta_isd_mip / delta_isd_nip, 10.1, atol=0.01)
```
`[d:toy_check]`

## 6. Verification & Where It Breaks
The MS-OECT was validated through multiple tiers: ex situ measurements in artificial sweat (90 mM NaCl, 10 mM NaCl, 5 mM NH₄Cl, 0.1 mM MgCl₂), skin-like PMMA microfluidic device testing, and on-body measurements on human volunteers [s:012][s:026][s:031]. Selectivity was confirmed against structural analogs—progesterone, cortisone, and testosterone—at concentrations up to 0.5 μM, none of which triggered a binding response [s:022]. Reversibility was demonstrated by cycling cortisol concentrations both low-to-high and high-to-low on the same device with continuous, stable responses [s:020]. On-body results correlated with standard cortisol ELISA with an RSD of 5% for two measurements [s:030]. Mechanically, the device endured 1000 bending cycles at 90° with ≤5% performance loss and uniform response up to 40% stretching; at 100% stretching, both substrate and sensor interface were visibly deformed and response decreased by ≥70% [s:024]. The device operates at V_G = 0.2 V vs. Ag/AgCl, minimizing electric shock risk, though the paper advises voltage- and current-limited measurement apparatus as a safety precaution [s:031][s:042]. The primary limitation is the RSD of 35% for n = 2 on-body measurements, indicating that larger-scale human validation is needed [s:030].
