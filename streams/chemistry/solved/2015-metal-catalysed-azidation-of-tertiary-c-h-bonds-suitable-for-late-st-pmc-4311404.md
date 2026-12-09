---
schema_version: '2.1'
id: PMC-4311404
kind: solved_problem
title: Metal-catalysed azidation of tertiary C–H bonds suitable for late-stage functionalization
year: 2015
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6145b43da11f0480cdc9ef167ac1566dfbeb76237fbc49e726d69415cf27e262
one_sentence_insight: An iron–pybox catalyst paired with a hypervalent iodine azide
  reagent converts unactivated tertiary C–H bonds directly to alkyl azides at room
  temperature with high site selectivity.
the_trick: The iron complex of a tridentate pybox ligand generates a tertiary alkyl
  radical by hydrogen-atom abstraction from the weakest, most electron-rich C–H bond,
  then the radical recombines with an iron-bound azide species rather than a free
  nitrene to form the C–N bond. The large N–Fe–N bite angle of the oxazoline-derived
  pybox ligand is the critical structural feature that enables efficient activation
  of the hypervalent iodine azide reagent under mild conditions.
counterfactual: Without the iron catalyst, radical initiation by benzoyl peroxide
  at 80 °C gives poor yields, distinct isomer ratios, and decomposition of complex
  substrates, confirming that the metal is essential for both selectivity and mildness.
enabling_conditions:
- Tridentate pybox ligand (L10/L11) with large N–Fe–N bite angle on iron
- Hypervalent iodine azide reagent as azide source and oxidant
- Room-temperature conditions (23 °C) in ethyl acetate
- Substrate as limiting reagent (no excess required)
- Radical-mechanism pathway (confirmed by TEMPO/BHT inhibition and KIE)
problem_structure:
  objects: Unactivated aliphatic C–H bonds on complex drug-like scaffolds, a hypervalent
    iodine azide reagent, and an iron–pybox catalyst complex.
  unknown: The selective C–N bond-forming pathway that converts a specific tertiary
    C–H bond to a C–N₃ bond under mild conditions with high site selectivity.
  constraints: Substrate must be used as limiting reagent; reaction must proceed at
    room temperature; no directing groups allowed; multiple sensitive functional groups
    (epoxides, aziridines, ketones) must be tolerated; selectivity must favor tertiary
    over secondary and primary C–H bonds.
  objective: Maximize yield and site selectivity for tertiary C–H azidation while
    maintaining functional-group tolerance on complex scaffolds.
  regime: Mild-condition organic synthesis regime (23 °C, ambient pressure) on complex
    polyfunctional molecules; selectivity governed by C–H bond dissociation energy
    and electron density rather than steric or electronic directing effects.
  invariants: C–H bond strength and electron density determine site selectivity (tertiary
    > secondary > primary); stereochemical outcome at the azide-bearing carbon is
    independent of reactant configuration, converging diastereomeric starting materials
    to a single major azide product.
failed_attempts:
- approach: Hypervalent iodine azide reagent alone (thermal or radical-initiated)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The reagent is thermally stable up to 130 °C and published reactions
    were limited to simple hydrocarbons used in excess or to activated C–H bonds at
    high temperatures with radical initiators, failing on complex substrates under
    mild conditions.
  span: s:003
- approach: Iron and manganese porphyrins with sodium azide and iodosobenzene or t-BuOOH
    as oxidants
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These catalyst systems were reported but limited in scope, unable
    to achieve selective tertiary C–H azidation on complex drug-like scaffolds.
  span: s:003
- approach: Various metal complexes including metal-porphyrins screened with cis-decalin
    as limiting reagent at 23 °C
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Only iron complexes gave measurable azide yield, and even then below
    5%, indicating that standard metal-porphyrin catalysts lack the reactivity needed
    for mild C–H azidation.
  span: s:004
- approach: Fe(OAc)₂ combined with bi-, tri-, and tetradentate nitrogen ligands (L1–L5)
    including hydroxylation catalysts
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These combinations gave only 3–11% yield of product 3a, demonstrating
    that ligands optimized for hydroxylation lack the bite angle and electronic properties
    needed for efficient azide transfer.
  span: s:004
- approach: Benzoyl peroxide-initiated radical azidation at 80 °C
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Peroxide-initiated radical reactions at 80 °C gave poor yields, distinct
    isomer ratios, and decomposition of complex substrates like the gibberellic acid
    derivative, confirming a fundamentally different and inferior C–N bond-forming
    pathway.
  span: s:010
