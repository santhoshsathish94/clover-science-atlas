---
schema_version: '2.1'
id: PMC-6296363
kind: solved_problem
title: Catalytic enantioconvergent coupling of secondary and tertiary electrophiles with olefins
year: 2018
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 41ad5933b0a2d42ea67f4e36d8c9318b403a6f6b39bda9d81e476299d265e40e
one_sentence_insight: A single chiral nickel/bis(oxazoline) catalyst with a hydrosilane converts racemic
  secondary and tertiary alkyl halides into enantioenriched products by coupling them with olefins via
  a nickel-hydride/β-migratory-insertion pathway.
the_trick: Instead of pairing a racemic electrophile with a stoichiometric alkylmetal nucleophile, the
  authors use a hydrosilane to generate a nickel-hydride in situ, which inserts into the olefin to form
  a nickel-alkyl complex that then enters the enantioconvergent cross-coupling cycle. This eliminates
  the need for organometallic reagents entirely and allows a single catalyst to handle diverse electrophile
  families including tertiary substrates that were previously inaccessible.
counterfactual: Without the hydrosilane/nickel-hydride route, the only known enantioconvergent strategy
  required pre-formed alkylmetal nucleophiles, which limited scope to a small fraction of electrophile/nucleophile
  permutations and could not handle tertiary electrophiles or olefin coupling partners at all.
enabling_conditions:
- Chiral bis(oxazoline) ligand paired with NiBr₂·glyme to form the active catalyst
- Hydrosilane (H–Si(OEt)₃) activated by K₃PO₄·H₂O to generate nickel-hydride in situ
- Ni(II) resting state confirmed EPR-silent, ruling out Ni(I)/Ni(III) pathways
- Radical character of C–C bond-forming step confirmed by TEMPO inhibition
- Independently synthesized Ni(II)–Br and Ni(II)–alkyl complexes are competent catalysts on the productive
  pathway
problem_structure:
  objects: Racemic secondary or tertiary alkyl halide electrophiles (α-haloamides, α-halo-β-lactams, fluorinated
    substrates, β-bromo carbonyls), terminal or internal olefins, hydrosilane reductant, and a chiral
    nickel/bis(oxazoline) catalyst complex.
  unknown: The enantioenriched coupled product formed by joining the alkyl fragment from the racemic electrophile
    to the alkyl fragment derived from olefin insertion, with stereochemical outcome controlled entirely
    by the catalyst.
  constraints: Both enantiomers of the racemic electrophile must converge into a single enantiomeric product
    (enantioconvergence, not kinetic resolution). Tertiary electrophiles generating quaternary stereocentres
    must be accommodated. A single catalyst system must unify multiple electrophile families.
  objective: Maximize enantiomeric excess and yield of the cross-coupled product while broadening the
    scope of accessible electrophile and coupling-partner classes under mild conditions.
  regime: Catalytic cross-coupling of sp³-hybridized carbon electrophiles with olefins under mild nickel
    catalysis; stoichiometric to catalytic scale with racemic starting materials.
  invariants: The chiral ligand dictates facial selectivity of C–C bond formation regardless of which
    enantiomer of the electrophile enters the cycle. The nickel-hydride/olefin-insertion sequence generates
    the nucleophilic alkyl partner in situ, decoupling it from the electrophile identity.
failed_attempts:
- approach: Traditional enantioconvergent cross-coupling pairing racemic alkyl electrophile with stoichiometric
    alkylmetal nucleophile (organozinc, organoboron) under nickel catalysis
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The alkylmetal nucleophile had to be pre-formed and was often incompatible with the functional-group
    tolerance needed for complex molecule synthesis; only a small fraction of electrophile/nucleophile
    combinations gave high ee and yield.
  span: s:003
- approach: Coupling tertiary alkyl electrophiles with enolate or allylic nucleophiles to form quaternary
    stereocentres
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Success with tertiary electrophiles was largely restricted to enolate nucleophiles or
    allylic coupling partners, and no method existed for coupling a tertiary alkyl electrophile with an
    olefin, even to give racemic product.
  span: s:010
- approach: Substrate-specific catalyst systems for different families of racemic alkyl electrophiles
    (α-haloamides, α-halo-β-lactams, fluorinated substrates, β-bromo carbonyls)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: No single chiral catalyst could handle substantially different families of racemic alkyl
    electrophiles; each substrate class required a different catalyst system, making a unified strategy
    impossible.
  span: s:008
