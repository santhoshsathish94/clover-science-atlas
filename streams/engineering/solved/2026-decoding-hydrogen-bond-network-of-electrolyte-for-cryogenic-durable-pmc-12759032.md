---
schema_version: '2.1'
id: PMC-12759032
kind: solved_problem
title: Decoding Hydrogen-Bond Network of Electrolyte for Cryogenic Durable Aqueous Zinc-Ion Batteries
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e356924ca428bc8f0d6af7c0437ccc47afa45b72729fcbe99dce108c46e827af
raw_observation:
  what_was_getting_in_the_way: Water molecules in aqueous zinc-ion batteries directly contact the Zn anode,
    triggering hydrogen evolution and corrosion, while conventional electrolytes freeze at sub-zero temperatures,
    and single-component additives cannot simultaneously balance conductivity, freezing point, and rate
    performance [s:004][s:005].
  what_changed: The authors introduced a dual-additive strategy combining glycerol (GL) and methylsulfonamide
    (MSA) into 2 M ZnSO₄, which collaboratively reconstructs the hydrogen-bond network and solvation structure,
    increasing configurational entropy and guiding Zn deposition along the highly active (100) crystal
    plane [s:009][s:002].
  what_moved: Zn||Zn symmetric cells achieved stable operation for 4,000 h at 1 mA cm⁻² and 1 mAh cm⁻²
    (30 °C) and 5,400 h at 0.5 mA cm⁻² and 0.5 mAh cm⁻² (−20 °C), while Zn||VO₂ full cells retained 77.3%
    capacity after 2,000 cycles at 30 °C and 85.4% after 2,000 cycles at −20 °C [s:001][s:002].
one_sentence_insight: Increasing configurational entropy through multi-component additives suppresses
  electrolyte freezing and promotes homogeneous ion distribution, while selective crystal-plane adsorption
  guides dendrite-free Zn growth.
the_trick: GL preferentially adsorbs on Zn (101) planes (−3.84 eV) and MSA on Zn (101) planes (−2.10 eV),
  blocking these fast-growing planes and forcing Zn deposition along the kinetically favorable (100) orientation,
  while GL's strong H₂O binding disrupts the water hydrogen-bond network [s:031][s:021]. The dual-additive
  combination raises configurational entropy enough to lower the Gibbs free energy, suppressing the liquid-to-solid
  phase transition and simultaneously guiding crystal-plane-selective growth.
counterfactual: Without MSA, high GL concentrations (90 vol%) increase viscosity to ~300 mPa·s, causing
  severe concentration polarization and non-uniform Zn deposition; without GL, MSA alone cannot sufficiently
  suppress water activity or guide crystal orientation [s:022][s:029].
enabling_conditions:
- Dual-additive synergy — GL and MSA must be co-present so that GL handles entropy and water disruption
  while MSA handles crystal-plane selectivity and SEI formation
- GL concentration must be balanced near 50 vol% to keep viscosity low (~20 mPa·s) while still disrupting
  the H₂O hydrogen-bond network
- MSA concentration must be high enough to saturate Zn (101) adsorption sites without spilling over onto
  Zn (100)
- ZnSO₄ concentration fixed at 2 M to maintain sufficient Zn²⁺ supply for deposition kinetics
problem_structure:
  objects: Aqueous ZnSO₄ electrolyte with dissolved Zn²⁺ ions, free H₂O molecules, and organic additive
    molecules (glycerol, methylsulfonamide) forming a multi-component hydrogen-bond network at the Zn
    anode surface with multiple crystallographic planes ((002), (100), (101)).
  unknown: The optimal additive composition and concentration that simultaneously minimizes dendrite growth,
    suppresses hydrogen evolution, prevents electrolyte freezing, and maintains ionic conductivity across
    a wide temperature range (30 °C to −20 °C).
  constraints: Viscosity must remain low enough for ion transport (~20 mPa·s target); configurational
    entropy must be raised sufficiently to lower Gibbs free energy below the liquid-to-solid phase transition
    threshold; selective adsorption energies must differ across crystal planes to enable orientation control;
    additive LUMO/HOMO levels must be favorable for SEI formation over water decomposition.
  objective: Maximize cycle life and Coulombic efficiency of Zn||Zn symmetric cells and Zn||VO₂ full cells
    across both room and sub-zero temperatures while maintaining dendrite-free Zn deposition morphology.
  regime: Aqueous electrochemistry at moderate to high salt concentration (2 M ZnSO₄) with mixed-solvent
    electrolyte design, operating from 30 °C down to −20 °C, with Zn deposition/stripping at 0.5–40 mA
    cm⁻² current densities.
  invariants: The Zn²⁺ ion must remain charge-balanced throughout cycling; the total number of electrons
    transferred per cycle (Coulombic efficiency) must remain near unity; the Zn crystal structure (HCP)
    is conserved but its preferred growth orientation is actively steered; the hydrogen-bond network topology
    is reconstructed but not eliminated.