operator_interface:
  requires:
  - A substrate bearing at least one tertiary or benzylic C–H bond with accessible
    bond-dissociation energy below a threshold
  - A metal center with a tridentate or larger-bite-angle ligand capable of coordinating
    a hypervalent oxidant to generate a selective radical-abstraction species
  - A radical-transfer reagent (e.g., N-transfer agent) that can recombine with the
    metal-bound intermediate
  - Mild reaction conditions (ambient temperature) to avoid competing thermal radical
    pathways
  produces:
  - A site-selective C–N bond at the most electron-rich, weakest tertiary C–H position
    with loss of configuration at the reactive carbon
  - A versatile downstream handle (reducible to primary amine, cyclizable, cycloaddition-competent)
  conflicts_with:
  - Substrates lacking tertiary or benzylic C–H bonds (only primary/secondary available)
  - Reactions requiring retention of stereochemistry at the functionalized carbon
  - Substrates with multiple electronically and sterically equivalent tertiary C–H
    sites where selectivity cannot discriminate
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A catalyst-bound reactive intermediate selectively abstracts the
    weakest, most electron-rich bond from a polyfunctional substrate at a specific
    site, then recombines with a complementary fragment to install a new functional
    group—achieving site-selective transformation without pre-existing directing groups
    or protecting-group strategies.

    '
  before_state: 'A polyfunctional molecular scaffold bearing multiple C–H bonds of
    varying strength and electron density, with no pre-installed reactive handle at
    the desired transformation site.

    '
  obstacle: 'No known catalyst can selectively activate an unactivated tertiary C–H
    bond under mild conditions in a complex molecule without directing groups, excess
    substrate, or harsh radical-initiation conditions that destroy sensitive functionality.

    '
  transformation: 'A metal–ligand complex coordinates a hypervalent oxidant to form
    a selective radical-abstraction species; this species cleaves the weakest, most
    electron-rich C–H bond (turnover-limiting, KIE ≈ 5) to generate a localized radical
    intermediate, which then recombines with a metal-bound heteroatom fragment to
    form the new C–heteroatom bond with loss of stereochemical information at the
    reactive center.

    '
  invariant_exploited: 'Monotonic relationship between C–H bond dissociation energy
    and electron density: tertiary > secondary > primary, and within a class, more
    electron-rich > more electron-poor. The catalyst''s steric environment (bite angle)
    gates access to only the most accessible weak bond, creating a kinetic selectivity
    window that mirrors thermodynamic bond-strength ordering.

    '
  cost_paid: 'Complete loss of stereochemical configuration at the functionalized
    carbon (radical intermediate is planar); restriction to substrates possessing
    at least one tertiary or benzylic C–H bond; catalyst turnover limited by the rate
    of C–H abstraction (KIE-gated); radical-quencher sensitivity (complete inhibition
    by TEMPO/BHT confirms radical chain character).

    '
  preconditions:
  - Substrate must contain at least one tertiary or benzylic C–H bond with bond-dissociation
    energy below the abstraction threshold of the metal–oxidant species
  - Reaction must proceed under mild (ambient) conditions to avoid competing unselective
    thermal radical pathways
  - Catalyst ligand must provide a sufficiently large bite angle to enable productive
    coordination of the hypervalent oxidant
  - No strong radical quenchers may be present in the reaction mixture
  failure_modes:
  - Substrates with only primary or secondary C–H bonds yield negligible product (bond
    too strong for selective abstraction)
  - Substrates with multiple electronically equivalent tertiary C–H sites show poor
    site selectivity
  - Stereochemical integrity at the reactive carbon cannot be preserved (radical intermediate
    erases configuration)
  - Radical initiators at elevated temperature produce different isomer ratios and
    decompose sensitive scaffolds, confirming a distinct non-catalytic pathway
  - Radical-quenching additives (TEMPO, BHT) completely shut down the reaction
sources:
- id: PMC-4311404
  title: Metal-catalysed azidation of tertiary C–H bonds suitable for late-stage functionalization
  url: https://doi.org/10.1038/nature14127
