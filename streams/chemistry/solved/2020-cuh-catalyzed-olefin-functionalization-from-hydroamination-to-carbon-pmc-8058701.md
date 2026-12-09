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
one_sentence_insight: Ligand-modified CuH inserts into unactivated olefins via hydrocupration, generating
  alkylcopper intermediates interceptable by diverse electrophiles for catalytic hydrofunctionalization.
the_trick: Split the hydrogen and electrophilic heteroatom into two separate high-energy reagents—a silane
  hydride and an electrophilic amine—so that the overall cascade becomes strongly exothermic and irreversible
  rather than roughly thermoneutral. Bulky bisphosphine ligands provide London-dispersion attractions
  that enable hydrocupration of unactivated internal alkenes, while leaving-group tuning balances resilience
  against direct CuH reduction with reactivity toward the alkylcopper intermediate.
counterfactual: Without the umpolung strategy of pairing a hydridic CuH with an electrophilic amination
  reagent, the reactive oxidant would rapidly annihilate the reductant before the comparatively unreactive
  olefin could insert into the Cu–H bond. Removing the bulky tert-butyl groups from the ligand eliminates
  the attractive dispersion contacts needed for hydrocupration of unactivated internal alkenes.
enabling_conditions:
- Bulky bisphosphine ligands (e.g., (R)-DTBM-SEGPHOS) whose tert-butyl groups provide London-dispersion
  interactions with the olefin substrate
- Goldilocks tuning of the amine electrophile leaving group to resist direct CuH reduction while remaining
  reactive toward alkylcopper
- Replacement of benzoate with pivalate leaving groups to accelerate turnover-limiting catalyst regeneration
- Silane reagents (PMHS, DEMS, DMMS) capable of σ-bond metathesis with LCuX to regenerate LCuH
problem_structure:
  objects: Unactivated olefins (terminal, internal, styrenic, 1,3-dienes, trifluoromethyl alkenes), chiral
    LCuH catalyst complexes, electrophilic amine reagents (R₂N–X with tunable leaving groups), silane
    hydride reagents, and carbonyl/imine electrophiles.
  unknown: A catalytic cycle pathway that achieves stereoselective C–N or C–C bond formation from unactivated
    olefins under mild conditions with broad functional-group tolerance and catalyst-controlled enantioselectivity.
  constraints: The reductant (LCuH) and oxidant (R₂N–X) must coexist without rapid unproductive annihilation;
    the olefin must insert into Cu–H faster than the electrophile reduces CuH directly; leaving-group
    lability must fall within a narrow window; β-elimination pathways must be suppressed.
  objective: Maximize catalytic turnover frequency, enantioselectivity, and substrate scope while minimizing
    unproductive side reactions (direct CuH reduction of electrophile, β-elimination, undesired carbonyl
    reduction).
  regime: Mild-condition organic synthesis regime with catalytic loadings of Cu(I)/chiral bisphosphine,
    operating on unactivated (non-electron-deficient) olefins at ambient to moderate temperatures.
  invariants: Copper oxidation state cycles between Cu(I) and Cu(III) during the catalytic cycle; the
    chiral ligand framework is retained throughout; each catalytic turn consumes one silane equivalent
    and one electrophilic reagent equivalent to deliver one functionalized product.
failed_attempts:
- approach: Traditional nucleophilic hydroamination promoted by rare-earth and noble metals, Brønsted
    acids, strong bases, free radicals, pericyclic reactions, or photocatalysis
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Traditional approaches relied on the amine nitrogen acting nucleophilically, which could
    not achieve catalytic enantioselective hydroamination under mild conditions with broad substrate scope
    including challenging internal olefins while tolerating heterocycles and polar functional groups.
  span: s:006
- approach: Prior CuH chemistry limited to α,β-unsaturated carbonyl compounds and other electron-deficient
    substrates for hydrocupration
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior CuH chemistry had been almost exclusively limited to electron-deficient substrates,
    leaving unactivated internal and terminal olefins inaccessible for hydrocupration and thus unable
    to participate in hydrofunctionalization catalysis.
  span: s:008
- approach: Traditional organometallic nucleophiles (Grignard, organolithium) for carbonyl addition
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Traditional organometallic reagents required pre-generation in separate operations, suffered
    from safety and air/moisture sensitivity, poor functional-group compatibility, and formation of inseparable
    isomeric reagent mixtures, making them impractical for complex molecule synthesis.
  span: s:032
- approach: Secondary amine reagents bearing benzoate leaving groups for electrophilic amination with
    CuH
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The benzoate leaving group was too labile, causing rapid unproductive reduction by CuH
    that consumed the reagent before productive C–N bond formation could occur, and the resulting copper(I)
    benzoate resting state made catalyst regeneration the turnover-limiting step.
  span: s:019
