---
schema_version: '2.1'
id: PMC-4768290
kind: solved_problem
title: Practical Ni-Catalyzed Aryl–Alkyl Cross-Coupling of Secondary Redox-Active
  Esters
year: 2016
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: dd2efbcf82a298ecfc9daa03c3f451fe0a9f93252c26d79835f0c79f04ba271f
one_sentence_insight: Redox-active NHPI esters of cheap carboxylic acids replace unstable
  alkyl halides as sp³ partners in mild nickel-catalyzed cross-coupling with aryl
  zinc reagents.
the_trick: The NHPI ester accepts a single electron from an aryl–Ni(I) species, triggering
  radical-anion fragmentation that expels the phthalimide anion and CO₂ to release
  a free secondary alkyl radical. This radical is captured by a Ni(II) intermediate
  to form a Ni(III) species that undergoes reductive elimination, forging the new
  sp²–sp³ C–C bond and closing the catalytic cycle without photoactivation or pre-formed
  organometallics.
counterfactual: Without the redox-active NHPI ester, attempted decarboxylative PET
  arylation on the same secondary acid substrates produced zero arylated product,
  proving that the specific electronic properties of the ester are the non-negotiable
  linchpin enabling single-electron reduction and radical release.
enabling_conditions:
- NHPI (N-hydroxyphthalimide) ester activation of the carboxylic acid to enable single-electron
  reduction
- Monometallic Ni(I)/Ni(II)/Ni(III) catalytic cycle operating thermally at 25 °C without
  photoactivation
- Aryl zinc reagent (PhZnCl·LiCl, 3 equiv) as transmetalation partner compatible with
  mild conditions
- Di-t-Bubipy ligand (40 mol%) paired with inexpensive NiCl₂·glyme (20 mol%) pre-catalyst
- DMF:THF (2:3) mixed solvent system enabling both polar ester reduction and organozinc
  compatibility
problem_structure:
  objects: Carboxylic acid feedstocks converted to NHPI redox-active esters (sp³ carbon
    electrophile equivalents) and aryl zinc reagents (sp² carbon nucleophile equivalents),
    coupled through a nickel catalyst with a bipyridyl-type ligand.
  unknown: The optimal combination of ester activation mode, nickel oxidation-state
    manifold, and ligand environment that enables catalytic turnover from a carboxylic
    acid derivative to a new sp²–sp³ C–C bond under mild thermal conditions.
  constraints: The sp³ partner must derive from a carboxylic acid (not a halide or
    pre-formed organometallic); the catalytic cycle must operate without photoactivation;
    the nickel pre-catalyst must be inexpensive; the reaction must tolerate heterocycles,
    silyl ethers, and fluorinated substrates common in drug-like molecules.
  objective: Maximize yield and substrate scope of decarboxylative sp²–sp³ cross-coupling
    while minimizing cost, temperature, and functional-group incompatibility.
  regime: Mild thermal conditions (25 °C), stoichiometric aryl zinc (3 equiv), catalytic
    nickel (20 mol%), applicable to secondary alkyl systems derived from aliphatic
    and heterocyclic carboxylic acids at both millimolar and gram scale.
  invariants: Nickel cycles through oxidation states I → II → III → I (net change
    zero per turn); one equivalent of ester produces exactly one equivalent of product
    plus CO₂ and phthalimide byproducts; the alkyl radical intermediate is discrete
    and stereochemistry-scrambling (racemization observed).
failed_attempts:
- approach: Ni-catalyzed sp²–sp³ coupling using alkyl halides or organometallic reagents
    (boron, silicates) via SET-based cycles
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These approaches required pre-functionalized substrates (alkyl halides
    or organoboron/silicate species) that were often unstable, expensive, or incompatible
    with sensitive functional groups in complex molecules, limiting their applicability
    to drug-like scaffolds.
  span: s:003
- approach: Decarboxylative PET (photoenzymatic/electron-transfer) arylation on simple
    secondary acid NHPI esters
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Attempted decarboxylative PET arylation on the NHPI ester of 2-ethylhexanoic
    acid failed completely to deliver any arylated product, demonstrating that the
    photochemical pathway could not access the desired radical fragmentation manifold
    under these substrate conditions.
  span: s:007
