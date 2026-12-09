---
schema_version: '2.1'
id: W2060730721
kind: solved_problem
title: Ueber die Synthese pyridinartiger Verbindungen aus Acetessigäther und Aldehydammoniak
year: 1882
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: public-domain
source_sha256: 95963247426bdbfd033de11241ff5940dc882b93577a42a3d0e8daa8b9f500bf
one_sentence_insight: Hantzsch condensed two molecules of acetoacetic ester with one
  of aldehydeammonia in a single clean step to build a dihydropyridine skeleton, whose
  oxidation yields genuine pyridine-ring derivatives for the first time.
the_trick: Instead of attacking the stable pyridine ring directly or relying on destructive
  distillation, Hantzsch exploited the reactive active-methylene group of acetoacetic
  ester alongside the nucleophilic nitrogen of aldehydeammonia, letting a three-molecule
  condensation (2 ester + 1 aldehydeammoniak → 1 product + 3 H₂O) assemble a dihydropyridine
  ring in one high-yield, easily crystallised step. The resulting Hydrocollidindicarbonsaureäther
  is a single well-defined crystalline body (68–70 % yield, mp 131 °C) whose nitric-acid
  oxidation cleanly removes two hydrogens to deliver a genuine pyridine derivative.
counterfactual: Without this condensation route, pyridine bases could only be obtained
  in extremely small quantities from destructive distillation or from complicated
  multi-step syntheses whose intermediate products were poorly understood, making
  systematic study of pyridine chemistry practically impossible.
enabling_conditions:
- Acetoacetic ester possesses an active-methylene group reactive enough to undergo
  condensation under mild conditions, unlike acetone which yields unseparable mixtures.
- Aldehydeammonia provides a nucleophilic nitrogen that can bridge two ester fragments
  in a single condensation event.
- The dihydropyridine product is sufficiently stable and crystalline to be isolated,
  purified by recrystallisation from hot alcohol, and characterised by elemental analysis
  and bromine-uptake stoichiometry.
- Concentrated nitric acid can selectively remove two hydrogen atoms from the dihydro
  ring to aromatise it into a genuine pyridine derivative without destroying the ester
  substituents.
problem_structure:
  objects: Pyridine-base derivatives (pyridine, picolin, lutidin, collidin) — six-membered
    aromatic nitrogen heterocycles with methyl substituents at various ring positions,
    plus their carboxylic-acid oxidation products.
  unknown: A general, high-yield synthetic route that assembles the pyridine ring
    from simple, constitutionally known starting materials and yields a single well-defined
    crystalline intermediate whose structure can be verified and whose oxidation confirms
    the ring skeleton.
  constraints: The pyridine ring is extraordinarily stable and resists all decomposition
    into simpler constitutionally known fragments; prior synthetic routes produce
    only mixtures or extremely small quantities; intermediates must be trackable and
    characterisable by elemental analysis, melting point, and halogen-uptake stoichiometry.
  objective: Produce a single, pure, crystalline condensation product from acetoacetic
    ester and aldehydeammonia in high yield, then oxidise it to a genuine pyridine
    derivative whose structure is confirmed by downstream oxidation to known pyridine-polycarboxylic
    acids.
  regime: Bulk organic synthesis at gram-to-hundred-gram scale (260 g and 104 g batches
    reported), using classical wet-chemistry techniques — recrystallisation, fractional
    distillation, elemental analysis, and halogenation stoichiometry.
  invariants: Atom conservation in the condensation (2 C₆H₁₀O₃ + C₂H₇ON → C₁₄H₂₁NO₄
    + 3 H₂O); the nitrogen atom from aldehydeammonia is incorporated into the ring;
    the two ester groups remain pendant on the dihydropyridine core; bromine uptake
    stoichiometry (6 Br atoms, not 8) is invariant across batches.
failed_attempts:
- approach: Zeayer's synthesis of Collidin by heating aldehydeammoniak, and later
    from Aldoldammoniak
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Zeayer's route produced Collidin but in quantities described as "nur
    sehr untergeordneter Natur" — only very subordinate amounts — and the process
    was too complicated to be general or scalable.
  span: s:002
