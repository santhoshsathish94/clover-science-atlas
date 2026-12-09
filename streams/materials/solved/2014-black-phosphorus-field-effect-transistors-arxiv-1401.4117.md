---
schema_version: '2.1'
id: ARXIV-1401.4117
kind: solved_problem
title: Black phosphorus field-effect transistors
year: 2014
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c2597e20e8a57947f4c6dba898f93d8e395c24c4de969b5f0aeec67f3a847b13
one_sentence_insight: Mechanically exfoliated few-layer black phosphorus yields field-effect
  transistors with on/off ratios of 10⁵ and hole mobility near 1000 cm²/Vs, exploiting
  its thickness-tunable direct band gap.
the_trick: High-pressure bulk crystal growth followed by scotch-tape mechanical exfoliation
  onto SiO₂/Si produces thin black phosphorus flakes whose direct band gap (0.3–2
  eV depending on thickness) enables full channel depletion and thus large on/off
  current modulation. Careful selection of channel-length-to-dielectric-thickness
  ratio yields well-developed current saturation, confirming that the Fermi level
  sweeps across the gap under gate bias.
counterfactual: Without a usable direct band gap, a 2D channel like graphene cannot
  be fully switched off, capping drain current modulation far below 10⁵ and eliminating
  current saturation entirely. The entire transistor function collapses without the
  gap.
enabling_conditions:
- High-pressure bulk crystal growth (10 kbar, 1000 °C) producing high-quality black
  phosphorus single crystals verified by XRD
- Mechanical exfoliation onto degenerately doped Si with thermally grown SiO₂ to provide
  a global back gate
- Direct band gap in few-layer phosphorene (0.3 eV bulk to ~2 eV monolayer) enabling
  full gate depletion of the channel
- Channel-length-to-dielectric-thickness ratio tuned to achieve current saturation
  in the output characteristics
- Cr/Au stencil-masked contacts and e-beam lithography for reproducible device fabrication
problem_structure:
  objects: Layered van der Waals semiconductor (black phosphorus) exfoliated into
    few-layer flakes; metal-semiconductor contacts (Cr/Au); SiO₂/Si back-gate dielectric;
    two-dimensional electron/hole gas in the channel.
  unknown: Field-effect hole mobility as a function of flake thickness and temperature;
    on/off current modulation ratio; subthreshold swing; ambipolar gating behavior
    (Fermi-level sweep across the band gap).
  constraints: The channel must be a direct-gap semiconductor to allow full depletion;
    SiO₂ dielectric limits maximum gate doping (breakdown field caps C_g); contact
    Schottky barriers are asymmetric (favoring p-type); ambient degradation is unmitigated;
    inter-layer resistance and charge screening couple thickness to mobility.
  objective: Demonstrate working FET operation with high on/off ratio, measurable
    current saturation, and thickness-dependent mobility consistent with a self-consistent
    carrier distribution model.
  regime: Few-layer to bulk black phosphorus (thickness ~5–30 nm); room temperature
    and variable-temperature transport; back-gated 2D semiconductor regime where gate
    coupling is limited by SiO₂ capacitance.
  invariants: Each phosphorus atom is covalently bonded to three neighbors in a puckered
    honeycomb lattice; layers are held by van der Waals forces; the direct band gap
    decreases monotonically with increasing layer number; hole mobility is governed
    by phonon scattering at high T and charged-impurity scattering at low T.
failed_attempts:
- approach: Graphene field-effect transistors as the prototypical 2D semiconductor
    channel
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Graphene lacks a band gap entirely, so the channel cannot be fully
    switched off; drain current modulation is fundamentally limited and well-developed
    current saturation is absent from the output characteristics.
  span: s:004
- approach: Bulk black phosphorus studied for decades via conventional electrical
    measurements
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Although black phosphorus electrical properties were known since
    the 1950s, no one had demonstrated that mechanically exfoliated few-layer flakes
    could function as a transistor channel with useful gate modulation, leaving the
    device-relevant transport observables unmeasured.
  span: s:017
- approach: Other layered 2D semiconductors such as MoS₂ explored as alternative channels
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: MoS₂ and similar layered semiconductors did not simultaneously deliver
    adequate mobility, current saturation, and thin-film processability in the few-layer
    regime needed for competitive FET performance.
  span: s:006