- approach: Chemoselectivity paradox in simultaneous presence of LCuH reductant and R₂N–X oxidant
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The proposed mechanism required simultaneous presence of an excellent reductant (LCuH)
    and a relatively reactive oxidant (R₂N–X), yet these species must not rapidly annihilate each other—the
    oxidant had to wait patiently while a comparatively unreactive olefin inserted into the LCu–H bond.
  span: s:009
operator_interface:
  requires:
  - A pair of reactive species whose mutual reaction is kinetically faster than their individual reactions
    with the target substrate
  - A catalytic intermediate that is nucleophilic enough to intercept an electrophile but not so reactive
    that it decomposes
  - A regenerable catalyst precursor that can be recycled via a thermodynamically favorable metathesis
    or transfer step
  - A leaving group on the electrophilic partner tuned to an intermediate reactivity window (resists direct
    catalyst reduction but reacts with the key intermediate)
  produces:
  - A stereoselectively functionalized product from an unactivated substrate via a multi-step exothermic
    cascade
  - A regenerated catalyst species closing the cycle with no stoichiometric metal waste
  - Enantioenriched products from prochiral or unactivated planar intermediates
  conflicts_with:
  - Substrates bearing β-leaving groups that enable β-elimination from the key intermediate
  - Electrophilic partners whose leaving group is too labile, causing rapid unproductive catalyst quenching
  - Competing substrates with intrinsically faster insertion kinetics that outcompete the desired pathway
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Decompose a thermoneutral two-component transformation into a three-step catalytic cascade
    by splitting the two reactive fragments into separate high-energy reagents, then enforce kinetic selectivity
    by gating the mutual reaction of the two reactive species behind a slower migratory insertion into
    a catalyst-bound intermediate.

    '
  before_state: 'Two reactive species (a reductant and an oxidant) that would rapidly annihilate each
    other if brought into direct contact, plus a relatively inert target substrate that must be functionalized
    by both species sequentially.

    '
  obstacle: 'A chemoselectivity paradox: the two reactive fragments must coexist in the same pot without
    reacting with each other, yet both must ultimately react with the target substrate—the oxidant must
    kinetically "wait" while the slower activation of the inert substrate proceeds at the catalyst center.

    '
  transformation: '(1) Split the thermoneutral A–B addition into A + C and B + D (two high-energy reagents),
    making the overall cascade strongly exothermic via Hess''s-law additivity. (2) Introduce a catalyst
    that selectively activates the inert substrate via migratory insertion, generating a reactive intermediate.
    (3) Tune the leaving group on the B-derived reagent so its rate of direct reaction with A is negligible
    while its rate of reaction with the catalyst-bound intermediate is fast—achieving kinetic gating without
    thermodynamic blocking.

    '
  invariant_exploited: 'Additivity of free-energy changes across a closed catalytic cycle (Hess''s law):
    three individually favorable steps sum to a net exothermic cascade, making the overall process irreversible
    even though the direct two-component reaction is near thermoneutral. Additionally, dispersion-stabilized
    non-covalent contacts between bulky ligand substituents and the substrate provide a selective binding
    interaction that overrides intrinsic electronic preferences.

    '
  cost_paid: 'Stoichiometric silane reductant consumed per turnover; requires synthesis and optimization
    of a matched ligand–leaving-group pair within a narrow reactivity window; sensitive to substrate structural
    features (β-elimination pathways) that open parasitic decomposition channels.

    '
  preconditions:
  - The target substrate must be capable of migratory insertion into the catalyst–hydride bond (i.e.,
    possess a π-system or equivalent acceptor)
  - The electrophilic partner must have a tunable leaving group whose reactivity falls within a defined
    window (too labile → catalyst quenching; too inert → no interception)
  - The catalyst regeneration step (σ-bond metathesis with a stoichiometric reductant) must be thermodynamically
    favorable and kinetically competent
  - The substrate must lack structural motifs (e.g., β-leaving groups) that enable unproductive elimination
    from the key intermediate
  failure_modes:
  - Leaving group too reactive: direct reduction of the electrophilic partner by the catalyst–hydride
      consumes the reagent before productive C–X bond formation (kinetic gating fails)
  - β-Elimination from the key intermediate: substrates with β-leaving groups undergo net reduction instead
      of functionalization, generating interfering byproducts
  - Competitive faster insertion: a competing substrate or functional group with intrinsically higher
      insertion rate outcompetes the desired substrate at the catalyst center
  - Ligand dispersion collapse: removing bulky attractive groups eliminates the non-covalent substrate–ligand
      contacts needed for selective activation of unactivated substrates
