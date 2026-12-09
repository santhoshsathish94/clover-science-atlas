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
    the transition-metal catalyst under thermal conditions
  - A dual-component reductant system (metal catalyst + stoichiometric sacrificial reductant) both present
    simultaneously
  - An aryl coupling partner with a sufficiently reactive halide leaving group (iodide-level reactivity)
  produces:
  - A cross-coupled sp²–sp³ product from a carboxylic-acid-derived alkyl radical and an aryl halide, without
    photochemical activation or pre-formed organometallic reagents
  - Decarboxylation byproducts (CO₂ and reduced leaving-group scaffold) that are thermodynamically driven
    and easily removed
  conflicts_with:
  - Coupling partners with less reactive halides (bromides, chlorides) where the aryl partner is not reduced
    on the catalytic timescale
  - Substrates whose ester leaving group has a reduction potential too negative for the metal catalyst
    to activate thermally
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'A catalytic metal relay thermally reduces a redox-active ester substrate to a free radical
    intermediate via single-electron transfer, while a sacrificial reductant regenerates the active catalyst
    oxidation state, enabling radical cross-coupling without photochemical activation or pre-formed organometallic
    reagents.

    '
  before_state: 'Two coupling partners exist in different reactivity classes: one is a redox-active ester
    of a carboxylic acid derivative (abundant but not directly electrophilic), the other is an aryl halide
    (electrophilic but requiring a specific halide reactivity level). No thermal pathway exists to convert
    the ester into a radical species under mild conditions without photocatalysis or stoichiometric organometallic
    reagents.

    '
  obstacle: 'The ester substrate cannot be directly reduced to a radical by the metal catalyst alone (catalyst
    is consumed), and the sacrificial reductant alone cannot reduce the ester (kinetically inaccessible).
    Prior methods required either photochemical excitation or pre-formed organometallic intermediates,
    both of which impose additional infrastructure or synthetic overhead.

    '
  transformation: 'A dual-component activation system (catalytic metal complex + stoichiometric sacrificial
    reductant) is employed where the metal catalyst performs single-electron reduction of the redox-active
    ester to generate a radical plus CO₂ and a reduced leaving-group byproduct, while the sacrificial
    reductant continuously regenerates the low-valent metal state. The radical is captured by the metal
    coordination sphere and undergoes reductive elimination with the second coupling partner.

    '
  invariant_exploited: 'The redox-active ester possesses a reduction potential within the thermodynamic
    window accessible by the metal catalyst under thermal conditions, and the decarboxylation step is
    thermodynamically irreversible (gas evolution drives equilibrium), making radical generation a one-way
    valve once initiated.

    '
  cost_paid: 'Stoichiometric sacrificial reductant (2 equiv metal powder) is consumed; reaction times
    are long (20 h); only the most reactive halide leaving group (iodide) is compatible; exact identity
    of the reduced metal intermediate and radical-chain initiation mechanism remain unresolved.

    '
  preconditions:
  - Substrate must bear a redox-active ester leaving group with reduction potential accessible to the
    chosen metal catalyst
  - Coupling partner must have a halide leaving group reactive enough for oxidative addition on the catalytic
    timescale (iodide level)
  - Both metal catalyst and sacrificial reductant must be present simultaneously (neither alone suffices)
  - Reaction must proceed under inert or at least oxygen-controlled atmosphere for sustained catalysis
  failure_modes:
  - If the sacrificial reductant is omitted, the catalyst is consumed in a single turnover and no catalytic
    cycle completes
  - If the metal catalyst is omitted, the reductant cannot reduce the ester on the relevant timescale
  - Coupling partners with less reactive halides (Br, Cl) are not activated, leading to ester consumption
    without productive coupling
  - Substrates with ester leaving groups that are too hard to reduce (e.g., N-succinimidyl esters) do
    not undergo radical generation
  - Impurities in the redox-active ester substrate lower yields, indicating sensitivity to radical-quenching
    contaminants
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
- photocatalytic-radical-generation-dependency
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 18a17cc1d17f
  domain_engineer:
    role: eng-12
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 72.31
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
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
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Alkyl coupling reagents are much less available than aryl coupling reagents, and prior methods to form alkyl radicals from carboxylates required photooxidation with a photocatalyst [s:002][s:003].
- **What Changed:** The authors replaced photocatalytic radical generation with a simple bipyridine nickel complex and zinc reductant, enabling NHP esters to be reduced to alkyl radicals without light or a photosensitizer [s:004][s:001].
- **What Moved:** Methyl, primary, and secondary alkyl groups all coupled in good yield (77% ave yield), and a neopentyl group coupled in better yield than the 38% reported using neopentyl iodide [s:001][s:008].
- **One-Sentence Insight:** Nickel-mediated reduction of NHP esters to alkyl radicals proceeds without photochemistry, making carboxylic acid derivatives viable alkyl electrophile equivalents in cross-electrophile coupling [s:004][s:018].
- **The Trick:** Use the inherent redox activity of NHP esters—nickel reduces them to form an alkyl radical, CO₂, and phthalimide—eliminating the need for photocatalysts or arylmetal reagents [s:004][s:012].
- **Counterfactual:** Nickel and zinc were both required for activation of the NHP ester, and a less-easily reduced NHS ester did not react, confirming that redox activation through nickel/zinc is essential [s:005].

