---
schema_version: '2.1'
id: PMC-5837429
kind: solved_problem
title: High-capacity aqueous zinc batteries using sustainable quinone electrodes
year: 2018
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: cd98948ee72190acef7f260e50418d61b982c907c18f8f631347c2f3b58cca9f
one_sentence_insight: A Nafion cation-exchange membrane confines soluble quinone discharge products to
  the cathode while shuttling Zn²⁺, enabling 1000-cycle aqueous zinc-organic batteries.
the_trick: 'The Nafion membrane acts as a size- and charge-selective barrier: its fixed sulfonate groups
  give a Zn²⁺ transmission number of 0.83, letting zinc ions pass freely while electrostatically repelling
  the large, negatively charged C4Q₂ₓ⁻ discharge fragments that would otherwise dissolve and migrate to
  the anode. This single membrane simultaneously solves two failure modes—active-material loss from dissolution
  and zinc-anode poisoning by crossover—without changing the electrolyte or the cathode chemistry.'
counterfactual: Without the Nafion membrane, in situ UV-vis shows the electrolyte turning light yellow
  as soluble C4Q₂ₓ⁻ discharge products dissolve and diffuse away, and migrating quinone species poison
  the zinc anode surface, destroying both capacity retention and cycle life.
enabling_conditions:
- Calix[4]quinone's bowl-shaped scaffold with eight para-positioned carbonyl groups provides minimal steric
  hindrance for Zn²⁺ coordination, enabling up to three Zn²⁺ ions per molecule (335 mA h g⁻¹).
- Nafion membrane's fixed sulfonate groups confer high cation selectivity (Zn²⁺ transmission number 0.83),
  physically blocking anion crossover while permitting fast Zn²⁺ transport.
- Aqueous electrolyte compatibility of both the quinone redox chemistry and the zinc anode, avoiding flammable
  organic solvents.
- Diffusion-controlled (not surface-adsorption-limited) Zn²⁺ insertion kinetics, confirmed by CV peak
  current scaling with square root of scan rate, enabling high-rate cycling at 500 mA g⁻¹.
problem_structure:
  objects: An organic quinone molecule (calix[4]quinone) with multiple carbonyl oxygen binding sites,
    Zn²⁺ cations in aqueous electrolyte, a cation-exchange membrane separator, and a metallic zinc anode.
  unknown: The number of Zn²⁺ ions each quinone molecule can reversibly bind during discharge (stoichiometry),
    the specific capacity achievable, and the cycle life under repeated insertion/extraction.
  constraints: Discharge products (reduced C4Q₂ₓ⁻) are soluble in aqueous electrolyte and must be confined
    to the cathode side. Carbonyl oxygen is the only redox-active site; the molecular scaffold must remain
    structurally intact over cycling. Ortho-positioned carbonyls cause steric hindrance that blocks Zn²⁺
    coordination.
  objective: Maximize reversible specific capacity (mA h g⁻¹) and cycle retention (%) while suppressing
    dissolution-driven active-material loss and anode poisoning.
  regime: Aqueous room-temperature battery cycling at moderate to high current densities (20–500 mA g⁻¹),
    multi-electron (2e⁻ per Zn²⁺) conversion-type organic electrode chemistry.
  invariants: The calix[4]quinone molecular scaffold (CH₂ bridges, benzene rings) remains chemically unchanged
    during cycling—confirmed by invariant FTIR/Raman peaks at ~1300 cm⁻¹. Only carbonyl C=O bonds participate
    in redox. The Nafion membrane's cation selectivity (transmission number) remains stable over 800+
    hours.
failed_attempts:
- approach: Organic quinone electrodes paired with non-aqueous organic electrolytes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Electroactive quinone molecules dissolved into the organic electrolyte during discharge,
    causing irreversible active-material loss, rapid capacity fading, and short cycle life, making the
    system impractical for rechargeable applications.
  span: s:003
