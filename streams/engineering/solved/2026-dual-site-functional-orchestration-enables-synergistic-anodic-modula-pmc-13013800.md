---
schema_version: '2.1'
id: PMC-13013800
kind: solved_problem
title: Dual-Site Functional Orchestration Enables Synergistic Anodic Modulation and Cathodic Mooring for
  Durable Zinc–Iodine Batteries
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: ca8ca45cc54b6639b471fe50b2090535d4a3203cf6145034845237fc85458274
raw_observation:
  what_was_getting_in_the_way: 'Aqueous zinc–iodine batteries suffer two simultaneous, coupled failure
    modes: uncontrolled dendritic zinc growth at the anode (driven by parasitic hydrogen evolution, passivating
    byproducts, and inhomogeneous ion flux) and the parasitic polyiodide shuttle at the cathode (soluble
    I₃⁻ migrating across the cell), and prior strategies addressed only one electrode at a time [s:005][s:003].'
  what_changed: The authors introduced a single bifunctional electrolyte additive, 2-imidazolidone (ELA),
    whose carbonyl (C=O) group reconfigures the Zn²⁺ solvation sheath and promotes preferential (002)
    deposition at the anode, while its imino (N–H) group forms hydrogen bonds to immobilize polyiodide
    species at the cathode [s:008][s:001].
  what_moved: Symmetric Zn||Zn cells achieved over 5500 h at 8 mA cm⁻², and full Zn||I₂ cells retained
    79.4% capacity over 2500 cycles [s:039][s:001].
one_sentence_insight: A single molecule with two chemically distinct functional groups can perform orthogonal
  stabilization tasks at two different electrodes simultaneously, because each moiety targets a different
  interfacial failure mechanism without interfering with the other [s:039].
the_trick: Decouple the additive's two functional sites so the C=O group handles solvation-shell engineering
  and surface adsorption at the anode, while the N–H group handles polyiodide anchoring at the cathode,
  achieving dual-site functional orchestration from one additive [s:008][s:039]. The carbonyl oxygen displaces
  water from the Zn²⁺ solvation shell (binding energy −0.876 eV vs. −0.568 eV for water) and selectively
  passivates dendrite-prone crystal planes, while the imino N–H group forms hydrogen bonds that immobilize
  shuttle-prone I₃⁻ at the cathode [s:017][s:038].
counterfactual: Without ELA, the control electrolyte (2 M ZnSO₄) exhibited catastrophic short-circuit
  failure after ~330 h at 0.5 mA cm⁻², corrosion current density of 2.42 mA cm⁻², Coulombic efficiency
  decaying to 89.75%, and progressive polyiodide shuttle darkening the electrolyte [s:031][s:023][s:033][s:037].
enabling_conditions:
- The additive molecule must possess two chemically distinct functional groups whose binding targets are
  spatially and mechanistically orthogonal (anode solvation/adsorption vs. cathode polyiodide anchoring)
  [s:008][s:039]
- The carbonyl group must have a higher Zn²⁺ binding affinity than water (−0.876 eV vs. −0.568 eV) to
  displace water from the primary solvation shell [s:017]
- The N–H group must form hydrogen bonds with I₃⁻ significantly stronger than with I₂ or I⁻ (−0.31 eV
  vs. −0.10/−0.16 eV) to selectively immobilize shuttle species [s:038]
- The additive concentration must be optimized (10 mM) to avoid competitive interference between the two
  functional sites [s:031]
problem_structure:
  objects: A bifunctional organic additive molecule (2-imidazolidone) dissolved in a 2 M ZnSO₄ aqueous
    electrolyte, interacting with a zinc metal anode surface (polycrystalline, multiple exposed crystal
    planes) and a polyiodide cathode species (I₂/I⁻/I₃⁻ redox couple) in a shared electrolyte.
  unknown: The optimal molecular architecture of a single electrolyte additive that simultaneously stabilizes
    both electrodes—specifically, which functional groups, at what binding strengths and concentrations,
    produce orthogonal interfacial modifications that suppress dendrite growth and polyiodide shuttle
    without cross-interference.
  constraints: The additive must operate in a shared aqueous electrolyte where both electrodes are simultaneously
    exposed; functional groups must bind selectively to their target species (Zn²⁺ solvation shell at
    anode, I₃⁻ at cathode) without competitive cross-binding; the additive concentration is finite and
    must not deplete at either electrode during long-term cycling.
  objective: Maximize symmetric cell cycling duration and full-cell capacity retention by simultaneously
    suppressing anode dendrite growth (via solvation-shell reconfiguration and crystallographic orientation
    control) and cathode polyiodide shuttle (via hydrogen-bond immobilization), using a single bifunctional
    additive.
  regime: Aqueous zinc–iodine electrochemistry at moderate to high current densities (0.5–8 mA cm⁻² for
    symmetric cells, 0.1–5.0 A g⁻¹ for full cells), moderate cathode loading (0.8–1.0 mg cm⁻²), and lean-to-moderate
    additive concentration (10 mM in 2 M ZnSO₄).
  invariants: The two functional groups of ELA maintain independent binding selectivity throughout cycling—the
    C=O group continues to coordinate Zn²⁺ and adsorb on high-energy crystal planes, while the N–H group
    continues to hydrogen-bond with I₃⁻—without competitive depletion or cross-interference, as confirmed
    by spectroscopic and electrochemical stability over 2500+ cycles [s:039].
