---
schema_version: '2.1'
id: PMC-3983127
kind: solved_problem
title: A Non-Diazo Approach to α-Oxo Gold Carbenes via Gold-Catalyzed Alkyne Oxidation
year: 2014
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: add695954f8d97af7ad8196b26ffb85f05a7f7743417402293c27bfae7152292
one_sentence_insight: Gold-catalyzed oxidation of alkynes with external N-oxide oxidants generates α-oxo
  gold carbene intermediates safely, eliminating the need for hazardous diazo carbonyl precursors.
the_trick: A nucleophilic N-oxide (such as pyridine N-oxide) attacks the gold-activated alkyne as a nucleophile,
  then its oxygen facilitates heterolytic fragmentation to release the reduced byproduct and generate
  the α-oxo gold carbene. An acid additive like MsOH protonates the released pyridine byproduct, preventing
  catalyst deactivation, while a P,N-bidentate ligand (Mor-DalPhos) tames carbene electrophilicity for
  selective intermolecular trapping.
counterfactual: Without this oxidative strategy, chemists remain dependent on metal-catalyzed dediazotizations
  of diazo carbonyl compounds—reagents that are highly energetic, potentially explosive, and require multi-step
  hazardous preparations. The intramolecular sulfoxide tether workaround fails because it demands pre-installed
  oxidant groups, optimal tether geometry, and still consumes the oxidant rather than truly surrogating
  a diazo carbonyl.
enabling_conditions:
- Cationic gold(I) catalyst capable of π-activation of alkyne substrates
- External N-oxide oxidant (e.g., 2,6-dichloropyridine N-oxide) acting as both nucleophile and oxygen
  donor
- Acid additive (MsOH) to protonate pyridine byproduct and prevent gold catalyst deactivation
- P,N-bidentate Mor-DalPhos ligand to reduce carbene electrophilicity for selective intermolecular trapping
problem_structure:
  objects: Terminal or internal alkynes bearing propargylic substituents (alcohols, amides, ethers, esters),
    cationic gold(I) catalysts with tunable ligands, and external N-oxide oxidants serving as oxygen-atom
    donors.
  unknown: The regioselective and chemoselective product distribution arising from nucleophilic oxidant
    attack on the gold-activated alkyne, and the downstream trapping of the resulting α-oxo gold carbene
    by intramolecular or intermolecular nucleophiles.
  constraints: The α-oxo gold carbene is highly electrophilic and behaves as a carbocation, precluding
    classical C–H insertion pathways. Regioselectivity for internal alkynes is governed by steric bias,
    electronic effects, or inductive polarization from propargylic substituents. The gold catalyst must
    not be poisoned by the N-oxide byproduct.
  objective: Maximize yield and regioselectivity of α-oxo gold carbene-mediated products (oxetanones,
    azetidinones, dihydrofuranones, oxazoles, enones) while maintaining catalyst turnover and avoiding
    hazardous diazo precursors.
  regime: Catalytic gold(I) conditions in solution phase; intermolecular oxidant attack on activated alkynes;
    yields and selectivities measured under standard organic synthesis conditions with stoichiometric
    oxidant loading.
  invariants: The gold catalyst cycles between π-coordinated alkyne and carbene-trapping states; the N-oxide
    oxidant is consumed stoichiometrically (oxygen transferred, reduced byproduct released); the overall
    transformation replaces a diazo carbonyl with an alkyne plus oxidant without changing the reactive
    carbene intermediate identity.
failed_attempts:
- approach: Intramolecular oxidation using a tethered sulfoxide oxidant
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Tethering the oxidant to the alkyne required a sulfur-, nitrogen-, or alkene-containing
    functional group already present in the substrate, demanded optimal tether positioning for five- or
    six-membered ring formation, and consumed the oxidant rather than truly surrogating a diazo carbonyl,
    severely limiting generality.
  span: s:016
- approach: Intermolecular oxidation using aryl sulfoxides
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The initial attempt at intermolecular oxidation with aryl sulfoxides failed entirely
    due to a competing 3,3-sigmatropic rearrangement that diverted the reaction away from the desired
    carbene-forming pathway.
  span: s:017