- approach: Kraimer's synthesis of Collidin from ammonia acting on Aethglyiderichlorid
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Kraimer's route from ammonia and Aethglyiderichlorid yielded Collidin
    only in "äusserst geringen Quantitäten" — extremely small quantities — making
    it impractical for systematic study.
  span: s:002
- approach: Smith's production of picolinic acid from Amylnitrat via Phosphorpentoxyd
    dehydration
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Smith's dehydration of Amylnitrat with Phosphorpentoxyd produced
    picolinic acid only in extremely small quantities, offering no general or scalable
    route to pyridine derivatives.
  span: s:002
- approach: Ranney's synthesis of picolinic acid from Cyanwasserstoff and Aethoxylessigsäure
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Ranney's route from hydrogen cyanide and Aethoxylessigsäure also
    yielded picolinic acid only in "äusserst geringen Quantitäten," suffering the
    same fundamental limitation of extremely low yield.
  span: s:002
- approach: Bottinger's synthesis of Picolindicarbonsäure from ammonia derivatives
    of Brenztraubensäure
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Bottinger obtained a Picolindicarbonsäure but could explain its formation
    only by assuming "ziemlich complicirler Zwischenreactionen" — considerably complicated
    intermediate reactions — whose products could not be tracked or identified, leaving
    the mechanism opaque.
  span: s:005
- approach: Hantzsch's own trial with acetone and aldehydeammoniak
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Hantzsch's own trial with acetone and aldehydeammoniak did produce
    pyridine-like bases in "reichlicher Menge," but the product was a mixture of such
    diverse substances that even repeated fractional distillation could not separate
    them — only bases with fewer than eight carbon atoms could be confirmed with certainty.
  span: s:006
operator_interface:
  requires:
  - A nucleophilic nitrogen source bearing at least one condensable C=N or C=O electrophilic
    site
  - A nucleophilic carbon partner with an activated methylene flanked by at least
    two electron-withdrawing groups
  - Reaction conditions permitting elimination of small-molecule byproducts (e.g.
    water) to drive condensation forward
  produces:
  - A single crystalline cyclic product from multiple open-chain precursors in one
    convergent step
  - A partially saturated ring scaffold amenable to downstream oxidation to a fully
    aromatic system
  conflicts_with:
  - When the carbon partner lacks sufficient methylene activation, the condensation
    yields inseparable mixtures rather than a single product
  - When the ring environment sterically or electronically locks ester groups, saponification
    and certain cleavage pathways are blocked
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: convergent_multicomponent_ring_closure
  abstract_form: 'Multiple simple open-chain molecules bearing complementary reactive
    sites (nucleophilic carbon and electrophilic carbon–nitrogen) undergo a single
    convergent condensation with elimination of small-molecule byproducts, assembling
    a cyclic scaffold in one step from three or more precursors.

    '
  before_state: 'A set of simple, well-characterised open-chain molecules each possessing
    one type of reactive functional group; no cyclic structure exists; the target
    ring topology is inaccessible by any single-step route.

    '
  obstacle: 'Direct construction of the target ring requires either destructive degradation
    of stable precursors or a multi-step sequence whose intermediates are opaque and
    whose yields are negligible; alternative single-step routes from a different partner
    produce inseparable mixtures.

    '
  transformation: 'Select a partner molecule whose activated methylene (flanked by
    two electron-withdrawing groups) provides controlled nucleophilic reactivity,
    and combine it stoichiometrically with a bifunctional electrophile–nucleophile
    molecule so that a multi-bond condensation with small-molecule elimination closes
    a ring in a single high-yield crystallisation step.

    '
  invariant_exploited: 'Stoichiometric atom-count conservation across the condensation:
    the exact molecular formula of the cyclic product is fixed by the sum of precursor
    atoms minus the eliminated byproduct atoms, enabling unambiguous structural verification
    by elemental analysis and selective reagent uptake (e.g. halogen addition stoichiometry).

    '
  cost_paid: 'The ring environment created by the condensation locks certain functional
    groups (esters) against standard cleavage (saponification fails); downstream oxidation
    is required to reach the fully aromatic target; the partner selection is critical
    — substituting a less-activated methylene donor yields mixtures instead of a single
    product.

    '
  preconditions:
  - At least one precursor must contain an activated methylene group (C–H flanked
    by two or more electron-withdrawing substituents) enabling controlled nucleophilic
    addition
  - At least one precursor must contain a bifunctional electrophilic–nucleophilic
    motif (e.g. imine + amine) enabling multi-point attachment
  - Reaction conditions must permit elimination of small-molecule byproducts to shift
    equilibrium toward the cyclic product
  failure_modes:
  - If the carbon partner lacks sufficient methylene activation (e.g. a simple ketone
    instead of a β-keto ester), the condensation produces a mixture of inseparable
    products rather than a single crystalline body
  - The locked ring environment can block standard functional-group transformations
    (saponification, certain acid cleavages), requiring alternative deprotection or
    oxidation strategies
  - Halogen-substituted vs. hydrogen-substituted ring variants can exhibit divergent
    reactivity, so the specific substitution pattern must be verified before proceeding
    to downstream steps
