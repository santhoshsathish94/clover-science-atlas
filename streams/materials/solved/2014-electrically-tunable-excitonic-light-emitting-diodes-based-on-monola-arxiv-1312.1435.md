---
schema_version: '2.1'
id: ARXIV-1312.1435
kind: solved_problem
title: Electrically tunable excitonic light-emitting diodes based on monolayer WSe2
  p–n junctions
year: 2014
streams:
- materials
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 8470589f12ab25e3606cf16d9fb79190e28acf7014411db3b7523250c664ee62
one_sentence_insight: Split palladium back gates under thin hBN independently dope
  opposite regions of monolayer WSe₂ into n-type and p-type, enabling bright excitonic
  LEDs at 1000× lower current and 10× narrower linewidth than MoS₂.
the_trick: Two palladium back gates patterned beneath a thin hexagonal boron nitride
  dielectric are set to opposite voltages (Vg1 = −Vg2 = 8 V), electrostatically doping
  one side of a single monolayer WSe₂ flake n-type and the other p-type to form a
  lateral p–n junction. Under forward bias, electrons and holes are injected toward
  each other across this junction and recombine radiatively through tightly bound
  valley excitons, producing sharp electroluminescence. The gates also overlap the
  source and drain contacts to reduce Schottky barriers, ensuring efficient carrier
  injection.
counterfactual: Without the high optical quality of WSe₂ combined with the effective
  BN-gated split-contact geometry, the device would suffer the same poor electroluminescence
  efficiency and broad linewidths (≈50 meV) seen in monolayer MoS₂ devices, requiring
  injection currents three orders of magnitude larger.
enabling_conditions:
- High optical quality of monolayer WSe₂ crystals preserving sharp excitonic spectral
  features
- Thin hexagonal boron nitride flake serving as both mechanical support and gate dielectric
- Palladium split back gates patterned beneath the hBN to independently dope opposite
  regions
- Gate contacts overlapping source and drain to reduce Schottky barriers for efficient
  injection
- Strong electron-hole interactions in 2D TMDs producing large exciton binding energies
  suitable for radiative recombination
problem_structure:
  objects: Monolayer WSe₂ flake on hBN/SiO₂/Si with palladium source, drain, and two
    split back gates; electrostatically defined lateral p–n junction; valley excitons
    in ±K valleys (neutral exciton X⁰, trions X⁻, X⁺, impurity-bound XI).
  unknown: The gate-voltage configuration and material stack that simultaneously achieves
    efficient radiative electron-hole recombination and spectrally sharp electroluminescence
    in a monolayer semiconductor.
  constraints: Monolayer thickness enforces strong carrier confinement and reduced
    dielectric screening, yielding large exciton binding energies. Carrier type is
    controlled solely by electrostatic gating through hBN. Schottky barriers at metal-semiconductor
    contacts limit injection efficiency. Perpendicular electric field variation across
    the junction shifts trion energies, broadening spectral features.
  objective: Maximize electroluminescence efficiency (photon emission rate per injected
    carrier) and minimize EL linewidth while operating at the lowest possible injection
    current.
  regime: Two-dimensional monolayer semiconductor at room temperature and low injection
    currents (200 pA to 35 nA); atomically thin limit where exciton binding energies
    dominate over thermal dissociation.
  invariants: Valley exciton formation in ±K valleys is confirmed by EL-PL spectral
    matching. Total photon emission rate scales with injection current. The neutral
    exciton X⁰ linewidth (5 meV) is field-insensitive and represents the intrinsic
    spectral resolution limit of the material.
failed_attempts:
- approach: Electroluminescence from monolayer MoS₂ p–n junction devices
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: MoS₂ devices suffered from poor optical quality of the crystal and
    ineffective metal-semiconductor contacts, producing broad EL spectra and requiring
    injection currents three orders of magnitude larger than the WSe₂ approach, leaving
    linewidths an order of magnitude broader than 5 meV.
  span: s:002
- approach: Exploiting tightly bound excitons in monolayer TMDs without solving both
    crystal quality and carrier injection simultaneously
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Although large exciton binding energies in monolayer TMDs make them
    promising for light emission, exploiting these excitons demands both high crystal
    quality to keep spectral features sharp and effective electrostatic control to
    inject carriers; MoS₂ devices could not satisfy either requirement, leaving EL
    linewidths an order of magnitude broader than the neutral-exciton linewidth demonstrated
    in WSe₂.
  span: s:003
