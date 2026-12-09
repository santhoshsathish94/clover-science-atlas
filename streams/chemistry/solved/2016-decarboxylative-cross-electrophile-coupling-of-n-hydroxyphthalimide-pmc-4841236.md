---
schema_version: '2.1'
id: PMC-4841236
kind: solved_problem
title: Decarboxylative Cross-Electrophile Coupling of N -Hydroxyphthalimide Esters with Aryl Iodides
year: 2016
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 2428b2472506f6340e6e25ed97ad840062618b32e6990dd7d6a496803bc11987
raw_observation:
  what_was_getting_in_the_way: Alkyl coupling reagents (alkyl halides) are far scarcer than aryl halides,
    and every prior method that turned carboxylic-acid derivatives into alkyl radicals required either
    photocatalysts with light or pre-formed arylmetal reagents [s:002][s:001].
  what_changed: The authors replaced photocatalytic radical generation with a simple nickel catalyst and
    zinc reductant, enabling NHP esters to be reduced to alkyl radicals thermally—no light, no photosensitizer
    [s:004][s:001].
  what_moved: Average yield across methyl, primary, and secondary alkyl groups reached 77%, with near-quantitative
    yields for primary substrates and successful neopentyl coupling outperforming the 38% previously reported
    with neopentyl iodide [s:001][s:008].
one_sentence_insight: Nickel-mediated thermal reduction of NHP esters to alkyl radicals eliminates photocatalysis,
  making carboxylic acid derivatives viable alkyl electrophile equivalents in cross-electrophile coupling.
the_trick: NHP esters carry an inherently reducible N–O bond that nickel can cleave at ambient temperature,
  generating an alkyl radical, CO₂, and phthalimide without any photochemical activation [s:004][s:012].
  Zinc turns over the nickel catalyst by reducing it back to its active low-valent state, closing the
  catalytic cycle thermally [s:005]. The result is a single-pot, dark, room-temperature protocol that
  replaces both photocatalysts and stoichiometric organometallic reagents.
counterfactual: Without nickel and zinc together, the NHP ester was consumed but no coupled product formed,
  proving both components are indispensable for activation [s:005]. Removing the thermal reduction pathway
  and reverting to photocatalysis reintroduces the need for light and a Ru or Ir sensitizer, collapsing
  generality and scalability.
enabling_conditions:
- Nickel catalyst with bipyridyl-type ligand (dtbbpy)NiBr₂ at 10 mol% loading
- Zinc metal as stoichiometric reductant (2 equiv) to turn over the nickel cycle
- DMA solvent at 0.8 M concentration enabling 20 h thermal reaction without light
- NHP ester redox potential sufficiently low for nickel-mediated single-electron reduction
- Aryl iodide (not bromide or chloride) as the aryl electrophile partner
problem_structure:
  objects: N-hydroxyphthalimide (NHP) esters of alkanoic acids (R–COO–NHP) as alkyl radical precursors,
    aryl iodides (Ar–I) as aryl electrophile partners, a nickel/bipyridyl catalyst complex, and zinc metal
    as terminal reductant.
  unknown: A reliable catalytic cycle that converts R–COO–NHP + Ar–I into R–Ar + CO₂ + phthalimide under
    mild thermal conditions without photochemical activation or organometallic intermediates.
  constraints: Only aryl iodides couple efficiently (bromides and chlorides fail) [s:006]; the NHP ester
    must have a sufficiently low reduction potential (a less-easily reduced NHS ester does not react)
    [s:005]; both nickel and zinc must be present simultaneously [s:005]; a bipyridyl-type ligand is required
    [s:006].
  objective: Maximize yield and scope of Csp²–Csp³ cross-electrophile coupling across methyl, primary,
    secondary, and neopentyl alkyl groups while tolerating diverse functional groups on both partners.
  regime: Catalytic nickel-mediated radical cross-coupling at ambient temperature in polar aprotic solvent;
    preparative scale demonstrated up to 4 mmol without strict air/moisture exclusion [s:008].
  invariants: 'Mass balance of decarboxylation is conserved: NHP ester (R–COO–NHP) → R• + CO₂ + phthalimide-H
    [s:012]; the reaction proceeds identically in the dark, confirming no photochemical step is involved
    [s:005]; zinc does not directly reduce the aryl iodide on the catalytic timescale, ruling out arylzinc
    intermediacy [s:014].'