- approach: Aqueous zinc batteries using only inorganic cathodes (MnO₂, Prussian blue analogues)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work focused almost entirely on inorganic cathode chemistries, leaving the structural
    diversity, lightweight nature, and sustainability advantages of organic quinone compounds completely
    unexplored in aqueous zinc battery systems.
  span: s:006
- approach: Tetrachlorobenzoquinone as aqueous battery electrode (1972 baseline)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Early aqueous quinone electrodes exhibited dissolution-driven capacity decay and low
    operating potential (0.7 V in dilute H₂SO₄), with no strategy to confine soluble discharge products
    or protect the counter electrode.
  span: s:006
operator_interface:
  requires:
  - A charge-storage molecule whose reduced (discharge) form is soluble in the working electrolyte
  - A cation-selective membrane with a high transference number for the working charge carrier (t_+ >>
    0.5)
  - A counter-electrode that is poisoned by crossover of the dissolved discharge species
  produces:
  - Long-term capacity retention (>80% over 1000 cycles) by eliminating active-material dissolution loss
  - Protection of the counter-electrode from crossover-induced parasitic reactions
  conflicts_with:
  - Electrolyte chemistries where the membrane's fixed charge groups degrade or foul
  - Systems where the charge carrier itself is anionic (membrane would block rather than permit transport)
  - High-utilization counter-electrode regimes where secondary degradation (e.g., dendrites) dominates
    over crossover
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: selective_barrier_crossover_confinement
  abstract_form: 'Introduce a charge-selective membrane that permits transport of the working charge carrier
    (transference number t_+ ≈ 0.83) while physically blocking dissolution and migration of reactive discharge
    products, thereby decoupling active-material retention from charge-carrier transport.

    '
  before_state: 'A charge-storage molecule undergoes reversible redox conversion, but the reduced (discharge)
    form is soluble in the electrolyte and freely diffuses across the cell, causing irreversible active-material
    loss and parasitic reactions at the counter-electrode.

    '
  obstacle: 'The soluble discharge species cannot be distinguished from the charge carrier by size-exclusion
    alone; any barrier that blocks the dissolved active species also blocks charge-carrier transport,
    creating a selectivity-vs-conductivity trade-off.

    '
  transformation: 'Deploy a fixed-charge cation-exchange membrane whose sulfonate groups create a Donnan
    exclusion environment: co-ions (anionic discharge products) are electrostatically repelled while counter-ions
    (Zn²⁺, t_+ = 0.83) pass through, confining the soluble species to one compartment without impeding
    ionic current.

    '
  invariant_exploited: 'Charge-sign asymmetry between the working charge carrier (cation) and the dissolved
    discharge products (anions): the membrane''s fixed negative charges permit cation passage via counter-ion
    conduction while rejecting anion passage via Donnan exclusion, a selectivity rooted in electrostatic
    potential discontinuity across the membrane interface.

    '
  cost_paid: 'Membrane adds ~17% impedance (1 − t_+ = 0.17 anion leakage and finite membrane resistance),
    limiting maximum rate capability; membrane fouling and finite lifetime impose a practical cycle-life
    ceiling; pouch-cell energy density is reduced by membrane dead mass.

    '
  preconditions:
  - The discharge product must carry a net charge opposite to the membrane's fixed-charge sign (anionic
    discharge product for a cation-exchange membrane)
  - The charge carrier must be a cation compatible with the membrane's ion-exchange capacity
  - The membrane must maintain mechanical and chemical stability in the working electrolyte over the target
    cycle life
  failure_modes:
  - If the discharge product is neutral or cationic, Donnan exclusion fails and the species crosses freely
  - At very high counter-electrode utilization, secondary degradation mechanisms (e.g., dendrite growth,
    passivation) dominate and mask the membrane's crossover protection
  - Membrane fouling by irreversible side products or pore blockage reduces transference number over extended
    cycling