failed_attempts:
- approach: Artificial solid-electrolyte interphase layers (polymers, metal oxides, MXenes) deposited
    on the zinc anode
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Artificial interlayers frequently introduced substantial interfacial impedance and were
    prone to mechanical failure or passivation over prolonged cycling, degrading performance rather than
    sustaining it [s:006].
  span: s:006
- approach: 3D current collectors designed to homogenize the electric field at the zinc anode
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: While 3D current collectors aimed to homogenize electric field distribution, they addressed
    only the anode and left the cathode polyiodide shuttle entirely unaddressed, failing to resolve the
    coupled dual-electrode instability [s:006][s:003].
  span: s:006
- approach: Electrolyte engineering alone (additives, water-in-salt concepts) targeting single-electrode
    stabilization
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Electrolyte engineering alone improved Zn stripping/plating reversibility and suppressed
    parasitic HER, but its efficacy was often transient and insufficient to address both electrodes simultaneously,
    leaving the coupled failure modes unresolved [s:006][s:003].
  span: s:006
operator_interface:
  requires:
  - A system with ≥2 spatially separated failure sites coupled through a shared medium
  - At least two chemically or functionally distinct reactive moieties available on a single molecular
    scaffold
  - Each moiety must target a different failure mechanism without competitive interference at the shared
    interface
  - Selective binding energies or interaction strengths must be distinguishable between target sites and
    competing species
  produces:
  - Simultaneous stabilization at both failure sites from a single additive dose
  - Preferential surface adsorption on high-energy defect sites while leaving low-energy stable sites
    available for desired function
  - Suppression of parasitic cross-talk (e.g., species migration) between the two sites
  conflicts_with:
  - Configurations where additive depletion at one site starves the other site of the bifunctional agent
  - Extreme concentrations where competitive adsorption or self-aggregation breaks the orthogonality of
    the two functional moieties
  - Systems where both failure modes share the same reactive site or the same molecular interaction channel,
    making decoupling impossible
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: dual_site_orthogonal_functional_orchestration
  abstract_form: 'A single molecular agent with two chemically distinct functional groups performs spatially
    decoupled, mechanism-specific stabilization tasks at two different failure sites within a shared-medium
    system, where each group targets a different interfacial degradation pathway without cross-interference.

    '
  before_state: 'A system with two or more spatially separated failure modes (e.g., uncontrolled surface
    growth at one site, parasitic species migration at another) coupled through a shared medium, where
    prior interventions addressed only one site in isolation, leaving the other failure mode unresolved.

    '
  obstacle: 'The two failure modes are coupled through the shared medium, so any intervention that helps
    one site can hurt the other; prior single-site strategies leave the coupled instability unresolved,
    and no single agent had been shown to perform functionally decoupled, orthogonal tasks at both sites
    simultaneously.

    '
  transformation: 'Design a single molecular scaffold bearing two chemically distinct functional moieties,
    each with selective binding affinity for a different target species at a different site. One moiety
    reconfigures the solvation/transport environment and selectively passivates high-energy defect sites
    at Site A (via preferential adsorption driven by differential binding energies), while the other moiety
    immobilizes migrating parasitic species at Site B (via selective non-covalent anchoring). The two
    moieties operate orthogonally because they target different molecular species through different interaction
    mechanisms at spatially separated interfaces.

    '
  invariant_exploited: 'Differential binding-energy hierarchy across crystallographic or chemical sub-sites:
    the agent binds more strongly to high-energy defect sites than to low-energy stable sites at one interface,
    and more strongly to the parasitic migrating species than to benign species at the other interface.
    This energy selectivity ensures that each functional group is thermodynamically channeled to its intended
    target without cross-reactivity.

    '
  cost_paid: 'Requires a carefully optimized additive concentration (too low: insufficient coverage at
    both sites; too high: competitive adsorption or aggregation breaks orthogonality). The bifunctional
    molecule must be stable under operating conditions at both interfaces simultaneously. The strategy
    assumes spatial separation of the two failure sites is sufficient to prevent competitive interference,
    which may break down under extreme cycling or lean-medium conditions.

    '
  preconditions:
  - Two or more spatially separated failure sites coupled through a shared medium
  - At least two chemically distinct reactive moieties available on a single molecular scaffold
  - Measurable differential binding energies between target and non-target species at each site
  - The two functional moieties must not competitively interfere (different interaction types or different
    target species)
  failure_modes:
  - Additive depletion at one site starves the other site, breaking simultaneous stabilization
  - At extreme concentrations, competitive adsorption or self-aggregation of the bifunctional agent breaks
    the orthogonality of the two functional moieties
  - If both failure modes share the same reactive site or interaction channel, the two moieties cannot
    be decoupled and the strategy fails
  - Long-term operation beyond the validated cycle life may exhaust the additive or degrade one functional
    moiety selectively