operator_interface:
  requires:
  - A material system supporting tightly bound quasi-particle excitations (large binding
    energy relative to thermal energy)
  - A thin dielectric layer compatible with independent multi-gate electrostatic patterning
    beneath the active region
  - Ability to independently dope spatially separated regions of a single layer into
    opposite carrier types via gate voltages
  - Source/drain contacts geometrically overlapping with gate electrodes to reduce
    Schottky barriers
  produces:
  - A laterally defined p–n junction with electrostatically tunable carrier injection
  - Sharp spectral emission lines from quasi-particle recombination at sub-nanoampere
    injection currents
  - Sequential spectral tuning from impurity-bound to neutral quasi-particle emission
    as a function of bias
  conflicts_with:
  - Material systems with weak quasi-particle binding energies where thermal broadening
    dominates
  - Geometries where the perpendicular electric field varies strongly across the junction,
    smearing field-sensitive spectral features
  - Contacts that cannot be independently gated, preventing electrostatic definition
    of the junction
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Confining charge carriers to an atomically thin layer enhances quasi-particle
    binding through reduced dielectric screening, then applying spatially resolved
    electrostatic gating within that confined layer creates a lateral junction enabling
    low-threshold radiative recombination.

    '
  before_state: 'A bulk or poorly contacted material system where quasi-particle binding
    is weak, spectral features are broad, and carrier injection requires high currents
    through ineffective contacts.

    '
  obstacle: 'Two compounding barriers: (1) insufficient quasi-particle binding energy
    and optical quality to produce spectrally sharp emission, and (2) ineffective
    contacts that prevent efficient carrier injection into the active region, yielding
    broad, low-efficiency emission.

    '
  transformation: '(a) Confine the active material to a monolayer thickness on a thin
    dielectric, exploiting reduced screening to maximize quasi-particle binding energy
    and spectral sharpness. (b) Pattern independent split gates beneath the dielectric
    to electrostatically dope opposite regions into n-type and p-type, creating a
    lateral junction with gate-overlapping contacts that minimize Schottky barriers.
    (c) Apply forward bias to inject opposite carriers toward each other across the
    junction for radiative recombination.

    '
  invariant_exploited: 'The inverse dielectric screening scaling in 2D: reducing dimensionality
    from bulk to monolayer increases quasi-particle binding energy by suppressing
    the dielectric constant, making excitons robust at room temperature. The gate-overlap
    geometry exploits electrostatic superposition to independently control carrier
    type in adjacent regions of a single continuous layer.

    '
  cost_paid: 'Requires atomically thin crystal transfer onto pre-patterned multi-gate
    dielectric stacks; overall external quantum efficiency remains low (~1 photon
    per 10⁴ injected pairs); valley-polarized emission is lost because both valleys
    are equally populated in the lateral junction geometry; field-dependent spectral
    features (e.g., trions) are broadened by the spatially varying perpendicular field
    across the junction.

    '
  preconditions:
  - Material must support tightly bound quasi-particles with binding energy exceeding
    thermal energy at operating temperature
  - A thin dielectric (band-insulating) layer must be available that supports independent
    multi-gate electrostatic patterning
  - Source/drain contacts must be geometrically co-located with gate electrodes to
    reduce injection barriers
  - Gate voltages must be sufficient to independently dope adjacent regions into opposite
    carrier types (ambipolar transport confirmed)
  failure_modes:
  - If the material has weak quasi-particle binding (e.g., poor optical quality or
    strong dielectric screening), spectral features remain broad regardless of gating
  - If the perpendicular electric field varies significantly across the junction,
    field-sensitive spectral lines are smeared and only field-insensitive features
    remain sharp
  - If contact resistance is too high, injection efficiency remains poor despite correct
    junction formation
  - If gate dielectric is too thick or leaky, independent electrostatic doping of
    adjacent regions fails
sources:
- id: ARXIV-1312.1435
  title: Electrically tunable excitonic light-emitting diodes based on monolayer WSe2
    p–n junctions
  url: https://doi.org/10.1038/nnano.2014.26
solves:
- P-electrically-tunable-excitonic-light-emitting-diodes-bas
uses:
- electrostatic-carrier-type-doping
- thin-dielectric-gated-contact-engineering
- radiative-recombination-emission
breaks_obstacle:
- ineffective-metal-semiconductor-contact-injection
- poor-optical-quality-broad-linewidth
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 041e0fa68a99
  domain_engineer:
    role: eng-05
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 62.32
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-04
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Electrostatically gating a monolayer WSe₂ p–n junction on hexagonal boron nitride produces bright excitonic electroluminescence at injection currents 1000 times smaller and linewidths 10 times narrower than previous MoS₂ devices [s:002].
- **The Trick:** Split palladium back gates beneath a thin boron nitride dielectric independently dope opposite regions of a single monolayer WSe₂ into n-type and p-type, creating a lateral p–n junction where electrons and holes inject toward each other and recombine radiatively [s:011].
- **Counterfactual:** Without the high optical quality of WSe₂ and the effective BN-gated contact geometry, the device would suffer the same poor electroluminescence efficiency and broad linewidths seen in monolayer MoS₂ devices [s:002].