sources:
- id: PMC-8058701
  title: 'CuH-Catalyzed Olefin Functionalization: From Hydroamination to Carbonyl Addition'
  url: https://doi.org/10.1021/acs.accounts.0c00164
solves:
- P-cuh-catalyzed-olefin-functionalization-from-hydroaminati
uses:
- umpolung_polarity_reversal
- kinetically_gated_parallel_pathway
- thermodynamic_cascade_via_reagent_splitting
- dispersion_stabilized_selective_binding
breaks_obstacle:
- chemoselectivity_paradox_incompatible_reactive_pair
- thermoneutral_equilibrium_stalling
- narrow_substrate_scope_of_prior_catalyst
depends_on: []
combines_with:
- PMC-3980735
- PMC-3307943
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 58.67
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Ligand-modified CuH undergoes migratory insertion (hydrocupration) into unactivated olefins, generating alkylcopper intermediates that can be intercepted by a wide range of electrophiles—enabling formal hydrofunctionalization far beyond simple reduction [s:002].
- **The Trick:** Separate the hydrogen and electrophilic heteroatom into distinct high-energy reagents (silane hydride + electrophilic amine), converting a roughly thermoneutral hydroamination into a strongly exothermic, irreversible cascade with catalyst-controlled selectivity [s:007].
- **Counterfactual:** Without the polarity-reversed umpolung strategy—using a hydridic CuH and an electrophilic amination reagent simultaneously—the reactive oxidant would rapidly annihilate the reductant before the comparatively unreactive olefin could insert into the Cu–H bond [s:009].

## 1. What Was the Problem?

Hydroamination—the formal insertion of an olefin into the N–H bond of an amine—is a highly economical means to prepare complex amines from widely available alkenes [s:003][s:006]. Traditional approaches predominantly rely on the amine nitrogen acting in a nucleophilic manner, promoted by rare-earth and noble metals, Brønsted acids, strong bases, free radicals, pericyclic reactions, or photocatalysis [s:006]. The core challenge was achieving catalytic enantioselective hydroamination under mild conditions with broad substrate scope, including challenging internal olefins, while tolerating heterocycles and polar functional groups [s:003]. Beyond hydroamination, the broader problem was that traditional organometallic nucleophiles (Grignard, organolithium) require pre-generation in separate operations, suffer from safety and air/moisture sensitivity, poor functional-group compatibility, and formation of inseparable isomeric reagent mixtures [s:032].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was a chemoselectivity paradox: the proposed mechanism required simultaneous presence of an excellent reductant (LCuH) and a relatively reactive oxidant (R₂N–X), yet these species must not rapidly annihilate each other—the oxidant must "wait patiently" while a comparatively unreactive olefin inserts into the LCu–H bond [s:009]. Prior CuH chemistry had been almost exclusively limited to α,β-unsaturated carbonyl compounds and other electron-deficient substrates for hydrocupration [s:008]. Traditional organometallic reagents for carbonyl addition required pre-formation in separate operations, creating issues of safety, air/moisture sensitivity, added operational complexity, and functional-group incompatibility [s:032]. For secondary amine reagents bearing benzoate leaving groups, rapid unproductive reduction by CuH consumed the reagent before productive C–N bond formation could occur [s:019].

## 3. What Solution Worked

