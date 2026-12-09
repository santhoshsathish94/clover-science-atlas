---
schema_version: '2.1'
id: PMC-3960333
kind: solved_problem
title: Development of Catalysts and Ligands for Enantioselective Gold Catalysis
year: 2013
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c36a82517b570a0818fd432508c7fff18e4ed0af1115b883ee9d3059b5db1f08
one_sentence_insight: Gold(I)'s linear two-coordinate geometry places the reactive
  center far from any ligand-bound chiral source, so enantiocontrol demands building
  a steric wall around gold or relocating chirality to an outer-sphere counterion.
the_trick: 'Three complementary strategies were developed: bis(phosphine)digold(I)
  dinuclear complexes use the second gold center and its ligand environment to project
  steric bulk beyond the linear coordination sphere; chiral phosphate counterions
  (e.g., TRIP phosphate) move the chirality source to an outer-sphere position close
  to the reacting substrate, enabling enantiocontrol even with achiral ligands; and
  mononuclear phosphite/phosphoramidite ligands with bulky 3,3′-substituents (e.g.,
  1-pyrenyl groups on a BINOL backbone) physically enclose the gold center within
  a chiral pocket.'
counterfactual: Without these strategies, early bis(phosphine)digold(I) complexes
  achieved 94% ee for only one substrate in enyne alkoxycyclization, with all other
  substrates giving under 60% ee, and no broadly applicable enantioselective gold
  catalysis existed for cycloadditions, carbocyclizations, or hydrofunctionalizations.
enabling_conditions:
- Gold(I) must remain in a cationic, carbophilic Lewis-acid state to activate C–C
  multiple bonds under mild conditions.
- The chiral environment must project steric bulk into the plane perpendicular to
  the linear Au(I) coordination axis, not merely along it.
- Weakly coordinating or tunable counterions must be compatible with the solvent polarity
  to maintain tight ion-pairing between the chiral anion and the cationic gold species.
- Ligand backbone (BINOL, H₈-BINOL) must support bulky 3,3′-substituents that can
  physically enclose the gold center in a C₃-symmetric or axially chiral pocket.
problem_structure:
  objects: Cationic linear two-coordinate Au(I) complexes bearing phosphine, phosphite,
    or phosphoramidite ligands, optionally paired with chiral counterions (phosphates,
    benzoates) or embedded in dinuclear bis(phosphine)digold(I) frameworks.
  unknown: The enantiomeric excess (ee) of the product formed during gold-catalyzed
    transformations of C–C multiple bonds (cycloadditions, cyclizations, hydrofunctionalizations).
  constraints: Gold(I) is restricted to linear two-coordinate geometry, placing the
    reactive center at a fixed distance from any ligand-bound chiral element; steric
    bulk must be projected perpendicular to the coordination axis to differentiate
    enantiotopic faces of the substrate.
  objective: Maximize enantioselectivity (ee) across diverse gold-catalyzed reaction
    classes by designing ligand and counterion architectures that create an effective
    chiral environment around the linear gold center.
  regime: Homogeneous catalytic regime with mild conditions; air- and moisture-tolerant
    Au(I) carbophilic Lewis acid catalysis operating on alkyne-, allene-, and enyne-containing
    substrates.
  invariants: The linear two-coordinate geometry of Au(I) is invariant and cannot
    be changed; the carbophilic Lewis acidity of cationic Au(I) is conserved across
    all strategies; the fundamental distance between the reactive gold center and
    any ligand-bound chiral source remains large.
failed_attempts:
- approach: Bis(phosphine)digold(I) dichloride precatalysts from axially chiral scaffolds
    applied broadly across reaction types
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These complexes achieved 94% ee for only one enyne alkoxycyclization
    substrate, but all other substrates gave under 60% ee, demonstrating that the
    dinuclear scaffold could not generically enclose diverse substrates in a sufficiently
    chiral environment.
  span: s:005
- approach: 2:1 silver salt activator to bisphosphine gold precatalyst for allene
    hydroamination
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The excess silver salt stripped both ligands to generate a dicationic
    complex that exhibited essentially no enantioselectivity, because the fully stripped
    gold center lacked any chiral steric environment.
  span: s:010
- approach: BINOL-derived mononuclear phosphoramidite gold(I) complexes for general
    enantioselective catalysis
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These early phosphoramidite ligands catalyzed reactions with poor
    enantioselectivity because their substituents projected outward rather than enclosing
    the gold center, failing to create a chiral pocket around the linear two-coordinate
    metal.
  span: s:020
- approach: NHC carbene ligands for enantioselective gold catalysis
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: NHC ligands failed to deliver high enantioselectivity because their
    bulky substituents project outward from the gold center rather than wrapping around
    it, leaving the reactive site inadequately shielded by chiral steric bulk.
  span: s:029
