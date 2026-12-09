---
schema_version: '2.1'
id: PMC-5314431
kind: solved_problem
title: Fe-Catalyzed C–C Bond Construction from Olefins via Radicals
year: 2017
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 225dbccea4f877c94db66df1b07009d654f842783e5055601d09675010e90794
one_sentence_insight: Iron hydride generated from an iron salt and a silane delivers
  a hydrogen atom to an olefin, creating a nucleophilic radical that adds into an
  electron-poor olefin to forge a new carbon–carbon bond.
the_trick: Replace unstable radical precursors (xanthates, iodides, boranes) with
  bench-stable olefins activated by an Fe–H species formed in situ from Fe(acac)₃
  or Fe(dibm)₃ and PhSiH₃. The Fe–H performs Markovnikov hydrogen atom transfer to
  the less substituted carbon of a donor olefin, generating a nucleophilic radical
  at the more substituted position that adds into an electron-deficient acceptor olefin
  at a long bond-forming distance (2.55 Å), sidestepping steric congestion. Ligand
  tuning (dibm over acac) and mild buffering (Na₂HPO₄) extend the scope to heteroatom-functionalized
  olefins without catalyst decomposition or acid-mediated side reactions.
counterfactual: Without the olefin-as-radical-precursor strategy, constructing sterically
  congested quaternary carbon centers would require multistep preparations of unstable
  radical progenitors (xanthates, iodides, boranes) or polar conjugate additions that
  fail under steric congestion. The unified donor–acceptor olefin coupling would remain
  inaccessible, blocking practical entry to terpene-like scaffolds and new chemical
  space.
enabling_conditions:
- Iron catalyst (Fe(acac)₃ at 30 mol% for simple olefins; Fe(dibm)₃ at 5 mol% for
  heteroatom-functionalized olefins)
- PhSiH₃ as stoichiometric terminal reductant to generate Fe–H in situ
- Protic solvent system (5:1 EtOH/(CH₂OH)₂ or neat EtOH) at 60 °C
- Na₂HPO₄ buffer (1 equiv) to prevent oxocarbenium ion formation from silyl enol ether
  protonation
- Electronic differentiation between donor (electron-rich) and acceptor (electron-poor)
  olefin partners
problem_structure:
  objects: 'Two olefins with complementary electronics: a nucleophilic donor olefin
    (electron-rich, substituted) and an electrophilic acceptor olefin (Michael acceptor,
    electron-deficient). An iron–hydride (Fe–H) species serves as the hydrogen atom
    shuttle. The radical intermediate is a carbon-centered species whose stability
    is governed by substitution pattern (tertiary > secondary > primary) and heteroatom
    adjacency.'
  unknown: The regioselective C–C bond connectivity between two olefins—specifically,
    which carbon of the donor olefin receives the radical and which carbon of the
    acceptor olefin is attacked—yielding a new σ-bond, potentially at a quaternary
    carbon center.
  constraints: 'Markovnikov regioselectivity governs HAT placement (H adds to less
    substituted carbon). Radical addition occurs at an early transition state with
    a long bond-forming distance (2.55 Å), tolerating steric congestion. Bond formation
    is directed adjacent to heteroatoms (O, N, S) by radical stabilization. Catalyst
    identity and ligand electronics constrain reactivity: excessive Lewis acidity
    (hfac) ablates turnover entirely.'
  objective: Maximize yield and regioselectivity of C–C bond construction between
    electronically differentiated olefins, including formation of sterically congested
    quaternary carbon centers, under mild catalytic conditions without pre-functionalized
    radical precursors.
  regime: Catalytic radical regime at moderate temperatures (60 °C) with substoichiometric
    iron loading (5–30 mol%). Operates in solution-phase protic solvents. Applicable
    to both intramolecular cyclizations (terpene scaffolds) and intermolecular cross-couplings
    of small-molecule olefins.
  invariants: 'The Markovnikov HAT regiochemistry is invariant: hydrogen always adds
    to the less substituted carbon, placing the radical at the more substituted (more
    stable) position. The electronic complementarity requirement (one donor, one acceptor
    olefin) is invariant. The long bond-forming distance of the early transition state
    is invariant across substrates, which is the structural reason steric tolerance
    is preserved.'