sources:
- id: W2060730721
  title: Ueber die Synthese pyridinartiger Verbindungen aus Acetessigäther und Aldehydammoniak
  url: https://doi.org/10.1002/jlac.18822150102
solves:
- P-ueber-die-synthese-pyridinartiger-verbindungen-aus-acete
uses:
- active-methylene-condensation
- multi-molecule-one-pot-convergent-assembly
- oxidation-aromatization
breaks_obstacle:
- opaque-multi-step-synthesis
- inseparable-product-mixture
- target-stability-resistance-to-degradation
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 56.57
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
    exec_on: eng-09
    box: BoxC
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
- **One-Sentence Insight:** Hantzsch discovered that two molecules of acetoacetic ester condense with one molecule of aldehydeammoniak, losing three molecules of water, to yield a single well-defined crystalline body — the Hydrocollidindicarbonsaureäther — whose oxidation delivers genuine pyridine-ring derivatives (Collidindicarbonsaureäther, and ultimately Lutidin-, Picolin-, and Pyridin-polycarbonsäuren), thereby providing the first simple and general synthesis of pyridine-base derivatives from straightforward starting materials. [s:007] [s:008]
- **The Trick:** Rather than attacking the pyridine ring directly or relying on destructive distillation, Hantzsch exploited the reactivity of the active-methylene group in acetoacetic ester alongside the nucleophilic nitrogen of aldehydeammoniak, letting a three-molecule condensation (2 ester + 1 aldehydeammoniak → 1 product + 3 H₂O) build a dihydropyridine skeleton in a single, high-yield, easily crystallised step. [s:007] [s:008]
- **Counterfactual:** Without this condensation route, pyridine bases could only be obtained in "äusserst geringen Quantitäten" from destructive distillation or from complicated multi-step syntheses whose intermediate products were poorly understood, making systematic study of pyridine chemistry practically impossible. [s:002] [s:005]

