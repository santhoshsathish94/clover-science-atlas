---
schema_version: '2.1'
id: PMC-6054510
kind: solved_problem
title: Molecularly selective nanoporous membrane-based wearable organic electrochemical device for noninvasive
  cortisol sensing
year: 2018
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 0b30be310d271402e6bb798f89f17da0be9af37a62666cd1f64ea64973c6041b
one_sentence_insight: A molecularly imprinted polymer nanoporous membrane on an organic electrochemical
  transistor enables selective, stable, noninvasive cortisol detection in sweat via shape-matched binding
  cavities.
the_trick: The team copolymerized methacrylic acid and EDMA around cortisol template molecules, then washed
  away the templates to leave behind nanopores (≤10 nm) whose size, shape, and functional-group arrangement
  are complementary to cortisol. By interposing this MIP membrane between the gate electrode and the PEDOT:PSS
  channel, only cortisol molecules can thread through and modulate ion transport, while larger or structurally
  mismatched analogs are sterically excluded.
counterfactual: Without the MIP membrane acting as a selective barrier, molecules—including interfering
  analogs—diffuse directly to the transducer surface, destroying molecular selectivity. The sensor would
  respond to everything in sweat rather than cortisol alone.
enabling_conditions:
- MIP nanopores ≤10 nm with shape- and size-complementary binding cavities for cortisol
- MIP membrane interposed between gate electrode and PEDOT:PSS channel to enforce selective ion gating
- Laser-patterned 20-μm microcapillary channels enabling passive capillary-driven sweat acquisition in
  under 6 minutes
- SEBS elastomer substrate providing mechanical compliance for on-skin wear through bending and stretching
- Plasticized PVC matrix embedding MIP at 40 wt% to form a flexible, inert ionic-barrier membrane
problem_structure:
  objects: Cortisol template molecules, methacrylic acid functional monomer, EDMA cross-linker, AIBN initiator,
    PEDOT:PSS semiconductor channel, Ag/AgCl gate reference electrode, SEBS elastomer substrate, plasticized
    PVC membrane matrix, laser-patterned microcapillary sweat channels.
  unknown: Cortisol concentration in sweat (0.005–5.0 μM range) mapped to a measurable drain-current change
    (ΔI_SD) at fixed gate voltage V_G = 0.2 V versus Ag/AgCl.
  constraints: Cortisol is uncharged at physiological pH, so it cannot gate the OECT directly via ion-based
    transduction. Sweat contains structural analogs (progesterone, cortisone, testosterone) at comparable
    concentrations that must be excluded. Sweat output from glands is low-volume, requiring rapid passive
    acquisition. The device must remain flexible and mechanically stable on curved, moving skin.
  objective: Maximize the sensing factor (ratio of MIP to NIP calibration slope) while maintaining selectivity
    against interfering analogs, sub-second response time, reversible binding, and mechanical durability
    under bending and stretching on skin.
  regime: Micromolar cortisol concentrations in dilute aqueous sweat matrix at physiological pH and body
    temperature; sub-second transient to steady-state current; 100–500 bending cycles and up to 40% uniaxial
    stretching on elastomeric substrate.
  invariants: The nanopore geometry (≤10 nm) and functional-group spatial arrangement in the MIP remain
    fixed after template elution. The PEDOT:PSS channel doping level and Ag/AgCl reference potential are
    stable across measurement cycles. The MSM reduces peak transconductance by a constant factor of ~3
    regardless of cortisol concentration.
failed_attempts:
- approach: Biological antibody-based biorecognition for cortisol selectivity
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Biological antibodies offer high selectivity but are intrinsically unstable at body temperature
    and incompatible with electronic device integration, causing recognition-element degradation over
    the timescale needed for continuous monitoring.
  span: s:010
- approach: Direct deposition of molecularly imprinted polymer onto the PEDOT:PSS channel without an intervening
    selective membrane
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a selective membrane barrier, all molecules in sweat—including structural analogs—diffused
    directly to the transducer surface, making it impossible to distinguish cortisol binding from nonspecific
    adsorption and causing complete selectivity loss.
  span: s:017
