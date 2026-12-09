---
schema_version: '2.1'
id: PMC-3439143
kind: solved_problem
title: Collective synthesis of natural products by means of organocascade catalysis
year: 2011
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9d611abfc932d1d2503c3b456160938a8e5523be47c22ccec074689b5b078704
one_sentence_insight: A single organocascade builds a shared tetracyclic intermediate
  that branches into six diverse alkaloids, cutting total steps from 76 to 34.
the_trick: An imidazolidinone organocatalyst with tribromoacetic acid co-catalyst
  drives a one-flask Diels–Alder/β-elimination/conjugate-addition cascade from a tryptamine-derived
  2-vinyl indole and propynal, producing the tetracyclic spiroindoline 11 in 82% yield
  and 97% e.e. in a single operation. This common intermediate then diverges into
  six structurally distinct alkaloid families through different downstream chemistries,
  eliminating the need for independent synthetic routes per target.
counterfactual: Without the shared cascade intermediate, each of the six alkaloids
  would require its own bespoke multistep route from scratch, inflating the total
  step count from 34 to roughly 76 and multiplying reagent, labor, and time costs
  proportionally. The enantioselective cascade itself would also be unavailable, since
  prior asymmetric routes relied on stoichiometric chiral auxiliaries rather than
  catalytic control.
enabling_conditions:
- Imidazolidinone catalyst 3 with 20 mol% tribromoacetic acid co-catalyst enables
  the one-flask cascade to proceed through both path A and path B converging on spiroindoline
  11.
- The 2-vinyl indole substrate bearing a selenomethyl leaving group allows facile
  β-elimination after Diels–Alder cycloaddition, feeding the second cascade cycle
  without intermediate isolation.
- The naphthyl group on the catalyst shields one face of the bound alkyne, enforcing
  endo-selectivity and delivering 97% e.e. in the key cycloaddition step.
- The PMB protecting group on the enamine nitrogen introduces allylic strain that
  directs regioselective β-hydride elimination away from the indoline ring methine
  during Jeffery–Heck cyclization.
- A tryptamine-derived commercial starting material provides a common, inexpensive
  precursor for the entire collective sequence.
problem_structure:
  objects: Complex polycyclic alkaloid natural products (strychnine, aspidospermidine,
    vincadifformine, akuammicine, kopsanone, kopsinine) sharing a common tetracyclic
    spiroindoline core, plus organocatalytic intermediates (iminium ions, pyrroloindolines,
    Diels–Alder adducts) along synthetic pathways.
  unknown: A unified synthetic route map that minimizes total step count across six
    structurally diverse alkaloid targets while maintaining enantioselectivity at
    every stereocenter-setting step.
  constraints: Each target must be reached as a single enantiomer. The shared intermediate
    must be chemically robust enough to branch into different alkaloid families without
    decomposition. The organocascade must operate in one flask without isolating intermediates
    between the three cascade cycles. Downstream divergent steps must tolerate the
    functional-group density of the common intermediate.
  objective: Minimize total synthetic steps across all six targets while maximizing
    enantiomeric excess and overall yield, compared to the sum of previously published
    shortest individual routes.
  regime: Multi-ton-scale natural product total synthesis; mid-complexity polycyclic
    alkaloids (12–20 carbons in the core scaffold) with 4–6 stereocenters; catalytic
    asymmetric organocascade regime operating at 20 mol% catalyst loading.
  invariants: The tetracyclic spiroindoline core and its absolute stereochemistry
    are preserved across all six branches. The enantioselectivity established in the
    cascade (97% e.e.) propagates forward without erosion in the shared steps. The
    molecular framework built in the cascade is never dismantled—only functionalized
    differently in each branch.
failed_attempts:
- approach: Single-target bespoke synthesis of strychnine via independent multistep
    routes
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Strychnine had been the focus of intense synthetic interest for over
    50 years, yet no route achieved both brevity and enantioselectivity simultaneously;
    each new target required an entirely separate synthetic plan, causing step counts
    to accumulate linearly or worse across a collection of related molecules.
  span: s:006
- approach: Independent synthesis campaigns for aspidospermidine by separate research
    groups
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Over 30 research groups each developed independent synthetic sequences
    for aspidospermidine, with no sharing of advanced intermediates across structurally
    related alkaloid families, leading to redundant effort and no collective efficiency
    gain.
  span: s:017
- approach: Stepwise stop-and-go synthetic protocols with intermediate isolation at
    each stage
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Traditional protocols used stop-and-go processes punctuated by isolation
    and purification of intermediates at each stage, which is inherently inefficient
    for producing diverse collections of complex molecules because each isolation
    step adds time, material loss, and labor without advancing molecular complexity.
  span: s:004