failed_attempts:
- approach: Polar conjugate addition (Michael addition under basic or nucleophilic
    catalysis)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Polar conjugate additions require close approach for σ-bond formation,
    making them highly susceptible to steric effects at congested quaternary carbon
    centers where radical processes succeed due to their early transition state at
    2.55 Å.
  span: s:008
- approach: Xanthate-based radical precursors (e.g., Barton–McCombie type)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Xanthates were chemically unstable and required multistep functional
    group interconversions to access, making them impractical as general radical progenitors
    for constructing complex congested scaffolds.
  span: s:009
- approach: Alkyl iodide homolysis to generate α-heteroatom-bearing radicals
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Neighboring oxygen, nitrogen, and sulfur atoms adjacent to the iodide
    caused facile elimination side reactions rather than clean radical generation,
    and the approach was generally inapplicable to heteroatoms other than oxygen and
    nitrogen.
  span: s:027
- approach: Direct hydrogen atom abstraction adjacent to heteroatoms
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Direct HAT adjacent to heteroatoms produced regioisomeric mixtures
    in unsymmetrical molecules because the selectivity between adjacent C–H bonds
    was insufficient, and the method was generally inapplicable to heteroatoms other
    than oxygen and nitrogen.
  span: s:029
- approach: Borane-based radical precursors
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Boranes required multistep preparation from the corresponding olefin
    or alcohol, adding synthetic overhead that negated the efficiency advantage of
    a radical coupling strategy.
  span: s:009
- approach: Fe(hfac)₃ catalyst (hexafluoroacetylacetonate ligand)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The excessive Lewis acidity of the hfac ligand completely ablated
    catalytic reactivity, preventing any turnover of the iron catalyst through the
    radical cycle.
  span: s:032