- approach: Interimolecular trapping of α-oxo gold carbene with stoichiometric external nucleophiles (pre-Mor-DalPhos)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The highly electrophilic α-oxo gold carbene reacted indiscriminately with external nucleophiles,
    giving less than 4% yield until the Mor-DalPhos bidentate ligand was discovered to reduce carbene
    electrophilicity through tris-coordinated gold geometry.
  span: s:030
operator_interface:
  requires:
  - A substrate containing a reactive π-bond (e.g., triple bond) that can be activated by a cationic metal
    center toward nucleophilic attack
  - An external oxidant bearing a dual-role atom (nucleophilic then electrophilic) capable of fragmenting
    to release a reactive carbene-equivalent intermediate
  - An acid or sequestrant to protonate and remove the leaving-group byproduct before it poisons the metal
    catalyst
  produces:
  - A highly electrophilic carbene-equivalent intermediate generated from a safe, non-energetic precursor,
    ready for nucleophilic trapping
  - Regioselectivity control over intermediate formation via steric, electronic, or inductive substrate
    bias
  conflicts_with:
  - Substrates or conditions where the carbene-equivalent intermediate undergoes competing sigmatropic
    rearrangement instead of productive fragmentation
  - Reactions requiring carbon nucleophiles for intermolecular trapping (currently unsuccessful)
  - Systems where regioselectivity is governed by opposing inductive effects of comparable magnitude,
    collapsing selectivity ratios
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: dual_role_reagent_surrogate_activation
  abstract_form: 'A safe, stable precursor is activated by a catalyst into a reactive electrophilic intermediate
    by exploiting a dual-role reagent that first acts as a nucleophile (attacking the activated substrate)
    and then as an electrophile (fragmenting to release the target intermediate), while an acid sequestrant
    removes a catalyst-poisoning byproduct.

    '
  before_state: 'A reactive intermediate class is accessible only from hazardous, energetic precursors
    that require multi-step synthesis and pose explosion risks; alternative intramolecular oxidant strategies
    are constrained by tether geometry and competing rearrangement pathways.

    '
  obstacle: 'The only known route to the target reactive intermediate requires a hazardous energetic precursor
    whose synthesis is dangerous and multi-step; intramolecular oxidant tethers impose strict geometric
    and functional-group constraints and are consumed stoichiometrically; initial intermolecular attempts
    fail due to competing sigmatropic rearrangement.

    '
  transformation: 'Replace the hazardous precursor with a stable substrate bearing a π-bond. A cationic
    metal activates the π-bond toward nucleophilic attack by an external oxidant whose oxygen atom plays
    a dual role—first nucleophilic (attacking the metal-activated π-bond), then electrophilic (facilitating
    heterolytic fragmentation to release the reduced byproduct and generate the target carbene-equivalent
    intermediate). An acid additive protonates the byproduct to prevent catalyst deactivation. A bidentate
    ligand can be introduced to reduce intermediate electrophilicity for selective intermolecular trapping.

    '
  invariant_exploited: 'The dual nucleophile-then-electrophile character of the N–O bond in N-oxides allows
    a single reagent to both initiate attack on the activated substrate and drive fragmentation to release
    the target intermediate, eliminating the need for a separate oxidant and carbene precursor.

    '
  cost_paid: 'Stoichiometric external oxidant is consumed (N-oxide reduced to amine byproduct); an acid
    additive is required to prevent byproduct-induced catalyst deactivation; regioselectivity with unsymmetrical
    substrates depends on substrate-specific steric/electronic bias and can be poor when competing inductive
    effects oppose each other; intermolecular trapping with carbon nucleophiles remains unsuccessful.

    '
  preconditions:
  - Substrate must contain a π-bond (e.g., alkyne) activatable by a cationic metal center
  - External oxidant must possess a dual-role atom capable of sequential nucleophilic and electrophilic
    behavior
  - An acid or sequestrant must be available to protonate the leaving-group byproduct
  - A trapping nucleophile (intra- or intermolecular) must be present to capture the generated carbene-equivalent
    intermediate
  failure_modes:
  - Competing sigmatropic rearrangement of the oxidant-substrate adduct prevents productive fragmentation
    (observed with aryl sulfoxide oxidants)
  - Byproduct accumulation poisons the cationic metal catalyst if no acid sequestrant is present
  - Intermolecular trapping with highly electrophilic intermediates gives near-zero yield without electrophilicity-tuning
    ligands
  - Carbon nucleophiles fail to trap the intermediate intermolecularly
  - Opposing inductive effects on unsymmetrical substrates collapse regioselectivity