sources:
- id: PMC-13013800
  title: Dual-Site Functional Orchestration Enables Synergistic Anodic Modulation and Cathodic Mooring
    for Durable Zinc–Iodine Batteries
  url: https://doi.org/10.1007/s40820-026-02144-5
solves:
- P-dual-site-functional-orchestration-enables-synergistic-a
uses:
- empirical-multi-objective-functional-parameterization
breaks_obstacle:
- limited-capacity-single-carrier-cathode
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3ebd5f3841e9
  domain_engineer:
    role: eng-06
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 61.11
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-18
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Aqueous zinc–iodine batteries suffer two simultaneous, coupled failure modes: uncontrolled dendritic zinc growth at the anode (driven by parasitic hydrogen evolution, passivating byproducts, and inhomogeneous ion flux) and the parasitic polyiodide shuttle at the cathode (soluble I₃⁻ migrating across the cell), and prior strategies addressed only one electrode at a time [s:005][s:003].
- **What Changed:** The authors introduced a single bifunctional electrolyte additive, 2-imidazolidone (ELA), whose carbonyl (C=O) group reconfigures the Zn²⁺ solvation sheath and promotes preferential (002) deposition at the anode, while its imino (N–H) group forms hydrogen bonds to immobilize polyiodide species at the cathode [s:008][s:001].
- **What Moved:** Symmetric Zn||Zn cells achieved over 5500 h at 8 mA cm⁻², and full Zn||I₂ cells retained 79.4% capacity over 2500 cycles [s:039][s:001].
- **One-Sentence Insight:** A single molecule with two chemically distinct functional groups can perform orthogonal stabilization tasks at two different electrodes simultaneously, because each moiety targets a different interfacial failure mechanism without interfering with the other [s:039].
- **The Trick:** Decouple the additive's two functional sites so the C=O group handles solvation-shell engineering and surface adsorption at the anode, while the N–H group handles polyiodide anchoring at the cathode, achieving dual-site functional orchestration from one additive [s:008][s:039].
- **Counterfactual:** Without ELA, the control electrolyte (2 M ZnSO₄) exhibited catastrophic short-circuit failure after approximately 330 h at 0.5 mA cm⁻², corrosion current density of 2.42 mA cm⁻², Coulombic efficiency decaying to 89.75%, and progressive polyiodide shuttle darkening the electrolyte [s:031][s:023][s:033][s:037].

## 1. What Was the Problem?