- approach: Simple hole-punch sweat acquisition layers for passive fluid delivery
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Simple hole-punch acquisition layers could not deliver sufficient sample volume rapidly
    from low-output sweat glands, requiring over 6 minutes before generating significant signal, which
    is too slow for real-time continuous monitoring.
  span: s:016
operator_interface:
  requires:
  - A target analyte with a stable molecular template that can be co-polymerized around and subsequently
    eluted to leave shape- and size-complementary cavities
  - An ionic or electronic transducer downstream of the selective barrier that converts binding events
    into a measurable signal change
  - A passive or active fluid-delivery mechanism capable of delivering analyte-containing sample to the
    membrane interface at sufficient rate
  produces:
  - Selective rebinding of template-shaped analyte from a complex mixture with exclusion of structural
    analogs differing in shape or size
  - Quantitative concentration-dependent signal output with a sensing factor (selectivity ratio) exceeding
    10× over non-imprinted control
  - Mechanically compliant, substrate-integrated sensing element compatible with flexible wearable form
    factors
  conflicts_with:
  - Analytes too large for nanopore diffusion into imprinted cavities (>10 nm pore cutoff)
  - Analytes that bind non-specifically to the polymer matrix outside imprinted cavities, degrading selectivity
  - Extreme mechanical deformation (>40% strain) causing substrate and interface delamination with ≥70%
    signal loss
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A selective barrier with shape- and size-complementary cavities—created by polymerizing
    around a removable template and eluting it—is interposed between a complex input stream and a transducer,
    so that only the template-shaped target passes through to modulate the signal while structurally similar
    distractors are excluded.

    '
  before_state: 'A transducer surface is directly exposed to a complex mixture containing a target analyte
    and multiple structural analogs; any molecule reaching the surface produces a nonspecific signal,
    making selective detection impossible.

    '
  obstacle: 'The target analyte is electrically neutral (uncharged at operating conditions), so conventional
    ion-gated transduction cannot distinguish it; biological recognition elements that could provide selectivity
    are thermally and chemically unstable on the device; and direct deposition of a selective layer onto
    the transducer fails because molecules bypass the barrier and reach the sensing surface by diffusion.

    '
  transformation: '(1) Co-polymerize functional monomer and cross-linker around the target template to
    form a rigid porous polymer. (2) Elute the template to leave nanopores (≤10 nm) with shape- and size-complementary
    binding cavities. (3) Embed this imprinted polymer into an inert flexible matrix to form a selective
    membrane. (4) Interpose this membrane between the gate electrode and the transducer channel so that
    only template-shaped molecules can traverse the barrier and modulate ion transport to the channel.

    '
  invariant_exploited: 'Geometric and steric complementarity: the eluted cavity preserves the exact three-dimensional
    shape, size, and functional-group arrangement of the template molecule, creating a lock-and-key binding
    site that discriminates the target from structural analogs differing in any of these properties.

    '
  cost_paid: 'The selective membrane adds impedance between gate and channel, reducing peak transconductance
    by a factor of ~3×; this sets a fundamental tradeoff between selectivity (higher MIP loading) and
    signal gain. Pore-size characterization is limited to the mesopore/small-macropore range by BJH analysis.
    On-body calibration demonstrated only n = 2 measurements (RSD = 35%), limiting statistical confidence.

    '
  preconditions:
  - A stable molecular template exists that can be co-polymerized around without covalent attachment and
    subsequently eluted without collapsing the polymer matrix
  - The target analyte is small enough (≤10 nm) to diffuse into the imprinted nanopores
  - A transducer downstream of the membrane can convert binding-modulated ion flux into a quantifiable
    electrical signal
  - The sample matrix contains interfering species that are structurally similar to the target but differ
    in shape or size sufficiently for steric discrimination
  failure_modes:
  - Non-specific adsorption onto the polymer matrix outside imprinted cavities overwhelms selective binding,
    collapsing the sensing factor toward 1
  - Mechanical strain exceeding ~40% causes substrate and sensor-interface deformation, degrading signal
    by ≥70%
  - Analyte concentration outside the calibrated dynamic range (0.005–5.0 μM) saturates or falls below
    the detection floor
  - Template rebinding or incomplete elution blocks cavities, reducing accessible binding sites and sensitivity
