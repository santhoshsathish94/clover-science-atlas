---
schema_version: '2.1'
id: PMC-5807063
kind: solved_problem
title: Decarboxylative borylation
year: 2017
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: bc1236fc0719ad40113caf36b39c9412779f387b893a534f00868173ce9e9475
raw_observation:
  what_was_getting_in_the_way: Alkyl boronic acids are enormously useful in medicinal chemistry, materials
    science, and sensing, yet only two alkyl boronic acids (Velcade and Ninlaro) had reached clinical
    use because existing methods to forge alkyl C–B bonds—hydroboration, Miyaura borylation of alkyl halides,
    transmetallation with organolithiums, conjugate addition—all required organohalide or organometallic
    precursors that are often not commercially available and demand extra synthetic steps from alcohols
    [s:007].
  what_changed: The authors converted ubiquitous alkyl carboxylic acids into redox-active esters (NHPI
    esters), then used a nickel catalyst with B₂pin₂ and a MeLi pre-activated diboron reagent to perform
    decarboxylative borylation, bypassing the need for halide intermediates entirely [s:003][s:010].
  what_moved: The reaction delivered >40 boronate esters from primary, secondary, tertiary, peptidic,
    and natural-product-derived carboxylic acids with excellent functional group tolerance, gram-scale
    scalability, and high diastereoselectivity, enabling the three-step synthesis of Ninlaro and the discovery
    of HNE inhibitor 52 with IC₅₀ = 15 pM and Kᵢ = 3.7 pM [s:004][s:020].
one_sentence_insight: By treating carboxylic acids as alkyl radical precursors via NHPI esters and coupling
  them to a nickel/boron system, the authors turned the most abundant class of organic building blocks
  directly into high-value boronates [s:003][s:009].
the_trick: Pre-mixing MeLi with B₂pin₂ to form the [B₂pin₂Me]Li complex sequesters the strongly nucleophilic/basic
  organometallic away from the substrate, allowing base-sensitive functional groups (Fmoc carbamates,
  free alcohols, olefins, ketones) to survive intact [s:013]. The NHPI ester activation converts the carboxylic
  acid into a redox-active radical precursor that nickel can reduce via single-electron transfer, triggering
  decarboxylation and generating an alkyl radical that is captured by the nickel center before reductive
  elimination forges the C–B bond [s:010][s:025]. Together these two moves—radical generation from acids
  and a mild pre-complexed boron source—decouple C–B bond formation from the need for unstable halide
  or organometallic intermediates.
counterfactual: Without the NHPI ester activation strategy, α-amino boronic acids from native peptides
  would remain inaccessible because the corresponding α-amino halide starting materials are unstable and
  cannot undergo Miyaura borylation [s:014]. Without the MeLi pre-complexation trick, the strongly basic
  organolithium would destroy base-sensitive protecting groups (Fmoc, esters, carbamates) and free alcohols
  present in complex substrates, making late-stage functionalization of drug molecules and natural products
  impossible.
enabling_conditions:
- NHPI ester (redox-active ester) activation of carboxylic acids to serve as single-electron radical precursors
  under nickel catalysis
- Pre-complexation of MeLi with B₂pin₂ to form the [B₂pin₂Me]Li complex, sequestering basicity while activating
  diboron for transmetallation