sources:
- id: PMC-5837429
  title: High-capacity aqueous zinc batteries using sustainable quinone electrodes
  url: https://doi.org/10.1126/sciadv.aao1761
solves:
- P-high-capacity-aqueous-zinc-batteries-using-sustainable-q
uses:
- limited-capacity-single-carrier-cathode
breaks_obstacle:
- limited-capacity-single-carrier-cathode
depends_on: []
combines_with:
- ARXIV-2103.04230
provenance:
  memory_snapshot_sha: 8ab00c33d959
  domain_engineer:
    role: eng-06
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 59.33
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
    exec_on: eng-02
    box: BoxA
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

- **One-Sentence Insight:** Calix[4]quinone (C4Q), a bowl-shaped molecule with eight carbonyl groups, can serve as a high-capacity organic cathode in aqueous zinc batteries when paired with a cation-selective Nafion membrane that blocks quinone dissolution, achieving 335 mA h g⁻¹ with 87% capacity retention over 1000 cycles at 500 mA g⁻¹ [s:003].
- **The Trick:** The Nafion cation-exchange membrane physically confines the discharge products (soluble C4Q₂ₓ⁻ species) to the cathode side while permitting Zn²⁺ transport with a transmission number of 0.83, simultaneously preventing active-material loss and protecting the zinc anode from quinone poisoning [s:016][s:019][s:027].
- **Counterfactual:** Without the Nafion membrane, in situ UV-vis spectroscopy shows the electrolyte turns light yellow with gradually enhanced absorption peaks from dissolved C4Q₂ₓ⁻ discharge products, and the zinc anode is poisoned by migrating quinone species, destroying cycle life [s:019][s:022].

## 1. What Was the Problem?