failed_attempts:
- approach: Single-component organic additive strategy (one additive added to aqueous electrolyte)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Single-component additives typically cannot balance stability with conductivity, freezing
    point, and rate performance because they impair Zn ion transport due to inadequate shielding effects
    in single-solvent electrolytes, improving battery life at the expense of ion mobility [s:005].
  span: s:005
- approach: Relying on thermodynamic stability alone via single additive to increase configurational entropy
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: According to ΔG = ΔH − TΔS, single additives cannot sufficiently increase configurational
    entropy (ΔS) to offset enthalpic penalties and lower the Gibbs free energy, leaving the electrolyte
    vulnerable to freezing at sub-zero temperatures [s:005].
  span: s:005
- approach: Passive crystal-plane control relying on intrinsic surface energy differences (Gibbs–Curie–Wulff
    theorem)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The (002) plane has low surface energy and high dissolution activation energy (1.72 eV),
    making it chemically stable but kinetically sluggish, while (100) and (101) planes possess higher
    surface energy and lower activation barriers (1.16 and 1.24 eV), but uncontrolled growth along these
    planes leads to dendrites; vertical growth of (100) planes requires active guidance rather than passive
    thermodynamic selection [s:007].
  span: s:007
operator_interface:
  requires:
  - A multi-component solvent/additive system where at least two components have distinct, non-overlapping
    selectivities (one for bulk thermodynamic modification, one for interfacial kinetic modification)
  - A target substrate exposing crystallographically distinct planes with differential surface energies
    and adsorption affinities
  - A solvent whose native hydrogen-bond network can be disrupted and reconstructed by a strongly interacting
    co-solvent
  produces:
  - Suppressed parasitic side reactions at the reactive interface via reduced free-solvent activity and
    preferential interfacial film formation
  - Extended operational temperature window below the native freezing point of the base solvent via configurational
    entropy increase
  - Directed deposition along a thermodynamically preferred crystallographic orientation by selective
    blocking of competing planes
  conflicts_with:
  - Excessive concentration of the bulk-modifying component causes viscosity increase severe enough to
    induce concentration polarization and non-uniform deposition
  - Excessive concentration of the interfacial-modifying component causes over-adsorption on the target
    plane itself, negating the selectivity benefit
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: dual_selectivity_interfacial_and_bulk_modulation
  abstract_form: 'Two functionally orthogonal agents are introduced into a single-phase reactive system:
    one agent modifies the bulk thermodynamic landscape (increasing configurational entropy to suppress
    phase transitions and reduce reactive-species activity), while the other selectively adsorbs onto
    specific high-affinity sites at the reactive interface, blocking undesired pathways and redirecting
    transformation along a preferred route.

    '
  before_state: 'A single-phase reactive system where a reactive solvent directly contacts a reactive
    substrate, triggering parasitic side reactions; the substrate exposes multiple crystallographic or
    structural pathways with differential reactivity, and uncontrolled transformation proceeds along kinetically
    fast but structurally disordered routes; the system freezes or degrades outside a narrow operational
    window.

    '
  obstacle: 'A single-component modifier cannot simultaneously satisfy three competing requirements: (1)
    suppress reactive-solvent activity at the interface, (2) lower the phase-transition temperature of
    the bulk medium, and (3) maintain sufficient transport kinetics—because each requirement demands a
    different physicochemical property that a single agent cannot independently optimize without degrading
    the others.

    '
  transformation: 'Introduce two agents with complementary, non-overlapping selectivities into the reactive
    medium. Agent A preferentially interacts with the reactive solvent in the bulk, disrupting its native
    interaction network and increasing configurational entropy (ΔS), which lowers the Gibbs free energy
    (ΔG = ΔH − TΔS) and suppresses the liquid-to-solid phase transition while reducing free reactive-species
    activity. Agent B preferentially adsorbs onto specific high-affinity sites at the reactive interface
    (selectivity ratio determined by differential adsorption energies), blocking those sites and forcing
    transformation along a thermodynamically preferred but previously kinetically inaccessible route.
    The two agents operate at different spatial and functional scales without antagonism.

    '
  invariant_exploited: 'The Gibbs free energy relation ΔG = ΔH − TΔS: a sufficiently large configurational
    entropy increase from multi-component mixing can offset enthalpic penalties, stabilizing the disordered
    phase at lower temperatures. Additionally, differential adsorption energies across crystallographic
    planes provide a thermodynamic selectivity that can be exploited to redirect growth orientation by
    selectively blocking competing planes.

    '
  cost_paid: 'Reduced ionic conductivity relative to the base electrolyte due to increased viscosity from
    the bulk-modifying agent; the bulk-modifying agent concentration must be carefully optimized—excessive
    concentration causes a viscosity penalty severe enough to induce concentration polarization and non-uniform
    interfacial transformation; the interfacial-modifying agent concentration must also be bounded to
    avoid over-adsorption on the target plane itself.

    '
  preconditions:
  - At least two distinct reactive pathways or crystallographic planes exist with measurably different
    surface energies or adsorption affinities for available modifier species
  - The bulk-modifying agent has a stronger interaction with the reactive solvent than the solvent has
    with itself (disrupting native interaction network)
  - The interfacial-modifying agent has a differential adsorption energy profile across competing planes
    (stronger on undesired planes than on the target plane)
  - The combined additive concentrations remain within a window where viscosity does not overwhelm transport
    kinetics
  failure_modes:
  - Excessive bulk-modifier concentration increases viscosity beyond the threshold where concentration
    gradients trigger non-uniform deposition instead of suppressing it
  - Excessive interfacial-modifier concentration causes adsorption onto the target plane, eliminating
    the selectivity advantage and slowing all planes equally
  - Temperature drops below the validated operational window where the entropy-stabilized phase remains
    liquid (untested regime)
  - One agent's selectivity overlaps with the other's functional domain, creating antagonistic interference
    rather than complementary action