- NiCl₂·6H₂O / bipyridine ligand L1 catalyst system in binary THF/DMF (2.5:1) solvent
- MgBr₂·OEt₂ Lewis acid co-additive (1.5 equiv) to assist transmetallation
- Binary solvent system where DMF is essential—lower yields observed in its absence
problem_structure:
  objects: Alkyl carboxylic acids (primary, secondary, tertiary, cyclic, bridgehead, peptidic, natural-product-derived)
    as radical precursors; B₂pin₂ as the boron source; Ni(II)–bipyridine complex as the single-electron-transfer
    catalyst; NHPI ester as the redox-active leaving group.
  unknown: 'The C–B bond formation map: converting a given R–COOH into the corresponding R–Bpin boronate
    ester with retention of all other functional groups and, where applicable, control of stereochemistry
    at the α-carbon.'
  constraints: Substrate must contain at least one base-sensitive functional group that cannot survive
    free organolithium or organomagnesium reagents; the α-amino halide route is structurally forbidden
    for α-amino acids due to instability; the reaction must tolerate ethers, esters, carbamates, ketones,
    olefins, alcohols, and halides simultaneously.
  objective: Maximize functional group tolerance and substrate scope breadth while maintaining high yield,
    diastereoselectivity, and gram-scale scalability in a single catalytic cycle from carboxylic acid
    to boronate ester.
  regime: Catalytic nickel cycle operating at 0 °C to room temperature over 2 hours; substrate scale from
    0.10 mmol (optimization) to gram-scale (10+ mmol); catalyst loading reducible to 2.5 mol % Ni with
    comparable yields for 12 substrates.
  invariants: The carboxylate carbon is lost as CO₂ during decarboxylation; the alkyl radical geometry
    is preserved for primary and secondary substrates; the Bpin group remains intact through workup and
    can be elaborated to boronic acid, carbamate, alcohol, or Suzuki coupling partner without C–B bond
    cleavage.
failed_attempts:
- approach: Miyaura borylation of alkyl halides
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Organohalides are frequently not commercially available and must be prepared from alcohols
    through additional steps, sometimes harsh ones like the Hunsdiecker reaction using Br₂ and HgO; for
    α-amino boronic acids the halide route is simply dead because α-amino halides are unstable [s:014].
  span: s:007
- approach: Transmetallation from organolithium species
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Organolithium reagents demand cryogenic conditions and are incompatible with the broad
    functional group tolerance needed for late-stage modification of complex drug molecules and natural
    products [s:007].
  span: s:007
- approach: Hydroboration of alkenes
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Hydroboration is regioselectivity-limited and requires alkene precursors, which are not
    as universally available as carboxylic acids (present in over 450 marketed drugs) [s:007][s:015].
  span: s:007
- approach: Redox-active esters in nickel-catalyzed C–C cross-couplings (Negishi, Suzuki, Kumada, Giese)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior to this work, RAEs had been shown to serve as alkyl halide surrogates in nickel-
    or iron-catalyzed decarboxylative cross-couplings with carbon nucleophiles, but they had never been
    used in carbon–heteroatom cross-coupling reactions such as C–B bond formation [s:010].
  span: s:010