Rechargeable batteries are needed to regulate the intermittent output of solar and wind energy, and organic quinone electrodes are attractive because they are lightweight, environmentally friendly, and sustainable [s:004]. Quinone compounds are ubiquitous in nature—more than 2400 kinds have been discovered from angiosperms, fungi, marine animals, and insects—and their redox chemistry underpins biological electron transport [s:004]. However, quinone electrodes in batteries had historically been paired with organic electrolytes, where dissolution of the active quinone molecules caused fast capacity fading and short cycle life, making them impractical [s:003][s:004]. Aqueous zinc batteries (ZBs) were among the most promising battery chemistries because zinc anodes are affordable, offer high theoretical capacity (820 mA h g⁻¹), and are compatible with water [s:005]. Yet, despite extensive work on inorganic cathodes like MnO₂ and Prussian blue analogues for ZBs, organic quinone compounds had never been explored as cathodes in aqueous zinc batteries [s:006]. The core problem was therefore twofold: quinones dissolve in electrolytes during cycling, and nobody had successfully coupled quinone electrochemistry with a zinc anode in an aqueous system [s:003][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck for quinone electrodes was dissolution. In organic electrolytes, electroactive quinone molecules dissolve into the electrolyte during discharge, leading to irreversible active-material loss, fast capacity fading, and short cycle life [s:003][s:004]. This dissolution problem had been known since quinones were first tested as aqueous battery electrodes in 1972, when tetrachlorobenzoquinone showed a reduction potential of 0.7 V in dilute H₂SO₄ [s:006]. Prior work on aqueous zinc batteries focused almost entirely on inorganic cathodes—metal oxides like α-MnO₂, Zn₃[Fe(CN)₆]₂, and Prussian salts—and while significant progress was made on those systems (e.g., α-MnO₂ nanofiber cathodes achieving 5000 cycles at 5C with MnSO₄ additive to suppress Mn³⁺ dissolution), organic quinone compounds remained completely unexplored in ZBs [s:005][s:006]. The structural diversity and lightweight nature of quinones made them theoretically attractive, but the lack of a strategy to confine dissolution in aqueous media was the critical barrier [s:004][s:006]. Additionally, the electrochemical mechanism and structure evolution of quinone electrodes in aqueous zinc systems were unstudied, leaving a gap in fundamental understanding of which molecular sites participate in Zn²⁺ storage [s:006].

## 3. What Solution Worked

The authors introduced two key innovations. First, they selected calix[4]quinone (C4Q)—a bowl-shaped molecule with eight carbonyl groups arranged in a calixarene scaffold—as the quinone cathode, synthesized from naturally abundant raw materials (calix[4]arene and *p*-aminobenzoic acid) under mild conditions (<100°C) with simple recrystallization purification [s:007][s:008]. C4Q achieved a high capacity of 335 mA h g⁻¹, a flat operation voltage of ~1.0 V, and a low polarization of 70 mV with 93% energy efficiency at 20 mA g⁻¹ [s:007]. Second, and critically, they introduced a Nafion cation-exchange membrane as the separator to suppress dissolution of discharge products and protect the zinc anode [s:007][s:016]. With Nafion, the battery achieved 1000 cycles with 87% capacity retention at 500 mA g⁻¹ [s:003][s:007]. Pouch cells with multilayered stacking delivered an energy density of ~220 Wh kg⁻¹ by electrode mass (C4Q cathode + theoretical Zn anode) and ~80 Wh kg⁻¹ by total pouch mass, far exceeding commercial aqueous lead-acid batteries (~40 Wh kg⁻¹) [s:018]. The Nafion membrane's Zn²⁺ transmission number of 0.83 confirmed high cation selectivity, and symmetric Zn/Nafion/Zn cells showed only 70 mV plating/stripping gap after 800 hours of cycling [s:016][s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Molecular design — para-carbonyl arrangement maximizes capacity.** Quinones with carbonyls in para-position (1,4-NQ, 9,10-AQ, C4Q) showed higher capacity and lower charge/discharge voltage gap than ortho-position isomers (1,2-NQ, 9,10-PQ), because ortho carbonyls cause larger steric hindrance for Zn²⁺ reactions [s:010]. C4Q's bowl-like structure, with two carbonyls on top and four on the bottom connected by C–C single bonds, provides minimal steric hindrance and accommodates up to six Zn²⁺ ions per molecule, yielding 335 mA h g⁻¹ [s:007][s:012].

2. **Electrostatic potential mapping identifies carbonyl oxygen as the active site.** DFT calculations with ESP mapping on the van der Waals surface showed that regions near carbonyl groups have more negative ESP values, making them the preferred sites for Zn²⁺ uptake during discharge [s:012]. The optimized C4Q–Zn configurations confirmed Zn–O coordination distances consistent with carbonyl oxygen binding [s:013].

3. **Operando spectroscopy confirms carbonyl redox mechanism.** In situ ATR-FTIR showed the carbonyl stretching vibration at ~1650 cm⁻¹ declining during discharge and recovering during charge, directly proving Zn²⁺ reacts with carbonyl groups [s:014]. In situ Raman spectra at ~1670 cm⁻¹ (C=O bond) showed the same reversible evolution [s:014]. The CH₂ connecting-benzquinone-unit peak at ~1300 cm⁻¹ remained unchanged, confirming the scaffold is stable [s:014].

4. **Nafion membrane solves the dissolution bottleneck.** In situ UV-vis spectroscopy revealed that batteries with Nafion showed nearly unchanged spectra and clear electrolyte after cycling, proving dissolution suppression [s:019]. Without Nafion, the electrolyte turned light yellow with growing UV-vis absorption peaks from soluble C4Q₂ₓ⁻ discharge products, confirmed by NMR of D₂O-based electrolyte [s:019]. The Nafion membrane's Zn²⁺ transmission number of 0.83 (calculated from membrane potential measurements) confirmed high cation selectivity [s:026][s:027].

5. **Diffusion-controlled kinetics enable high-rate performance.** CV peak current scaled linearly with the square root of scan rate, confirming Zn²⁺ uptake/removal is diffusion-controlled [s:011]. This diffusion-limited process, combined with the membrane's fast Zn²⁺ transport, enabled stable cycling at 500 mA g⁻¹ with 87% retention over 1000 cycles [s:003][s:011].

## 5. Concrete Walkthrough / Core Equation

The specific capacity of a battery electrode is determined by the number of electrons transferred per formula unit, the molar mass, and Faraday's constant. For C4Q, each Zn²⁺ ion insertion involves two-electron transfer, and one Zn²⁺ with two-electron transfer generates a specific capacity of 112 mA h g⁻¹ [s:009]. The full capacity of 335 mA h g⁻¹ corresponds to uptake of approximately three Zn²⁺ ions (3 × 112 = 336 ≈ 335 mA h g⁻¹) [s:009][s:003]. We verify this arithmetic identity below.

```python
# [d:toy_check]
import numpy as np

# Faraday constant in C/mol
F = 96485.0  # C/mol

# Molar mass of C4Q (from elemental analysis: C 69.91%, H 3.49%, density 1.6 g/cm3)
# Molecular formula from ESI-MS: [M] = 480.4 g/mol [s:023]
M_C4Q = 480.4  # g/mol

# Specific capacity per Zn2+ with 2-electron transfer [s:009]
# Formula: capacity = n_electrons * F / (3.6 * M)  in mA h / g
n_electrons_per_Zn = 2
cap_per_Zn = n_electrons_per_Zn * F / (3.6 * M_C4Q)  # mA h / g

# Verify: one Zn2+ gives ~112 mA h/g
assert abs(cap_per_Zn - 112.0) < 1.0, f"Per-Zn capacity {cap_per_Zn:.1f} != 112"

# Three Zn2+ ions should give ~335 mA h/g
cap_3Zn = 3 * cap_per_Zn
assert abs(cap_3Zn - 335.0) < 2.0, f"3-Zn capacity {cap_3Zn:.1f} != 335"

print(f"Capacity per Zn2+: {cap_per_Zn:.1f} mA h/g")
print(f"Capacity for 3 Zn2+: {cap_3Zn:.1f} mA h/g")
```
The computed value of ~112 mA h g⁻¹ per Zn²⁺ and ~336 mA h g⁻¹ for three Zn²⁺ ions matches the reported 335 mA h g⁻¹, confirming the stoichiometry [d:toy_check][s:009].

## 6. Verification & Where It Breaks

The authors verified the carbonyl redox mechanism through three independent operando spectroscopic techniques: ATR-FTIR (carbonyl peak at ~1650 cm⁻¹ reversibly diminishes and recovers), Raman (C=O peak at ~1670 cm⁻¹), and UV-vis (dissolution products tracked in real time) [s:014][s:019]. The Nafion membrane's Zn²⁺ selectivity was independently quantified via membrane potential measurements yielding a transmission number of 0.83 [s:026][s:027]. Symmetric Zn/Nafion/Zn cells demonstrated 800 hours of stable plating/stripping with only 70 mV voltage gap, confirming the membrane does not impede Zn²⁺ transport [s:016]. However, the system has clear limitations. In pouch cells with high zinc utilization (~50%), capacity fading began within 10 cycles, indicating that zinc anode protection at high utilization remains unsolved [s:018]. The energy density of ~80 Wh kg⁻¹ by total pouch mass, while exceeding lead-acid (~40 Wh kg⁻¹), is still modest for practical applications [s:018]. The flat ~1.0 V operating voltage is safe but low compared to lithium-ion systems. The authors also noted that a fourth Zn²⁺ uptake occurs at a much lower potential, suggesting the practical three-Zn²⁺ capacity may not be the theoretical maximum [s:021]. The approach was demonstrated with C4Q specifically; while other calixquinones (calix[6]quinone, calix[8]quinone) were noted as potentially promising, only C4Q was fully characterized in the aqueous ZB configuration [s:021].
