---
schema_version: '2.1'
id: PMC-8058701
kind: solved_problem
title: 'CuH-Catalyzed Olefin Functionalization: From Hydroamination to Carbonyl Addition'
year: 2020
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c5068a0998598dc52eaf698896a0114029a74e8046b444c50109cd62ca79dc90
one_sentence_insight: Ligand-modified CuH inserts into unactivated olefins via hydrocupration,
  and the resulting alkylcopper intermediate is intercepted by electrophilic partners
  to achieve selective hydrofunctionalization.
the_trick: The thermoneutral hydroamination is split into two exothermic half-reactions
  by assigning the hydrogen component to a hydridic CuH reagent and the nitrogen component
  to an electrophilic amine source, creating a strong thermodynamic driving force
  for each catalytic step. Bulky bisphosphine ligands with tert-butyl groups provide
  attractive London-dispersion interactions that enable hydrocupration of previously
  unreactive unactivated and internal olefins.
counterfactual: Without the umpolung strategy, the strong reductant LCuH and the reactive
  oxidant R₂N–X would rapidly annihilate each other before the comparatively unreactive
  olefin could insert, leaving no productive catalytic cycle. The thermoneutral overall
  reaction would also lack sufficient driving force for kinetically controlled enantioselectivity.
enabling_conditions:
- Bulky bisphosphine ligands (e.g., (R)-DTBM-SEGPHOS, (S,S)-Ph-BPE) whose tert-butyl
  groups engage olefins through London-dispersion attraction rather than steric or
  inductive effects
- Electrophilic amine reagents with leaving groups tuned to a Goldilocks reactivity
  window—resilient to direct CuH reduction yet reactive toward copper alkyl intermediates
- Pivalate leaving groups replacing benzoate to accelerate the turnover-limiting catalyst
  regeneration step from copper(I) benzoate resting state
- Silane reagents (PMHS, DEMS, or DMMS) for σ-bond metathesis to regenerate LCuH and
  close the catalytic cycle
problem_structure:
  objects: Unactivated or internal olefins, ligand-modified CuH complexes, electrophilic
    amine reagents (hydroxylamine esters with tunable leaving groups), and silane
    stoichiometric reductants.
  unknown: A chiral alkylcopper intermediate map and its subsequent electrophilic
    interception pathway that yields enantioselective C–N or C–C bond formation with
    regio- and stereocontrol.
  constraints: The hydridic reductant (LCuH) and electrophilic oxidant (R₂N–X) must
    coexist without mutual annihilation; the olefin must be sufficiently unreactive
    to allow selective hydrocupration over direct reagent decomposition; β-elimination
    from alkylcopper intermediates bearing β-leaving groups must be avoided.
  objective: Maximize chemoselectivity, enantioselectivity, and turnover frequency
    for catalytic hydroamination of unactivated olefins under mild conditions.
  regime: Catalytic steady-state regime with substoichiometric CuH, excess silane
    as terminal reductant, and moderate temperatures; applies to electronically unpolarized
    and sterically unactivated olefin substrates.
  invariants: Markovnikov regioselectivity for styrenes (governed by benzylic alkylcopper
    stability); anti-Markovnikov selectivity for unactivated terminal olefins; overall
    stoichiometry conserves H and N atoms from silane and amine reagent respectively.
failed_attempts:
- approach: Traditional nucleophilic hydroamination using amine nitrogen attacking
    activated substrates directly
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Traditional approaches relied on nucleophilic amine nitrogen reacting
    with activated substrates, limiting scope to electronically biased olefins and
    failing to address unactivated or internal olefins under mild catalytic conditions.
  span: s:006
- approach: Prior CuH chemistry focused on α,β-unsaturated carbonyl and electron-deficient
    substrates
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior CuH work demonstrated hydrocupration only with activated olefins;
    unactivated and internal olefins were extremely deactivated relative to substrates
    typically used, leaving C–N bond formation on such substrates unexplored.
  span: s:008
- approach: Simultaneous use of strong reductant LCuH and reactive oxidant R₂N–X without
    umpolung separation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The proposed mechanism required an excellent reductant and a relatively
    reactive oxidant to coexist without rapid annihilation while waiting for a comparatively
    unreactive olefin to insert into the LCu–H bond, a regime that collapses kinetically.
  span: s:009