operator_interface:
  requires:
  - A donor substrate bearing an unsaturated bond (π-system) that can accept a hydrogen
    atom at the less-substituted position to generate a stabilized radical at the
    more-substituted position
  - An acceptor substrate with an electron-deficient π-system (e.g., conjugate acceptor)
    capable of capturing nucleophilic radicals at long bond-forming distances
  - A catalytic metal precursor reducible by a stoichiometric silane reductant to
    form an active metal-hydride HAT species in situ
  - Buffered or neutral conditions when the donor bears acid-labile protecting groups
    or silyl ethers
  produces:
  - A new σ-bond formed between the more-substituted carbon of the donor unsaturated
    bond and the β-carbon of the acceptor, with Markovnikov regioselectivity dictated
    by radical stability ordering
  - Access to sterically congested quaternary carbon centers via early transition
    states (long bond-forming distances ~2.55 Å)
  conflicts_with:
  - Strongly Lewis-acidic metal centers that completely ablate catalytic turnover
  - Substrates where the desired radical site is primary (insufficient stabilization
    for productive HAT selectivity)
  - Acceptor substrates with steric bulk adjacent to the reactive π-bond that override
    the early-TS advantage
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a class of unstable, multistep-prepared reactive intermediates
    with a stable, ubiquitous feedstock class by introducing a catalytic in-situ activation
    relay that generates the reactive intermediate on-demand at a thermodynamically
    preferred site, then couples it to a complementary reactive partner in a single
    pot.

    '
  before_state: 'A target transformation requires generating a reactive intermediate
    from a precursor that is either thermally/photochemically unstable, requires multistep
    functional-group installation, or produces regioisomeric mixtures upon direct
    activation — making the transformation impractical for sterically congested or
    functionally dense substrates.

    '
  obstacle: 'The reactive intermediate cannot be stored or handled directly; its progenitors
    decompose, require elaborate pre-functionalization, or generate regioisomeric
    mixtures. Polar (two-electron) alternatives to the same transformation fail under
    steric congestion because σ-bond formation demands close approach of bulky substituents.

    '
  transformation: 'Introduce a catalytic species that, activated by a stoichiometric
    reductant, delivers a single atom (H•) to the kinetically accessible position
    of a stable feedstock, leaving behind a stabilized reactive intermediate at the
    thermodynamically preferred position. This intermediate then adds into a complementary
    electron-deficient partner at long bond-forming distance, exploiting the early
    transition state to bypass steric congestion. The stable feedstock replaces all
    unstable progenitors, unifying their reactivity under one catalytic interface.

    '
  invariant_exploited: 'Thermodynamic radical stability ordering (tertiary > secondary
    > primary) ensures Markovnikov-selective HAT places the radical at the most substituted
    carbon; the early transition state of radical addition to electron-deficient π-systems
    (bond-forming distance ~2.55 Å vs. ~1.5 Å for polar addition) provides inherent
    steric tolerance.

    '
  cost_paid: 'Requires stoichiometric silane reductant (atom-economy cost); catalytic
    metal loading (5–30 mol%) with turnover-limiting catalyst decomposition; regioselectivity
    is governed by radical stability rather than arbitrary control, limiting scope
    to substrates where the desired radical site is thermodynamically favored; chiral
    auxiliary approaches yield only modest diastereoselectivity (dr ~1:1.5).

    '
  preconditions:
  - Donor substrate must possess an unsaturated bond with at least one position where
    HAT generates a thermodynamically stabilized (secondary or tertiary) radical
  - Acceptor substrate must be electron-deficient enough to react with nucleophilic
    radicals at long bond-forming distances
  - Catalytic metal precursor must be compatible with the silane reductant to form
    an active metal-hydride species without decomposition
  - Reaction medium must not introduce competing protonation pathways that destroy
    acid-sensitive protecting groups on the substrate
  failure_modes:
  - Excessively Lewis-acidic metal centers increase catalyst decomposition rate and
    completely ablate reactivity
  - Primary-carbon radical sites lack sufficient thermodynamic stabilization, leading
    to poor regioselectivity or unproductive HAT
  - Bulky substituents adjacent to the acceptor π-bond override the early-TS steric
    advantage, decreasing yields
  - Acid-labile protecting groups (e.g., silyl enol ethers) undergo protonation and
    oxocarbenium ion formation without adequate buffering
  - Increasing steric bulk on the donor (e.g., larger silyl groups) monotonically
    decreases yield due to hindered HAT approach
sources:
- id: PMC-5314431
  title: Fe-Catalyzed C–C Bond Construction from Olefins via Radicals
  url: https://doi.org/10.1021/jacs.6b13155
solves:
- P-fe-catalyzed-c-c-bond-construction-from-olefins-via-radi
uses:
- hydrogen-atom-transfer-catalysis
breaks_obstacle:
- unstable-radical-progenitor-requiring-multistep-synthesis
- steric-congestion-blocks-polar-conjugate-addition
depends_on: []
combines_with:
- PMC-6607890
- PMC-4311404
provenance:
  memory_snapshot_sha: 93594f85fd56
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 60.15
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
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
- **One-Sentence Insight:** Iron-catalyzed hydrogen atom transfer from a silane to an olefin generates a nucleophilic carbon radical that adds into an electron-deficient acceptor olefin, enabling C–C bond construction between two electronically differentiated olefins without pre-functionalized radical precursors [s:012].
- **The Trick:** Replacing unstable radical progenitors (xanthates, iodides, boranes) with bench-stable olefins activated by an Fe–H species formed in situ from Fe(acac)₃ or Fe(dibm)₃ and PhSiH₃, then trapping the resulting radical with a Michael acceptor [s:010][s:013].
- **Counterfactual:** Without the olefin-as-radical-precursor strategy, constructing sterically congested quaternary carbon centers would require multistep preparations of traditional radical progenitors or polar conjugate additions that fail under steric congestion [s:008][s:009].