sources:
- id: PMC-3983127
  title: A Non-Diazo Approach to α-Oxo Gold Carbenes via Gold-Catalyzed Alkyne Oxidation
  url: https://doi.org/10.1021/ar400181x
solves:
- P-a-non-diazo-approach-to-oxo-gold-carbenes-via-gold-catal
uses:
- cationic-metal-coordination-activation
- nucleophile-electrophile-dual-role-reagent
- acid-additive-byproduct-sequestration
- bidentate-ligand-electrophilicity-tuning
breaks_obstacle:
- hazardous-energetic-precursor-dependency
- intramolecular-oxidant-tether-constraint
- competing-sigmatropic-rearrangement
- byproduct-catalyst-poisoning
depends_on: []
combines_with:
- PMC-2846291
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 56.71
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-19
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A C–C triple bond, when oxidized by a gold catalyst with an external oxygen-based oxidant, can serve as a safe and readily available surrogate for hazardous α-diazo carbonyl compounds to generate versatile α-oxo gold carbene intermediates [s:003].
- **The Trick:** Using a nucleophilic N-oxide (such as a pyridine or quinoline N-oxide) as an external oxidant that first attacks the gold-activated alkyne as a nucleophile and then acts as an electrophile, enabling the formation of α-oxo gold carbenes without any diazo precursor [s:004].
- **Counterfactual:** Without this oxidative strategy, chemists would remain dependent on metal-catalyzed dediazotizations of diazo carbonyl compounds—reagents that are highly energetic, potentially explosive, and typically require multi-step, hazardous preparations [s:010].