operator_interface:
  requires:
  - A substrate convertible to a redox-active ester capable of accepting one electron
    and fragmenting to release a carbon-centered radical
  - A redox-cycling metal center with accessible M(I)/M(II)/M(III) oxidation states
  - An aryl (or vinyl) organometallic transmetalation partner compatible with the
    metal center
  - A bidentate or tridentate auxiliary ligand stabilizing the high-valent metal intermediate
  produces:
  - A new sp2-sp3 C-C bond from a carboxylic-acid-derived alkyl fragment and an aryl
    (or vinyl) partner
  - A closed catalytic cycle with net-zero change in metal oxidation state
  - CO2 and phthalimide as stoichiometric byproducts
  conflicts_with:
  - Substrates whose esters cannot undergo radical-anion fragmentation under the chosen
    conditions (e.g., esters lacking sufficient N-O bond weakness)
  - Sterically encumbered radical precursors where radical capture by the metal center
    is kinetically blocked
  - Substrates incompatible with the radical intermediate (e.g., those prone to intramolecular
    HAT or cyclization before capture)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A stable, unreactive feedstock molecule is converted into a redox-active
    ester that accepts a single electron from a low-valent metal center, triggering
    radical-anion fragmentation and loss of a small-molecule leaving group to generate
    a discrete radical intermediate; this radical is then captured by a higher-valent
    metal species, enabling reductive elimination to forge a new bond between two
    otherwise incompatible fragments.

    '
  before_state: 'Two chemically inert fragments: (A) a carboxylic-acid-derived species
    that is thermodynamically stable and kinetically unreactive toward direct bond
    formation, and (B) an aryl organometallic species bearing a transmetalatable bond.
    No direct reaction pathway exists between them under mild conditions.

    '
  obstacle: 'The stable feedstock (A) lacks a low-energy pathway for single-electron
    acceptance and subsequent fragmentation into a reactive radical under mild thermal
    conditions. Prior activated ester types either failed to fragment cleanly or required
    photoactivation, and alternative activation strategies (e.g., direct decarboxylative
    pathways) produced no product at all for the target substrate class.

    '
  transformation: 'Convert feedstock (A) into a redox-active ester with a weak N-O
    bond. The aryl-metal(I) complex donates one electron to the ester, generating
    a radical anion that fragments (releasing an anionic leaving group and CO2) to
    yield a carbon-centered radical. This radical and the leaving-group anion are
    simultaneously captured by the resulting metal(II) species to form a metal(III)
    intermediate, which undergoes reductive elimination to produce the coupled product
    and regenerate the metal(I) catalyst.

    '
  invariant_exploited: 'The redox-active ester is tuned so that its reduction potential
    matches the reducing power of the aryl-metal(I) species, enabling thermodynamically
    favorable single-electron transfer. The N-O bond in the ester is weak enough to
    undergo mesolytic cleavage post-reduction, and the resulting radical is sufficiently
    long-lived to diffuse and be captured by the metal center before side reactions
    occur. The metal center''s accessible M(I)/M(II)/M(III) redox ladder closes the
    catalytic cycle with net-zero oxidation-state change.

    '
  cost_paid: 'Three equivalents of the aryl organometallic partner are consumed (two
    equivalents are stoichiometric waste). A stoichiometric amount of the redox-active
    ester auxiliary (phthalimide-derived) is consumed and released as byproduct. CO2
    is extruded as waste. The reaction requires 16 h at 25 °C, which is longer than
    some alternative couplings.

    '
  preconditions:
  - The feedstock acid must be convertible to a redox-active ester with an N-O bond
    weak enough to undergo mesolytic cleavage after single-electron reduction
  - The metal catalyst must possess at least three accessible oxidation states spanning
    the range needed for SET, radical capture, and reductive elimination
  - The aryl organometallic partner must transmetalate efficiently to the metal center
    under the reaction conditions
  - The auxiliary ligand must stabilize the high-valent metal intermediate long enough
    for reductive elimination to outcompete decomposition
  failure_modes:
  - If the ester's reduction potential is too negative relative to the metal(I) reductant,
    no SET occurs and no radical is generated
  - If the radical intermediate is too sterically encumbered, radical capture by the
    metal center is kinetically suppressed and yields diminish
  - If the radical undergoes fast intramolecular side reactions (HAT, cyclization)
    before metal capture, the desired product is not formed
  - If the metal center lacks a stable high-valent state under the reaction conditions,
    reductive elimination cannot occur and the cycle stalls