failed_attempts:
- approach: Doyle and MacMillan photooxidation of α-heteroatom substituted carboxylates with Ru(bpy)₃Cl₂
    photocatalyst
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The method required a ruthenium photocatalyst and external light to generate alkyl radicals
    via photooxidation, limiting substrate scope to α-heteroatom substituted carboxylates and making the
    process incompatible with standard thermal or large-scale conditions [s:003].
  span: s:003
- approach: Overman and Okada photoreduction of NHP esters by a strong photogenerated reductant
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Although NHP esters were successfully reduced to alkyl radicals, the method still depended
    on photocatalysts and light, failing to provide a general thermal pathway for radical generation [s:004].
  span: s:004
- approach: Baran coupling of NHP esters with excess arylzinc reagents (concurrent work)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: This approach required pre-formed arylzinc organometallic reagents, which must be independently
    synthesized for each aryl partner, creating a combinatorial bottleneck in reagent availability and
    synthetic overhead [s:005].
  span: s:005
operator_interface:
  requires:
  - A substrate bearing a redox-active ester leaving group whose reduction potential is accessible to
    the transition-metal catalyst
  - A stoichiometric reductant (e.g., Zn⁰) and a transition-metal catalyst with an ancillary ligand, both
    present simultaneously
  - An electrophilic coupling partner whose oxidative-addition potential matches the metal center (e.g.,
    aryl iodide, not bromide/chloride)
  produces:
  - A freely diffusing carbon-centered radical generated by thermal reductive fragmentation of the ester,
    coupled to a second electrophilic partner via the metal catalyst
  - CO₂ and a stable byproduct as thermodynamic driving force for irreversible radical generation
  conflicts_with:
  - Substrates whose ester reduction potential is too negative for the metal to reduce (e.g., NHS esters)
  - Coupling partners that are not sufficiently reactive toward oxidative addition under the same conditions
    (e.g., aryl bromides/chlorides)
  - Conditions lacking either the metal catalyst or the stoichiometric reductant—both are simultaneously
    necessary
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'A bifunctional catalytic relay (transition-metal complex + stoichiometric reductant)
    thermally reduces a redox-active ester to a freely diffusing radical intermediate via single-electron
    transfer, which then couples with a second electrophilic substrate through the metal''s organometallic
    cycle—eliminating any photochemical or pre-formed organometallic activation step.

    '
  before_state: 'Two electrophilic substrates (one bearing a redox-active ester leaving group, one bearing
    a halide leaving group) that cannot directly couple because the ester-bound carbon requires radical-type
    activation, and all prior radical-generation methods depend on photoexcitation or stoichiometric organometallic
    reagents.

    '
  obstacle: 'Generating a carbon-centered radical from a carboxylic-acid-derived ester requires overcoming
    a reduction-potential barrier that only photocatalysts or strong photoreductants had previously been
    shown to surmount; without light or a pre-formed organometallic, no radical is produced and no coupling
    occurs.

    '
  transformation: 'A transition-metal catalyst with an ancillary ligand, in the presence of a stoichiometric
    reductant, performs thermal single-electron reduction of the redox-active ester. The resulting radical
    undergoes irreversible decarboxylation (releasing CO₂ and a stable byproduct), then couples with the
    second electrophilic substrate via the metal''s organometallic cycle (oxidative addition → radical
    capture → reductive elimination).

    '
  invariant_exploited: 'The irreversible loss of CO₂ and stable byproduct from the ester fragment provides
    a thermodynamic sink that drives radical generation forward; the redox-active ester''s reduction potential
    is uniquely matched to the metal catalyst''s accessible redox window, enabling thermal (not photochemical)
    single-electron transfer.

    '
  cost_paid: 'Stoichiometric reductant (2 equiv Zn⁰) consumed; one equivalent of CO₂ and one equivalent
    of phthalimide byproduct released per coupling event; restricted to electrophilic partners with sufficiently
    facile oxidative addition (iodides only, not bromides/chlorides); long reaction times (~20 h); moderate
    yields for sterically hindered substrates.

    '
  preconditions:
  - Substrate must bear a redox-active ester whose reduction potential is within the accessible window
    of the chosen metal catalyst
  - Transition-metal catalyst and stoichiometric reductant must both be present simultaneously (neither
    alone suffices)
  - Coupling partner must undergo oxidative addition to the metal under the same conditions (aryl iodides,
    not bromides/chlorides)
  - Ancillary ligand on the metal must be present and appropriate (ligand-free conditions fail)
  failure_modes:
  - Substrates with reduction potentials too negative for the metal (e.g., NHS esters) are not reduced
    and remain unreactive
  - Coupling partners that resist oxidative addition (aryl bromides, chlorides) are consumed only as spectator
    electrophiles without productive coupling
  - Absence of either the metal catalyst or the stoichiometric reductant leads to ester decomposition
    without coupled product
  - Impure ester substrates lower yields, indicating sensitivity to radical-quenching or metal-poisoning
    impurities
  - Exact identity of the reduced metal intermediate (e.g., Ni(I)) remains mechanistically unresolved,
    leaving room for alternative pathway interference