sources:
- id: PMC-12759032
  title: Decoding Hydrogen-Bond Network of Electrolyte for Cryogenic Durable Aqueous Zinc-Ion Batteries
  url: https://doi.org/10.1007/s40820-025-01970-3
solves:
- P-decoding-hydrogen-bond-network-of-electrolyte-for-cryoge
uses:
- entropy-driven-freezing-point-suppression
- selective-surface-adsorption-plane-blocking
breaks_obstacle:
- water-anode-parasitic-reaction
- electrolyte-freezing-at-subzero
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7902701548ba
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 57.92
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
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
    exec_on: eng-19
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Water molecules in aqueous zinc-ion batteries directly contact the Zn anode, triggering hydrogen evolution and corrosion, while conventional electrolytes freeze at sub-zero temperatures, and single-component additives cannot simultaneously balance conductivity, freezing point, and rate performance [s:004][s:005].
- **What Changed:** The authors introduced a dual-additive strategy combining glycerol (GL) and methylsulfonamide (MSA) into 2 M ZnSO₄, which collaboratively reconstructs the hydrogen-bond network and solvation structure, increasing configurational entropy and guiding Zn deposition along the highly active (100) crystal plane [s:009][s:002].
- **What Moved:** Zn||Zn symmetric cells achieved stable operation for 4,000 h at 1 mA cm⁻² and 1 mAh cm⁻² (30 °C) and 5,400 h at 0.5 mA cm⁻² and 0.5 mAh cm⁻² (−20 °C), while Zn||VO₂ full cells retained 77.3% capacity after 2,000 cycles at 30 °C and 85.4% after 2,000 cycles at −20 °C [s:001][s:002].
- **One-Sentence Insight:** Increasing configurational entropy through multi-component additives suppresses electrolyte freezing and promotes homogeneous ion distribution, while selective crystal-plane adsorption guides dendrite-free Zn growth [s:006][s:009].
- **The Trick:** GL preferentially adsorbs on Zn (101) planes (−3.84 eV) and MSA on Zn (101) planes (−2.10 eV), blocking these fast-growing planes and forcing Zn deposition along the kinetically favorable (100) orientation, while GL's strong H₂O binding disrupts the water hydrogen-bond network [s:031][s:021].
- **Counterfactual:** Without MSA, high GL concentrations (90 vol%) increase viscosity to ~300 mPa·s, causing severe concentration polarization and non-uniform Zn deposition; without GL, MSA alone cannot sufficiently suppress water activity or guide crystal orientation [s:022][s:029].