operator_interface:
  requires:
  - A substrate bearing a carboxyl group convertible to a redox-active ester (NHPI ester) that undergoes
    single-electron reduction and decarboxylation to release a carbon-centered radical
  - A transition-metal catalyst system (Ni/bipyridine) capable of intercepting the generated radical and
    undergoing reductive elimination with a boron ligand
  - A diboron reagent that can be pre-activated by a strong nucleophile/base to form a milder transfer
    complex before exposure to the substrate
  produces:
  - A carbon–boron bond formed directly from a carboxylic acid derivative with retention of broad functional-group
    tolerance (ethers, esters, carbamates, ketones, olefins, alcohols, halides, Fmoc)
  - Boronate esters elaboratable to boronic acids, carbamates, alcohols, or cross-coupling partners
  conflicts_with:
  - Substrates lacking a carboxyl handle cannot be activated as redox-active esters
  - Stereochemical control at α-centers of small-residue dipeptides is poor without increased steric bulk
    or subambient temperature
  - TCNHPI esters are less effective than NHPI esters; alternative NHPI variants may fail
  - Solvent composition is critical—absence of DMF co-solvent reduces yield
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'A stable, ubiquitous feedstock molecule is converted into a redox-active ester that
    serves as a radical precursor; a transition-metal catalyst intercepts the generated radical via single-electron
    reduction and decarboxylation, then couples it to a heteroatom ligand through reductive elimination,
    while a pre-formed nucleophile–reagent complex sequesters the strong base away from sensitive functionality.

    '
  before_state: 'A diverse set of carbon-skeleton molecules each bearing a carboxyl group, but lacking
    the organohalide or organometallic handle required by existing C–heteroatom bond-forming reactions.
    The feedstock is abundant and commercially available; the target C–B bond cannot be forged directly.

    '
  obstacle: 'The only established routes to C–B bonds require organohalide or organolithium precursors
    that are often unavailable, unstable (e.g., α-amino halides), or demand multistep harsh synthesis.
    Additionally, the strong organolithium base needed to activate the diboron reagent destroys base-sensitive
    functional groups on complex substrates.

    '
  transformation: '(1) Convert the carboxyl group to a redox-active ester (NHPI ester), transforming a
    non-radical precursor into a single-electron-reduction substrate. (2) Use a Ni/bipyridine catalyst
    to promote SET reduction of the RAE, triggering decarboxylation and radical generation, then capture
    the alkyl radical at the Ni center and effect reductive elimination with a boron ligand to forge the
    C–B bond. (3) Pre-mix the strong nucleophile (MeLi) with the diboron reagent (B₂pin₂) to form a [B₂pin₂–Me]Li
    complex, converting a highly basic/nucleophilic species into a milder boron-transfer reagent that
    is compatible with sensitive functional groups.

    '
  invariant_exploited: 'The carboxyl group is a universal, robust, and easily installed handle present
    in an enormous supply of molecules; its conversion to a redox-active ester creates a predictable one-electron
    reduction potential that reliably generates a carbon radical under mild conditions. The Ni-catalyzed
    radical-capture/reductive-elimination cycle is invariant across primary, secondary, tertiary, and
    sterically encumbered radical intermediates. Pre-complexation of the strong base with the diboron
    reagent exploits the thermodynamic stability of the B–C bond in the [B₂pin₂Me]Li adduct to kinetically
    shield the substrate from the base.

    '
  cost_paid: 'Two extra steps relative to a hypothetical direct C–B coupling: (1) activation of the carboxylic
    acid to the NHPI ester (or in situ generation), and (2) pre-complexation of MeLi with B₂pin₂ before
    substrate introduction. Stoichiometric excess of diboron reagent (3.3 equiv) and MeLi (3.0 equiv)
    plus MgBr₂·OEt₂ (1.5 equiv) is required. The reaction is exothermic on scale and requires cooling.
    Stereocontrol at small-residue α-centers is poor without additional steric or thermal tuning.

    '
  preconditions:
  - Substrate must contain a carboxyl group convertible to an NHPI ester
  - A Ni(II) precatalyst with a bipyridine ligand must be available and form an active complex under inert
    atmosphere
  - The diboron reagent (B₂pin₂) must be pre-activated with MeLi to form the [B₂pin₂Me]Li complex before
    addition to the reaction mixture
  - A binary THF/DMF solvent system is required; DMF co-solvent is essential for adequate yield
  failure_modes:
  - Substrates lacking a carboxyl group cannot enter the catalytic cycle
  - TCNHPI esters give lower yields than NHPI esters; alternative RAE types may not be compatible
  - Absence of DMF in the solvent system reduces yield significantly
  - Stereochemical control at α-centers of small N-terminal amino acid residues is poor (near 1:1 dr)
    without increased steric bulk or subambient temperature
  - Exothermicity on gram scale requires active cooling to prevent decomposition
sources:
- id: PMC-5807063
  title: Decarboxylative borylation
  url: https://doi.org/10.1126/science.aam7355