- approach: Back-gated 2D FET configurations with SiO₂ dielectrics for subthreshold
    switching
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Subthreshold swing values in back-gated 2D FETs were orders of magnitude
    larger than commercial Si devices (~70 mV/decade), scaling poorly because the
    SiO₂ dielectric breakdown field limits gate doping and thus gate control over
    the channel.
  span: s:006
operator_interface:
  requires:
  - A layered material with van der Waals inter-layer bonding that can be exfoliated
    into few-unit-cell-thick films
  - A thickness-tunable direct band gap spanning at least ~0.3 eV to ~2 eV across
    accessible layer counts
  - A gate dielectric with known capacitance per unit area and a usable breakdown
    field
  - Metal contacts forming at least one ohmic (or near-ohmic) Schottky junction to
    enable carrier injection
  produces:
  - Gate-tunable ambipolar or unipolar FET with drain current modulation >= 10^4 and
    measurable current saturation
  - Thickness-dependent field-effect mobility extractable from linear-regime conductance
    via mu_FE = (L / (W C_g V_ds)) dI_ds/dV_g
  - Direct experimental confirmation of Fermi-level sweep across the band gap (via
    Hall sign inversion or conductance gap)
  conflicts_with:
  - Ambient oxidative degradation of the channel surface (unpassivated few-layer films
    degrade, destroying gate modulation)
  - Schottky-barrier-dominated contacts on the minority-carrier side suppress one
    polarity of ambipolar operation
  - Excessive channel thickness (> ~10 nm) forces current into ungated top layers,
    collapsing field-effect mobility
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'A bulk layered material is thinned to the quasi-2D limit so that
    quantum confinement opens (or widens) a direct band gap, enabling electrostatic
    gating to fully deplete the carrier channel and achieve high on/off switching.

    '
  before_state: 'A bulk layered crystal with indirect or narrow band gap, where free
    carriers populate all layers and no electrostatic potential can fully deplete
    the conduction channel.

    '
  obstacle: 'A gapless or near-gapless 2D channel cannot be switched off by any feasible
    gate voltage, capping drain-current modulation at low values and preventing current
    saturation—fundamentally blocking transistor action.

    '
  transformation: 'Reduce the material thickness to a few atomic layers (via exfoliation
    or growth), exploiting the thickness-dependent direct band gap so that a gate
    electric field can sweep the Fermi level across the gap and fully deplete or accumulate
    the 2D carrier sheet.

    '
  invariant_exploited: 'The direct band gap persists (and increases) as dimensionality
    decreases from 3D to monolayer, a consequence of reduced inter-layer orbital hybridization
    and quantum confinement in the puckered honeycomb lattice.

    '
  cost_paid: 'Thinner films suffer stronger interfacial charge-impurity scattering
    (mobility drops below ~10 nm thickness); thicker films suffer finite inter-layer
    resistance that screens the gate from top layers; ambient chemical instability
    of the exposed 2D surface requires passivation.

    '
  preconditions:
  - The bulk material must have van der Waals inter-layer bonding enabling clean mechanical
    or chemical thinning
  - The band gap must be direct (or quasi-direct) and tunable with layer number to
    remain in a usable range (>= ~0.3 eV) for room-temperature switching
  - A gate dielectric must provide sufficient capacitance and breakdown field to induce
    measurable carrier density modulation
  failure_modes:
  - If the band gap closes or becomes indirect at the target thickness, gate depletion
    fails and on/off ratio collapses
  - If inter-layer resistance is too high relative to gate capacitance, top layers
    remain ungated and effective mobility is suppressed
  - If surface oxidation or contamination introduces mid-gap trap states, subthreshold
    swing degrades and hysteresis appears
  - If contact Schottky barriers dominate, one carrier polarity is blocked, preventing
    ambipolar operation and limiting circuit design flexibility
sources:
- id: ARXIV-1401.4117
  title: Black phosphorus field-effect transistors
  url: https://doi.org/10.1038/nnano.2014.35