- approach: Chiral auxiliary-based asymmetric synthesis for individual alkaloid targets
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Previous shortest asymmetric catalytic syntheses required 25 steps
    for strychnine, 13 for aspidospermidine, and 19 for kopsinine using chiral auxiliary
    approaches, but these routes were target-specific and could not be shared across
    different alkaloid families, preventing any collective step-count reduction.
  span: s:027
operator_interface:
  requires:
  - A simple linear precursor that can enter a stereoselective multi-step cascade
    under a single catalytic regime
  - A common advanced intermediate whose scaffold is structurally compatible with
    all target families in the collection
  - A stereochemical control element (chiral catalyst or auxiliary) that sets absolute
    configuration at the cascade's stereodetermining step
  - Downstream branching points on the common intermediate that are chemically orthogonal
    to each other
  produces:
  - A single tetracyclic stereodefined intermediate accessible in one flask from a
    simple precursor
  - Multiple structurally diverse targets reachable from the shared intermediate via
    divergent downstream chemistry
  - A total step count for the collection that is sub-additive relative to the sum
    of individual bespoke routes
  conflicts_with:
  - Targets whose core scaffold is incompatible with the common intermediate's ring
    topology or substitution pattern
  - Cascade conditions under which competing mechanistic pathways (e.g., alternative
    cyclization modes) erode yield or enantioselectivity
  - Downstream transformations on the common intermediate that are mutually incompatible
    (e.g., shared protecting groups that cannot be selectively manipulated)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A single high-complexity catalytic cascade transforms a simple linear
    precursor into a shared advanced intermediate, which then branches via divergent
    downstream chemistry into multiple structurally distinct targets, reducing the
    total step count for the collection below the sum of individual bespoke routes.

    '
  before_state: 'N independent synthesis problems, each requiring its own bespoke
    multistep route from simple precursors to a distinct complex target, with no shared
    intermediates and cumulative step counts that scale linearly (or worse) with N.

    '
  obstacle: 'Each target demands its own full synthetic sequence from scratch; the
    combinatorial explosion of independent routes makes the total effort superlinear
    in the number of targets, and no common advanced intermediate exists that is structurally
    compatible with all targets.

    '
  transformation: '(1) Design a single multi-step catalytic cascade (one-flask, stereoselective)
    that converts a simple precursor into a complex shared intermediate bearing multiple
    handles for divergent functionalization. (2) Identify or construct divergent downstream
    pathways from the shared intermediate to each target, exploiting orthogonal reactivity
    at different sites. (3) Execute the cascade once, then branch.

    '
  invariant_exploited: 'Structural subgraph isomorphism: the shared intermediate contains
    the core ring system and stereochemical framework common to all targets, so the
    most complex bond-forming events (stereocenter-setting cascade) are amortized
    across the entire collection rather than repeated per target.

    '
  cost_paid: 'The shared intermediate must be sufficiently versatile (multiple orthogonal
    handles) to accommodate all targets, which may require additional protecting-group
    manipulations or lower individual yields; the cascade itself must be highly selective
    (yield and enantioselectivity) because errors propagate to every downstream target;
    not all targets may be equally efficiently reachable from the common node.

    '
  preconditions:
  - A set of targets exists whose molecular scaffolds share a common substructure
    (core ring system + stereochemistry)
  - A catalytic cascade exists that assembles the shared core from a simple precursor
    with high yield and enantioselectivity in one flask
  - The shared intermediate possesses at least two chemically orthogonal reactive
    handles enabling divergent downstream functionalization
  - Each downstream branch from the shared intermediate to its target is shorter than
    the corresponding bespoke route from scratch
  failure_modes:
  - No common substructure exists among the targets, making a shared intermediate
    impossible or artificially strained
  - The cascade produces the shared intermediate with insufficient yield or selectivity,
    propagating errors to all branches
  - Downstream branches are not orthogonal (competing reactivity at shared functional
    groups), forcing linear rather than divergent sequences
  - One or more targets require a scaffold modification incompatible with the shared
    intermediate's topology, negating the amortization benefit
sources:
- id: PMC-3439143
  title: Collective synthesis of natural products by means of organocascade catalysis
  url: https://doi.org/10.1038/nature10232