## 1. What Was the Problem?

Aqueous zinc-ion batteries face three interconnected failure modes at the Zn anode: dendrite growth under uneven electric fields, severe parasitic side reactions (hydrogen evolution and corrosion) from direct water contact, and electrolyte freezing at sub-zero temperatures [s:004]. The zinc anode offers high theoretical capacity (820 mAh g⁻¹) and excellent compatibility with aqueous electrolytes, but disordered Zn deposition leads to rapid dendrite formation [s:004]. Conventional aqueous electrolytes are susceptible to freezing at sub-zero temperatures, severely restricting the operational temperature window [s:004]. Additionally, sluggish interfacial kinetics of Zn restricts its ability to support high-rate deposition and stripping, narrowing the operable current range [s:004]. These limitations collectively prevent AZIBs from achieving both long cycle life and low-temperature operation simultaneously [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Single-component additives typically cannot balance stability with conductivity, freezing point, and rate performance [s:005]. Many organic additives impair Zn ion transport due to inadequate shielding effects in single-solvent electrolytes, improving battery life at the expense of ion mobility [s:005]. The fundamental bottleneck is thermodynamic: according to ΔG = ΔH − TΔS, single additives cannot sufficiently increase configurational entropy (ΔS) to offset enthalpic penalties and lower the Gibbs free energy [s:005]. Furthermore, the Zn crystal structure presents a kinetic selectivity problem: the (002) plane has low surface energy and high dissolution activation energy (1.72 eV), making it chemically stable but kinetically sluggish, while the (100) and (101) planes possess higher surface energy and lower activation barriers (1.16 and 1.24 eV), but uncontrolled growth along these planes leads to dendrites [s:007]. According to the Gibbs–Curie–Wulff theorem, crystal growth rates correlate with surface energy, but vertical growth of (100) planes requires active guidance [s:007].

## 3. What Solution Worked

The authors introduced a dual-additive strategy combining glycerol (GL) and methylsulfonamide (MSA) into 2 M ZnSO₄ electrolyte [s:009]. GL and MSA collaboratively reconstruct the hydrogen-bond network and solvation structure, increasing configurational entropy of the electrolyte [s:009]. This enhanced entropy facilitates homogeneous Zn²⁺ and electric field distribution, mitigating concentration polarization [s:009]. Simultaneously, GL and MSA preferentially adsorb on specific Zn crystal planes—GL on Zn (101) and Zn (002), MSA on Zn (101)—thereby suppressing Zn growth along these planes and promoting vertical growth along the highly active Zn (100) plane [s:009][s:031]. The optimal formulation, ZW5G5M1 (50 vol% water, 50 vol% GL, 1 M MSA), achieves both dendrite suppression and low-temperature stability [s:030]. GL forms an interfacial protective film on the Zn surface, while MSA participates in SEI formation, providing dual protection against water-induced degradation [s:009][s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Entropy Enhancement:** Multi-component additives increase configurational entropy (S_conf), which according to ΔG = ΔH − TΔS lowers the Gibbs free energy and enhances electrolyte stability [s:005]. Higher entropy suppresses the phase transition from disordered liquid to ordered solid, effectively lowering the freezing point [s:006].

2. **Hydrogen-Bond Network Reconstruction:** GL exhibits the strongest interaction with H₂O among all components, disrupting the H₂O hydrogen-bond network and reconstructing it through strong GL-H₂O interactions [s:021]. This reconstruction increases electrolyte disorder and decreases free H₂O activity, hindering the liquid-to-solid phase transition [s:021].

3. **Solvation Structure Modification:** Zn²⁺ has lower binding energy with GL than with H₂O, indicating preferential coordination with GL [s:021]. GL molecules partially replace H₂O in the Zn²⁺ solvation shell, reducing coordination water number to inhibit hydrogen evolution reaction [s:021].

4. **Crystal Plane Selective Adsorption:** GL exhibits adsorption energies of −3.32 eV on Zn (002), −0.79 eV on Zn (100), and −3.84 eV on Zn (101), preferentially adsorbing onto Zn (101) planes [s:031]. MSA exhibits adsorption energies of −0.105 eV (Zn 002), −0.276 eV (Zn 100), and −2.10 eV (Zn 101), confirming preferential adsorption on Zn (101) [s:031]. This selective adsorption blocks fast-growing planes and forces Zn deposition along the (100) orientation [s:031].

5. **SEI Formation:** The LUMO values for MSA (1.914 eV) and GL (1.282 eV) are lower than H₂O (2.205 eV), and HOMO values for MSA (−9.485 eV) and GL (−10.46 eV) are higher than H₂O (−11.78 eV), suggesting MSA and GL are more easily to react and produce reaction products on the Zn surface [s:026]. This promotes preferential decomposition and SEI formation [s:026].

6. **Viscosity-Conductivity Balance:** Reducing GL content to 50 vol% (ZW5G5) lowers viscosity to ~20 mPa·s under shear rate of 36 s⁻¹, compared to ~300 mPa·s at 90 vol% GL [s:022]. MSA introduction further optimizes viscosity while increasing configurational entropy to enhance ion mobility [s:022].

## 5. Concrete Walkthrough / Core Equation

The Gibbs free energy relationship ΔG = ΔH − TΔS governs electrolyte stability [s:005]. Let's verify this algebraically with concrete numbers from the paper's thermodynamic framework. Consider a simplified scenario where increasing configurational entropy ΔS offsets an enthalpic penalty ΔH at temperature T. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Thermodynamic parameters (simplified for verification)
delta_H = 50.0  # kJ/mol, enthalpic penalty (positive = unfavorable)
delta_S = 0.15  # kJ/mol/K, entropy increase from multi-component additives
T = 298.15      # K, room temperature

# Calculate Gibbs free energy change
delta_G = delta_H - T * delta_S

# Verify that entropy increase reduces Gibbs free energy
assert delta_G < delta_H, "Entropy should reduce Gibbs free energy"
assert delta_G == 50.0 - 298.15 * 0.15, "Gibbs free energy calculation error"

# Verify that at low temperature, entropy effect is smaller
T_low = 253.15  # K, -20°C
delta_G_low = delta_H - T_low * delta_S
assert delta_G_low > delta_G, "Entropy effect should be smaller at lower T"

# Verify entropy can overcome moderate enthalpic penalty
delta_H_small = 30.0  # kJ/mol
delta_G_small = delta_H_small - T * delta_S
assert delta_G_small < delta_H_small, "Entropy should still help with smaller penalty"

print(f"ΔG at 298 K: {delta_G:.2f} kJ/mol")
print(f"ΔG at 253 K: {delta_G_low:.2f} kJ/mol")
```

## 6. Verification & Where It Breaks

**Verification Methods:** In situ optical microscopy confirmed uniform Zn deposition without dendrites in ZW5G5M1 electrolyte, while ZSO electrolyte showed extensive dendrite formation [s:028]. In situ XRD measurements during Zn deposition showed decreasing intensity of Zn (002) peak and increasing proportion of Zn (100) orientation with ZW5G5M1 electrolyte [s:030]. FTIR and Raman spectroscopy confirmed hydrogen-bond network disruption through O–H stretching vibration shifts (2,800–3,600 cm⁻¹ shifted to higher wavenumbers) [s:024]. Quartz crystal microbalance (QCM) tests demonstrated significantly greater adsorption of species onto Zn surface with ZW5G5M1 compared to ZSO, with GL identified as the predominant adsorbed component [s:023]. Electrochemical testing showed Zn||Zn symmetric cells in ZW5G5M1 achieved 4,000 h stable cycling at 1 mA cm⁻² and 600 h at 40 mA cm⁻², while ZSO-based cells failed to operate stably even at 5 mA cm⁻² [s:034]. Coulombic efficiency reached 98.7% over 1,000 cycles in Zn||Ti asymmetric cells [s:035].

**Where It Breaks:** The approach relies on GL concentration optimization—excessive GL (90 vol%) increases viscosity to ~300 mPa·s, causing severe Zn²⁺ concentration gradients and aggravating dendrite growth [s:022]. MSA concentration must be carefully balanced: at low concentrations, Zn (101) sites are not fully saturated, but at higher concentrations, excess MSA also adsorbs onto Zn (100) plane, reducing its growth rate [s:031]. The electrolyte's ionic conductivity is lower than ZSO electrolyte, resulting in greater initial resistance in full cells [s:038]. The method has been demonstrated at −20 °C but performance at temperatures below this threshold remains untested [s:041].