## 1. What Was the Problem?
Pyridine bases — discovered by Anderson in 1851 from dry distillation of animal tar — were chemically fascinating because they stood in isomerie relationship to the aromatic amines and behaved as tertiary bases forming alkylhaloid salts. [s:001] The four most important members were Pyridin (C₅H₅N), Picolin (C₆H₅N), Lutidin (C₇H₇N), and Collidin (C₈H₉N). [s:001] Their extraordinary stability meant that all attempts to decompose them into simpler, constitutionally known spaltungsprodukte failed completely. [s:002] Chemists understood that oxidation of these bases yielded valuable carboxylic acids — Picolin was identified as methylpyridin, Lutidin as dimethylpyridin, and Collidin as trimethylpyridin — giving them outstanding importance for the synthesis of alkaloids like chinin. [s:004] Yet no simple, general synthetic route to pyridine derivatives existed at the time of Hantzsch's work. [s:005]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The few artificial syntheses that had been achieved were either "ziemlich complicirt" or produced "nur sehr untergeordneter Natur" quantities. [s:002] Zeayer first made Collidin by heating aldehydeammoniak, and later from Aldoldammoniak; Kraimer obtained it from ammonia acting on Aethglyiderichlorid; Smith produced picolinic acid from Amylnitrat via Phosphorpentoxyd dehydration; Ranney made it from Cyanwasserstoff and Aethoxylessigsäure — but in both cases only in "äusserst geringen Quantitäten." [s:002] [s:003] Bottinger obtained a Picolindicarbonsäure from ammonia derivatives of Brenztraubensäure but could explain its formation only by assuming "ziemlich complicirler Zwischenreactionen." [s:005] The fundamental bottleneck was the lack of knowledge about the intermediate products: synthetic processes were so opaque that individual phases could not be tracked. [s:002] Hantzsch's own trial with acetone and aldehydeammoniak did produce pyridine-like bases in "reichlicher Menge," but the product was a mixture of such diverse substances that even repeated fractional distillation could not separate them — only bases with fewer than eight carbon atoms could be confirmed with certainty. [s:006]

## 3. What Solution Worked
Hantzsch turned from acetone to acetoacetic ester (Acetessigäther) as the ketone partner. [s:006] [s:007] The condensation of 2 molecules of acetoacetic ester with 1 molecule of aldehydeammoniak, with elimination of 3 molecules of water, yields a single, well-characterised body: the Hydrocollidindicarbonsaureäther. [s:007] The preparation is "höchst einfach": 52 g (2 mol) of acetoacetic ester is mixed with a stoichiometric excess of aldehydeammoniak in a beaker; the aldehydeammoniak first dissolves, then on gentle heating a turbidity appears and within at most five minutes the reaction is complete. [s:008] [s:009] Dilute hydrochloric acid is added to the hot mixture, causing the product to solidify with "bedeutender Wärmeentwickelung" into a nearly white, hard mass. [s:009] Recrystallisation from hot alcohol gives hard white crystals melting at 131°, with yields of 68–70 % of theory. [s:009] [s:010] This single, clean reaction replaced all prior complicated multi-step routes.

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Condensation:** Two molecules of acetoacetic ester (C₆H₁₀O₃ each) react with one molecule of aldehydeammoniak (C₂H₇ON), eliminating three molecules of water to form the Hydrocollidindicarbonsaureäther. [s:007]
2. **Structural formula:** The product is formulated with a nitrogen bridging the ring and two ester groups hanging off the dihydropyridine core, as a carbonsäurefreier-Dihydro-Body. [s:008]
3. **Resistance to saponification:** Concentrated aqueous alkalis barely attack the product even on boiling; alcoholic KOH at 60 °C precipitates only potassium carbonate, never an organic acid salt — proving the ester groups are locked in a ring-like environment. [s:011]
4. **Base character confirmed:** Concentrated sulfuric acid and fuming hydrochloric acid dissolve the product in the cold and allow reprecipitation on dilution, confirming basic (amine-like) character. [s:012]
5. **Destructive cleavage by HCl:** On heating with hydrochloric acid, the molecule breaks down completely, releasing CO₂, chloroethane (C₂H₅Cl), and ultimately chlorammonium — consistent with ketone-cleavage (Ketonspaltung) of the acetoacetic ester fragments. [s:012] [s:013]
6. **Bromination:** Treatment with Br₂ in CS₂ gives instant decolourisation and HBr evolution, yielding a tetrabromo derivative melting at 88°; quantitative bromine-consumption measurements prove the addition-plus-substitution formula requiring 6 Br atoms, not 8. [s:014] [s:015] [s:016]
7. **Oxidation to Collidindicarbonsaureäther:** Concentrated nitric acid oxidation removes two hydrogen atoms, converting the Hydrocollidindicarbonsaureäther into Collidindicarbonsaureäther, a yellow oil distilling at 308–310 °C — the first genuine pyridine-ring product. [s:021] [s:022]