## 1. What Was the Problem?
Terpene biosynthesis achieves chemo-, regio-, and stereoselective C–C bond construction from olefins through cyclase enzymes, avoiding the functional group interconversions that plague laboratory synthesis [s:003]. Replicating this in the laboratory required generating radicals from electron-neutral or -rich olefins and capturing them with electron-deficient partners [s:005]. The specific challenge was constructing sterically congested quaternary carbon centers—present in ent-kaurane diterpenes and other complex scaffolds—through radical conjugate addition [s:008]. Traditional radical precursors (xanthates, iodides, boranes) were either unstable or required multiple functional group interconversions to access [s:009]. The goal was a unified olefin reactivity where both coupling partners are olefins, one electron-rich (donor) and one electron-deficient (acceptor), enabling practical access to new chemical space [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Polar conjugate additions struggle with sterically congested quaternary carbon centers because σ-bond formation requires close approach, making these reactions highly susceptible to steric effects [s:008]. Radical processes excel here because σ-bond formation occurs at relatively long lengths (calculated to be 2.55 Å for t-Bu• addition to methyl vinyl ketone) due to the early transition state [s:008]. However, existing radical precursors had critical limitations: xanthates and iodides were unstable, boranes required multistep preparation, and alcohol activation for α-oxy radicals would likely undergo facile elimination to phenol and acetaldehyde rather than forming the desired radical [s:009][s:026]. Alkyl iodide homolysis to generate α-heteroatom-bearing radicals was complicated by neighboring oxygen, nitrogen, and sulfur atoms causing elimination side reactions [s:027]. Direct hydrogen atom abstraction adjacent to heteroatoms provided regioisomeric mixtures in unsymmetrical molecules and was generally inapplicable to heteroatoms other than oxygen and nitrogen [s:029].

## 3. What Solution Worked
The solution employed iron catalysts (Fe(acac)₃ or Fe(dibm)₃) with PhSiH₃ as a terminal reductant to generate Fe–H species that perform Markovnikov hydrogen atom transfer to olefins, creating nucleophilic radicals that add into electron-deficient acceptor olefins [s:012][s:013]. For simple alkyl and aryl substituted olefins, 30 mol% Fe(acac)₃ in 5:1 EtOH/(CH₂OH)₂ with PhSiH₃ enabled intramolecular cyclizations and intermolecular cross-couplings [s:016][s:018]. For heteroatom-functionalized olefins (silyl enol ethers, enamines, thioenols, boronates), 5 mol% Fe(dibm)₃ with 2 equiv PhSiH₃ and 1 equiv Na₂HPO₄ at 60 °C in EtOH provided optimized conditions [s:034]. The dibm ligand improved yields over acac by decreasing catalyst decomposition rate, while Na₂HPO₄ buffered the reaction system and prevented oxocarbenium ion formation from silyl enol ether protonation [s:031][s:033]. This unified olefin reactivity enabled coupling of electronically differentiated donor and acceptor olefins with yields up to 78% for optimized silyl enol ether substrates [s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Fe–H generation:** Fe(acac)₃ or Fe(dibm)₃ reacts with PhSiH₃ to form an iron hydride species in situ [s:012].
2. **Markovnikov HAT:** The Fe–H species transfers a hydrogen atom to the less substituted carbon of the donor olefin, generating a nucleophilic tertiary or secondary radical at the more substituted position [s:012].
3. **Radical addition:** The nucleophilic radical adds into the electron-deficient acceptor olefin (Michael acceptor) at relatively long bond-forming distance (2.55 Å for model systems), minimizing steric repulsion [s:008].
4. **Chain propagation or termination:** The resulting radical is either reduced or continues the catalytic cycle [s:012].
5. **Ligand optimization:** For heteroatom-functionalized olefins, the bulkier dibm ligand decreased catalyst decomposition without slowing desired reactivity, while electron-deficient ligands like hfac completely ablated reactivity due to increased Lewis acidity [s:031][s:032].
6. **Buffering:** Na₂HPO₄ prevented Brønsted acid-mediated protonation of silyl enol ethers that would lead to oxocarbenium ion byproducts [s:033].
7. **Regioselectivity:** Bond formation occurs adjacent to heteroatoms (oxygen, nitrogen, sulfur) due to radical stabilization provided by these atoms [s:035][s:037][s:039].

## 5. Concrete Walkthrough / Core Equation
Consider the intramolecular reductive cyclization of diene 25 to form decalin 38 [s:017]. The trisubstituted olefin undergoes Markovnikov HAT to generate a tertiary radical, which then adds into the tethered enone acceptor. The early transition state (2.55 Å bond formation) enables facile construction of the sterically congested decalin core [s:008][s:017]. For the intermolecular case, 1-methylcyclohexene (donor) couples with methyl vinyl ketone (acceptor) to form a quaternary carbon center [s:019]. The algebraic identity here is the Markovnikov regioselectivity: HAT occurs at the less substituted carbon, placing the radical at the more substituted position. This can be verified by checking that the radical stability order (tertiary > secondary > primary) matches the observed product distribution.

```python
# [d:toy_check]
import numpy as np

# Radical stability ranking (higher = more stable)
# Based on substitution: tertiary > secondary > primary
radical_stability = {
    'primary': 1.0,
    'secondary': 2.0,
    'tertiary': 3.0
}

# For 1-methylcyclohexene: C1 is tertiary (has methyl), C2 is secondary
# Markovnikov HAT: H adds to C2, radical forms at C1 (tertiary)
donor_olefin = {
    'C1': 'tertiary',  # more substituted carbon
    'C2': 'secondary'  # less substituted carbon
}

# Verify: radical forms at more stable position
predicted_radical_site = max(donor_olefin.keys(), 
                             key=lambda c: radical_stability[donor_olefin[c]])
assert predicted_radical_site == 'C1', "Markovnikov HAT should favor tertiary radical"

# Bond formation distance for early TS (from paper: 2.55 Å)
bond_distance_early_ts = 2.55
assert bond_distance_early_ts > 2.0, "Early TS should have longer bond distance"
```
[s:017][s:019][d:toy_check]

## 6. Verification & Where It Breaks
The reaction scope was verified across diverse substrates: intramolecular cyclizations of terpene scaffolds (decalin 38 at 60%, cyclopropane 45 at 81% on gram scale, bicyclo[2.2.1]hepane 47 with three contiguous quaternary carbons) [s:017]. Intermolecular coupling tolerated silyl-protected alcohols, Boc-protected amines, pyridines, and indoles, though heteroaromatics required stoichiometric Fe(acac)₃ [s:019][s:021]. The reaction breaks down with certain ligand combinations: Fe(hfac)₃ completely ablated reactivity due to excessive Lewis acidity [s:032], and aryl diketone ligands (dibenzoylmethane, pyridyl, furyl, thienyl) gave yields of 9% or less [s:032]. For heteroatom-functionalized olefins, yields decreased as silyl group size increased (TMS enol ether 141 gave 46%, TIPS enol ether 145 gave 9%) [s:035]. Alkyl substitution adjacent to the electron-withdrawing group in acceptor olefins decreased yields (2-cyclopentenone gave 60%, 2-methyl-2-cyclopentenone gave 38%) [s:023]. Enamine coupling required N-protection with electron-withdrawing groups to suppress Stork enamine Michael addition [s:037]. Chiral auxiliary approaches using (−)-α-phenylethylamine provided only modest diastereoselectivity (1:1.5 and 1:1.4 dr) [s:037].