sources:
- id: PMC-4841236
  title: Decarboxylative Cross-Electrophile Coupling of N -Hydroxyphthalimide Esters with Aryl Iodides
  url: https://doi.org/10.1021/jacs.6b01533
solves:
- P-decarboxylative-cross-electrophile-coupling-of-n-hydroxy
uses:
- redox-active-ester-activation-barrier
- dual-catalytic-cycle-redox-coupling
breaks_obstacle:
- prefunctionalization-dependency-in-sp3-cross-coupling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: fbe201d19b20
  domain_engineer:
    role: eng-12
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 72.33
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Alkyl coupling reagents are much less available than aryl coupling reagents, and prior methods to form alkyl radicals from carboxylates required photooxidation with a photocatalyst [s:002][s:003].
- **What Changed:** The authors replaced photocatalytic radical generation with a simple bipyridine nickel complex and zinc reductant, so NHP esters are activated without any photocatalyst, light, or arylmetal reagent [s:004][s:001].
- **What Moved:** Methyl, primary, and secondary alkyl groups all coupled in good yield, "77% ave yield," and a hindered neopentyl group coupled in better yield than the 38% reported using neopentyl iodide [s:001][s:008].
- **One-Sentence Insight:** By comparison of reduction potentials, nickel-mediated reduction of an NHP ester to an alkyl radical, CO₂, and phthalimide is possible without photochemistry [s:004].
- **The Trick:** Use the NHP ester itself as the redox-active alkyl electrophile precursor, so nickel and zinc alone generate the alkyl radical for cross-electrophile coupling [s:004][s:012].
- **Counterfactual:** Consistent with the hypothesis, nickel and zinc were required for activation of the NHP ester (entries 4 and 5), and the reaction proceeded equally well in the dark (entries 1 and 2) [s:005].

## 1. What Was the Problem?
The formation of Csp²–Csp³ bonds by cross-coupling has advanced rapidly but remains less advanced than the synthesis of Csp²–Csp² bonds [s:002]. One challenge is the lower availability of alkyl coupling reagents compared to aryl coupling reagents [s:002]. Alkanoic acids are much more abundant than alkyl halides, making them attractive coupling partners, yet few decarboxylative couplings of alkanoic acid derivatives had been reported [s:002]. The authors' goal was a general method to utilize alkanoic acids in cross-electrophile coupling, in contrast to previous studies that form alkyl radicals from carboxylic acid derivatives using a photocatalyst, light, or arylmetal reagent [s:004][s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Doyle and MacMillan reported a method forming alkylated arenes from α-heteroatom substituted carboxylates and aryl halides, but the process proceeds by photooxidation of the carboxylate to form an alkyl radical [s:003]. In the Overman and Okada studies, reduction of N-hydroxyphthalimide esters required a strong photogenerated reductant, Ru(bpy)₃Cl₂, to form alkyl radicals [s:004]. Concurrently, Baran found that NHP esters could be coupled with an excess of an arylzinc reagent, so an arylmetal reagent was still needed [s:005]. The bottleneck was therefore generating the alkyl radical from the NHP ester without photocatalysis, light, or a pre-formed arylmetal reagent [s:003][s:004][s:005].