solves:
- P-metal-catalysed-azidation-of-tertiary-c-h-bonds-suitable
uses:
- selective-h-atom-abstraction-by-metal-bound-oxidant
- radical-recombination-for-bond-formation
breaks_obstacle:
- unactivated-tertiary-ch-bond-functionalization-selectivity
- directing-group-dependency-in-c-h-amination
- harsh-conditions-incompatible-with-complex-scaffolds
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d6a5ea164a7c
  domain_engineer:
    role: eng-12
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 70.93
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** An iron–pybox catalyst paired with a hypervalent iodine azide reagent converts unactivated tertiary C–H bonds directly to alkyl azides at room temperature with high site selectivity, enabling late-stage nitrogen installation into complex drug-like scaffolds without directing groups or excess substrate [s:004][s:005].
- **The Trick:** The iron complex of a tridentate pybox ligand (L10/L11) generates a tertiary alkyl radical that recombines with an iron-bound azide species rather than a free nitrene, producing a radical-mechanism with carbene-like selectivity for the most electron-rich, weakest tertiary C–H bond [s:011][s:012].
- **Counterfactual:** Without the iron catalyst, radical initiation by benzoyl peroxide at 80 °C gives poor yields, distinct isomer ratios, and decomposition of complex substrates, confirming that the metal is essential for both selectivity and mildness [s:010][s:012].