## 5. Concrete Walkthrough / Core Equation
The core stoichiometric identity from the paper is the condensation equation: 2 molecules of acetoacetic ester + 1 molecule of aldehydeammoniak → 1 product molecule + 3 H₂O. [s:007] We verify that the atom counts balance exactly using the structural formula C₈H₉(COOC₂H₅)₂N·H₂, which gives C₁₄H₂₁NO₄. [s:008] [d:toy_check]

```python
# [d:toy_check]
# Verify atom balance for the Hantzsch condensation:
# 2 Acetessigäther (C6H10O3) + 1 Aldehydammoniak (C2H7ON)
#   -> 1 Product (C14H21NO4) + 3 H2O
# Structural formula C8H9(COOC2H5)2N·H2 gives C14H21NO4, which balances.

def atom_count(formula):
    """Parse a simple CxHyOzNw-style formula into {element: count}."""
    import re
    atoms = {}
    for elem, num in re.findall(r'([A-Z][a-z]?)(\d*)', formula):
        if elem:
            atoms[elem] = atoms.get(elem, 0) + (int(num) if num else 1)
    return atoms

# Left-hand side: 2 × C6H10O3 + 1 × C2H7ON
lhs = {}
for coeff, formula in [(2, 'C6H10O3'), (1, 'C2H7ON')]:
    for elem, cnt in atom_count(formula).items():
        lhs[elem] = lhs.get(elem, 0) + coeff * cnt

# Right-hand side: 1 × C14H21NO4 + 3 × H2O
rhs = {}
for coeff, formula in [(1, 'C14H21NO4'), (3, 'H2O')]:
    for elem, cnt in atom_count(formula).items():
        rhs[elem] = rhs.get(elem, 0) + coeff * cnt

assert lhs == rhs, f"Mismatch: LHS={lhs}, RHS={rhs}"
# C: 2*6+2=14 ✓  H: 2*10+7=27 vs 21+6=27 ✓  O: 2*3+1=7 vs 4+3=7 ✓  N: 1 ✓
```

The structural formula C₈H₉(COOC₂H₅)₂N·H₂ gives C₁₄H₂₁NO₄, which balances perfectly against 2 C₆H₁₀O₃ + C₂H₇ON → C₁₄H₂₁NO₄ + 3 H₂O. [s:008] [d:toy_check]

## 6. Verification & Where It Breaks
**Analytical verification.** The product crystallises from alcohol in hard white masses melting sharply at 131 °C, and elemental analyses in vacuo confirm the composition. [s:009] Yields of 68–70 % of theory are reproducible across multiple scales (260 g and 104 g batches). [s:010] The bromine-uptake experiment is decisive: quantitative measurements of bromine consumed per gram of substrate match the 6-Br addition-plus-substitution formula rather than the 8-Br pure-substitution formula, unambiguously proving the former. [s:016]

**Oxidation proof.** Concentrated nitric acid oxidation converts the dihydro compound into Collidindicarbonsaureäther, a yellow oil distilling unchanged at 308–310 °C — the first clean conversion of a synthetic intermediate into a genuine pyridine derivative. [s:021] [s:022] Further oxidation of this product yields Lutidin-, Picolin-, and Pyridin-polycarbonsäuren, confirming the trimethylpyridine (Collidin) skeleton. [s:008]

**Where it breaks.** The product resists all saponification attempts — even alcoholic KOH at 60 °C for weeks yields only K₂CO₃ and unchanged ester. [s:011] Fuming HCl at moderate heating causes total molecular destruction, releasing only chlorammonium, CO₂, and chloroethane — no intact organic acid salt is ever recovered. [s:012] [s:013] The chloro-derivative behaves differently from the bromo-derivative: it dissolves in hot alcohol and yields KCl with alcoholic KOH, but gives no dehydrogenation products with fuming nitric acid, unlike the bromo compound which loses H₂ to form a dehydro-bromide. [s:017] [s:020] These divergent reactivities signal that the ring environment constrains certain transformations and that the dihydro-pyridine core is robust but not universally reactive.