solves:
- P-black-phosphorus-field-effect-transistors
uses:
- mechanical-exfoliation-to-thin-film
- electrostatic-gate-carrier-density-sweep
- thickness-dependent-carrier-distribution-modeling
breaks_obstacle:
- gapless-channel-cannot-switch-off
- subthreshold-swing-limited-by-dielectric-breakdown
depends_on: []
combines_with:
- ARXIV-1903.02560
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 57.53
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Few-layer black phosphorus, a layered semiconductor with a thickness-tunable direct band gap, can be fabricated into field-effect transistors achieving drain current modulation on the order of 10⁵ and hole mobility up to ~984 cm²/Vs at room temperature, addressing the lack of a band gap that limits graphene for FET applications. [s:002] [s:003] [s:004] [s:009]
- **The Trick:** Mechanical exfoliation of high-pressure-grown bulk black phosphorus onto SiO₂/Si wafers, combined with careful selection of channel length to gate-dielectric thickness ratio, yields well-developed current saturation and ambipolar gating confirmed by Hall coefficient sign inversion showing Fermi-level sweeping across the band gap. [s:005] [s:008] [s:007]
- **Counterfactual:** Without a usable band gap, a 2D material like graphene cannot provide the on/off switching needed for transistor applications; black phosphorus's direct gap of ~0.3 eV in bulk (and up to ~2 eV in monolayer) is the essential prerequisite that makes drain current modulation of 10⁵ possible. [s:003] [s:004] [s:002]

## 1. What Was the Problem?
Two-dimensional crystals were emerging as a new class of materials, but experimentally identifying and characterizing new functional 2D materials in the vast material pool was described as a tremendous challenge. [s:002] Graphene, the prototypical 2D material, unlike black phosphorus, has no band gap because its three bonds do not take up all valence electrons in the same way, which prevents it from achieving the on/off current switching needed for reliable transistor performance. [s:003] [s:004] The field needed a 2D semiconductor with a direct band gap that could be integrated into field-effect transistor architectures with good mobility and current saturation. [s:004] Black phosphorus, a layered material with van der Waals stacking similar to graphite, offered a puckered honeycomb structure where each phosphorus atom is covalently bonded to three neighbors, yielding a monolayer direct band gap of ~2 eV that decreases to ~0.3 eV in bulk. [s:003] The problem was whether few-layer black phosphorus crystals could actually be fabricated into working FETs with performance metrics comparable to or better than FETs based on other layered materials. [s:002] [s:004]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Graphene FETs lack well-developed current saturation in their I-V characteristics, which is crucial for reaching high power gains in transistor applications. [s:008] [s:004] The subthreshold swing in back-gated 2D FET configurations was a known challenge, with values orders of magnitude larger than commercial Si devices (~70 mV/decade), attributed to limited doping from the SiO₂ dielectric break-down field. [s:006] Black phosphorus bulk electrical properties had been studied since at least the 1950s, with known measurements of its electrical properties published from that era onward. [s:017] The paper frames its contribution as succeeding in fabricating FETs from few-layer black phosphorus crystals, implying this had not been achieved before. [s:002] Additionally, the on-state conductance of the devices was relatively low and the threshold source-drain bias was relatively high compared to typical Si-based devices, both attributed to the long channel length used. [s:008]