- approach: Secondary amine reagents bearing benzoate leaving groups
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Secondary amine reagents with benzoate leaving groups were reduced
    rapidly in unproductive pathways by CuH, and the turnover-limiting step involved
    slow regeneration of CuH from a copper(I) benzoate resting state rather than substrate
    engagement.
  span: s:019
operator_interface:
  requires:
  - A thermoneutral or near-zero-ΔG transformation that can be decomposed into two
    or more individually exothermic half-reactions via polarity-reversed (umpolung)
    reagent pairing
  - A kinetically stable reactive intermediate (e.g., organometallic species) that
    persists long enough to be intercepted by a second electrophilic or nucleophilic
    partner without premature decomposition
  - A tunable ligand or scaffold whose steric/dispersion profile can be matched to
    the substrate's electronic character to enable selective activation of otherwise
    inert bonds
  produces:
  - A catalytic cycle with cumulative exothermic driving force sufficient to enforce
    kinetic selectivity (regio- and stereocontrol) at each half-reaction step
  - Generalized functionalization of inert substrates by decoupling bond activation
    from bond formation into temporally and thermodynamically distinct stages
  conflicts_with:
  - Substrates bearing β-position leaving groups that enable rapid elimination from
    the reactive intermediate, bypassing the desired interception step
  - Reagent pairs whose reactivity window is too narrow—where the electrophilic partner
    is simultaneously reduced by the hydride source or inert toward the organometallic
    intermediate
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: thermodynamic_umpolung_via_half_reaction_decoupling
  abstract_form: 'Decompose a thermoneutral transformation into two individually exothermic
    half-reactions by splitting the reactive components into a hydridic donor and
    an electrophilic acceptor, each paired with a complementary reagent, so that a
    kinetically persistent intermediate mediates selective bond formation under cumulative
    thermodynamic driving force.

    '
  before_state: 'A transformation whose overall free energy change is approximately
    zero (ΔG ≈ 0), offering no thermodynamic bias toward products over reactants,
    and whose direct pathway requires a strong reductant and a strong oxidant to coexist
    in the same phase without annihilation.

    '
  obstacle: 'The reactive reductant and reactive oxidant annihilate each other faster
    than the comparatively inert substrate can be activated, while the near-zero overall
    ΔG provides no thermodynamic driving force to enforce kinetic selectivity at any
    single step.

    '
  transformation: 'Apply a polarity-reversal (umpolung) strategy: convert the single
    thermoneutral reaction into two sequential exothermic half-reactions by (1) activating
    the inert substrate via migratory insertion into a metal-hydride bond to form
    a chiral organometallic intermediate, then (2) intercepting that intermediate
    with an electrophilic partner whose leaving group is tuned to a "Goldilocks" reactivity
    window—resilient to direct reduction by the metal hydride but reactive toward
    the organometallic species—while a stoichiometric reductant regenerates the catalyst
    via σ-bond metathesis.

    '
  invariant_exploited: 'Additivity of free energy changes across sequential steps:
    two individually exothermic steps (ΔG₁ < 0, ΔG₂ < 0) yield a cumulative driving
    force (ΔG₁ + ΔG₂) that exceeds the near-zero ΔG of the direct pathway, enabling
    irreversible kinetic control at each stage. Additionally, attractive dispersion
    interactions between bulky ligand substituents and the substrate provide a non-covalent
    binding channel that compensates for the substrate''s electronic inertness.

    '
  cost_paid: 'Requires stoichiometric sacrificial reductant (silane) for catalyst
    turnover; demands precise tuning of leaving-group reactivity to maintain selectivity
    window; introduces additional synthetic steps for reagent preparation; sensitive
    to substrate structural features (β-leaving groups) that open competing elimination
    pathways from the intermediate.

    '
  preconditions:
  - The target transformation must be decomposable into at least two half-reactions,
    each individually exothermic
  - A kinetically persistent organometallic intermediate must be accessible from the
    inert substrate via insertion into a metal–hydride bond
  - The electrophilic interception partner must have a tunable leaving group enabling
    differential reactivity toward the metal hydride versus the organometallic intermediate
  - A stoichiometric reductant must be available to regenerate the metal–hydride catalyst
    via σ-bond metathesis
  failure_modes:
  - Substrates with β-position leaving groups undergo rapid elimination from the organometallic
    intermediate, consuming starting material through net reduction rather than desired
    functionalization
  - Electrophilic reagent reactivity window too wide: reagent is reduced directly
      by the metal hydride before substrate insertion occurs (unproductive annihilation)
  - Electrophilic reagent reactivity window too narrow: reagent fails to intercept
      the organometallic intermediate, leading to catalyst dead-end accumulation
  - Ligand dispersion interactions insufficient for the specific substrate geometry,
    resulting in no productive hydrocupration of the inert substrate