sources:
- id: PMC-6054510
  title: Molecularly selective nanoporous membrane-based wearable organic electrochemical device for noninvasive
    cortisol sensing
  url: https://doi.org/10.1126/sciadv.aar2904
solves:
- P-molecularly-selective-nanoporous-membrane-based-wearable
uses:
- molecular-imprint-template-elution
- nanoporous-selective-barrier-transduction
- passive-capillary-fluid-delivery
breaks_obstacle:
- non-biological-recognition-instability
- neutral-analyte-selectivity-in-complex-matrix
- direct-deposition-selectivity-loss
depends_on: []
combines_with:
- PMC-4996079
- PMC-5342654
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 56.43
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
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
    exec_on: eng-13
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A molecularly imprinted polymer (MIP) nanoporous membrane integrated onto an organic electrochemical transistor (OECT) enables stable, selective, noninvasive cortisol detection in sweat on a flexible wearable patch [s:002][s:008].
- **The Trick:** Instead of fragile biological antibodies, the team copolymerized methacrylic acid and EDMA around cortisol templates, then eluted the template to leave nanopores (≤10 nm) with shape- and size-complementary binding cavities that selectively rebinding cortisol while excluding structural analogs [s:007][s:010][s:015].
- **Counterfactual:** Without the MIP membrane, directly depositing the polymer onto the PEDOT:PSS channel caused selectivity loss due to direct diffusion of molecules to the transducer surface [s:017].

