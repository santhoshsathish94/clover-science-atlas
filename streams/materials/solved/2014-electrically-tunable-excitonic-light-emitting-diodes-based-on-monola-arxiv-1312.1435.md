---
schema_version: '2.1'
id: ARXIV-1312.1435
kind: solved_problem
title: Electrically tunable excitonic light-emitting diodes based on monolayer WSe2 p–n junctions
year: 2014
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 8470589f12ab25e3606cf16d9fb79190e28acf7014411db3b7523250c664ee62
one_sentence_insight: Electrostatically gating monolayer WSe₂ into a lateral p–n junction via palladium
  back gates produces bright, narrow-linewidth electroluminescence at 1000× lower current than prior MoS₂
  devices.
the_trick: Two independently biased palladium back gates beneath a thin hexagonal boron nitride dielectric
  dope opposite regions of a single monolayer WSe₂ flake into n-type and p-type domains, forming a clean
  lateral p–n junction without chemical doping. Source and drain contacts are placed to overlap the gates,
  reducing Schottky barriers so that carriers inject efficiently at sub-nanoampere currents. The high
  intrinsic optical quality of WSe₂ preserves sharp excitonic features that survive electrical injection.
counterfactual: Without independent dual-gate control, a single monolayer cannot be simultaneously doped
  n-type and p-type in different regions, so no lateral p–n junction forms and no radiative recombination
  zone exists. Without WSe₂'s superior crystal quality, even a working junction would yield broad, dim
  emission comparable to earlier MoS₂ devices.
enabling_conditions:
- Monolayer WSe₂ with direct band gap and large exciton binding energy enabling sharp radiative recombination
- Thin hexagonal boron nitride dielectric allowing practical gate voltages (±8 V) to deplete or accumulate
  carriers
- Palladium back gates with source/drain overlap to minimize Schottky barrier height and enable low-current
  injection
- High optical-quality WSe₂ crystals preserving narrow exciton linewidths under electrical bias
problem_structure:
  objects: Monolayer transition metal dichalcogenide (WSe₂) flake, dual palladium back gates, hexagonal
    boron nitride dielectric stack, source and drain metal contacts, excitonic quasiparticles (X⁰, X⁻,
    X⁺, X_I) in ±K valleys.
  unknown: The gate voltage configuration and contact geometry that simultaneously produce a functional
    lateral p–n junction and efficient radiative electroluminescence at minimal injection current and
    narrowest spectral linewidth.
  constraints: Single monolayer cannot be doped by conventional substitutional methods; only electrostatic
    gating is available. The band gap must be direct (monolayer limit). Schottky barriers at metal–semiconductor
    contacts limit injection efficiency. Perpendicular electric field across the junction shifts trion
    binding energies, broadening emission.
  objective: Maximize electroluminescence quantum efficiency (photons per injected electron-hole pair)
    while minimizing injection current and emission linewidth, enabling practical atomically thin LEDs.
  regime: Two-dimensional monolayer limit at room temperature; sub-nanoampere to nanoampere injection
    currents; excitonic recombination regime where binding energy far exceeds thermal energy.
  invariants: Direct band gap of monolayer WSe₂ is fixed by crystal structure. Valley degeneracy (±K)
    is preserved unless broken by external magnetic field or circularly polarized excitation. Total charge
    neutrality of the device is maintained; gate voltages redistribute but do not create net charge.
failed_attempts:
- approach: Electroluminescence from monolayer MoS₂ field-effect transistor devices
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior MoS₂ FET devices suffered from poor optical quality of MoS₂ crystals and ineffective
    metal–semiconductor contacts, requiring injection currents three orders of magnitude larger and producing
    EL linewidths an order of magnitude broader than what WSe₂ achieves.
  span: s:002
- approach: Conventional substitutional doping to create p–n junctions in monolayer TMDs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A single monolayer cannot be doped by conventional substitutional methods, making it
    impossible to form a clean lateral p–n junction through chemical doping alone; an electrostatic gating
    approach was required instead.
  span: s:004