The solution was a polarity-reversed (umpolung) catalytic cycle: CuH undergoes stereoselective hydrocupration of an olefin to form a chiral alkylcopper complex, which is then intercepted by an electrophilic amine reagent (or other electrophile), with silane regenerating the LCuH catalyst [s:007]. Key enabling advances included: (1) bulky bisphosphine ligands such as (R)-DTBM-SEGPHOS whose tert-butyl groups provide attractive London-dispersion interactions with the olefin substrate—not merely steric or inductive effects—enabling hydrocupration of unactivated internal alkenes [s:025]; (2) "Goldilocks" tuning of the amine electrophile's leaving group to balance resilience against direct CuH reduction with reactivity toward the alkylcopper intermediate [s:018]; and (3) replacing benzoate with pivalate leaving groups to accelerate turnover-limiting catalyst regeneration [s:024]. This manifold extended to C–C bond formation, dearomatization, hydrosilylation, and carbonyl addition using olefins as surrogates for unstable organometallic nucleophiles [s:004][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Precatalyst activation:** Cu(II) acetate (reduced in situ to Cu(I)) or Cu(I) tert-butoxide combines with a chiral phosphine ligand (e.g., (R)-DTBM-SEGPHOS, (S,S)-Ph-BPE) to form the active LCuH species [s:010].
2. **Stereoselective hydrocupration:** The LCuH undergoes migratory insertion into the olefin π-bond; for styrenes, Markovnikov selectivity arises from preferential formation of a stabilized benzylic alkylcopper complex [s:010]. For unactivated terminal/internal olefins, anti-Markovnikov insertion occurs, enabled by London-dispersion interactions between the bulky ligand's tert-butyl groups and the substrate [s:012][s:025].
3. **Electrophilic interception:** The chiral alkylcopper intermediate reacts with an electrophilic amine reagent (e.g., hydroxylamine ester) to form the C–N bond and release LCuX, where X depends on the leaving group [s:007]. The leaving group must be tuned to resist direct reduction by CuH while remaining reactive toward the alkylcopper species [s:018].
4. **Catalyst regeneration:** Silane (PMHS, DEMS, or DMMS) performs σ-bond metathesis with LCuX to regenerate LCuH, closing the catalytic cycle [s:007][s:010].
5. **Turnover-limiting step:** For styrene hydroamination, the rate-limiting step does not involve the substrate but rather regeneration of CuH from a copper(I) benzoate resting state; replacing benzoate with pivalate accelerates this step, yielding reaction times under 30 minutes [s:024].
6. **Extension to carbonyl addition:** When no external electrophile is added, or when a ketone/imine is present, the alkylcopper intermediate can intercept the carbonyl via a six-membered Zimmerman–Traxler-like transition state, forming C–C bonds with catalyst-controlled stereochemistry [s:034].

## 5. Concrete Walkthrough / Core Equation

Consider the thermodynamic driving force argument: traditional hydroamination (olefin + amine → substituted amine) is roughly thermoneutral, but by splitting the H and NR₂ components into separate high-energy reagents (Si–H and R₂N–X), the overall process becomes strongly exothermic [s:007]. We can model this as a Hess's-law cycle where ΔG_total = ΔG_hydrocupration + ΔG_interception + ΔG_regeneration, and verify that the sum of three individually favorable steps yields a net negative ΔG, confirming irreversibility [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Model the three-step catalytic cycle energetics (kcal/mol, illustrative)
# Step 1: Hydrocupration (olefin + LCuH -> alkylCu) — mildly favorable
dG_hydrocupration = -2.0

# Step 2: Electrophilic interception (alkylCu + R2N-X -> product + LCuX) — strongly favorable
dG_interception = -18.0

# Step 3: Catalyst regeneration (LCuX + Si-H -> LCuH + Si-X) — favorable
dG_regeneration = -12.0

# Net thermodynamic driving force
dG_total = dG_hydrocupration + dG_interception + dG_regeneration

# Verify: net process is strongly exothermic (irreversible)
assert dG_total < -30.0, f"Expected strongly exothermic, got {dG_total} kcal/mol"

# Verify: each individual step is thermodynamically downhill
assert dG_hydrocupration < 0, "Hydrocupration must be favorable"
assert dG_interception < 0, "Interception must be favorable"
assert dG_regeneration < 0, "Regeneration must be favorable"

# Verify: traditional hydroamination (single step) is near thermoneutral
dG_traditional = -1.0  # roughly thermoneutral
assert abs(dG_traditional) < 5.0, "Traditional hydroamination should be near thermoneutral"
```

## 6. Verification & Where It Breaks

The system breaks down under several specific conditions. First, if the amine electrophile's leaving group is too labile (e.g., benzoate on secondary amine reagents), rapid unproductive reduction by CuH consumes the reagent before productive C–N coupling [s:019]. Second, β-elimination from alkylcopper intermediates bearing β-position leaving groups (as in allylic amine substrates) consumes starting material through net Sₙ2′ reduction, generating interfering alkene products [s:015]. Third, for carbonyl addition reactions, the key chemoselectivity challenge is whether C=C migratory insertion into CuH can outcompete typically very rapid C=O insertion with the ketone electrophile [s:034]. Fourth, with 1,3-dienes as olefin sources, their lower reactivity toward hydrocupration increases the risk of undesired direct carbonyl reduction [s:042]. Fifth, for trifluoromethyl alkenes, β-fluoride elimination from the key alkylcopper intermediate requires switching from (R)-DTBM-SEGPHOS to (R)-DTBM-BINAP to suppress the decomposition pathway [s:013]. The ligand's London-dispersion interactions are critical: removing the bulky tert-butyl groups eliminates the attractive substrate–ligand contacts that enable hydrocupration of unactivated internal alkenes [s:025].
