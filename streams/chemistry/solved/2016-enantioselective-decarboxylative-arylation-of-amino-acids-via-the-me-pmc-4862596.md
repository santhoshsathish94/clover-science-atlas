---
schema_version: '2.1'
id: PMC-4862596
kind: solved_problem
title: Enantioselective Decarboxylative Arylation of α-Amino Acids via the Merger
  of Photoredox and Nickel Catalysis
year: 2016
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: df29672ba79a54f7cd6cfe0cb6784097ed552ce983067c132ed83a9e177970f8
one_sentence_insight: Merging photoredox and nickel catalysis enables enantioconvergent
  decarboxylative Csp3–Csp2 cross-coupling of α-amino acids into chiral benzylic amines
  with high enantiomeric excess.
the_trick: A photocatalyst oxidizes and decarboxylates the α-amino acid to generate
  a prochiral α-amino radical, which is intercepted by a chiral Ni(II)–aryl complex
  formed via oxidative addition of an aryl halide. The resulting diorganonickel(III)
  adduct undergoes reductive elimination to forge the Csp3–Csp2 bond, with stereocontrol
  determined entirely by the configuration of a semicorrin-like bis(oxazoline) chiral
  ligand bearing para-tert-butyl substituents.
counterfactual: Without the semicorrin-like bis(oxazoline) ligand with para-tert-butyl
  substituents, the reaction fails to achieve high enantioselectivity; conventional
  chiral 1,2-diamine and bis(oxazoline) ligands that work in related nickel-catalyzed
  couplings are ineffective for this decarboxylative arylation. Without the photocatalyst
  or light, the α-amino acid cannot be oxidized and decarboxylated to generate the
  required α-amino radical intermediate.
enabling_conditions:
- Semicorrin-like bis(oxazoline) ligand (S,S)-6 with para-tert-butyl substituents
  (commercially available and air-stable)
- Photocatalyst-mediated single-electron oxidation of carboxylate to trigger decarboxylation
- N-Boc protection of α-amino acid substrates (N-Cbz protection reduces yield to 45%)
- Aryl halide coupling partner with appropriate electronic properties (electron-neutral
  Ph–I gives modest 66% ee)
- Synergistic dual catalysis requiring nickel complex, chiral ligand, photocatalyst,
  and light simultaneously
problem_structure:
  objects: α-Amino acids (N-Boc-protected, with diverse side chains), aryl halides,
    chiral bis(oxazoline) ligands, nickel catalyst, and photocatalyst.
  unknown: The three-dimensional stereochemical configuration (R or S) at the newly
    formed Csp3 stereocenter of the benzylic amine product.
  constraints: The prochiral α-amino radical intermediate is planar and achiral, so
    stereochemistry must be set entirely during C–C bond formation at the nickel center.
    The chiral ligand environment around nickel dictates which enantioface of the
    radical is captured.
  objective: Maximize enantiomeric excess and yield of the benzylic amine product
    while maintaining functional-group tolerance across diverse α-amino acid and aryl
    halide substrates.
  regime: Catalytic cross-coupling regime involving radical intermediates generated
    photochemically and intercepted by a transition-metal complex; operates at mild
    conditions compatible with sensitive functional groups.
  invariants: The configuration of the chiral ligand uniquely determines the absolute
    configuration of the product; using (S,S)-6 versus (R,R)-6 yields opposite enantiomers
    from the same enantiopure starting material.
failed_attempts:
- approach: Chiral nickel-catalyzed asymmetric cross-coupling of racemic alkyl halides
    with pre-formed organometallic nucleophiles (organozinc, -boron, -silicon, -magnesium,
    -zirconium)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: This approach required pre-formed organometallic reagents and racemic
    Csp3–halide starting materials rather than direct use of naturally abundant α-amino
    acids, making it impossible to leverage the vast library of commercially available
    amino acids as coupling partners.
  span: s:003
- approach: Dual photoredox–nickel catalysis platform for decarboxylative arylation
    using carboxylic acids as nucleophile surrogates
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: While this platform successfully enabled carboxylic acids to replace
    organometallic nucleophiles in nickel-mediated fragment couplings, the metallaphotoredox-mediated
    decarboxylative arylation had not been made enantioselective, leaving the stereochemical
    outcome uncontrolled.
  span: s:004