## 1. What Was the Problem?
Cross-coupling to form Csp²–Csp³ bonds has advanced rapidly but remains less advanced than the synthesis of Csp²–Csp² bonds, partly because alkyl coupling reagents are much less available than aryl coupling reagents [s:002]. Alkanoic acids are much more abundant than alkyl halides, making them attractive coupling partners, yet few decarboxylative couplings of alkanoic acid derivatives had been reported [s:002]. Prior methods that formed alkyl radicals from carboxylates required photooxidation with a photocatalyst such as Ru(bpy)₃Cl₂ [s:003][s:004]. The authors sought a general method to use alkanoic acids in cross-electrophile coupling without photocatalysis, light, or arylmetal reagents [s:001][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Doyle and MacMillan reported a method forming alkylated arenes from α-heteroatom substituted carboxylates and aryl halides, but the process proceeds by photooxidation of the carboxylate to form an alkyl radical, requiring light [s:003]. Overman and Okada showed that reduction of NHP esters by a strong photogenerated reductant (Ru(bpy)₃Cl₂) formed alkyl radicals for various transformations, again requiring photochemistry [s:004]. Baran's concurrent work coupled NHP esters with an excess of arylzinc reagents, requiring pre-formed organometallic species [s:005]. The bottleneck was generating alkyl radicals from NHP esters without photochemistry or stoichiometric organometallic reagents [s:004][s:005].

## 3. What Solution Worked
The authors coupled NHP esters with aryl iodides using 10 mol% of (dtbbpy)NiBr₂ and Zn⁰ (2 equiv) in DMA (0.8 M) for 20 h, with no photocatalyst or light [s:003]. Methyl, primary, and secondary alkyl groups all coupled in good yield (77% ave yield) [s:001]. The reaction tolerated electron-rich and -poor iodoarenes, ketones, esters, protected nitrogen, a boronic acid pinacol ester, and unprotected alcohols [s:009]. NHP esters performed equal to or better than couplings with alkyl iodides and bromides, with near-quantitative yields for primary alkanoic esters [s:008]. The chemistry could be run on preparative scale (4 mmol PhI) without strict exclusion of moisture and air [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Nickel and zinc were both required for activation of the NHP ester, and the reaction proceeded equally well in the dark, confirming no photochemical step is needed [s:005].
2. A less-easily reduced NHS ester did not react, confirming that reduction potential governs reactivity [s:005].
3. The NHP ester is reduced to form an alkyl radical, CO₂, and phthalimide; formation of phthalimide and gas was observed in reactions [s:012].
4. Stoichiometric reaction of (dtbbpy)Niᴵᴵ(2-tolyl)I with excess NHP ester formed cross-product with or without added reductant, but zinc improved yield to excellent levels [s:013].
5. A typical aryl iodide (ethyl 3-iodobenzoate) does not directly react with zinc on the time scale of catalytic reactions, arguing against arylzinc intermediacy [s:014].
6. The mechanism likely proceeds by a radical-chain process, though the role of zinc in initiation remains under study [s:015].

## 5. Concrete Walkthrough / Core Equation
Consider the stoichiometric reaction: (dtbbpy)Niᴵᴵ(2-tolyl)I (**6**) reacts with excess NHP ester **1b** to form cross-product **3h**, with or without added reductant, and zinc improves the yield to excellent levels [s:013]. The key transformation is decarboxylation of the NHP ester: R–COO–NHP → R• + CO₂ + phthalimide, as observed by formation of phthalimide and gas [s:012]. For a concrete example, if R = CH₂Ph (benzyl from phenylacetic acid NHP ester), the radical R• = CH₂Ph• couples with the aryl group on nickel to form PhCH₂–Ar [d:toy_check].

```python
# [d:toy_check]
# Verify mass balance for NHP ester of phenylacetic acid (PhCH2-CO-O-NHP)
# NHP = C8H4NO2; ester = C6H5-CH2-C(=O)-O-N(C4H2(CO)2) = C16H13NO4
# Homolysis products: PhCH2• (C7H7) + CO2 + NHP-H (C8H6NO2, H from workup)

reactant = {'C': 16, 'H': 13, 'N': 1, 'O': 4}
products = {
    'R_radical':   {'C': 7, 'H': 7, 'N': 0, 'O': 0},  # PhCH2• (benzyl radical)
    'CO2':         {'C': 1, 'H': 0, 'N': 0, 'O': 2},
    'phthalimide': {'C': 8, 'H': 6, 'N': 1, 'O': 2}   # C8H4NO2 + H from workup
}

product_sum = {
    atom: products['R_radical'][atom] + products['CO2'][atom] + products['phthalimide'][atom]
    for atom in reactant
}

for atom in reactant:
    assert product_sum[atom] == reactant[atom], f"{atom} balance: {product_sum[atom]} != {reactant[atom]}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
Reactions conducted without added ligand did not produce coupled product but did consume the NHP ester [s:006]. Impure NHP esters resulted in lower yields, and currently aryl iodides are required for high yields [s:006]. Reactions of less reactive substrates (Ar–Br, Ar–Cl) result in consumption of NHP ester but not aryl halide [s:006]. For substrates that provided a moderate yield, a slight excess of the NHP ester usually provided a higher yield [s:006]. The stoichiometric reactions were slower than the catalytic reaction, which could indicate slow radical-chain initiation or a different non-chain mechanism [s:017]. Zinc alone did not react with an NHP ester, suggesting that reduction of the nickel species facilitates the coupling [s:017].