sources:
- id: PMC-4768290
  title: Practical Ni-Catalyzed Aryl–Alkyl Cross-Coupling of Secondary Redox-Active
    Esters
  url: https://doi.org/10.1021/jacs.6b00250
solves:
- P-practical-ni-catalyzed-aryl-alkyl-cross-coupling-of-seco
uses:
- single-electron-transfer-radical-generation
- radical-capture-by-metal-center
- reductive-elimination-from-high-valent-metal
breaks_obstacle:
- sp3-electrophile-unavailability
- redox-active-ester-activation-barrier
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 12c64d2faf31
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 72.23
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
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Simple alkyl carboxylic acids, converted to redox-active NHPI esters, can serve as direct surrogates for alkyl halides in Ni-catalyzed sp²–sp³ cross-coupling with aryl zinc reagents under mild, monometallic conditions. [s:002] [s:005]
- **The Trick:** The redox-active ester accepts a single electron from an aryl–Ni(I) species, triggering radical-anion fragmentation, CO₂ extrusion, and alkyl radical capture by a Ni(III) intermediate—bypassing the need for pre-formed alkyl metals or halides entirely. [s:011]
- **Counterfactual:** Without the redox-active ester activation, attempted decarboxylative PET arylation on the same substrates failed to deliver any arylated product, proving that ester choice is the non-negotiable linchpin. [s:007]

## 1. What Was the Problem?
Forging bonds between sp² and sp³ carbons is critical across chemical science, yet prior methods relied almost exclusively on alkyl halides or alkyl metal species as the sp³ component. [s:003] These reagents are often unstable, expensive, or incompatible with sensitive functional groups found in drug-like molecules. [s:003] Carboxylic acids, by contrast, are among the most widespread, stable, and inexpensive carbon-based building blocks available. [s:014] The challenge was to devise a catalytic cycle that could activate these abundant feedstock acids directly in cross-coupling, eliminating the need for stoichiometric organometallic reagents or halide precursors. [s:005] A practical method using cheap nickel pre-catalyst (NiCl₂·6H₂O, ca. $9.5/mol) and simple carboxylic acid feedstocks (e.g., cyclohexanecarboxylic acid at ca. $9/mol) would enable immediate widespread adoption. [s:002] [s:009]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior Ni-catalyzed sp²–sp³ couplings depended on alkyl halides or organometallics (boron, silicates) and operated through SET-based catalytic cycles. [s:003] While elegant, these approaches required pre-functionalized substrates that were often impractical for complex molecule synthesis. [s:003] The key bottleneck was identifying an activated ester derivative that could accept an electron to form a radical anion and then gracefully fragment to release a carbon-centered radical under mild conditions. [s:006] This was explicitly described as "uncharted territory." [s:006] When the authors attempted decarboxylative PET arylation—a known alternative pathway—on a simple secondary acid system (NHPI ester of 2-ethylhexanoic acid), it failed completely to deliver any arylated product. [s:007] The choice of ester proved critical: only redox-active esters meeting specific electronic criteria enabled the desired catalytic turnover. [s:006]