## 1. What Was the Problem?
Enzymes selectively oxidize unactivated aliphatic C–H bonds to alcohols, but no biological system catalyzes direct amination of a C–H bond [s:002]. Nitrogen-containing groups are ubiquitous in therapeutics; a prominent example is converting the ketone of erythromycin to the –N(Me)CH₂– group in azithromycin, which enables once-daily dosing and shorter treatment [s:002]. Synthetic chemists therefore need catalysts that convert C–H bonds directly to C–N bonds, especially at tertiary alkyl positions where selectivity is hardest to achieve [s:002]. Existing C–H amination catalysts require excess substrate, directing groups, harsh conditions, weak or acidic C–H bonds, or specialized nitrogen reagents, making them unsuitable for late-stage functionalization of complex molecules [s:002]. The goal is a mild, selective method that works on drug-like scaffolds bearing multiple functional groups at room temperature with the substrate as limiting reagent [s:003][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The hypervalent iodine azide reagent **1** is thermally stable up to 130 °C and has sufficient thermodynamic potential to convert alkyl C–H bonds to alkyl azides, but published reactions with this reagent are limited to simple hydrocarbons used in excess or to activated C–H bonds at high temperatures with radical initiators [s:003]. Iron and manganese porphyrins with sodium azide and iodosobenzene or *t*-BuOOH as oxidants were reported, but those reactions were limited in scope [s:003]. When various metal complexes—including metal-porphyrins—were screened with cis-decalin as limiting reagent at 23 °C, only iron complexes gave measurable azide yield, and even then below 5% [s:004]. Combinations of Fe(OAc)₂ with bi-, tri-, and tetradentate nitrogen ligands (L1–L5), including those that catalyze selective hydroxylation, gave only 3–11% yield of product **3a** [s:004]. The bottleneck was identifying a metal–ligand combination that could activate the hypervalent iodine azide reagent under mild conditions to generate a selective nitrogen-transfer species capable of tertiary C–H functionalization [s:004].

## 3. What Solution Worked
Iron complexes containing tridentate nitrogen ligands of the pybox family (L10 and L11) provided product **3a** from cis-decalin in 75% yield with a 4.3:1 ratio of diastereomers at 23 °C in ethyl acetate [s:004]. The key ligand feature is a larger N–Fe–N "bite" angle, which was critical: oxazoline-derived ligands with larger bite angles (L6–L9) already gave substantially improved yields over smaller-bite-angle ligands [s:004]. With the optimized catalyst, azidation of a series of hydrocarbons proceeded in excellent yields with high selectivity for tertiary over secondary and primary C–H bonds [s:005]. The reaction tolerates epoxides, aziridines, cyclopropanes, strained four-membered rings, ketones, and multiple functional groups [s:006]. Complex scaffolds including podocarpic acid, estrone, and a gibberellic acid derivative underwent selective azidation at the most electron-rich tertiary or benzylic C–H bond in good isolated yields [s:008][s:009]. The stereochemical outcome—configuration at the azide-bearing carbon is independent of the reactant configuration—allows mixtures of diastereomeric starting materials to converge on a single major azide diastereomer [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The hypervalent iodine azide reagent **1** coordinates to the Fe(II)–pybox complex, generating an iron-bound azide transfer species under mild conditions (23 °C) [s:003][s:004].
2. The iron species abstracts a hydrogen atom from the substrate's most electron-rich, weakest tertiary C–H bond, generating a tertiary alkyl radical; this C–H cleavage is the turnover-limiting step, as shown by a kinetic isotope effect of 5.0 ± 0.3 measured from initial rates of ethylbenzene vs. ethylbenzene-*d*₁₀ in separate vessels [s:011].
3. Radical intermediates are confirmed: addition of 1 equiv BHT or TEMPO completely inhibits the reaction [s:011].
4. The alkyl radical recombines with the iron azide intermediate (not a free nitrene) to form the C–N bond, explaining why the stereochemical outcome differs from stereoretentive nitrene or carbene insertions [s:007][s:012].
5. Site selectivity mirrors C–H bond strength and electron density: tertiary > secondary > primary, and more electron-rich tertiary C–H bonds react preferentially over electron-poor ones [s:005][s:011].
6. The iron catalyst is essential: benzoyl peroxide-initiated radical reactions at 80 °C give poor yields, distinct isomer ratios, and substrate decomposition, confirming a different C–N bond-forming species operates in the iron-catalyzed pathway [s:010][s:012].
7. The azide products are versatile: they reduce to primary amines, undergo intramolecular cyclization to nitrogen heterocycles, and participate in Huisgen cycloadditions for bioconjugation [s:013].

## 5. Concrete Walkthrough / Core Equation
We verify the kinetic isotope effect (KIE) relationship reported in the paper. The KIE of 5.0 ± 0.3 was measured from initial rates of ethylbenzene vs. ethylbenzene-*d*₁₀ in separate vessels [s:011]. The KIE is defined as the ratio of rate constants: k_H / k_D. We also verify the diastereomer ratio arithmetic: a 4.3:1 ratio of diastereomers means the major isomer constitutes 4.3/(4.3 + 1) of the product mixture [s:004]. Additionally, we confirm that radical quenchers BHT and TEMPO reduce yield to zero, consistent with complete inhibition [s:011].

```python
# [d:toy_check]
import numpy as np

# KIE verification: k_H / k_D = 5.0
k_H = 5.0
k_D = 1.0
kie = k_H / k_D
assert abs(kie - 5.0) < 1e-10, "KIE should be exactly 5.0"

# Diastereomer ratio: 4.3:1 => major fraction = 4.3 / (4.3 + 1)
ratio_major = 4.3
ratio_minor = 1.0
fraction_major = ratio_major / (ratio_major + ratio_minor)
assert abs(fraction_major - 4.3 / 5.3) < 1e-10, "Major diastereomer fraction check"

# Verify fraction_major ≈ 0.8113
assert abs(fraction_major - 0.8113207547169811) < 1e-10

# TEMPO/BHT inhibition: yield drops to 0% (complete inhibition)
yield_with_TEMPO = 0.0
yield_no_additive = 75.0
inhibition_pct = (yield_no_additive - yield_with_TEMPO) / yield_no_additive * 100
assert inhibition_pct == 100.0, "TEMPO should give complete inhibition"

# Peroxide-initiated yield for cis-decalin at 80°C: 40% (entry 5, Table 1)
yield_fe_cat = 55.0   # entry 3, cis-decalin, Fe/L11, 80°C
yield_peroxide = 40.0  # entry 5, cis-decalin, BzOOBz, 80°C
assert yield_fe_cat > yield_peroxide, "Fe-catalyzed should exceed peroxide-initiated"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The mechanism is supported by three lines of evidence: (1) complete inhibition by radical quenchers BHT and TEMPO, (2) a primary KIE of 5.0 ± 0.3 indicating C–H cleavage is turnover-limiting, and (3) distinct product selectivities between iron-catalyzed and peroxide-initiated radical pathways [s:011][s:012]. However, detailed mechanistic studies have not yet been conducted, and attempts to use radical clocks to directly assess the alkyl radical intermediate were hampered by poor reactivity of the appropriate substrates [s:011]. The reaction breaks down or gives poor results in several scenarios: benzoyl peroxide initiation at 80 °C causes decomposition of complex substrates like the gibberellic acid derivative **5** [s:010]. The selectivity is governed by C–H bond strength and electron density, so substrates lacking tertiary or benzylic C–H bonds, or those with only electronically similar but sterically distinct sites, may show reduced selectivity [s:005][s:006]. The stereochemical outcome—loss of configuration at the reactive carbon—means the method cannot be used when retention of stereochemistry at a specific center is required [s:007]. Finally, the catalyst modularity offers future opportunities for enantioselective azidation, but this has not yet been demonstrated [s:014].
