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
one_sentence_insight: Pyridine N-oxide oxidants replace hazardous diazo carbonyl precursors
  by delivering oxygen to gold-activated alkynes, generating α-oxo gold carbenes under
  mild intermolecular conditions.
the_trick: 'Pyridine or quinoline N-oxides act as dual-role oxidants: the N-oxide
  oxygen first attacks the gold-activated alkyne as a nucleophile, then promotes heterolytic
  fragmentation as an electrophile to release the α-oxo gold carbene. A bidentate
  P,N-ligand (Mor-DalPhos) further tames the carbene''s electrophilicity by forming
  a tris-coordinated gold complex that resists solvent interference and enables selective
  intermolecular trapping.'
counterfactual: Without external N-oxide oxidants, only intramolecular tethered sulfoxides
  could deliver oxygen, requiring mandatory installation and removal steps that severely
  limit synthetic flexibility and fail for intermolecular transformations. Without
  the bidentate ligand, the α-oxo gold carbene's extreme electrophilicity causes abysmal
  yields (<4%) from competing solvent or uncontrolled nucleophile capture.
enabling_conditions:
- Pyridine or quinoline N-oxide as external oxygen donor (2,6-dichloropyridine N-oxide
  or 2-bromopyridine N-oxide)
- MsOH (2 equiv) additive to protonate pyridine byproduct and prevent gold catalyst
  deactivation
- Mor-DalPhos P,N-bidentate ligand for tris-coordinated gold carbene formation in
  intermolecular trapping
- Cationic gold(I) catalyst (Ph3PAu+ or IPrAuNTf2) for alkyne π-bond activation
- Ambient or controlled low temperature (−20 °C for regioselectivity with internal
  alkynes)
problem_structure:
  objects: Terminal or internal alkynes bearing propargylic hydroxyl or ester groups,
    gold(I) catalysts, pyridine/quinoline N-oxide oxidants, and optional bidentate
    phosphine-nitrogen ligands.
  unknown: The regioselective and chemoselective generation of α-oxo gold carbene
    intermediates from alkynes, and their downstream transformation into oxetan-3-ones,
    dihydrofuranones, oxazoles, or other trapped products.
  constraints: The C–C triple bond must be activated by cationic gold(I) coordination;
    the N-oxide must serve as both nucleophilic and electrophilic oxygen donor; the
    gold carbene's extreme electrophilicity demands ligand-controlled attenuation
    for intermolecular selectivity; regioselectivity for internal alkynes depends
    on inductive polarization or steric bias.
  objective: Replace explosive diazo carbonyl precursors with safe alkyne/N-oxide
    combinations while achieving high yields and regioselectivity across terminal
    and internal alkyne substrates.
  regime: Ambient to sub-ambient temperature gold(I) catalysis in solution; applies
    to substrates where alkyne polarization can be controlled by substituents or ligand
    sterics.
  invariants: Gold(I) remains in the +1 oxidation state throughout the catalytic cycle;
    the N-oxide oxygen is transferred stoichiometrically to the alkyne carbon; the
    pyridine byproduct is generated in equimolar amount and must be sequestered to
    avoid catalyst poisoning.
failed_attempts:
- approach: Intramolecular alkyne oxidation using tethered sulfoxides
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The tethered sulfoxide approach required a sulfur/nitrogen/alkene
    functional group to be pre-installed and optimally positioned for five- or six-membered
    cyclic intermediates, and installation/removal of the oxygen-delivering group
    diminished overall efficiency unless it was part of the final target molecule.
  span: s:016
- approach: Intermolecular oxidation using aryl sulfoxides
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Aryl sulfoxides underwent facile competing 3,3-sigmatropic rearrangement
    instead of the desired oxygen transfer to the gold-activated alkyne, completely
    diverting the reaction pathway.
  span: s:017