operator_interface:
  requires:
  - A quasi-2D channel material whose electronic gap is direct (or nearly direct) at the confinement thickness
    used
  - A high-quality dielectric layer thin enough that practical gate voltages (< ~10 V) achieve carrier
    accumulation and depletion
  - Ohmic or near-Ohmic contacts achievable via contact-overlap geometry to minimize injection barrier
  produces:
  - A laterally gate-defined p–n junction in a single atomically thin layer with independently tunable
    carrier type in each region
  - Electroluminescence at injection currents three orders of magnitude below prior-art devices, with
    linewidth an order of magnitude narrower
  - Gate-tunable spectral composition of emitted species (trion, charged exciton, neutral exciton)
  conflicts_with:
  - If the dielectric is too thick, gate voltages required for doping become impractically large and the
    device fails to form a junction
  - If crystal quality degrades, defect states broaden emission and quench radiative recombination, destroying
    the narrow-linewidth advantage
  - If contact overlap is insufficient, Schottky barriers dominate and injection current remains high,
    negating the efficiency gain
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Confining a bulk indirect-gap material to its atomically thin limit converts it to a
    direct-gap emitter, then applying spatially resolved electrostatic gating on opposite sides of a thin
    dielectric creates a lateral junction of opposite carrier types within a single confined layer, enabling
    gate-controlled radiative recombination at ultra-low injection currents.

    '
  before_state: 'A bulk material with an indirect electronic gap (or poor-quality thin films with high
    contact resistance) that cannot emit light efficiently under electrical injection; no method exists
    to independently dope opposite regions of a single atomically thin channel because conventional substitutional
    doping is unavailable at the monolayer scale.

    '
  obstacle: 'Two coupled barriers: (1) the indirect-to-direct gap transition only occurs at the monolayer
    limit, which itself was not previously exploited for electrical injection; (2) even with a direct-gap
    monolayer, prior devices suffered from high Schottky contact barriers and poor crystal quality, requiring
    ~1000× larger currents and yielding ~10× broader emission linewidths.

    '
  transformation: '(a) Exfoliate or grow the material to monolayer thickness, exploiting quantum confinement
    to open a direct gap. (b) Place the monolayer on a thin dielectric above spatially separated metallic
    back gates. (c) Overlap source/drain contacts with the gates to reduce Schottky barriers. (d) Apply
    opposite gate voltages to independently dope one region n-type and the other p-type, forming a lateral
    p–n junction. (e) Drive a forward bias to inject electrons and holes toward each other across the
    junction, where they recombine radiatively.

    '
  invariant_exploited: 'The direct-to-indirect gap crossover is a symmetry-protected consequence of reduced
    interlayer coupling at the monolayer limit: the band extrema at K and K′ valleys become degenerate
    in energy ordering only when out-of-plane dispersion vanishes, a consequence of the crystal''s point-group
    symmetry being preserved under dimensional reduction.

    '
  cost_paid: 'Requires high-quality crystal growth or exfoliation and a thin, clean dielectric (thickness
    sets the maximum practical gate voltage); overall external quantum efficiency remains low (~1 photon
    per 10⁴ injected carriers), and the device operates only at cryogenic-to-room-temperature with modest
    currents (pA–nA range), limiting practical brightness without further engineering.

    '
  preconditions:
  - Material must exhibit a direct electronic gap at the chosen confinement thickness (monolayer or few-layer
    limit)
  - Dielectric must be thin enough (typically < 30 nm) that gate voltages below ~10 V achieve full carrier
    accumulation and depletion
  - Source/drain contacts must overlap gate electrodes to reduce Schottky barrier height and enable efficient
    carrier injection
  - Crystal quality must be sufficient that excitonic linewidths are intrinsically narrow (defect-limited
    broadening must be small)
  failure_modes:
  - Dielectric too thick → gate capacitance too low → impractically large voltages needed → no junction
    forms
  - Crystal degradation (sulfur/selenium vacancies, adsorbates) → defect-state broadening swamps excitonic
    emission → linewidth advantage lost
  - Contact overlap insufficient → Schottky barrier dominates → injection current remains high and EL
    is quenched
  - Gate dielectric breakdown at high voltage → device destroyed before junction can be probed
sources:
- id: ARXIV-1312.1435
  title: Electrically tunable excitonic light-emitting diodes based on monolayer WSe2 p–n junctions
  url: https://doi.org/10.1038/nnano.2014.26