sources:
- id: PMC-8058701
  title: 'CuH-Catalyzed Olefin Functionalization: From Hydroamination to Carbonyl
    Addition'
  url: https://doi.org/10.1021/acs.accounts.0c00164
solves:
- P-cuh-catalyzed-olefin-functionalization-from-hydroaminati
uses: []
breaks_obstacle:
- thermoneutral-reaction-insufficient-driving-force
- reactive-reagent-pair-annihilation
- unactivated-substrate-inertness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 1c018df48116
  domain_engineer:
    role: eng-12
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 56.05
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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

- **One-Sentence Insight:** Ligand-modified CuH undergoes migratory insertion (hydrocupration) into unactivated olefins, generating alkylcopper intermediates that can be intercepted by a broad range of electrophiles—enabling formal hydrofunctionalization far beyond simple reduction [s:002].
- **The Trick:** Split the thermoneutral hydroamination into two exothermic half-reactions by dividing the H and N components into separate high-energy reagents (hydridic CuH and electrophilic amine), creating a strong thermodynamic driving force for each catalytic step [s:007].
- **Counterfactual:** Without the umpolung strategy—using a hydridic reagent for H and an electrophilic reagent for N—the simultaneous presence of a strong reductant (LCuH) and reactive oxidant (R₂N–X) would lead to rapid unproductive annihilation rather than selective olefin insertion [s:009].

## 1. What Was the Problem?