## 1. What Was the Problem?
Wearable biosensors for continuous health monitoring face critical challenges: selectivity among interfering molecules, stability of biorecognition elements, efficient sample handling from low-volume sweat, and mechanical compliance for user comfort [s:002]. Cortisol, the primary stress hormone, ranges from 0.02 to 0.5 μM in sweat, and sustained elevated levels disrupt cardiovascular, immune, renal, skeletal, and endocrine systems [s:004]. Because cortisol is not charged at physiological pH, conventional electrochemical transduction via OECTs cannot directly detect it through ion-based gating [s:005]. Prior wearable stress sensors focused mainly on physical signals—skin perspiration, heart rate, and temperature—rather than direct biochemical detection of cortisol [s:004]. The device needed to simultaneously solve molecular selectivity, stable recognition element durability, passive sweat acquisition from low-output glands, and flexibility on the human epidermis [s:002][s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was achieving molecular selectivity for a neutral, uncharged analyte (cortisol) in a complex matrix (sweat containing progesterone, cortisone, testosterone) using a robust, non-biological recognition element [s:005][s:022]. Biological antibodies offer selectivity but are intrinsically unstable at body temperature and incompatible with electronic device integration [s:010]. Directly depositing molecularly imprinted polymers onto the PEDOT:PSS channel resulted in selectivity loss because molecules diffused directly to the transducer surface without passing through a selective barrier [s:017]. Additionally, on-body biosensors struggle with low sweat output from skin; simple hole-punch acquisition layers could not deliver sufficient sample volume rapidly, requiring over 6 minutes before generating significant signal [s:016][s:028]. The combined challenge of selective recognition, rapid passive fluid delivery, and mechanical stability on a stretchable substrate had not been solved in a single integrated platform [s:002][s:008].

## 3. What Solution Worked
The team integrated three key components into a single patch-type wearable device on a SEBS elastomer substrate [s:008]. First, a cortisol-selective MIP was synthesized by bulk polymerization of methacrylic acid (functional monomer), EDMA (cross-linker), and AIBN (initiator) with cortisol as template at a 1:6:30 molar ratio in dichloromethane under UV irradiation at 4°C for 30 hours, achieving a sensing factor of 10.1 [s:014]. Second, the MIP (40% by weight) was entrapped in a plasticized PVC matrix to form the molecularly selective membrane (MSM), which was interposed between the gate electrode and the PEDOT:PSS channel to regulate ion transport [s:017]. Third, laser-patterned microcapillary channels (20-μm-wide, 80-μm-thick medical-grade tape) provided passive capillary-driven sweat acquisition and precise delivery to the sensor interface [s:016][s:040]. The MSM reduced peak OECT transconductance by a factor of ~3 but preserved efficient sensor operation at V_G = 0.2 V versus Ag/AgCl [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **MIP synthesis:** Cortisol template (0.2 mmol), MAA (1.2 mmol), EDMA (3.6–12 mmol), and AIBN were dissolved in solvent, degassed with N₂, and polymerized under UV at 4°C for 30 hours [s:034].
2. **Template elution:** After polymerization, the polymer was ground and washed in acetic acid/methanol (8:2 v/v) to remove cortisol templates, revealing complementary nanopores (≤10 nm) and mesopores (10–100 nm) [s:015][s:034].
3. **MSM formation:** The cortisol-selective MIP (40 wt%) was incorporated into a plasticized PVC matrix to form a flexible, inert membrane that acts as an ionic barrier and molecular sieve [s:017].
4. **Device fabrication:** Ag/AgCl paste contacts were screen-printed on SEBS, PEDOT:PSS (~100 nm) was spin-coated as the semiconductor channel, and the MSM was layered on top [s:035].
5. **Sensing mechanism:** Cortisol molecules in sweat bind to complementary cavities in the MSM, modulating ion transport to the PEDOT:PSS channel and changing the drain current (ΔI_SD) at V_G = 0.2 V [s:010][s:018].
6. **Sample acquisition:** Laser-patterned 20-μm microcapillary channels in medical-grade tape passively drew sweat to the sensor interface immediately, maintaining stable readings over 10 minutes [s:016][s:028][s:040].
7. **Selectivity demonstration:** The MS-OECT responded to cortisol (0.005–5.0 μM) while progesterone, cortisone, and testosterone at up to 0.5 μM did not trigger binding events [s:022].
8. **On-body validation:** Applied to a volunteer's forearm after 20-min running exercise, the MS-OECT showed cortisol binding while the NS-OECT control showed no signal; results correlated with standard ELISA (RSD = 5%) [s:031][s:030].

## 5. Concrete Walkthrough / Core Equation
The sensing factor (imprinting efficiency) quantifies selectivity as the ratio of the calibration-curve slope of the MIP-based sensor to that of the non-imprinted control sensor [s:013][s:014]. For the optimal formulation D1630, this ratio was 10.1 [s:014]. We verify this ratio arithmetic with a toy example: if the MIP sensor yields a slope of 1.01 μA/μM and the NIP control yields 0.1 μA/μM, the sensing factor must equal 10.1. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy calibration slopes (μA per μM cortisol)
slope_mip = 1.01   # MS-OECT with molecularly imprinted polymer
slope_nip = 0.10   # NS-OECT with non-imprinted control polymer

# Sensing factor = ratio of slopes (imprinting efficiency)
sensing_factor = slope_mip / slope_nip

# Verify it matches the reported value for formulation D1630
assert np.isclose(sensing_factor, 10.1), f"Expected 10.1, got {sensing_factor}"
```

The sensing factor of 10.1 means the MIP device produces a drain-current response 10.1 times greater per unit cortisol concentration than the non-imprinted control, confirming that the nanoporous cavities—not nonspecific adsorption—drive the signal [s:014][s:020].

## 6. Verification & Where It Breaks
The MS-OECT demonstrated fast response times of just under 1 second to reach steady-state current, reversible binding in both low-to-high and high-to-low concentration regimes, and selectivity against progesterone, cortisone, and testosterone at 0.5 μM [s:020][s:022]. On-body measurements after exercise correlated with standard cortisol ELISA with an RSD of 5% for two measurements [s:030]. Under mechanical stress, the device maintained performance (≤5% degradation) through 100–500 bending cycles at 90° and up to 40% stretching [s:024]. However, at 100% stretching, both substrate and sensor interface were visibly deformed and the sensor response decreased significantly (≥70%) [s:024]. The on-body calibration showed a relative standard deviation of 35% for n = 2, indicating limited sample size for full statistical confidence [s:030]. The MSM reduces transconductance by ~3× due to higher impedance between gate and channel, which sets a fundamental tradeoff between selectivity and signal gain [s:018]. The BJH pore-size analysis applies only to the mesopore and small macropore range, limiting full characterization of larger structural features [s:007].