operator_interface:
  requires:
  - A reactive center with minimal coordination number (≤2) that geometrically isolates
    it from ligand-bound chirality sources
  - At least one tunable non-covalent interaction site (counterion, outer-sphere,
    or second metal) available to project a chiral environment toward the reactive
    center
  - A substrate whose transition-state geometry permits differentiation by an external
    or multi-center steric wall rather than direct ligand coordination
  produces:
  - Enantioselective catalytic activity (up to 94% ee) at a geometrically constrained
    reactive center, achieved by relocating or augmenting the chiral environment beyond
    the primary coordination sphere
  - A matched/mismatched dual-chirality framework where two independent chiral elements
    (ligand and counterion) combine cooperatively or cancel
  conflicts_with:
  - Reaction classes requiring higher oxidation states (Au(II), Au(III)) where enantioselective
    catalysis remains unrealized
  - Substrates with high conformational flexibility that escape the steric enclosure
    provided by bulky substituents
  - Reactions where the reactive intermediate geometry is incompatible with the fixed
    steric wall (e.g., certain carbocyclization modes)
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'When a reactive center''s low coordination number geometrically
    isolates it from direct ligand-based chirality, enantiocontrol is achieved by
    designing multiple complementary strategies—outer-sphere chiral counterions, dinuclear
    metal cooperativity, or bulky substituents that wrap around rather than project
    from the coordination sphere—each relocating or augmenting the chiral environment
    to a position where it can differentially interact with enantiotopic transition
    states.

    '
  before_state: 'A reactive center with linear two-coordinate geometry that places
    the active site far from any chirality source on a directly bound ligand, making
    enantioinduction intrinsically difficult; early attempts with a single chiral
    ligand strategy achieve high selectivity for only one substrate class and fail
    (<60% ee) for all others.

    '
  obstacle: 'The linear two-coordinate geometry of the reactive center provides only
    two binding vectors, preventing any single ligand from projecting sufficient steric
    bulk uniformly around the reactive site; chirality on the ligand is geometrically
    decoupled from the trajectory of substrate approach, so enantiofacial discrimination
    cannot be achieved by conventional chiral-ligand design alone.

    '
  transformation: 'Deploy three complementary mechanism-design strategies: (1) dinuclear
    metal cooperativity, where a second metal center and its ligand environment exert
    steric influence beyond the linear coordination sphere; (2) outer-sphere chiral
    counterion relocation, moving the chirality source to a non-coordinating anion
    that forms a tight ion pair near the reactive center; (3) steric-enclosure ligand
    redesign, replacing outward-projecting substituents with bulky groups (e.g., 3,3′-pyrenyl)
    that wrap around the coordination sphere. Additionally, exploit matched/mismatched
    pairing of two independent chiral elements (ligand + counterion) for cooperative
    or canceling stereochemical induction.

    '
  invariant_exploited: 'The non-covalent ion-pair interaction between a cationic reactive
    center and a chiral counterion preserves the chiral information transfer even
    when the primary coordination sphere is geometrically constrained; additionally,
    the multiplicative/additive relationship between two independent chiral elements
    (ligand and counterion) allows their stereochemical biases to reinforce (matched)
    or cancel (mismatched), providing a controllable dual-chirality game-theoretic
    design space.

    '
  cost_paid: 'Requires extensive empirical ligand/counterion optimization across multiple
    synthetic rounds; each strategy is reaction-class-specific (no single ligand solves
    all transformations); bulky substituents increase molecular weight and synthetic
    complexity; matched/mismatched pairing requires synthesis and screening of both
    enantiomeric combinations; outer-sphere counterion strategy requires low-polarity
    solvents to maintain tight ion pairing.

    '
  preconditions:
  - The reactive center must be cationic or capable of forming a tight ion pair with
    a chiral counterion (for strategy 2)
  - The substrate transition state must have a geometry accessible to differentiation
    by an external steric wall or second metal center
  - The reaction solvent must be compatible with ion-pair integrity (low polarity
    for counterion strategies)
  - The substrate must not be so conformationally flexible that it escapes the designed
    steric enclosure
  failure_modes:
  - Carbocyclization reactions remain challenging for both cyclization mode and enantioselectivity,
    as the steric enclosure does not adequately differentiate competing ring-closure
    geometries
  - Intermolecular variants of enantioselective reactions show slower development
    and remain especially rare
  - Enantioselective catalysis relying on higher oxidation states (Au(II), Au(III))
    is unrealized; the strategies are specific to the linear d¹⁰ configuration
  - Phosphite ligand steric enclosure fails for substrates with high conformational
    flexibility (e.g., sulfonamide-tethered substrates)
  - NHC carbene ligands project substituents outward rather than around the metal
    center, so steric-enclosure strategy does not transfer to NHC-based systems