- approach: Chiral 1,2-diamine and bis(oxazoline) ligands previously used in related
    asymmetric nickel-catalyzed cross-coupling reactions with organometallic nucleophiles
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These ligand classes, despite extensive use in related asymmetric
    nickel-catalyzed cross-coupling reactions employing organometallic nucleophiles,
    were found to be ineffective for the enantioselective decarboxylative arylation,
    failing to provide adequate stereochemical control in the radical-intercept regime.
  span: s:007
operator_interface:
  requires:
  - A prochiral radical intermediate that is planar (sp2-hybridized) at the stereocenter-forming
    carbon, erasing prior stereochemical information
  - A chiral metal center whose ligand environment can differentiate the two faces
    of the prochiral radical during bond formation
  - A photocatalyst whose redox potential is sufficient to oxidize the carboxylate
    precursor to trigger radical generation
  - A metal catalyst capable of both oxidative addition with an aryl electrophile
    and radical interception to form a high-valent organometallic intermediate
  produces:
  - A single stereoisomer of a coupled product with enantiomeric excess determined
    solely by the chiral ligand configuration, independent of the starting material's
    stereochemistry
  - Stereochemical inversion or retention controlled by switching between enantiomeric
    ligand configurations
  conflicts_with:
  - Substrates whose protecting groups alter coordination to the chiral metal center,
    degrading yield
  - Coupling partners with electronic properties far from the optimized range, reducing
    enantioselectivity
  - Radical intermediates that are not planar at the stereocenter-forming carbon (e.g.,
    bridged or conformationally locked radicals)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Two independent catalytic cycles—one oxidative and one reductive—are
    merged so that a prochiral planar intermediate generated by the first cycle is
    intercepted by a chiral second cycle, collapsing a stereochemistry-dependent problem
    into a stereochemistry-independent one whose outcome is governed entirely by the
    chiral environment of the second catalyst.

    '
  before_state: 'A racemic or enantiopure substrate bearing a stereocenter adjacent
    to a leaving group, with no established method to couple it enantioselectively
    to a second reaction partner via a radical intermediate.

    '
  obstacle: 'The radical intermediate at the stereocenter-forming carbon is planar
    and achiral, erasing any prior stereochemical information; existing chiral ligand
    classes designed for two-electron organometallic pathways fail to induce enantioselectivity
    when the intermediate is a freely diffusing radical.

    '
  transformation: '(1) An oxidative photocatalytic cycle generates a prochiral planar
    radical by single-electron oxidation and loss of a small-molecule byproduct from
    the substrate. (2) A chiral metal catalyst independently undergoes oxidative addition
    with an electrophilic partner. (3) The chiral metal intercepts the prochiral radical
    to form a high-valent diorganometallic intermediate. (4) Reductive elimination
    forges the new bond under facial selectivity imposed entirely by the chiral ligand,
    producing a single enantiomer regardless of the substrate''s initial stereochemistry.

    '
  invariant_exploited: 'The planar (sp2) geometry of the radical intermediate guarantees
    complete erasure of substrate stereochemistry, making the product''s absolute
    configuration a deterministic function of the chiral ligand''s facial bias rather
    than the substrate''s configuration—enabling enantiostereoconvergence.

    '
  cost_paid: 'Requires a photocatalyst with a precisely matched redox window (strong
    enough to oxidize the carboxylate but not other functional groups), a carefully
    screened chiral ligand class (most standard chiral ligands fail), and rigorous
    exclusion of oxygen and moisture; substrate scope is limited to protecting groups
    compatible with the chiral metal coordination sphere.

    '
  preconditions:
  - The substrate must undergo irreversible loss of a small-molecule byproduct upon
    one-electron oxidation to yield a planar prochiral radical at the stereocenter-forming
    carbon
  - A chiral metal catalyst must be identified whose ligand creates sufficient steric
    and electronic differentiation of the two radical faces during bond formation
  - The photocatalyst redox potential must be thermodynamically matched to the substrate's
    oxidation potential without over-oxidizing other components
  - The electrophilic coupling partner must undergo oxidative addition to the metal
    catalyst at a rate compatible with radical interception
  failure_modes:
  - If the radical intermediate is not planar (e.g., conformationally biased or bridged),
    residual stereochemical memory leaks through and enantioselectivity collapses
  - If the chiral ligand cannot differentiate the two radical faces (as with standard
    1,2-diamine or bis(oxazoline) ligands in this context), racemic product is obtained
  - If the protecting group on the substrate coordinates too strongly or too weakly
    to the chiral metal center, yield and ee degrade
  - If the coupling partner's electronics are mismatched to the optimized range, the
    reductive elimination step becomes diastereoselectivity-blind, reducing ee