- approach: Intermolecular trapping of α-oxo gold carbenes with stoichiometric external
    nucleophiles
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The strong electrophilicity of α-oxo gold carbenes posed a stern
    challenge to intermolecular trapping, with stoichiometric external nucleophiles
    yielding abysmal results below 4% due to uncontrolled reactivity and solvent interference.
  span: s:030
operator_interface:
  requires:
  - A substrate with an unsaturated bond (alkyne) that can be activated by a cationic
    metal center toward nucleophilic attack
  - A dual-role oxidant bearing both nucleophilic and electrophilic character (e.g.,
    N-oxide with O⁻/O⁺ ambiphilicity)
  - A bidentate or sterically tuned ligand system capable of modulating the electrophilicity
    of the resulting reactive intermediate
  - An acid co-additive to protonate and remove a leaving-group byproduct that would
    otherwise deactivate the catalyst
  produces:
  - A highly electrophilic carbene-equivalent intermediate generated intermolecularly
    from an unsaturated bond and an external oxidant, without requiring a hazardous
    pre-functionalized precursor
  - Regioselective functionalization of unsymmetrical substrates when inductive or
    steric polarization is present on the substrate
  conflicts_with:
  - Substrates lacking inductive or steric bias on unsymmetrical bonds (regioselectivity
    collapses)
  - Reactions requiring true carbene character (e.g., C–H insertion) rather than carbocation-like
    electrophilic behavior
  - Carbonucleophile trapping of the generated intermediate (remains unsuccessful)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: ambiphilic_oxidant_dual_role_activation
  abstract_form: 'A single ambiphilic reagent first acts as a nucleophile attacking
    a metal-activated unsaturated bond, then switches role to an electrophile promoting
    heterolytic fragmentation, generating a reactive intermediate from a previously
    inert substrate without requiring a pre-functionalized hazardous precursor.

    '
  before_state: 'An unsaturated bond (alkyne) coordinated to a cationic metal center,
    plus an external ambiphilic oxidant with both nucleophilic and electrophilic sites,
    in solution with a spectator byproduct that can poison the catalyst.

    '
  obstacle: 'The reactive intermediate class (α-oxo carbene equivalent) was accessible
    only via hazardous pre-functionalized precursors (diazo compounds) or via intramolecular
    oxidant tethers requiring strict geometric positioning and additional installation/removal
    steps; intermolecular alternatives failed due to competing rearrangements or excessive
    electrophilicity causing unselective side reactions.

    '
  transformation: 'The ambiphilic oxidant attacks the metal-activated unsaturated
    bond through its nucleophilic site, forming an adduct; the same oxidant then promotes
    heterolytic fragmentation through its electrophilic site, releasing the leaving
    group and generating the reactive carbene-equivalent intermediate at the substrate
    terminus. A bidentate ligand tunes the coordination sphere to moderate intermediate
    electrophilicity, and an acid additive protonates the leaving-group byproduct
    to prevent catalyst deactivation.

    '
  invariant_exploited: 'The ambiphilic (nucleophilic-then-electrophilic) duality of
    the N-oxide oxygen atom within a single reagent, enabling a two-step mechanistic
    sequence (attack → fragmentation) without requiring two separate reagents or a
    pre-installed oxidant tether.

    '
  cost_paid: 'Stoichiometric consumption of the N-oxide oxidant (not catalytic in
    oxidant); generation of a pyridine byproduct requiring acid-mediated removal;
    restriction to oxygen-nucleophilic/electrophilic ambiphilic reagents; inability
    to trap the intermediate with carbon nucleophiles; intermediate behaves as a carbocation
    rather than a true carbene, precluding certain reaction classes (e.g., C–H insertion).

    '
  preconditions:
  - Substrate must contain an unsaturated bond activatable by cationic metal coordination
  - Oxidant must possess both nucleophilic and electrophilic character within the
    same molecular framework
  - A bidentate or sterically encumbering ligand must be available to modulate intermediate
    electrophilicity when intermolecular trapping is desired
  - An acid co-additive must be compatible with the reaction conditions to protonate
    and remove the leaving-group byproduct
  failure_modes:
  - Regioselectivity collapses when opposing inductive effects on an unsymmetrical
    substrate cancel each other out
  - Carbon nucleophiles fail to trap the generated intermediate
  - The intermediate exhibits carbocation-like (not true carbene) reactivity, preventing
    C–H insertion pathways
  - Substrates with non-stabilized tertiary alcohol tethers decompose under the acidic
    conditions required for byproduct removal
  - Competing sigmatropic rearrangement pathways can divert the oxidant adduct when
    the wrong oxidant class is used