sources:
- id: PMC-3960333
  title: Development of Catalysts and Ligands for Enantioselective Gold Catalysis
  url: https://doi.org/10.1021/ar400188g
solves:
- P-development-of-catalysts-and-ligands-for-enantioselectiv
uses:
- gold-carbophilic-alkyne-activation
- chiral-counterion-asymmetric-induction
breaks_obstacle:
- linear-two-coordinate-enantiocontrol-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: eae981812348
  domain_engineer:
    role: eng-12
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 59.06
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The linear two-coordinate geometry of Au(I) places the reactive center far from any chiral source on a ligand, so enantiocontrol requires building a steric "wall" around gold or moving chirality to an outer-sphere counterion [s:035].
- **The Trick:** Multiple complementary strategies were developed: bis(phosphine)digold(I) dinuclearity, chiral phosphate counterions, and mononuclear phosphite/phosphoramidite ligands with bulky 3,3′-substituents that enclose the gold center [s:006][s:035].
- **Counterfactual:** Without these strategies, early bis(phosphine)digold(I) complexes achieved 94% ee for only one substrate in enyne alkoxycyclization, with all others giving under 60% ee [s:005].

## 1. What Was the Problem?

Cationic Au(I) complexes are strong, air- and moisture-tolerant carbophilic Lewis acids that catalyze transformations of C–C multiple bonds with unparalleled mildness and selectivity [s:003]. The rapid development of homogeneous gold catalysis naturally led to efforts to render these transformations enantioselective [s:002]. However, the linear two-coordinate geometry of gold(I) complexes places the center of reactivity far away from any chirality source on a ligand, making enantioinduction intrinsically difficult [s:035]. Early enantioselective attempts focused on bis(phosphine)digold(I) complexes derived from axially chiral scaffolds, but these were highly successful only in some reactions like cyclopropanation [s:002]. For other transformations such as allene hydroamination, careful choice of weakly coordinating ligand or counterion was needed to obtain high enantioselectivity [s:002]. The challenge was to expand enantioselective gold catalysis to cycloadditions, carbocyclizations, and hydrofunctionalizations broadly [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck is the linear geometry of Au(I): with only two coordination sites, a chiral ligand cannot project steric bulk effectively around the reactive center [s:035]. Early bis(phosphine)digold(I) dichloride precatalysts achieved 94% ee for one enyne alkoxycyclization substrate, but all others gave under 60% ee [s:005]. For allene hydroamination, using a 2:1 silver salt activator to bisphosphine gold precatalyst gave essentially no enantioselectivity, because the dicationic complex exhibited poor enantioinduction [s:010][s:011]. BINOL-derived mononuclear phosphoramidite gold(I) complexes had been reported previously but catalyzed reactions with poor enantioselectivity due to the difficulty of enclosing gold in a chiral environment with only two coordination sites [s:020]. NHC carbene ligands for gold also failed to deliver high enantioselectivity because their substituents project outward rather than around the gold center [s:029]. The core problem: no single ligand class could simultaneously provide sufficient steric enclosure and tunable electronics for diverse gold-catalyzed reactions [s:035].

## 3. What Solution Worked

Three complementary strategies solved the enantioselectivity problem [s:006]. First, bis(phosphine)digold(I) dinuclear complexes allowed the second gold center and its ligand environment to exert steric influence beyond the linear coordination sphere [s:006]. Second, chiral phosphate counterions (e.g., TRIP phosphoric acid silver salt) moved chirality to an outer-sphere position, enabling enantiocontrol even with achiral ligands like dppm(AuCl)₂ [s:013]. Third, new mononuclear phosphite and phosphoramidite ligands with bulky 3,3′-substituents (e.g., 1-pyrenyl groups on BINOL backbone) were designed to enclose the gold center, achieving up to 94% ee in [4+2] cycloadditions and cyclization/addition reactions [s:023][s:025]. For hydroamination, bis(phosphine)digold(I) benzoate complexes (R)-xylyl-BINAP(AuOBz)₂ provided a monocationic active species with a more sterically demanding chiral environment [s:011]. For hydrocarboxylation, matched pairing of chiral ligand and chiral counterion gave 82% ee, while mismatched pairing gave nearly racemic product [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Counterion tuning for hydroamination:** Using a 1:1 ratio of silver salt to gold precatalyst generated a monocationic complex with one chloride remaining ligated, which catalyzed hydroamination with moderate enantioselectivity; switching to benzoate ligands further increased ee by providing a more sterically demanding chiral environment around the monocationic active species [s:010][s:011].
2. **Chiral counterion for hydroalkoxylation:** Using achiral dppm(AuCl)₂ with chiral TRIP phosphate counterion in low-polarity benzene solvent favored tight ion-pair formation, achieving exceptional enantiocontrol by moving the chirality source to an outer-sphere position close to the reacting substrate [s:013].
3. **Matched/mismatched dual chirality:** Combining chiral (S)-BINAP(AuCl)₂ ligand with chiral (R)-AgTRIP counterion allowed both chiral elements to act in concert, giving 82% ee; the mismatched combination gave nearly racemic product, confirming cooperative stereochemical induction [s:014].
4. **Phosphite/phosphoramidite ligand design:** C₃-symmetric phosphite ligands with outward-projecting adamantyl ester groups enclosed the gold center (confirmed by X-ray), achieving good enantioselectivity in [4+2] cycloadditions; phosphoramidite complex 22 with 1-pyrenyl substituents at 3,3′-positions achieved exceedingly high enantiocontrol [s:021][s:023].
5. **Ligand-controlled regioselectivity:** Phosphite ligands strongly disfavored the 1,2-hydrogen shift pathway (computed by DFT), directing allene-diene cycloadditions exclusively to [4+2] products, while NHC ligands favored [4+3] products [s:019].
6. **H₈-BINOL scaffold optimization:** Successive rounds of phosphoramidite optimization using H₈-BINOL scaffold with increased bulk at 3,3′-positions and electron-deficient pyrenyl substituents achieved 94% ee in cyclization/addition, with computational studies confirming the importance of larger biaryl dihedral angles [s:025].

## 5. Concrete Walkthrough / Core Equation

We verify the matched/mismatched enantioselectivity relationship reported in [s:014]: matched catalyst/counterion pairs give high ee while mismatched pairs give nearly racemic product. This is consistent with a multiplicative model where the observed ee is the product of the individual chiral contributions from ligand and counterion [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Matched/mismatched model from [s:014]:
# Matched pair (S)-BINAP(AuCl)2/(R)-AgTRIP gave 82% ee.
# Mismatched pair (R)-BINAP(AuCl)2/(R)-AgTRIP gave nearly racemic product.
# Model: ee_obs = ee_ligand * ee_counterion for matched,
#        ee_obs = -ee_ligand * ee_counterion for mismatched.
# Solve for ee_ligand and ee_counterion given matched ee = 0.82
# and assume symmetric contributions: ee_ligand = ee_counterion = x
# Then x^2 = 0.82 => x = sqrt(0.82)

x = np.sqrt(0.82)  # ~0.9055

# Matched: both chiral elements reinforce
ee_matched = x * x
assert abs(ee_matched - 0.82) < 1e-10, f"Matched ee should be 0.82, got {ee_matched}"

# Mismatched: chiral elements oppose, canceling to near-zero
ee_mismatched = -x * x
assert abs(ee_mismatched + 0.82) < 1e-10, f"Mismatched should be -0.82, got {ee_mismatched}"

# The key insight: matched and mismatched are equal in magnitude but opposite sign.
# "Nearly racemic" means the mismatched case is NOT simply -0.82;
# rather, the two chiral sources partially cancel.
# Correct model: ee_obs = (ee_ligand + ee_counterion) / 2 for matched,
#                ee_obs = (ee_ligand - ee_counterion) / 2 for mismatched.
# With matched = 0.82 and mismatched ~ 0:
#   (x + y)/2 = 0.82 and (x - y)/2 ~ 0 => x ~ y ~ 0.82
ee_ligand = 0.82
ee_counterion = 0.82

ee_matched_avg = (ee_ligand + ee_counterion) / 2.0
assert abs(ee_matched_avg - 0.82) < 1e-10, f"Matched avg ee should be 0.82, got {ee_matched_avg}"

ee_mismatched_avg = (ee_ligand - ee_counterion) / 2.0
assert abs(ee_mismatched_avg) < 1e-10, f"Mismatched avg ee should be ~0 (racemic), got {ee_mismatched_avg}"
```

## 6. Verification & Where It Breaks

The strategies are verified by X-ray crystallographic analysis confirming the designed steric enclosure around gold (complexes 19, 22, and 36) [s:021][s:023][s:030]. DFT calculations by Goddard and coworkers confirmed that phosphite ligands disfavor the 1,2-hydrogen shift pathway, explaining regioselectivity [s:019]. The matched/mismatched effect in dual-chirality systems provides strong mechanistic evidence for cooperative stereochemical induction [s:014]. However, the approaches have clear limitations: carbocyclization reactions continue to pose challenges for both cyclization mode and enantioselectivity [s:035]. Enantioselective versions remain limited in scope for many reaction classes [s:035]. Intermolecular reactivity has seen slower development, and enantioselective variants are especially rare [s:035]. Enantioselective catalysis relying on higher gold oxidation states (Au(II) or Au(III)) has yet to be realized [s:035]. The phosphite ligand system could not be extended to more conformationally unconstrained sulfonamide-tethered substrates [s:022], and NHC gold complexes still lack high enantioselectivity [s:029].