sources:
- id: PMC-4862596
  title: Enantioselective Decarboxylative Arylation of α-Amino Acids via the Merger
    of Photoredox and Nickel Catalysis
  url: https://doi.org/10.1021/jacs.5b13211
solves:
- P-enantioselective-decarboxylative-arylation-of-amino-acid
uses:
- photoredox-single-electron-transfer
- hyperconverged-resource-pooling
breaks_obstacle:
- racemic-substrate-enantiostereoconvergence
- chiral-ligand-incompatibility-with-radical-intermediate
depends_on:
- id: PMC-5664923
  span: s:004
  reason: '[s:004] explicitly cites the dual photoredox–nickel catalysis platform
    enabling carboxylate oxidation–CO₂ extrusion as a generic mechanism for nucleophile
    activation, which this work extends to enantioselective Csp3–Csp2 coupling.'
combines_with: []
provenance:
  memory_snapshot_sha: b133765745c7
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 72.8
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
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

- **One-Sentence Insight:** Merging photoredox and nickel catalysis enables an enantioconvergent decarboxylative C<sub>sp3</sub>–C<sub>sp2</sub> cross-coupling that transforms abundant α-amino acids and aryl halides into chiral benzylic amines in high enantiomeric excess [s:002].
- **The Trick:** A photocatalyst oxidizes and decarboxylates the α-amino acid to generate a prochiral α-amino radical, which is intercepted by a chiral Ni(II)–aryl complex formed via oxidative addition, achieving stereocontrol entirely through the chiral ligand configuration [s:006].
- **Counterfactual:** Without the chiral 1,2-diamine or bis(oxazoline) ligands (which were ineffective), the semicorrin-like bis(oxazoline) ligand with *para*-*tert*-butyl substituents (ligand *(S,S)*-**6**) was essential for high enantioselectivity and yield [s:007].

## 1. What Was the Problem?

Benzylic amines are a subunit in a wide array of bioactive compounds, including agrochemicals, natural products, and pharmaceuticals such as rivastigmine for Alzheimer's disease and repaglinide for type II diabetes [s:005]. The development of enantioselective methods for the synthesis of this important pharmacophore from inexpensive starting materials remained an important challenge [s:005]. Prior nickel-catalyzed asymmetric cross-coupling required racemic C<sub>sp3</sub>–halide containing starting materials and traditional organometallic nucleophiles (e.g., organozinc, -boron, -silicon, -magnesium, and -zirconium reagents) [s:003]. The bottleneck was that no method existed to directly use naturally abundant α-amino acids as coupling partners in enantioselective C<sub>sp3</sub>–C<sub>sp2</sub> bond formation [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Chiral nickel catalysts had been employed since 2005 to achieve enantioselective coupling of racemic alkyl halides with organometallic nucleophiles, but this required pre-formed organometallic reagents rather than direct carboxylic acid utilization [s:003]. A dual photoredox–nickel catalysis platform had been introduced enabling carboxylate oxidation–CO₂ extrusion as a generic mechanism for nucleophile activation, allowing carboxylic acids to replace organometallic nucleophiles in nickel-mediated fragment couplings [s:004]. However, this metallaphotoredox-mediated decarboxylative arylation had not been made enantioselective [s:005]. The critical gap was that chiral 1,2-diamine and bis(oxazoline) ligands, which had found extensive use in related asymmetric nickel-catalyzed cross-coupling reactions employing organometallic nucleophiles, were ineffective for this enantioselective decarboxylative arylation [s:007].

## 3. What Solution Worked