sources:
- id: PMC-3983127
  title: A Non-Diazo Approach to α-Oxo Gold Carbenes via Gold-Catalyzed Alkyne Oxidation
  url: https://doi.org/10.1021/ar400181x
solves:
- P-a-non-diazo-approach-to-oxo-gold-carbenes-via-gold-catal
uses: []
breaks_obstacle:
- hazardous-diazo-precursor-dependency
- intramolecular-oxidant-positioning-constraint
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d3d988e205f1
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 58.49
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Gold-catalyzed intermolecular alkyne oxidation using N-oxide oxidants generates α-oxo gold carbenes from readily available alkynes, replacing hazardous diazo carbonyl precursors entirely [s:003].
- **The Trick:** Pyridine/quinoline N-oxides serve as dual-role oxidants—first acting as nucleophiles attacking the gold-activated alkyne, then as electrophiles promoting heterolytic fragmentation to release the α-oxo gold carbene intermediate [s:004].
- **Counterfactual:** Without external N-oxide oxidants, intramolecular tethered sulfoxides were required, severely limiting synthetic flexibility due to mandatory oxidant installation and removal steps [s:016].

## 1. What Was the Problem?
α-Oxo gold carbenes are highly versatile intermediates enabling C–H insertion, ylide formation, and cyclopropanation reactions that are synthetically challenging by other means [s:002]. The standard method—metal-catalyzed dediazotization of diazo carbonyl compounds—suffers from severe safety hazards due to the explosive nature of diazo moieties [s:010]. These hazardous substrates require small-scale operations despite industrial demand, and their preparation typically demands energetic reagents and multiple synthetic steps unless the methylene group is fairly acidic [s:010]. Rhodium catalysis permits enantioselective transformations but remains constrained by substrate hazards [s:010]. The field needed a safe surrogate that could replace diazo carbonyl compounds while maintaining reactivity toward valuable transformations [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Intramolecular alkyne oxidation using tethered sulfoxides worked but created four critical limitations: (1) a sulfur/nitrogen/alkene functional group must be present to deliver oxygen, (2) the oxidant must be optimally positioned for five- or six-membered cyclic intermediates, (3) installation and removal of the oxygen-delivering group diminishes overall efficiency unless it's part of the final target, and (4) the C–C triple bond is not a true diazo surrogate because the oxidant is reduced in the process [s:016]. Initial attempts at intermolecular oxidation using aryl sulfoxides failed due to facile competing 3,3-sigmatropic rearrangement [s:017]. The strong electrophilicity of α-oxo gold carbenes posed a stern challenge to intermolecular trapping, with stoichiometric external nucleophiles yielding abysmal results (<4% yield) [s:030].

## 3. What Solution Worked
Pyridine N-oxides—particularly 2,6-dichloropyridine N-oxide and 2-bromopyridine N-oxide—served as effective external oxidants for gold catalysis at ambient temperature [s:018]. With MsOH (2 equiv) as an additive to protonate the pyridine byproduct and prevent gold catalyst deactivation, dihydrofuranone products formed in good yields from homopropargyl alcohols [s:018]. For intermolecular trapping with external nucleophiles, Mor-DalPhos, a P,N-bidentate ligand, enabled 87% yield of 2,4-disubstituted oxazoles from primary amides [s:030]. The ligand's bidentate nature allows tris-coordinated gold carbene formation, reducing electrophilicity and minimizing solvent interference [s:032]. For internal alkynes, regioselectivity was controlled through steric bias (IPrAuNTf₂ with 8-isopropylquinoline N-oxide at −20 °C) or inductive effects from propargylic acetates [s:036][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Cationic gold(I) coordinates to the alkyne π bond, promoting nucleophilic attack at the C–C triple bond and forming an alkenyl gold intermediate [s:006].
2. The N-oxide oxygen acts first as a nucleophile (O⁻) attacking the gold-activated alkyne, then as an electrophile (O⁺) promoting heterolytic fragmentation [s:012].
3. Gold-promoted heterolytic fragmentation generates the α-oxo gold carbene intermediate at the alkyne terminus [s:012].
4. MsOH protonates the pyridine byproduct to prevent coordination-based deactivation of Ph₃PAu⁺ catalyst [s:018].
5. For intermolecular trapping, Mor-DalPhos coordinates as a P,N-bidentate ligand, forming a tris-coordinated gold carbene that is less electrophilic and more selective [s:032].
6. The additional nitrogen coordination stabilizes the gold carbene through DFT-verified coordination (Au–N distance 2.930 Å in bis-coordinated form) [s:033].
7. With internal alkynes bearing propargylic acetates, inductive polarization directs oxidant attack to the distal alkyne end, achieving >82% regioselectivity for enone 30-OAc over 30-H [s:039].
8. The electron-withdrawing acetoxy group polarizes the C–C triple bond as revealed by natural charges calculated at B3LYP/6-31G* level [s:039].

## 5. Concrete Walkthrough / Core Equation
Consider the regioselectivity ratio for propargylic acetate 29 oxidation: with standard catalysts, enones 30-H and 30-OAc formed in 11% and 82% yield respectively [s:039]. With Mor-DalPhos ligand, the 30-OAc/30-H ratio improved to >150 [s:041]. This represents a selectivity enhancement factor calculable from the yield ratio. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Standard catalyst yields from [s:039]
yield_30H_standard = 11.0  # percent
yield_30OAc_standard = 82.0  # percent

# Calculate selectivity ratio for standard conditions
selectivity_standard = yield_30OAc_standard / yield_30H_standard

# Mor-DalPhos achieves >150 ratio per [s:041]
selectivity_mor_dalphos_lower_bound = 150.0

# Calculate enhancement factor (minimum)
enhancement_factor = selectivity_mor_dalphos_lower_bound / selectivity_standard

# Verify the calculation
assert abs(selectivity_standard - 7.4545) < 0.01, f"Standard selectivity: {selectivity_standard}"
assert enhancement_factor > 20.0, f"Enhancement factor: {enhancement_factor}"
print(f"Standard selectivity: {selectivity_standard:.2f}")
print(f"Enhancement factor: {enhancement_factor:.1f}x")
```

## 6. Verification & Where It Breaks
The oxidative strategy was verified through oxetan-3-one formation from propargyl alcohols, where the highly strained small ring permits reasonable exclusion of alternative mechanisms [s:019]. Both secondary alcohols with terminal alkynes and tertiary alcohols with electron-withdrawing groups at the alkyne terminus afforded oxetan-3-ones in acceptable to good yields [s:020]. The method fails with nonsubstituted tertiary alcohols under acidic conditions due to instability [s:020]. For internal alkynes, regioselectivity breaks down when opposing inductive effects cancel: product 31 showed only 23% yield for the oxidative regioisomer due to attenuated polarization by the BnO group [s:041]. Intermolecular trapping with carbonucleophiles remains unsuccessful [s:035]. The α-oxo gold carbene behaves mostly as a carbocation rather than a true carbene, preventing C–H insertions achieved with Rh carbenes [s:026]. Chloride abstraction from 1,2-dichloroethane solvent under acidic conditions demonstrates the strong electrophilicity [s:026].