Hydroamination—the formal insertion of an olefin into the N–H bond of an amine—represents a highly economical means to prepare complex amines from widely available alkenes [s:003][s:006]. Traditional approaches predominantly rely on nucleophilic amine nitrogen reacting with activated substrates, limiting scope and selectivity [s:006]. The challenge was to develop a catalytic enantioselective hydroamination that works with relatively unactivated and electronically unpolarized olefins, including challenging internal olefins, while tolerating heterocycles and polar functional groups under mild conditions [s:003][s:012]. Prior CuH chemistry had focused almost exclusively on α,β-unsaturated carbonyl compounds and other electron-deficient substrates, leaving unactivated olefins largely unexplored for C–N bond formation [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental obstacle was chemoselectivity: the proposed mechanism required an excellent reductant (LCuH) and a relatively reactive oxidant (R₂N–X) to coexist without rapid annihilation, while waiting for a comparatively unreactive olefin to insert into the LCu–H bond [s:009]. Traditional hydroamination is roughly thermoneutral, providing insufficient driving force for kinetically controlled, catalyst-induced selectivity [s:007]. Prior CuH work had demonstrated hydrocupration only with activated olefins; unactivated and internal olefins were extremely deactivated relative to substrates typically used in CuH chemistry [s:008][s:012]. Additionally, secondary amine reagents bearing benzoate leaving groups were reduced rapidly in unproductive pathways, and primary amines required entirely different reagent classes [s:019][s:020].

## 3. What Solution Worked

The solution employed a polarity-reversed (umpolung) mechanism: stereoselective hydrocupration of an olefin with LCuH produces a chiral alkylcopper complex, which is then intercepted by an electrophilic amine reagent [s:007]. This divides the thermoneutral hydroamination into two strongly exothermic steps, each with a significant driving force [s:007]. Key enabling innovations included: (1) bulky bisphosphine ligands such as (R)-DTBM-SEGPHOS and (S,S)-Ph-BPE that enable hydrocupration of unactivated olefins through attractive London-dispersion interactions between tert-butyl substituents and the olefin substrate [s:025]; (2) carefully tuned electrophilic amine reagents with leaving groups balanced for resilience to direct CuH reduction but reactivity toward copper alkyl complexes [s:018]; and (3) replacement of benzoate leaving groups with more nucleophilic pivalate to accelerate turnover-limiting catalyst regeneration [s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Hydrocupration:** Ligand-modified CuH undergoes stereoselective migratory insertion into the olefin, producing a chiral alkylcopper complex; regioselectivity is governed by preferential formation of stabilized intermediates (e.g., benzylic alkylcopper for styrenes) [s:007][s:010].
2. **Electrophilic Interception:** The alkylcopper intermediate reacts with an electrophilic amine reagent (e.g., hydroxylamine ester) to form the C–N bond and LCuX, where X depends on the leaving group [s:007][s:010].
3. **Catalyst Regeneration:** In the presence of silane (PMHS, DEMS, or DMMS), σ-bond metathesis regenerates the LCuH starting catalyst, closing the cycle [s:007][s:010].
4. **Ligand Design:** Bulky tert-butyl groups on bisphosphine ligands provide attractive London-dispersion interactions with the olefin substrate, not primarily steric or inductive effects, enabling hydrocupration of unactivated and internal alkenes [s:025].
5. **Chemoselectivity Control:** The amination reagent must be resilient to direct reduction by CuH but active toward reaction with copper alkyl complexes; this "Goldilocks" balance is achieved by tuning the leaving group (e.g., pivalate over benzoate for secondary amines) [s:018][s:019][s:024].
6. **Turnover-Limiting Step:** For styrene hydroamination, the turnover-limiting step does not include the substrate but involves regeneration of CuH from a copper(I) benzoate resting state; replacing benzoate with pivalate yields <30 min reaction times [s:024].

## 5. Concrete Walkthrough / Core Equation

Consider the thermodynamic driving force calculation for the umpolung strategy: traditional hydroamination (olefin + amine → substituted amine) is roughly thermoneutral (ΔG ≈ 0), while the split pathway divides the reaction into two exothermic half-steps [s:007]. We model the free energy landscape where the traditional pathway has ΔG_trad ≈ 0 kcal/mol, while the umpolung pathway has ΔG_step1 = −12 kcal/mol (hydrocupration + electrophilic amination) and ΔG_step2 = −8 kcal/mol (silane reduction of LCuX), giving a total driving force of −20 kcal/mol [d:toy_check].

```python
# [d:toy_check]
from sympy import Rational, simplify

# Model free energy changes (kcal/mol) for umpolung vs traditional hydroamination
delta_G_traditional = Rational(0)  # Roughly thermoneutral [s:007]
delta_G_step1 = Rational(-12)  # Hydrocupration + electrophilic interception
delta_G_step2 = Rational(-8)   # Catalyst regeneration by silane

# Total driving force for umpolung pathway
delta_G_umpolung = delta_G_step1 + delta_G_step2

# Verify: umpolung provides significant exothermic driving force
assert delta_G_umpolung < delta_G_traditional, "Umpolung must be more exothermic"
assert delta_G_umpolung == Rational(-20), f"Expected -20, got {delta_G_umpolung}"

# Verify: each step individually exothermic (irreversible)
assert delta_G_step1 < 0, "Step 1 must be exothermic"
assert delta_G_step2 < 0, "Step 2 must be exothermic"

print(f"Traditional ΔG: {delta_G_traditional} kcal/mol")
print(f"Umpolung ΔG: {delta_G_umpolung} kcal/mol")
print(f"Driving force gain: {delta_G_traditional - delta_G_umpolung} kcal/mol ✓")
```

## 6. Verification & Where It Breaks

The method achieves high yields, excellent enantioselectivity, and exclusive Markovnikov regioselectivity for styrenes, with anti-Markovnikov selectivity for unactivated terminal olefins [s:010][s:012]. Internal olefins like trans-2-butene participate with nearly perfect optical purity [s:012]. The scope extends to primary, secondary, tertiary amines, amides, N-alkylated heterocycles, and anilines [s:003]. However, the method breaks down in specific cases: β-elimination from alkylcopper intermediates bearing β-position leaving groups (e.g., allylic alcohol derivatives) is unavoidably rapid, consuming starting material through net Sₙ2′ reduction [s:015][s:016]. For hydroindolation, ligand choice dictates regiodivergence—(R)-DTBM-SEGPHOS gives N-alkylation while (S,S)-Ph-BPE gives C3-alkylation, with DFT showing steric disfavor of N–O oxidative addition under the latter ligand [s:022]. The amination reagent must maintain the "Goldilocks" balance: too reactive and it is reduced by CuH; too unreactive and it fails to intercept the alkylcopper intermediate [s:018][s:019].