The successful merger combined enantioselective nickel-catalyzed cross-coupling with metallaphotoredox-mediated decarboxylative arylation to enable a one-step synthesis of enantioenriched benzylic amines from naturally occurring α-amino acids using light and a synergistic catalytic system [s:005]. The optimized protocol employed semicorrin-like bis(oxazoline) ligand *(S,S)*-**6** with *para*-*tert*-butyl substituents, which is commercially available and air-stable [s:007]. A variety of N-Boc-protected α-amino acids bearing alkyl side chains (protected Leu, Ser, Asp, Glu, and Lys) were arylated with 71–84% yield and 82–92% ee [s:009]. For α-amino acids bearing a CH₂Ar side chain, ligand **5** proved optimal, delivering 51–76% yield and 84–91% ee [s:009]. The mild nature of this protocol allowed for the presence of a wide range of functional groups, including carbamate, ether, ester, alkyl chloride, carbonate, indole, and thiophene moieties [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Photocatalyst-mediated oxidation and decarboxylation of an α-amino acid produces a prochiral α-amino radical [s:006].
2. Simultaneously, activation of an aryl halide via oxidative addition leads to a Ni(II)–aryl complex [s:006].
3. The Ni(II)–aryl complex intercepts the newly generated α-amino radical to form a diorganonickel(III) adduct [s:006].
4. The diorganonickel(III) adduct undergoes reductive elimination to forge the desired C<sub>sp3</sub>–C<sub>sp2</sub> bond [s:006].
5. The presence of an appropriate chiral ligand induces enantioselectivity, with the stereochemical outcome determined entirely by the configuration of the ligand [s:006].
6. Control experiments established that the nickel complex, the chiral ligand, the photocatalyst, and light are all essential for the reaction [s:008].
7. Using either *(S,S)*-**6** or *(R,R)*-**6** as the chiral ligand leads to the formation of opposite enantiomers of the desired product from enantiopure Boc-L-Leu-OH [s:008].

## 5. Concrete Walkthrough / Core Equation

Consider the cross-coupling of N-Boc-leucine with 4-bromobenzonitrile using ligand *(S,S)*-**6** [d:toy_check]. The reaction transforms a racemic or enantiopure α-amino acid into a single enantiomer of a benzylic amine product. The key algebraic relationship is the enantiomeric excess calculation: ee = |R − S|/(R + S) × 100%. For a product with 92% ee, the enantiomeric ratio is 96:4 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Enantiomeric excess formula: ee = |R - S| / (R + S) * 100
# For 92% ee, verify the enantiomeric ratio
ee_target = 92.0
# If R + S = 100, then |R - S| = 92
# Solving: R = 96, S = 4
R = (100 + ee_target) / 2
S = (100 - ee_target) / 2

# Verify the formula
ee_calculated = abs(R - S) / (R + S) * 100
assert np.isclose(ee_calculated, 92.0), f"Expected 92% ee, got {ee_calculated}"

# Verify enantiomeric ratio sums to 100
assert np.isclose(R + S, 100.0), f"R + S should equal 100, got {R + S}"

# Verify ratio is 96:4
assert np.isclose(R, 96.0) and np.isclose(S, 4.0), f"Expected 96:4 ratio, got {R}:{S}"
```

## 6. Verification & Where It Breaks

The protocol was verified through control experiments establishing that the nickel complex, the chiral ligand, the photocatalyst, and light are all essential components [s:008]. The stereochemical outcome was confirmed to be determined entirely by the configuration of the ligand, as using either *(S,S)*-**6** or *(R,R)*-**6** leads to the formation of opposite enantiomers from enantiopure Boc-L-Leu-OH [s:008]. The generality of this protocol was illustrated through the cross-coupling of a variety of amino acids and aryl halides, with the utility demonstrated for the preparation of pharmaceutically relevant compounds [s:012]. Products bearing bis-trifluoromethylphenyl substitution and methylbenzoate groups could be advanced to corresponding bioactive compounds through straightforward synthetic sequences such as amide coupling and Buchwald–Hartwig amination [s:011]. The protocol breaks down in yield when N-Cbz-protected substrates are employed, delivering only 45% yield with 88% ee compared to the optimized N-Boc-protected substrates [s:009]. Additionally, when an electron-neutral aryl halide (Ph–I) was employed as a coupling partner with N-Boc-protected phenylalanine, the desired benzylic amine was generated with more modest ee (66%) [s:010].