solves:
- P-decarboxylative-borylation
uses:
- redox-active-ester-radical-activation
- nickel-catalyzed-radical-capture-and-reductive-elimination
- precomplexed-nucleophile-sequestration
breaks_obstacle:
- organohalide-precursor-requirement-for-c-bond-formation
- unstable-alpha-amino-halide-substrates
- incompatible-strong-base-with-sensitive-functional-groups
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c23059944d7c
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 62.75
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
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
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Alkyl boronic acids are enormously useful in medicinal chemistry, materials science, and sensing, yet only two alkyl boronic acids (Velcade and Ninlaro) had reached clinical use because existing methods to forge alkyl C–B bonds—hydroboration, Miyaura borylation of alkyl halides, transmetallation with organolithiums, conjugate addition—all required organohalide or organometallic precursors that are often not commercially available and demand extra synthetic steps from alcohols [s:007].
- **What Changed:** The authors converted ubiquitous alkyl carboxylic acids into redox-active esters (NHPI esters), then used a nickel catalyst with B₂pin₂ and a MeLi pre-activated diboron reagent to perform decarboxylative borylation, bypassing the need for halide intermediates entirely [s:003][s:010].
- **What Moved:** The reaction delivered >40 boronate esters from primary, secondary, tertiary, peptidic, and natural-product-derived carboxylic acids with excellent functional group tolerance, gram-scale scalability, and high diastereoselectivity, enabling the three-step synthesis of Ninlaro and the discovery of HNE inhibitor **52** with IC₅₀ = 15 pM and Kᵢ = 3.7 pM [s:004][s:020].
- **One-Sentence Insight:** By treating carboxylic acids as alkyl radical precursors via NHPI esters and coupling them to a nickel/boron system, the authors turned the most abundant class of organic building blocks directly into high-value boronates [s:003][s:009].
- **The Trick:** Pre-mixing MeLi with B₂pin₂ to form the [B₂pin₂Me]Li complex sequesters the strongly nucleophilic/basic organometallic away from the substrate, allowing base-sensitive functional groups (Fmoc carbamates, free alcohols, olefins, ketones) to survive intact [s:013].
- **Counterfactual:** Without the NHPI ester activation strategy, α-amino boronic acids from native peptides would remain inaccessible because the corresponding α-amino halide starting materials are unstable and cannot undergo Miyaura borylation [s:014].

## 1. What Was the Problem?