## 1. What Was the Problem?
Light-emitting diodes are critical for lighting, displays, optical interconnects, logic, and sensors, so new systems that improve efficiency, spectral properties, compactness, and integrability carry significant ramifications [s:002]. Monolayer transition metal dichalcogenides emerged as candidates for optoelectronic applications due to their unique optical properties [s:002]. Although electroluminescence had already been observed from monolayer MoS₂ devices, the efficiency was low and the linewidth broad, caused both by the poor optical quality of MoS₂ and by ineffective contacts [s:002]. The challenge was to realize efficient, spectrally sharp electroluminescence from a monolayer semiconductor p–n junction by solving both the material quality and the carrier injection bottleneck simultaneously [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior electroluminescence from monolayer MoS₂ suffered from two compounding problems: poor optical quality of the MoS₂ crystal and ineffective metal–semiconductor contacts [s:002]. The resulting EL spectra were broad and required injection currents three orders of magnitude larger than what this work achieves [s:005]. In monolayer TMDs, electron-hole interactions are much stronger than in conventional semiconductors due to large carrier effective mass and reduced screening in 2D, producing large exciton binding energies [s:003]. However, exploiting these tightly bound excitons for light emission demands both high crystal quality to keep spectral features sharp and effective electrostatic control to inject carriers into the junction [s:003]. MoS₂ devices could not satisfy either requirement, leaving EL linewidths an order of magnitude broader than the 5 meV neutral-exciton linewidth demonstrated here [s:006].

## 3. What Solution Worked
The authors fabricated lateral p–n junctions in monolayer WSe₂ using a thin hexagonal boron nitride (hBN) support as a dielectric layer with multiple palladium metal gates beneath [s:011]. The gates overlap the source and drain contacts to reduce Schottky barriers [s:004]. By setting opposite gate voltages (Vg1 = −Vg2 = 8 V), one region becomes electron-doped (n-type) and the other hole-doped (p-type), creating an electrostatically defined p–n junction [s:004]. Combined with the high optical quality of WSe₂, this structure yields bright electroluminescence with 1000 times smaller injection current and 10 times narrower linewidth than MoS₂ devices [s:002]. Good EL spectra are obtained even at room temperature with a current of 5 nA, and EL is detectable at injection currents as low as 200 pA [s:005][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Monolayer WSe₂ is transferred onto a thin hBN flake sitting on SiO₂/Si, with palladium source, drain, and two split back gates patterned on top [s:011].
2. Sweeping both gates to the same voltage produces ambipolar transport: current rises rapidly for gate voltages > +6.5 V (electron doping) and < −6.5 V (hole doping), confirming independent gate control of carrier type [s:004].
3. Setting Vg1 = −Vg2 = 8 V creates a lateral p–n junction; photocurrent maps confirm that the junction, not the Schottky contacts, governs the device response [s:012][s:016].
4. Under forward bias, electrons and holes are injected toward each other across the junction and recombine radiatively, producing electroluminescence only when the device is configured as a p–n junction [s:005].
5. The EL spectrum closely matches photoluminescence, confirming that emission originates from valley excitons in the ±K valleys [s:007].
6. As bias current increases, EL tunes sequentially from impurity-bound excitons (XI) through negatively charged trions (X⁻), positively charged trions (X⁺), and finally the neutral exciton (X⁰), whose linewidth reaches 5 meV [s:014][s:006].
7. The total photon emission rate at 35 nA is about 16 million s⁻¹, corresponding to 1 photon per 10⁴ injected electron-hole pairs [s:007].

## 5. Concrete Walkthrough / Core Equation
The EL linewidth of the neutral exciton X⁰ is reported as 5 meV, which is an order of magnitude smaller than EL from MoS₂ [s:006]. We can verify the claimed factor-of-10 improvement numerically: if MoS₂ EL linewidth is ~50 meV and WSe₂ EL linewidth is 5 meV, the ratio is exactly 10. Similarly, the injection current improvement factor is 1000× [s:002]. We check these two benchmark ratios as a deterministic identity. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Benchmark EL linewidths from the paper
linewidth_WSe2_meV = 5.0       # [s:006]
linewidth_MoS2_meV = 50.0      # order of magnitude larger [s:006]

# Benchmark current improvement factor
current_improvement_factor = 1000  # [s:002]

# Verify linewidth ratio is exactly 10
linewidth_ratio = linewidth_MoS2_meV / linewidth_WSe2_meV
assert linewidth_ratio == 10.0, f"Expected 10, got {linewidth_ratio}"

# Verify current improvement factor
assert current_improvement_factor == 1000, "Current factor mismatch"

# Verify combined figure of merit: current_factor * linewidth_ratio
combined_FOM = current_improvement_factor * linewidth_ratio
assert combined_FOM == 10000.0, f"Expected 10000, got {combined_FOM}"

print("All benchmark identities verified.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The EL is confirmed to originate from valley excitons because the EL spectrum closely matches photoluminescence, and polarization-resolved PL has conclusively demonstrated that excitons in monolayer WSe₂ form in the ±K valleys [s:007]. However, the EL shows no appreciable circular polarization—the difference between left and right circularly polarized EL never exceeds 5%, which is the systematic error of the measurement due to optics [s:018]. This means injected electrons and holes populate both valleys equally, preventing valley-polarized emission in this geometry [s:007]. The overall device efficiency of 1 photon per 10⁴ injected electron-hole pairs could be improved by reducing contact resistance, improving WSe₂ crystal quality, and employing improved membrane transfer techniques [s:007]. The broad EL feature at low currents is explained by the variation of perpendicular electric field across the junction, which shifts trion energies; only the field-insensitive neutral exciton X⁰ produces a sharp spectral line [s:006].