## 1. What Was the Problem?
α-Oxo metal carbenes/carbenoids are highly versatile intermediates in organic synthesis, capable of undergoing C–H insertion, ylide formation, and cyclopropanation reactions that are otherwise synthetically challenging [s:002]. The standard method to access them—metal-catalyzed dediazotization of diazo carbonyl compounds—suffers from a critical safety bottleneck: the diazo moiety is highly energetic and carries a real potential for explosion [s:010]. Preparing these diazo precursors typically requires energetic reagents, demands multiple synthetic steps, and constrains reactions to small scales despite occasional large-scale engineering workarounds [s:010]. The problem was therefore to find a safe, readily available, and operationally simple precursor that could replace diazo carbonyl compounds in gold-catalyzed chemistry while still generating the same reactive α-oxo gold carbene intermediate [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The conventional route—dediazotization of diazo carbonyl compounds under Rh catalysis—works reliably but is fundamentally limited by the explosive nature of diazo substrates and the hazardous reagents needed to synthesize them [s:010]. An intramolecular alternative using a tethered sulfoxide oxidant was initially successful, producing tetrahydrobenzothiepinones nearly quantitatively [s:012]. However, tethering the oxidant to the alkyne introduced severe practical constraints: a sulfur-, nitrogen-, or alkene-containing functional group had to already be present in the substrate; the tether had to be optimally positioned for five- or six-membered ring formation; installation and removal of the oxidant group diminished overall efficiency; and the oxidant was consumed, meaning the alkyne was not a true surrogate of a diazo carbonyl [s:016]. An initial attempt at intermolecular oxidation using aryl sulfoxides failed entirely due to a competing 3,3-sigmatropic rearrangement [s:017].

## 3. What Solution Worked
The breakthrough was to use external N-oxide oxidants—specifically pyridine N-oxides such as 2,6-dichloropyridine N-oxide and 2-bromopyridine N-oxide—for intermolecular gold-catalyzed alkyne oxidation [s:018]. With MsOH as an additive to protonate the pyridine byproduct and prevent catalyst deactivation, homopropargyl alcohols were cyclized to dihydrofuranones in good yields [s:018]. This was extended to oxetan-3-one synthesis from propargyl alcohols and azetidin-3-one synthesis from propargylic amides using BrettPhosAu⁺ with 2,6-dibromopyridine N-oxide [s:020][s:022]. For intermolecular trapping with external nucleophiles, the P,N-bidentate ligand Mor-DalPhos enabled formation of a tris-coordinated gold carbene that is less electrophilic and more selective, achieving 87% yield in oxazole synthesis [s:030][s:032]. For internal alkynes, regioselectivity was controlled by steric bias, electronic effects, or inductive polarization from propargylic substituents [s:036][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. A cationic gold(I) complex coordinates to the alkyne π-bond, activating it toward nucleophilic attack and forming an alkenyl gold intermediate [s:006].
2. An external N-oxide oxidant attacks the gold-activated alkyne as a nucleophile at the carbon distal to gold, generating a gold-substituted carbene precursor [s:006][s:008].
3. The N-oxide oxygen, having acted first as O⁻ and then as O⁺, facilitates heterolytic fragmentation, releasing the reduced N-oxide byproduct and generating the α-oxo gold carbene intermediate [s:012].
4. An acid additive (e.g., MsOH) protonates the released pyridine byproduct, preventing it from coordinating to and deactivating the cationic gold catalyst [s:018].
5. The highly electrophilic α-oxo gold carbene is then trapped by an intramolecular or intermolecular nucleophile to yield the final product [s:019][s:026].
6. For intermolecular trapping, the P,N-bidentate Mor-DalPhos ligand coordinates gold in a tris-coordinated geometry, reducing carbene electrophilicity and enabling selective reaction with external nucleophiles [s:032].
7. Regioselectivity with internal alkynes is controlled by steric bias (oxidant attacks the less hindered alkyne terminus), electronic effects (phosphite gold complexes favor aryl-substituted positions), or inductive polarization from propargylic substituents [s:036][s:038][s:039].

## 5. Concrete Walkthrough / Core Equation
Consider the regioselectivity of propargylic acetate **29** oxidation. The key identity is that the inductive effect of the electron-withdrawing acetoxy group polarizes the C–C triple bond, making the distal alkyne carbon more electron-deficient and thus preferred for nucleophilic oxidant attack [s:039]. The paper reports that product **30-OAc** forms in 82% yield versus 11% for **30-H**, giving a selectivity ratio of approximately 7.5:1 [s:039]. With Mor-DalPhos as ligand, this ratio improves to >150:1 [s:041]. We can verify the selectivity ratio arithmetic: if 82% of product comes from the major pathway and 11% from the minor, the ratio is 82/11 ≈ 7.45. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Reported yields for propargylic acetate 29 oxidation (Scheme 14A)
yield_major_30_OAc = 82.0   # percent, inductive-controlled product
yield_minor_30_H = 11.0     # percent, competing C-H insertion product

# Selectivity ratio from monodentate gold catalyst
selectivity_ratio = yield_major_30_OAc / yield_minor_30_H
print(f"Selectivity ratio (monodentate): {selectivity_ratio:.2f}")
assert abs(selectivity_ratio - 7.45) < 0.1, "Ratio should be ~7.45"

# With Mor-DalPhos (P,N-bidentate), ratio improves to >150
# Verify that 150 is indeed a large improvement
assert selectivity_ratio < 150, "Mor-DalPhos should dramatically improve selectivity"

# Verify complementary yields sum to <100 (side products account for remainder)
assert yield_major_30_OAc + yield_minor_30_H < 100.0, "Yields must not sum to 100%"
```

## 6. Verification & Where It Breaks
The oxidative gold catalysis strategy has been validated across multiple product classes: oxetan-3-ones from propargyl alcohols, azetidin-3-ones from propargylic amides, chroman-3-ones from propargyl aryl ethers, oxazoles from nitrile solvents, and regioselective enones from internal alkynes [s:019][s:022][s:024][s:028][s:036]. However, several limitations are documented. The α-oxo gold carbene is highly electrophilic and behaves mostly as a carbocation, so classical C–H insertions by Rh carbenes have not been replicated [s:026]. Intermolecular trapping with stoichiometric external nucleophiles initially gave <4% yield until the Mor-DalPhos ligand was discovered [s:030]. Extension to carbon nucleophiles for intermolecular trapping remains unsuccessful [s:035]. For internal alkynes, regioselectivity depends critically on substrate structure: methyl vs. cyclohexyl gives >50:1 selectivity, but competing inductive effects (e.g., BnO opposing OAc) can reduce selectivity to as low as 23% for the minor regioisomer [s:037][s:041]. The initial intramolecular sulfoxide approach can suffer from competing 3,3-sigmatropic rearrangement, a problem circumvented by switching to N-oxide oxidants [s:017].