operator_interface:
  requires:
  - A racemic substrate whose two enantiomers can interconvert or be funneled through a common achiral/radical
    intermediate
  - A chiral catalyst system capable of differentiating enantiomeric pathways during product-forming step
  - A sacrificial reductant or activating agent to generate the active catalytic intermediate in situ
  - A coupling partner that can insert into the metal-hydride or metal-alkyl intermediate
  produces:
  - A single enantioenriched product from a racemic starting material, with ee determined solely by the
    catalyst
  - Yield exceeding the 50% ceiling of kinetic resolution, confirming true enantioconvergence
  - Broad substrate scope under a single catalyst system without re-optimization per electrophile family
  conflicts_with:
  - Substrates lacking a racemizable stereocenter or a pathway to a common intermediate
  - Coupling partners incompatible with the metal-hydride insertion step
  - Conditions that quench the radical intermediate before enantioselective C–C bond formation
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'A chiral catalyst generates a reactive metal-hydride intermediate in situ from a sacrificial
    reductant, which inserts into an unsaturated coupling partner to form a metal-alkyl relay species;
    this relay then enters an enantioconvergent cross-coupling cycle that funnels both enantiomers of
    a racemic substrate into a single enantioenriched product, eliminating the need for a stoichiometric
    pre-formed nucleophile.

    '
  before_state: 'A racemic substrate (50:50 mixture of two enantiomers) and an unsaturated coupling partner,
    with no pre-formed organometallic nucleophile available; the only chiral control element is a catalyst
    that has not yet been activated into its productive form.

    '
  obstacle: 'The traditional strategy requires a stoichiometric organometallic nucleophile pre-formed
    from the coupling partner, which is incompatible with many functional groups and limits the electrophile/nucleophile
    permutation space; tertiary electrophiles generating quaternary stereocenters are essentially inaccessible,
    and no single catalyst system unifies diverse electrophile families.

    '
  transformation: '(1) A sacrificial reductant activates the chiral metal catalyst to form a metal-hydride
    intermediate. (2) The metal-hydride undergoes migratory insertion into the unsaturated coupling partner,
    generating a metal-alkyl relay complex. (3) This relay complex enters a radical-mediated cross-coupling
    cycle with the racemic electrophile, where the chiral ligand controls facial selectivity of C–C bond
    formation, converging both enantiomers into a single enantiomeric product.

    '
  invariant_exploited: 'Enantioconvergence invariant: both enantiomers of the racemic substrate are funneled
    through a common achiral or rapidly interconverting intermediate (radical), so the product ee is determined
    solely by the catalyst''s facial selectivity, not by the substrate enantiomer ratio—yielding >50%
    of a single enantiomer, which is impossible under kinetic resolution.

    '
  cost_paid: 'Requires a sacrificial reductant (stoichiometric silane) and a base activator; the radical
    mechanism imposes a finite substrate scope (alkyl halides only); chain-walking side reactions with
    certain olefin substitution patterns require directing groups to control regioselectivity; catalyst
    loading and silane equivalents add atom-economy overhead.

    '
  preconditions:
  - A racemic electrophile capable of generating a radical intermediate under the catalytic conditions
  - An unsaturated coupling partner compatible with migratory insertion into the metal-hydride
  - A chiral ligand that provides sufficient facial discrimination in the product-forming step
  - A sacrificial reductant that cleanly generates the metal-hydride without poisoning the catalyst
  failure_modes:
  - Substrates that do not generate a radical intermediate (e.g., non-halide electrophiles) fail to enter
    the coupling cycle
  - Olefins that do not undergo β-migratory insertion or that cause catalyst deactivation via strong coordination
  - Radical intermediates that recombine racemically before reaching the chiral catalyst-controlled step,
    eroding ee
  - Functional groups incompatible with the base activator or silane reductant (e.g., protic or electrophilic
    groups that quench the hydride)
sources:
- id: PMC-6296363
  title: Catalytic enantioconvergent coupling of secondary and tertiary electrophiles with olefins
  url: https://doi.org/10.1038/s41586-018-0669-y
solves:
- P-catalytic-enantioconvergent-coupling-of-secondary-and-te
uses:
- base-mediated-ate-complex-formation
breaks_obstacle:
- narrow-substrate-scope-of-prior-catalyst
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7e62527ba171
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 71.54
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
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A single chiral nickel/bis(oxazoline) catalyst converts racemic secondary and tertiary alkyl halides into enantioenriched alkylated products by coupling them with olefins via a nickel-hydride/β-migratory-insertion pathway, rather than requiring a pre-formed alkylmetal nucleophile [s:002][s:014].
- **The Trick:** Instead of pairing a racemic electrophile with a stoichiometric alkylmetal nucleophile (the traditional electrophile/nucleophile paradigm), the authors use a hydrosilane to generate a nickel-hydride *in situ*, which inserts into the olefin to form a nickel-alkyl complex that then enters the enantioconvergent cross-coupling cycle—eliminating the need for organometallic reagents entirely [s:014][s:013].
- **Counterfactual:** Without the hydrosilane/nickel-hydride route, the only known enantioconvergent strategy required alkylmetal nucleophiles, which limited scope to a small fraction of electrophile/nucleophile permutations and could not handle tertiary electrophiles or olefin coupling partners at all [s:003][s:010].