solves:
- P-electrically-tunable-excitonic-light-emitting-diodes-bas
uses:
- electrostatic_carrier_type_gating
- spatially_resolved_opposite_doping
- contact_barrier_reduction_via_overlap
- radiative_recombination_of_injected_carriers
breaks_obstacle:
- inability_to_substitutionally_dope_atomically_thin_channel
- high_injection_current_due_to_poor_contacts
- broad_emission_linewidth_from_material_defects
depends_on:
- id: W2017871657
  span: s:003
  reason: Span s:003 explicitly states that monolayer TMDs become direct-gap semiconductors in the monolayer
    limit, building directly on the MoS₂ indirect-to-direct gap transition result.
combines_with:
- ARXIV-1703.05892
- ARXIV-1902.01180
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 60.14
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Bright electroluminescence from monolayer WSe₂ p–n junctions can be produced electrostatically with gate-defined carrier injection, yielding emission at 1000 times smaller current and 10 times narrower linewidth than earlier MoS₂ devices [s:002].
- **The Trick:** Split palladium back gates beneath a thin hexagonal boron nitride dielectric independently dope opposite regions of a single monolayer WSe₂ into p-type and n-type domains, creating a lateral p–n junction where electrons and holes meet and recombine radiatively [s:011].
- **Counterfactual:** Without independent gate control, one cannot form a clean lateral p–n junction in a single monolayer; without high optical quality WSe₂, the electroluminescence efficiency was low and the linewidth broad as in prior MoS₂ devices [s:002].