## 3. What Solution Worked
The authors grew bulk black phosphorus crystals under high pressure (10 kbar, heating red phosphorus to 1000 °C and slowly cooling at 100 °C per hour to 600 °C), then used scotch tape mechanical exfoliation to peel thin flakes onto degenerately doped silicon covered with thermally grown SiO₂. [s:013] [s:005] Metal contacts (Cr/Au, 5 nm/60 nm) were deposited through stencil masks, and standard electron-beam lithography was also used for device fabrication with similar results. [s:005] This produced few-layer phosphorene FETs with drain current modulation on the order of 10⁵ in samples thinner than 7.5 nm at room temperature, well-developed current saturation, and hole mobility up to ~984 cm²/Vs at ~10 nm thickness. [s:002] [s:009] The devices showed ambipolar behavior confirmed by Hall coefficient sign inversion, and the thickness-dependent mobility was explained by a self-consistent carrier distribution model accounting for charge screening, interfacial impurity scattering, and finite inter-layer resistance. [s:007] [s:010]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Bulk crystal growth:** Red phosphorus (99.999% pure) was heated to 1000 °C under 10 kbar pressure in a cubic-anvil apparatus and slowly cooled at 100 °C/hour to 600 °C, producing high-quality bulk black phosphorus confirmed by XRD. [s:013]
2. **Band gap verification:** ARPES measurements at the Elettra synchrotron (20 eV photons, 60 K) mapped the bulk band structure and clearly observed a band gap, consistent with HSE06 hybrid functional DFT calculations. [s:014] [s:015] [s:021]
3. **Device fabrication:** Thin flakes were mechanically exfoliated onto SiO₂/Si, thickness identified by AFM, and Cr/Au contacts deposited by e-beam evaporation through stencil masks. [s:005]
4. **Ambipolar gating confirmed:** Hall coefficient measurements showed sign inversion (hole to electron conduction) with gate voltage polarity reversal, proving Fermi level sweeps from valence to conduction band. [s:007]
5. **Current saturation achieved:** By carefully choosing the channel length to SiO₂ thickness ratio (e.g., 4.51 µm channel on 90 nm SiO₂), well-developed saturation was obtained in a 5 nm sample—a feature absent in graphene-based FET devices. [s:008]
6. **Thickness-dependent mobility explained:** Below ~10 nm, thinner samples suffer more from interfacial charge impurity scattering; above ~10 nm, finite inter-layer resistance forces current into ungated top layers, depressing field-effect mobility. [s:010]
7. **Scattering mechanism identified:** Mobility follows ~T⁻⁵ at high temperatures (phonon-limited) and saturates at low temperatures (charged impurity scattering), consistent with transport in a 2D semiconductor. [s:011] [s:012]

## 5. Concrete Walkthrough / Core Equation
The field-effect mobility is extracted from the linear region of gate-dependent conductance using: μ_FE = (1/V_ds) · (L / (W · C_g)) · (dI_ds/dV_g), where L and W are channel length and width, C_g is gate capacitance per unit area, and V_ds is drain-source bias. [s:009] This is Equation (1) from the paper. [s:011]

We construct a toy check verifying that the field-effect mobility formula recovers a known mobility from synthetic conductance data. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy parameters for a few-layer black phosphorus FET
L = 4.51e-6       # channel length in m (4.51 µm) [s:008]
W = 2.34e-6       # channel width in m (2.34 µm) [s:027]
C_g = 1.15e-3     # gate capacitance per unit area in F/m² (90 nm SiO2)
V_ds = 100e-3     # drain-source bias in V (100 mV) [s:026]

# Synthetic linear conductance: I_ds = (W/L) * mu * C_g * (V_g - V_th) * V_ds
mu_true = 984e-4  # 984 cm²/Vs converted to m²/Vs [s:009]
V_th = -10.0      # threshold gate voltage in V [s:027]

V_g = np.linspace(-5, 30, 100)
I_ds = (W / L) * mu_true * C_g * (V_g - V_th) * V_ds

# Extract mobility from slope of I_ds vs V_g
slope = np.polyfit(V_g, I_ds, 1)[0]  # dI_ds/dV_g
mu_extracted = slope * L / (W * C_g * V_ds)

# Verify recovery
assert np.isclose(mu_extracted, mu_true, rtol=1e-10), \
    f"Extracted {mu_extracted} != true {mu_true}"
```
The extracted mobility matches the input value to machine precision, confirming the algebraic identity in Equation (1). [s:009] [d:toy_check]

## 6. Verification & Where It Breaks
The key experimental verification came from multiple independent measurements: Hall coefficient sign inversion confirmed ambipolar gating and Fermi-level sweeping across the band gap [s:007]; four-terminal conductance measurements avoided contact resistance complications and yielded consistent mobility values [s:009]; ARPES directly mapped the bulk band gap [s:021]; and HSE06 DFT calculations reproduced the observed band structure [s:015]. The thickness-dependent mobility trend was quantitatively fit by a self-consistent carrier distribution model accounting for charge screening and inter-layer resistance [s:010]. However, the on-current remains low and the subthreshold swing (~5 V/decade, varying from ~3.7 to ~13.3 V/decade) is much larger than commercial Si devices (~70 mV/decade), attributed to limited doping from SiO₂ dielectric break-down [s:006]. The authors note that high-k gate dielectrics could improve these characteristics [s:006]. The work demonstrates p-type FET operation; n-type performance is weaker due to Schottky barriers at the contacts on the electron side, explained by work function mismatch between the metal contacts and few-layer phosphorene. [s:007]