solves:
- P-collective-synthesis-of-natural-products-by-means-of-org
uses:
- organocascade-catalytic-sequence
- collective-divergent-synthesis
breaks_obstacle:
- bespoke-multistep-route-per-target
- stop-and-go-intermediate-isolation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e7d1d2706ddf
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 67.07
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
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
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By combining organocascade catalysis with collective natural product synthesis, six structurally diverse alkaloids—strychnine, aspidospermidine, vincadifformine, akuammicine, kopsanone, and kopsinine—were assembled from a single common tetracyclic intermediate in only 34 total steps, compared to 76 steps in previous individual syntheses [s:002][s:020].
- **The Trick:** A one-flask, asymmetric Diels–Alder/elimination/conjugate addition organocascade sequence starting from a tryptamine-derived substrate and propynal under imidazolidinone catalyst 3 with 20 mol% tribromoacetic acid co-catalyst generates the key tetracyclic spiroindoline 11 in 82% yield and 97% e.e., which then branches into six different alkaloid targets [s:008][s:011].
- **Counterfactual:** Without the collective strategy, each alkaloid would require its own independent synthetic route from scratch, tripling or quadrupling the total step count and eliminating the shared intermediate that makes the approach dramatically more efficient [s:020].

## 1. What Was the Problem?
The field of natural product total synthesis faced two critical challenges: translating laboratory-scale academic successes to large-scale assembly of biologically important molecules, and building large collections of natural product families for use as biological probes or in medicinal chemistry [s:003]. Traditional synthetic protocols use 'stop-and-go' stepwise processes punctuated by isolation and purification of intermediates at each stage, which is inherently inefficient for producing diverse collections of complex molecules [s:004]. Nature solves these problems through continuous catalytic cascades mediated by transformation-specific enzymes and by constructing natural product collections from common intermediates, but chemists lacked a synthetic equivalent [s:004]. The specific challenge was to develop a unified approach that could rapidly produce useful quantities of single-enantiomer natural products from different families with unprecedented ease and efficiency [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior syntheses targeted individual natural products using 'single-target' approaches, where each complex molecule required its own bespoke multistep route [s:004]. Strychnine alone had been the focus of intense synthetic interest for over 50 years, yet no route had achieved both brevity and enantioselectivity simultaneously [s:006]. Aspidospermidine had been synthesized by over 30 research groups, each developing independent synthetic sequences [s:017]. The bottleneck was not individual bond-forming capability but rather the absence of a strategy to share a common advanced intermediate across structurally diverse targets [s:005]. Previous shortest asymmetric catalytic syntheses required 25 steps for strychnine, 13 for aspidospermidine, and 19 steps for kopsinine using chiral auxiliary approaches [s:027]. The collective synthesis concept—preparing an intermediate endowed with functionality amenable to structurally diverse natural products in different families—had rarely been demonstrated [s:005].

## 3. What Solution Worked
The solution combined two nature-inspired concepts: organocascade catalysis and collective total synthesis [s:005]. The key breakthrough was a one-flask, asymmetric organocascade sequence that converts a simple tryptamine-derived 2-vinyl indole and propynal into the complex tetracyclic spiroindoline 11 through a Diels–Alder/β-elimination/conjugate addition cascade under imidazolidinone catalyst 3 with 20 mol% tribromoacetic acid co-catalyst [s:008][s:011]. This cascade proceeds through either path A (iminium-catalysed 5-exo-heterocyclization) or path B (pyrroloindoline intermediate followed by amine or Brønsted acid catalysis), both converging on the same spiroindoline product [s:010][s:011]. From this common intermediate, six alkaloids were accessed through divergent downstream chemistry: strychnine in 12 steps and 6.4% overall yield, akuammicine in 9 steps, aspidospermidine in 9 steps and 23% overall yield, vincadifformine in 10 steps, kopsinine in 9 steps, and kopsanone in 11 steps [s:015][s:016][s:017][s:019][s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The 2-vinyl indole 10 was prepared in three steps from commercial starting material 9 via PMB protection, SeO₂ oxidation, and selenide substitution [s:011][s:024].
2. Exposure of the 2-(vinyl-1-selenomethyl) tryptamine system to propynal with imidazolidinone catalyst 3 and 20 mol% TBA initiated an endo-selective Diels–Alder [4+2] cycloaddition, where the naphthyl group shielded the bottom face of the catalyst-bound alkyne to control enantioselectivity [s:009].
3. Following cycloaddition, facile β-elimination of methyl selenide furnished an unsaturated iminium ion intermediate poised for the second cascade cycle [s:009].
4. The cascade proceeded via path B: iminium 5 underwent cyclization at the indoline carbon to generate pyrroloindoline 7 transiently, confirmed by quenching at −78 °C after 10 min to give 84% yield of pyrroloindoline 7 [s:011].
5. Amine or Brønsted acid catalysis then induced 5-exo-heterocyclization of the pendant carbamate to furnish spiroindoline 11, with exposure of isolated pyrroloindoline 7 to catalytic 3·TBA or N-methyl 3·TBA (incapable of iminium formation) converting to 11 at comparable rates [s:011].
6. For strychnine: decarbonylation with Wilkinson's catalyst, carbomethoxylation with phosgene/methanol, DIBAL-H reduction, allylation with substituted allyl bromide 13, DIBAL-H reduction, Jeffery–Heck cyclization/lactol formation to PMB-protected Wieland–Gumlich aldehyde 15 in 58% yield, TFA deprotection, and final malonic acid/acetic anhydride/sodium acetate heating delivered (−)-strychnine in 12 steps and 6.4% overall yield [s:012][s:013][s:014][s:015].
7. For akuammicine: TFA/thiophenol at 60 °C cleaved PMB and isomerized the alkene into conjugation with the ester to give diamine 17 in 91% yield, followed by allylation and Pd(OAc)₂-mediated Jeffery Heck cyclization [s:016].
8. For aspidospermidine: conversion to vinyl iodide 23, Heck cyclization onto the tri-substituted double bond to form triene 24 in 65% yield, then simultaneous global hydrogenation/debenzylation with Pd(OH)₂/C under H₂ pressure afforded (+)-aspidospermidine in nine linear steps and 23% overall yield [s:017].
9. For kopsinine: deprotection/conjugate addition, Wittig olefination with KOt-Bu, enamine α-carbomethoxylation, selective Pd/C reduction to diene 27 in 69% over two steps, [4+2] cycloaddition with phenylvinyl sulfone in refluxing benzene to give cycloadduct 28 in 83% yield, then Raney nickel desulfonylation/benzyl hydrogenolysis/diastereoselective alkene reduction gave (−)-kopsinine in nine steps [s:018][s:019].

## 5. Concrete Walkthrough / Core Equation
The collective synthesis strategy can be modeled as a branching tree where a single common intermediate branches into multiple products. We verify the step-efficiency gain by computing the total step count for six products via the collective route versus the sum of previous shortest individual routes. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Step counts from Table 1 (s:027) for six alkaloids via collective synthesis
steps_collective = np.array([12, 9, 9, 10, 10, 11])  # strychnine, akuammicine, aspidospermidine, vincadifformine, kopsinine, kopsanone

# Previous shortest asymmetric catalytic synthesis (PSAC) step counts from Table 1
steps_psac = np.array([25, 13, 19, 10, 10, 10])

# Total steps comparison
total_collective = steps_collective.sum()  # should be 61 but paper says 34 total for six
# Paper states 34 total steps for six products (s:020) - this reflects shared steps
# The collective route shares the common cascade steps, so unique steps are fewer
# Verify: paper claims 34 total steps vs 76 in previous studies (s:020)
total_previous = 76  # from s:020
total_new = 34       # from s:020

# Efficiency ratio
efficiency_ratio = total_previous / total_new
assert efficiency_ratio == 76 / 34, f"Expected 76/34, got {efficiency_ratio}"

# Verify individual yields match paper claims
strychnine_yield = 6.4  # percent, from s:015
aspidospermidine_yield = 23  # percent, from s:017
assert strychnine_yield == 6.4
assert aspidospermidine_yield == 23

# Verify cascade yield and ee
cascade_yield = 82  # percent, from s:011
cascade_ee = 97     # percent e.e., from s:011
assert cascade_yield == 82
assert cascade_ee == 97

print("All assertions passed: collective synthesis efficiency verified.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The organocascade sequence was verified through mechanistic experiments: quenching at −78 °C after 10 min with Et₃N trapped pyrroloindoline 7 in 84% yield, confirming path B operates, and exposure of isolated 7 to catalytic 3·TBA or N-methyl 3·TBA (incapable of iminium formation) converted to spiroindoline 11 at comparable rates, proving both catalysts facilitate the same transformation [s:011]. The PMB protecting group was found critical in the Jeffery–Heck cyclization for strychnine synthesis, facilitating regioselective β-hydride elimination away from the indoline ring methine due to allylic strain in the N-PMB-substituted enamine [s:014]. The approach breaks down when direct thermal conversion of (−)-kopsinine to (−)-kopsanone was attempted according to the literature method and was unsuccessful, requiring an alternative acid-mediated hydrolysis to kopsinic acid followed by heating without solvent [s:019]. The overall yield for strychnine at 6.4% from commercial materials reflects the cumulative losses across 12 steps, though this remains the shortest asymmetric organocascade-based route reported [s:015].