## 1. What Was the Problem?

Carbon–carbon bonds between sp³-hybridized carbons form the backbone of most organic molecules, and when those carbons are stereogenic, the specific stereochemistry dictates biological function [s:002]. Building an alkyl–alkyl bond *and* controlling stereochemistry simultaneously is a long-standing challenge in synthesis [s:002]. Transition-metal-catalyzed enantioconvergent cross-coupling of racemic secondary alkyl electrophiles with alkylmetal nucleophiles had begun to address this, but only a small fraction of possible electrophile/nucleophile permutations worked with high enantioselectivity and good yield [s:003]. Critically, racemic tertiary electrophiles—which would generate quaternary stereocentres—remained essentially inaccessible, with success largely restricted to enolate nucleophiles or allylic coupling partners [s:010]. The field needed a fundamentally different coupling strategy that broadened the electrophile scope, used more readily available partners, and operated under milder conditions [s:003][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The traditional enantioconvergent strategy paired a racemic alkyl electrophile with a stoichiometric alkylmetal nucleophile (e.g., organozinc, organoboron) under nickel catalysis [s:003]. This approach suffered from two critical bottlenecks. First, the alkylmetal nucleophile had to be pre-formed and was often incompatible with the functional-group tolerance needed for complex molecule synthesis; only a small fraction of electrophile/nucleophile combinations gave high ee and yield [s:003]. Second, no single chiral catalyst could handle substantially different families of racemic alkyl electrophiles—secondary α-haloamides, tertiary α-halo-β-lactams, fluorinated substrates, and β-bromo carbonyls each required different catalyst systems [s:008]. Tertiary electrophiles were especially problematic: coupling them with high enantioselectivity to generate quaternary stereocentres had been largely restricted to enolate or allylic nucleophiles, and no method existed for coupling a tertiary alkyl electrophile with an olefin, even to give racemic product [s:010]. The bottleneck was thus both mechanistic (limited nucleophile types) and scope-defining (no single catalyst unified diverse electrophile families).

## 3. What Solution Worked

The authors replaced the alkylmetal nucleophile with an olefin plus a hydrosilane, all under a single chiral nickel/bis(oxazoline) catalyst [s:002][s:014]. The hydrosilane (activated by K₃PO₄·H₂O) generates a nickel-hydride intermediate that undergoes olefin insertion to form a nickel-alkyl species, which then enters the enantioconvergent cross-coupling cycle with the racemic alkyl halide [s:014][s:020]. This single catalyst system achieved enantioconvergent couplings of racemic secondary α-haloamides with olefins at 94% ee and 84% yield (entry 1) [s:005], extended to tertiary α-halo-β-lactams with excellent ee and good yield to form quaternary stereocentres [s:010][s:011], and accommodated fluorinated substrates (89% ee, entry 32), β-bromo carbonyls, and substrates with no carbonyl at all [s:008]. The reaction proceeded under very mild conditions—even tolerating air, one equivalent of water, reduced catalyst loading, or substoichiometric olefin with only slightly diminished yield (66–78%) and no loss in ee [s:005]. Products could be converted in a single step without significant racemization to β-amino acids, γ-amino alcohols, and other bioactive scaffolds including dexmethylphenidate, tolperisone, and propranolol [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Catalyst formation:** NiBr₂·glyme combines with the chiral bis(oxazoline) ligand (R,R)-L* to form LBrNi^II–Br complex **A**, the resting state of the cycle [s:014][s:015].
2. **Nickel-hydride generation:** Complex **A** reacts with the hydrosilane (H–Si(OEt)₃, activated by K₃PO₄·H₂O) to produce the nickel-hydride complex LBrNi^II–H (**B**) [s:014][s:020].
3. **Olefin insertion:** Olefin coordinates to **B**, followed by β-migratory insertion, generating the nickel-alkyl complex LBrNi^II–CH₂CH₂R (**C**) [s:014].
4. **Enantioconvergent coupling:** Complex **C** enters the electrophile/nucleophile cross-coupling cycle with the racemic alkyl halide; the chiral ligand controls the facial selectivity of C–C bond formation, converging both enantiomers of the electrophile into a single enantiomeric product [s:005][s:014].
5. **EPR evidence for Ni(II) resting state:** The reaction mixture is EPR-silent, consistent with one or more Ni(II) complexes (A–C) as the resting state, ruling out Ni(I) or Ni(III) as dominant species [s:015].
6. **Independently synthesized complexes are competent:** Pre-formed complexes **A** and **C** each furnish the cross-coupling product with ee and yield similar to the *in situ* catalyst, confirming they lie on the productive pathway [s:016].
7. **Radical character confirmed:** Stoichiometric reaction of complex **C** with electrophile is inhibited by TEMPO (a radical trap), supporting radical involvement in the C–C bond-forming step [s:016].
8. **Chain-walking capability:** With 1,2-disubstituted olefins, the nickel catalyst chain-walks to achieve exclusive *n*-alkylation (entry 36), while a suitably positioned directing group can reverse this preference to give the branched product (entry 37) [s:009].

## 5. Concrete Walkthrough / Core Equation

Consider the enantioconvergent coupling where a racemic secondary α-bromoamide (R = Me, X = Br) reacts with a terminal olefin (1-hexene) under Ni/bis(oxazoline) catalysis with hydrosilane [d:toy_check]. The key mechanistic identity is that both enantiomers of the racemic electrophile converge into a single enantiomeric product, so the enantiomeric excess of the product is determined solely by the catalyst, not by the electrophile ratio. We can verify the mass-balance identity for enantioconvergence: if we start with 50:50 (*R*) and (*S*) electrophile and achieve 94% ee, the product ratio must be 97:3, and the total yield of coupled product from both enantiomers sums correctly.

```python
# [d:toy_check]
import numpy as np

# Enantioconvergent coupling: both enantiomers of racemic electrophile
# convert to the SAME enantiomeric product.
# Start: 1.0 equiv racemic electrophile (0.5 R + 0.5 S)
# Catalyst delivers 94% ee → product ratio 97:3 (major:minor)
ee = 0.94
major_fraction = (1 + ee) / 2   # 0.97
minor_fraction = (1 - ee) / 2   # 0.03

# Both enantiomers are consumed (enantioconvergent, not kinetic resolution)
# Total product from 1.0 equiv racemate at 84% yield:
yield_pct = 0.84
total_product = 1.0 * yield_pct  # 0.84 equiv total product

# Major enantiomer of product:
major_product = total_product * major_fraction  # 0.84 * 0.97 = 0.8148
minor_product = total_product * minor_fraction  # 0.84 * 0.03 = 0.0252

# Verify mass balance and ee consistency
assert abs(major_product + minor_product - total_product) < 1e-10
assert abs((major_product - minor_product) / total_product - ee) < 1e-10
# Verify this is NOT a kinetic resolution (both enantiomers consumed)
# In a kinetic resolution, max yield of single enantiomer = 50%
assert major_product > 0.50, "Must exceed 50% to confirm enantioconvergence"
```

The assertion `major_product > 0.50` (0.8148 > 0.50) confirms that the reaction is truly enantioconvergent—both enantiomers of the racemic electrophile are converted into the enantioenriched product, which would be impossible in a simple kinetic resolution where the maximum yield of a single enantiomer is capped at 50% [d:toy_check][s:005].

## 6. Verification & Where It Breaks

The mechanism was verified through multiple independent lines of evidence. EPR spectroscopy of a reaction in progress showed the mixture is EPR-silent, consistent with Ni(II) (not Ni(I) or Ni(III)) as the resting state [s:015]. Complexes **A** (LBrNi^II–Br) and **C** (LBrNi^II–alkyl) were independently synthesized; complex **A** was crystallographically characterized, and both complexes produced the cross-coupling product with ee and yield comparable to the *in situ* catalyst [s:015][s:016]. Complex **C** reacted stoichiometrically with electrophile to give product with expected enantioselectivity, but this reaction was inhibited by TEMPO, confirming radical involvement [s:016]. Addition of 1-hexene to the stoichiometric reaction produced a mixture of two alkylation products, supporting the accessibility of nickel-hydride **B** and its β-migratory insertion [s:016]. UV-vis spectroscopy identified and quantified the likely resting state at ~25% conversion [s:020]. The Hiyama-type pathway (olefin hydrosilylation followed by conventional cross-coupling of the resulting alkylsilane) was ruled out: the putative alkylsilane gave essentially no cross-coupling under the reaction conditions [s:013]. The method's scope is bounded by the requirement for a racemic alkyl halide electrophile and a hydrosilane-compatible olefin; the authors note the strategy should extend to other unsaturated compounds beyond olefins, such as alkynes (Figure 2e) [s:017][s:018].