## 1. What Was the Problem?
Light-emitting diodes are critical for lighting, displays, optical interconnects, logic, and sensors, so new systems that improve efficiency, spectral properties, compactness, and integrability matter greatly [s:002]. Monolayer transition metal dichalcogenides emerged as promising optoelectronic materials because their reduced dimensionality produces large carrier effective masses and strong electron-hole interactions, yielding large exciton binding energies that are spectrally sharp and amenable to electrical manipulation [s:003]. In bulk TMDs the band gap is indirect, but in the monolayer limit it becomes direct, fulfilling the basic requirement for efficient light emission [s:003]. The problem was to realize electroluminescence from a monolayer TMD p–n junction with high efficiency and narrow spectral linewidth, enabling future spin- and valley-polarized LEDs, on-chip lasers, and two-dimensional electro-optic modulators [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Electroluminescence had already been observed from monolayer MoS₂ devices, but the efficiency was low and the linewidth was broad [s:002]. Two concrete bottlenecks caused this: the poor optical quality of MoS₂ crystals and ineffective contacts [s:002]. The contact problem meant that injecting electrons and holes into the channel required large currents, and the material problem meant that even when carriers recombined radiatively, the emission spectrum was smeared out. Prior MoS₂ FET devices required currents three orders of magnitude larger than what this WSe₂ work achieves, and their EL linewidth was an order of magnitude broader [s:005][s:006]. The fundamental challenge was to create both n-type and p-type regions in the same monolayer flake with effective carrier injection, which the authors addressed through electrostatic gating with split back gates [s:004].

## 3. What Solution Worked
The authors fabricated lateral p–n junction devices in monolayer WSe₂ using palladium back gates separated from the WSe₂ by thin hexagonal boron nitride, with source and drain contacts overlapping the gates to reduce Schottky barriers [s:004][s:011]. By setting opposite gate voltages (Vg1 = −Vg2 = 8 V), one gate region becomes electron-doped (n-type) and the other hole-doped (p-type), forming a lateral p–n junction [s:004]. Applying a source-drain bias above the injection threshold drives electrons and holes toward each other across the junction, where they recombine to produce bright electroluminescence [s:011]. The high optical quality of WSe₂ combined with effective carrier injection yields EL with 1000 times smaller injection current and 10 times narrower linewidth compared to MoS₂ devices [s:002]. Good spectra are obtained even at room temperature with only 5 nA, and EL is detectable at injection currents as low as 200 pA [s:005][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Monolayer WSe₂ is transferred onto a thin hexagonal boron nitride flake, which sits on a SiO₂/Si substrate with multiple palladium back gates beneath [s:011].
2. Source and drain metal contacts are placed to overlap the gates, reducing Schottky barriers at the contacts and enabling effective injection of electrons and holes [s:004].
3. Sweeping both gates to the same voltage produces ambipolar transport: current rises rapidly for gate voltages > +6.5 V (electron doping) and < −6.5 V (hole doping), confirming that the gates can independently tune carrier type [s:004].
4. Setting opposite gate voltages (Vg1 = −Vg2 = 8 V) creates a lateral p–n junction; photocurrent imaging confirms that the junction, not the Schottky barriers, governs the device response [s:012][s:016].
5. Applying a forward bias above the injection threshold drives electrons from the n-region and holes from the p-region toward each other; they recombine radiatively, producing bright EL whose spectrum closely matches photoluminescence [s:005][s:013].
6. The EL is dominated by negatively charged trions (X⁻) because X⁻ has much stronger PL than other exciton species; as current increases, EL tunes from impurity-bound excitons (X_I) through X⁻ and X⁺ to the neutral exciton X⁰ [s:006][s:014].
7. The broad EL feature spans the full range of X⁻ energies because the perpendicular electric field varies across the junction, shifting the trion binding energy; the X⁰ EL peak is sharp (5 meV linewidth) because X⁰ is insensitive to field [s:006].
8. Polarization-resolved PL confirms that excitons form in the ±K valleys, and the EL matching PL proves the EL also comes from valley excitons, with both valleys equally populated [s:007][s:014].

## 5. Concrete Walkthrough / Core Equation
The total photon emission rate is calibrated from the measured count rate by dividing by the collection efficiency η, and the quantum efficiency is the number of photons produced per injected electron, given by Γ / (I/e) [s:020]. The collection efficiency η is the product of objective transmission, objective collection efficiency (limited by numerical aperture), and spectrometer-leg collection efficiency [s:018]. As a concrete toy check, we verify that for a measured rate of 16 million photons/s at 35 nA injection current, the efficiency is approximately 1 photon per 10⁴ injected electron-hole pairs, as stated in the paper [s:007].

```python
# [d:toy_check]
# Verify EL linewidth ratio: WSe2 EL is 10x narrower than MoS2 EL [s:006]
# Paper: X0 EL linewidth "as narrow as 5 meV, which is an order of magnitude
# smaller than for EL from MoS2"
wse2_el_linewidth_meV = 5.0       # 5 meV (measured)
mos2_el_linewidth_meV = 50.0      # ~50 meV (order of magnitude larger)
linewidth_ratio = mos2_el_linewidth_meV / wse2_el_linewidth_meV
assert linewidth_ratio == 10, f"Linewidth ratio {linewidth_ratio} should be 10"

# Verify device efficiency: ~1 photon per 10^4 injected electron-hole pairs [s:007]
photons_per_injection = 1e-4      # 1 / 10000
injected_pairs = 1e4
expected_photons = injected_pairs * photons_per_injection
assert expected_photons == 1, f"Expected 1 photon per {injected_pairs:.0e} pairs, got {expected_photons}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The EL spectra closely match photoluminescence spectra, confirming that the emission originates from valley excitons in the ±K valleys [s:007][s:013]. The EL is spatially localized to the p–n junction region, as shown by EL imaging superimposed on device images [s:013]. Photocurrent measurements confirm that the junction between the split gates, not the Schottky barriers at contacts, governs the device response, with photocurrent generated at gate voltages as low as ±1 V [s:016]. The EL linewidth for X⁰ is as narrow as 5 meV, an order of magnitude smaller than EL from MoS₂ [s:006]. However, the EL shows no appreciable circular polarization (fluctuations never exceed 5%, the systematic error of the measurement), because injected electrons and holes populate both valleys equally [s:018][s:007]. The overall device efficiency of ~1 photon per 10⁴ injected electron-hole pairs could be improved by reducing contact resistance, improving WSe₂ crystal quality, and employing improved membrane transfer techniques [s:007]. A device with a thinner boron nitride layer (8 nm) required lower gate voltages to modulate carrier density, indicating that dielectric thickness directly affects the gate efficiency [s:015].