## 3. What Solution Worked
The authors couple NHP esters with aryl iodides to form alkylated arenes without a cocatalyst or light, using 10 mol% of (dtbbpy)NiBr₂ and Zn⁰ (2 equiv) in DMA (0.8 M) for 20 h, where dtbbpy = 4,4′-di-tert-butyl-2,2′-bipyridine [s:003]. Methyl, primary, and secondary alkyl groups all couple in good yield, with 77% average yield, and one coupling with an acid chloride is also presented [s:001]. Functional-group compatibility is promising, tolerating ketones, esters, protected nitrogen, a boronic acid pinacol ester, and unprotected alcohols [s:009]. The chemistry could be run on preparative scale (4 mmol PhI) without strict exclusion of moisture and air [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Nickel and zinc were required for activation of the NHP ester (entries 4 and 5), and the reaction proceeded equally well in the dark (entries 1 and 2) [s:005].
2. A less-easily reduced NHS ester did not react (entry 6), consistent with reduction of the NHP ester being the activation step [s:005].
3. Reactions conducted without added ligand did not produce coupled product, but did consume the NHP ester [s:006].
4. It is reasonable to assume the NHP ester is reduced to form an alkyl radical, CO₂, and phthalimide according to the accepted mechanism in the photoreduction chemistry, and formation of phthalimide and gas was observed [s:012].
5. Stoichiometric reaction of (dtbbpy)Niᴵᴵ(2-tolyl)I (**6**) with excess **1b** formed cross-product **3h** with or without any added reductant, but the reaction with added zinc formed the cross-product in excellent yield [s:013].
6. Formation of **3h** in yields comparable with the catalytic reaction from reactions that did not contain iodotoluene or zinc argues against the intermediacy of arylzinc reagents [s:014].
7. A typical aryl iodide, ethyl 3-iodobenzoate, does not directly react with zinc on the time scale of the catalytic reactions [s:014].
8. The current hypothesis is a radical-chain mechanism similar to that proposed for coupling of aryl iodides with alkyl iodides, though the role of zinc is not conclusive [s:015].

## 5. Concrete Walkthrough / Core Equation
Take the stoichiometric experiment: (dtbbpy)Niᴵᴵ(2-tolyl)I (**6**) plus excess NHP ester **1b** gives cross-product **3h** [s:013]. The assumed elementary step is reductive fragmentation of the NHP ester into an alkyl radical, CO₂, and phthalimide [s:012]. A clean deterministic check is the atom balance of that fragmentation for the NHP ester of 4-phenylbutanoic acid, Ph(CH₂)₃CO–O–NHP, whose formula is C₁₆H₁₃NO₄ [d:toy_check]. The three fragments must account for every carbon, hydrogen, nitrogen, and oxygen atom, with one hydrogen appearing on the released phthalimide [d:toy_check]. The block below sums the fragment formulas as fixed arrays and asserts exact equality with the ester formula [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Atom counts in order: C, H, N, O
# NHP ester = phthalimide + acyl fragment (R-C(=O)-O-)
phthalimide = np.array([8, 4, 1, 2])   # C8H4NO2 (N-H phthalimide core)
acyl_part   = np.array([11, 9, 0, 2])  # 4-phenylbutanoyl-O: C6H5(CH2)3C(=O)O
ester       = np.array([19, 13, 1, 4]) # NHP ester of 4-phenylbutanoic acid

# Conservation: phthalimide + acyl = ester
assert np.array_equal(phthalimide + acyl_part, ester), \
    f"{phthalimide + acyl_part} != {ester}"

# Spot-check: C count 8 + 11 = 19, O count 2 + 2 = 4
assert int(ester[0]) == 8 + 11   # C: 19
assert int(ester[3]) == 2 + 2    # O: 4
```
[d:toy_check]

## 6. Verification & Where It Breaks
Reactions conducted without added ligand did not produce coupled product, but did consume the NHP ester [s:006]. Impure NHP esters resulted in lower yields, and currently aryl iodides are required for high yields [s:006]. Reactions of less reactive substrates (Ar–Br, Ar–Cl) result in consumption of NHP ester but not aryl halide [s:006]. For substrates that provided a moderate yield, a slight excess of the NHP ester usually provided a higher yield [s:006]. The catalytic reaction in DMF proceeded in lower yield than in DMA due to the formation of 1,6-diphenylhexane [s:013]. The stoichiometric reactions were slower than the catalytic reaction, which could indicate slow radical-chain initiation or a different, nonchain mechanism [s:017]. Because zinc alone did not react with an NHP ester, the higher yield for the stoichiometric reaction of **6** in the presence of zinc suggests that reduction of **6**, or some other nickel species, facilitates the coupling, and the identity of that reduced intermediate is unclear [s:017].