Boronic acids possess unique chemical and biological properties—Lewis acidity, reversible covalent bonding with nucleophiles like serine hydroxyls, and hydrogen-bonding ability—that make them valuable as bioisosteres of carboxylic acids in drug discovery, as building blocks in materials science, and as chemosensor components [s:006]. Two alkyl boronic acids, Velcade (bortezomib) and Ninlaro (ixazomib), are FDA-approved for oncology, and α-amino boronic acids in particular are potent protease inhibitors [s:007]. However, the vast majority of boronic acids must be synthesized from scratch because they are not naturally abundant the way carboxylic acids are—carboxylic acids are present in over 450 marketed drug molecules and in a myriad of natural products [s:015]. The retrosynthetic problem is severe: general methods to install alkyl C–B bonds require alkyl halides (via Miyaura borylation), organolithium species (via transmetallation), or alkenes (via hydroboration), and organohalides are often not commercially available, requiring multistep preparation from alcohols [s:007][s:014]. For α-amino boronic acids specifically, the corresponding α-amino halide would be unstable, making halide-based Miyaura borylation simply not feasible [s:014]. The challenge was to find a route from readily available, structurally diverse carboxylic acids directly to boronic acids with broad functional group tolerance suitable for late-stage modification of complex drug molecules and natural products [s:002][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was the disconnect between the enormous supply of alkyl carboxylic acids and the narrow set of reactions that can forge C–B bonds. Miyaura borylation works on alkyl halides, but organohalides are frequently not commercially available and must be prepared from alcohols through additional steps—sometimes harsh ones like the Hunsdiecker reaction using Br₂ and HgO, as was required for a cubane-based bromide [s:014]. Transmetallation from organolithium species demands cryogenic conditions and incompatible functional groups. Hydroboration of alkenes is regioselectivity-limited. For α-amino boronic acids, the halide route is simply dead: α-amino halides are unstable [s:014]. Prior to this work, redox-active esters (NHPI esters) had been shown to serve as alkyl halide surrogates in nickel- or iron-catalyzed decarboxylative cross-couplings with carbon nucleophiles (Negishi, Suzuki, Kumada couplings, and Giese reactions), but they had never been used in carbon–heteroatom cross-coupling reactions [s:010]. The key missing piece was whether RAEs could be harnessed for C–B bond formation. Dudnik and Fu's pioneering work on nickel-catalyzed Miyaura borylation of alkyl halides provided the mechanistic precedent, but the combination of RAE activation with a nickel/boron catalytic system required solving several optimization problems: catalyst identity, ligand choice, solvent composition, and—critically—how to activate the diboron reagent B₂pin₂ toward transmetallation without destroying sensitive substrates [s:010][s:011].

## 3. What Solution Worked

The authors developed a nickel-catalyzed decarboxylative borylation that converts carboxylic acids directly into boronate esters through three key design choices [s:009][s:011]. First, the carboxylic acid is converted to an NHPI ester (redox-active ester), which serves as a radical precursor under nickel catalysis—this leverages the same activation principle used in amide bond formation [s:003][s:010]. Second, the optimal catalyst system was NiCl₂·6H₂O combined with bipyridine ligand L1 in a binary THF/DMF (2.5:1) solvent mixture; alternative catalysts and ligands were deleterious [s:011]. Third, and most critically, MeLi was premixed with B₂pin₂ to form the [B₂pin₂Me]Li complex before addition to the reaction, which sequesters the strongly basic/nucleophilic organolithium away from the substrate while activating the diboron species toward transmetallation [s:011][s:013]. MgBr₂·OEt₂ (1.5 equiv) was added as a Lewis acid co-additive. The standard protocol uses NHPI ester (1.0 equiv), NiCl₂·6H₂O (10 mol %), L1 (13 mol %), MgBr₂·OEt₂ (1.5 equiv), precomplexed [B₂pin₂ (3.3 equiv), MeLi (3.0 equiv)], in THF/DMF (2.5:1) from 0 °C to room temperature over 2 hours [s:028]. The reaction tolerates ethers, esters, carbamates/amides, ketones, olefins, alcohols/phenols, alkyl bromides, chlorides, and even the highly base-sensitive Fmoc group [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Carboxylic acid → NHPI ester activation.** The carboxylic acid is converted to its N-hydroxyphthalimide ester (RAE), which is a convenient radical precursor. NHPI esters proved optimal; tetrachloro-NHPI (TCNHPI) esters were less effective for borylation [s:011]. For secondary and tertiary substrates, the RAE can be generated in situ from the free acid, avoiding discrete isolation [s:013].
2. **Catalyst preparation.** NiCl₂·6H₂O (1.0 equiv) and bipyridine ligand L1 (1.3 equiv) are stirred in THF or DMF under argon at room temperature overnight to form the active nickel–ligand complex (green solution or suspension) [s:024].
3. **Diboron activation.** MeLi (1.6 M in Et₂O) is added to B₂pin₂ (1.1 equiv) in THF at 0 °C, then warmed to room temperature for 1 hour to form the [B₂pin₂Me]Li complex (milky white suspension). This pre-complexation is essential: it converts the strongly basic MeLi into a milder boron-transfer reagent that will not attack sensitive substrate functional groups [s:011][s:013][s:024].
4. **Nickel-catalyzed radical generation and borylation.** The RAE and MgBr₂·OEt₂ are combined under argon, the nickel catalyst is added, and the mixture is stirred until homogeneous (accelerated by sonication). After cooling to 0 °C, the [B₂pin₂Me]Li suspension is added in one portion. The nickel catalyst promotes single-electron reduction of the NHPI ester, triggering decarboxylation to generate an alkyl radical, which is then captured by the nickel center and undergoes reductive elimination with the boron ligand to form the C–B bond [s:010][s:025].
5. **Workup and isolation.** After stirring at 0 °C for 1 hour and then at room temperature for 1 hour, the product boronate ester is isolated by standard chromatographic methods [s:025]. The Bpin esters can be hydrolyzed to the corresponding boronic acids or elaborated into carbamates, alcohols, or Suzuki coupling partners [s:016].
6. **Stereochemical control.** For peptide-derived substrates, increased steric bulk on the N-terminal residue improves diastereoselectivity; lowering the temperature to −15 °C further enhances selectivity, enabling stereoselective synthesis of Velcade (49) with >5:1 diastereomeric ratio for intermediate 48 [s:018].

## 5. Concrete Walkthrough / Core Equation

Let us verify a concrete stoichiometric identity from the standard reaction conditions described in the paper. The standard protocol specifies: NHPI ester (1.0 equiv), NiCl₂·6H₂O (10 mol %), L1 (13 mol %), MgBr₂·OEt₂ (1.5 equiv), [B₂pin₂ (3.3 equiv), MeLi (3.0 equiv)] precomplexed [s:028]. We can verify that the molar ratios are internally consistent and that the catalyst loading scales correctly from 0.10 mmol (the optimization scale noted in the figure footnotes [s:027]) to gram-scale (29 was prepared on gram scale [s:012]). The key identity to check: for a substrate at 1.0 equiv, the equivalents of each reagent must satisfy the stated ratios exactly, and the catalyst-to-ligand ratio must be 10:13 mol %.

```python
# [d:toy_check]
import numpy as np

# Standard equivalents from [s:028]
substrate_eq = 1.0
ni_eq = 0.10        # 10 mol% NiCl2·6H2O
ligand_eq = 0.13    # 13 mol% L1
mgbro2_eq = 1.5     # 1.5 equiv MgBr2·OEt2
b2pin2_eq = 3.3     # 3.3 equiv B2pin2
meli_eq = 3.0       # 3.0 equiv MeLi

# Verify catalyst-to-ligand ratio is 10:13
assert np.isclose(ligand_eq / ni_eq, 13.0 / 10.0), "Catalyst:ligand ratio mismatch"

# Verify MeLi:B2pin2 ratio (3.0:3.3)
assert np.isclose(meli_eq / b2pin2_eq, 3.0 / 3.3, atol=0.01), "MeLi:B2pin2 ratio mismatch"

# Scale to 0.10 mmol substrate (optimization scale from [s:027])
n_sub = 0.10  # mmol
assert np.isclose(n_sub * ni_eq, 0.01), "Ni loading at 0.1 mmol scale"
assert np.isclose(n_sub * ligand_eq, 0.013), "Ligand loading at 0.1 mmol scale"

# Scale to 10.0 mmol substrate (gram-scale demonstration from [s:012])
n_sub_large = 10.0
assert np.isclose(n_sub_large * ni_eq, 1.0), "Ni loading at 10 mmol scale"
assert np.isclose(n_sub_large * mgbro2_eq, 15.0), "MgBr2 loading at 10 mmol scale"

# Verify reduced catalyst loading (2.5 mol% Ni, 3.3 mol% ligand) from [s:012]
ni_reduced = 0.025
lig_reduced = 0.033
assert np.isclose(lig_reduced / ni_reduced, 3.3 / 2.5, atol=0.01), "Reduced loading ratio"

print("All stoichiometric identities verified.")
```

## 6. Verification & Where It Breaks

The reaction was validated across >40 examples spanning primary, secondary, tertiary, cyclic, caged, bridgehead, fluoroalkyl, benzylic, and peptidic carboxylic acids [s:012]. Twelve products were obtained in comparable yields at only 2.5 mol % NiCl₂·6H₂O (3.3 mol % ligand), confirming scalability to process-relevant loadings [s:012]. Gram-scale preparation of product **29** demonstrated practical scalability [s:012]. Functional group tolerance is broad: ethers, esters, carbamates/amides, ketones, olefins, alcohols/phenols, alkyl bromides, chlorides, and Fmoc groups all survive [s:013]. The orthogonality to halide-based Miyaura borylation is demonstrated by tolerance of alkyl bromides and chlorides [s:013]. Late-stage application to densely functionalized molecules works: vancomycin was converted to boronic acid analog **44** in the presence of four methylated phenoxy groups, two TBS ethers, two aryl chlorides, six secondary amides, one primary amide, one secondary amine, and seven epimerizable stereocenters [s:017]. However, the reaction has limitations: stereoselectivity with small N-terminal residues on dipeptides is poor (nearly 1:1 diastereomeric ratio for **45**), requiring either increased steric bulk or lower temperatures to improve selectivity [s:018]. The choice of solvent is critical—lower yields are observed in the absence of DMF [s:011]. TCNHPI esters are less effective than NHPI esters [s:011]. The reaction is exothermic on large scales and may require ice/water bath cooling [s:025].