## 3. What Solution Worked
The authors developed a Ni-catalyzed decarboxylative cross-coupling using NHPI (N-hydroxyphthalimide) esters of carboxylic acids coupled with aryl zinc reagents (PhZnCl·LiCl, 3 equiv). [s:006] Optimized conditions employed 20 mol% NiCl₂·glyme, 40 mol% di-*t*Bubipy ligand in DMF:THF (2:3) at 25 °C for 16 h. [s:006] [s:008] This monometallic catalytic cycle operates thermally without photoactivation, uses an extremely inexpensive nickel source, and tolerates a broad range of functional groups including heterocycles, silyl ethers, and fluorinated substrates. [s:005] [s:002] The reaction exhibited broad substrate scope: acids lacking any radical-stabilizing groups reacted smoothly, and even simple feedstock acids like cyclobutane- (ca. $30/mol), cyclopentane- (ca. $82/mol), and cyclohexanecarboxylic acid (ca. $9/mol) coupled successfully. [s:007] [s:009] Gram-scale reactions proceeded in 79% isolated yield without modification of conditions. [s:010]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Transmetalation:** Aryl–Ni(I) complex I transmetalates with aryl zinc reagent to produce aryl–Ni(I) complex II. [s:011]
2. **Single-electron transfer:** Complex II acts as a reducing agent, delivering an electron into the redox-active ester (NHPI ester **1g**), generating radical anion III and Ni complex IV. [s:011]
3. **Fragmentation & decarboxylation:** Radical anion III fragments, liberating the phthalimide anion and extruding CO₂ to generate the desired secondary alkyl radical species. [s:011]
4. **Radical capture:** The alkyl radical and phthalimide anion recombine with complex IV to render Ni(III) intermediate V. [s:011]
5. **Reductive elimination:** Intermediate V undergoes reductive elimination to afford the cross-coupled product and close the catalytic cycle. [s:011]
6. **Radical evidence:** Stoichiometric reaction of enantiopure (*S*)-tetrahydrofuroic acid HOAt ester gave racemic product **25**; cyclopropane-containing keto acid **34** gave 74% ring-opened product **35**; TEMPO completely suppressed product formation—all supporting a discrete alkyl radical intermediate. [s:013]

## 5. Concrete Walkthrough / Core Equation
Consider the catalytic cycle stoichiometry: one equivalent of redox-active ester (substrate) reacts with 3 equivalents of aryl zinc reagent in the presence of 20 mol% Ni catalyst and 40 mol% ligand. [s:008] The key mechanistic identity is the electron balance: Complex II (aryl–Ni(I)) donates one electron to the ester, becoming Complex IV (Ni(II)), which then captures both the alkyl radical and phthalimide anion to form Ni(III) intermediate V. [s:011] The overall transformation converts one C–O bond (in the ester) and one C–Zn bond (in the aryl zinc) into one new C–C bond, releasing CO₂ and phthalimide as byproducts. [s:011] [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Catalytic cycle electron bookkeeping verification
# Ni(I) -> Ni(II) after SET (1 electron donated)
# Ni(II) + alkyl radical + phthalimide anion -> Ni(III)
# Ni(III) -> Ni(I) after reductive elimination (cycle closes)

# Oxidation state changes in the cycle
ni_states = [1, 2, 3, 1]  # I -> II -> V -> back to I
oxidation_changes = np.diff(ni_states)

# Verify: +1 (SET), +1 (radical capture), -2 (reductive elimination)
assert np.array_equal(oxidation_changes, [1, 1, -2]), "Electron balance mismatch"

# Verify net change is zero (catalytic cycle)
assert np.sum(oxidation_changes) == 0, "Cycle not closed"

# Stoichiometry check: 1 ester + 3 ArZnCl -> 1 product + 2 ArZnCl waste + CO2 + PhthN-
ester_eq = 1
arzn_eq = 3
product_eq = 1
waste_arzn_eq = arzn_eq - product_eq  # 2 equivalents unreacted

assert waste_arzn_eq == 2, "Stoichiometry error"
assert product_eq == ester_eq, "Product-ester stoichiometry mismatch"
```

## 6. Verification & Where It Breaks
The reaction was verified across a broad substrate scope including secondary acids with radical-stabilizing and non-stabilizing groups, heterocyclic acids (N-Boc proline, N-Boc azetidine, tetrahydrofuroic acids), silyl-protected hydroxy acids, and fluorinated bioisosteres. [s:007] [s:009] Gram-scale demonstration at 79% isolated yield confirmed scalability without condition modification. [s:010] Mechanistic support came from three independent experiments: racemization of enantiopure substrate, cyclopropane ring-opening (74% yield of ring-opened product **35**), and complete product suppression by TEMPO radical trap. [s:013] The reaction breaks down or requires diminished yields for sterically encumbered substrates such as the tetramethylated cyclopropane (**23**). [s:009] The requirement for 3 equivalents of aryl zinc reagent represents a practical limitation for scale-up, though the inexpensive nickel source and mild conditions (25 °C, thermal) mitigate other barriers to adoption. [s:008] [s:002]