Aqueous zinc–iodine batteries offer high theoretical energy density (~220 Wh kg⁻¹), fast I₂/I⁻ redox kinetics, intrinsic safety from non-flammable aqueous electrolytes, and earth-abundant materials, making them compelling for large-scale energy storage [s:005]. However, their practical deployment is blocked by two intertwined interfacial instabilities that occur simultaneously [s:003][s:005]. At the zinc anode, the high redox potential of Zn/Zn²⁺ in aqueous media triggers parasitic hydrogen evolution reaction (HER) and formation of passivating zinc hydroxide sulfate (ZHS) byproducts; combined with inhomogeneous ion flux, this leads to uncontrolled dendritic growth that can pierce the separator and cause short circuits [s:005]. At the cathode, soluble polyiodide intermediates (especially I₃⁻) migrate away from the cathode during cycling—the "shuttle effect"—causing active material loss, impedance growth, and rapid capacity fade [s:003][s:037]. These two failure modes are coupled through the shared electrolyte: any additive that helps one electrode can hurt the other, and prior approaches that treated only one electrode in isolation left the other failure mode unaddressed [s:006][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior strategies for zinc anode stabilization fell into three camps: artificial solid-electrolyte interphases (polymers, metal oxides, MXenes), 3D current collectors to homogenize electric field, and electrolyte engineering (additives, water-in-salt concepts) [s:006]. Artificial interlayers frequently introduced substantial interfacial impedance and were prone to mechanical failure or passivation over prolonged cycling [s:006]. Electrolyte engineering alone improved Zn stripping/plating reversibility and suppressed parasitic HER, but its efficacy was often transient and insufficient to address both electrodes simultaneously [s:006]. The real bottleneck was that all prior approaches addressed failure modes at individual electrodes in isolation, leaving the coupled, simultaneous instability of both anode dendrites and cathode polyiodide shuttle unresolved [s:003][s:006]. No single additive had been shown to perform functionally decoupled, orthogonal tasks at both electrodes at once—each functional group needed to target a different interfacial mechanism without cross-interference [s:008][s:039].

## 3. What Solution Worked

The authors introduced 2-imidazolidone (ELA) as a single bifunctional electrolyte additive at 10 mM concentration in 2 M ZnSO₄, implementing a "dual-site functional orchestration" strategy [s:010][s:008]. The carbonyl (C=O) group of ELA preferentially coordinates with Zn²⁺ (DFT binding energy −0.876 eV vs. −0.568 eV for water), displacing water from the primary solvation shell and reducing water coordination number from ~5.0 to 3.9 [s:017]. At the anode surface, ELA's higher-lying HOMO (−5.823 eV vs. −6.939 eV for water) and smaller HOMO–LUMO gap (6.040 eV vs. 6.694 eV) drive preferential chemisorption onto the zinc surface, forming a dynamic regulatory adlayer that homogenizes ion flux and selectively passivates high-energy (100)/(101) crystal planes (binding energies −1.44 and −1.69 eV) while leaving the thermodynamically stable (002) plane available for deposition [s:019][s:028]. Simultaneously, at the cathode, the imino (N–H) group forms robust N–H···I hydrogen bonds with I₃⁻ (DFT binding energy −0.31 eV, significantly stronger than −0.10 eV for I₂ or −0.16 eV for I⁻), immobilizing shuttle-prone polyiodide species [s:038]. This dual-site mechanism achieved over 7000 h at 0.5 mA cm⁻², over 5500 h at 8 mA cm⁻², average Coulombic efficiency of 99.12%, and 79.4% capacity retention over 2500 cycles in full cells [s:031][s:032][s:033][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Solvation sheath reconfiguration:** ELA's carbonyl oxygen displaces water from the Zn²⁺ primary solvation shell, driven by a binding energy of −0.876 eV (vs. −0.568 eV for H₂O). MD simulations show water coordination drops from ~5.0 to 3.9, with a new sharp Zn–O(ELA) peak at coordination number ~1.0 in the RDF [s:017]. This lowers the desolvation energy penalty at the anode interface [s:024].

2. **Bulk and interfacial property improvement:** Ionic conductivity increases from 37.4 to 40.2 mS cm⁻¹, and the contact angle on the Zn surface drops from 105.31° to 85.34°, indicating improved ion transport and wetting [s:015]. FTIR shows a blueshift of ν(SO₄²⁻) from 1074 to 1082 cm⁻¹, confirming weakened Zn²⁺···SO₄²⁻ ion pairing [s:016].

3. **Preferential surface adsorption and adlayer formation:** ELA's higher HOMO (−5.823 eV vs. −6.939 eV for H₂O) and smaller HOMO–LUMO gap (6.040 eV vs. 6.694 eV) make it a superior electron donor that preferentially chemisorbs onto the zinc surface via C=O···Zn dative interaction, confirmed by ATR-FTIR redshift and XPS core-level shifts [s:019][s:020]. This adlayer reduces electric double-layer capacitance, statistically obstructing direct water contact with the zinc surface [s:020][s:021].

4. **Crystallographic orientation control:** ELA selectively adsorbs on high-energy (100) and (101) planes (binding energies −1.44 and −1.69 eV) while binding weakly to the (002) plane (−0.61 eV), passivating dendrite-prone planes and channeling Zn²⁺ flux toward (002) [s:028]. XRD confirms I₀₀₂/I₁₀₀ ratio rises to 1.42 (vs. 1.12 for ELA-0 and 1.02 for pristine Zn), and HRTEM shows near-single-crystalline (002)-oriented domains with interplanar spacings of 0.2489–0.2495 nm [s:026][s:027].

5. **Parasitic reaction suppression:** LSV reveals a 40 mV cathodic shift in HER onset potential, and Tafel analysis shows corrosion current density drops from 2.42 to 1.24 mA cm⁻² [s:023]. Activation energy for Zn stripping/plating decreases from 41.32 to 36.67 kJ mol⁻¹, and Zn²⁺ transference number increases from 0.37 to 0.43 [s:024].

6. **Cathodic polyiodide mooring:** ELA's N–H group forms N–H···I hydrogen bonds with I₃⁻ (DFT binding energy −0.31 eV, vs. −0.10 eV for I₂ and −0.16 eV for I⁻), immobilizing shuttle-prone polyiodides at the cathode [s:038]. In situ UV–vis spectroscopy confirms suppressed I₃⁻ migration, and DRT analysis shows consistently low R_ct throughout cycling in ELA-10% cells [s:037].

7. **Full-cell performance:** The ELA-10% full cell retains 79.4% capacity over 2500 cycles at 0.5 A g⁻¹, with stable rate capability from 0.1 to 5.0 A g⁻¹ and suppressed self-discharge [s:036][s:039].

## 5. Concrete Walkthrough / Core Equation

The key quantitative relationship demonstrated in this paper is the selective adsorption hierarchy of ELA on different Zn crystal planes, which drives crystallographic reorientation. ELA binds more strongly to high-energy (100) and (101) planes than to the (002) plane, creating a thermodynamic driving force for preferential (002) deposition [s:028]. We can verify the selectivity ordering and the resulting orientation preference using the reported DFT binding energies and XRD intensity ratios. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# DFT binding energies of ELA on Zn planes (eV) [s:028]
E_bind_002 = -0.61   # low-energy, thermodynamically stable plane
E_bind_100 = -1.44   # high-energy, dendrite-prone plane
E_bind_101 = -1.69   # high-energy, dendrite-prone plane

# Verify ELA binds more strongly to (100) and (101) than (002)
# More negative binding energy = stronger adsorption
assert E_bind_100 < E_bind_002, "ELA should bind more strongly to (100) than (002)"
assert E_bind_101 < E_bind_002, "ELA should bind more strongly to (101) than (002)"

# Verify the XRD orientation ratio improvement [s:026]
I_ratio_ELA10 = 1.42      # ELA-10% cycled electrode
I_ratio_ELA0  = 1.12      # ELA-0 cycled electrode
I_ratio_pristine = 1.02   # pristine Zn foil

# ELA-treated electrode should show highest (002)/(100) preference
assert I_ratio_ELA10 > I_ratio_ELA0 > I_ratio_pristine, \
    "ELA should enhance (002) orientation over control and pristine"

# Verify binding energy ordering: (101) most negative, then (100), then (002)
assert E_bind_101 < E_bind_100 < E_bind_002, \
    "Binding energy ordering should be (101) < (100) < (002)"
```

The assert statements confirm that ELA's preferential binding to (100)/(101) planes over (002) is thermodynamically consistent with the experimentally observed I₀₀₂/I₁₀₀ ratio enhancement from 1.02 (pristine) to 1.42 (ELA-treated), validating the selective passivation mechanism [s:028][s:026].

## 6. Verification & Where It Breaks

The mechanism is verified through a multi-modal characterization cascade: DFT binding energies and MD simulations establish the thermodynamic driving forces [s:017][s:028]; spectroscopic techniques (FTIR, Raman, XPS, NMR) confirm the molecular-level interactions at both solvation and surface levels [s:016][s:020]; XRD and HRTEM validate the crystallographic reorientation [s:026][s:027]; and electrochemical tests (LSV, Tafel, EIS/DRT, symmetric cell cycling, full-cell cycling) quantify the performance outcomes [s:023][s:024][s:031][s:032][s:036]. The cathode-side mechanism is confirmed by in situ optical imaging and UV–vis spectroscopy showing suppressed I₃⁻ migration [s:037], and DFT binding energies for ELA–polyiodide interactions [s:038]. The strategy's limits are implicit: the additive concentration is optimized at 10 mM (with concentration-dependent optimization shown in Fig. S13) [s:031], and the full-cell performance (79.4% retention over 2500 cycles) represents a significant but not indefinite improvement [s:039]. The cathode loading (0.8–1.0 mg cm⁻²) is modest [s:011], and long-term validation at industrially relevant areal capacities and lean electrolyte conditions remains to be demonstrated. The dual-site mechanism assumes both functional groups operate independently without competitive interference, which is supported by the spatial separation of anode and cathode processes but could break down at extreme concentrations or in configurations where the additive is depleted at one electrode [s:039].
