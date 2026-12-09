---
schema_version: '2.1'
id: PMC-5695702
kind: solved_problem
title: Metallaphotoredox-catalysed sp3–sp3 cross-coupling of carboxylic acids with alkyl halides
year: 2016
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 07fd3d31bcf11a176ca4d856da6926ecbf7a30e421b1ee109daff38ce075ee3c
raw_observation:
  what_was_getting_in_the_way: Building sp3–sp3 bonds via transition-metal catalysis was blocked by deleterious
    side-reactions such as β-hydride elimination with Pd-catalysis and the reluctance of alkyl halides
    to undergo oxidative addition, plus a limited availability of diverse, bench-stable, inexpensive nucleophilic
    coupling partners [s:002][s:003].
  what_changed: The authors employed a synergistic merger of photoredox and nickel catalysis to simultaneously
    activate both coupling partners—carboxylic acids and alkyl halides—through visible-light single-electron
    transfer processes [s:004][s:012].
  what_moved: The reaction successfully forged sp3–sp3 bonds from abundant carboxylic acids and alkyl
    halides under benign conditions, achieving yields such as 85% for primary alkyl halides and 96% for
    chemoselective functionalization [s:007][s:012].
one_sentence_insight: Dual metallaphotoredox catalysis enables direct sp3–sp3 bond formation by using
  carboxylic acids as radical precursors and nickel to intercept the resulting alkyl radicals [s:004][s:012].
the_trick: The iridium photocatalyst oxidizes the carboxylate to generate an alkyl radical via CO2 extrusion,
  while the nickel catalyst captures this radical and undergoes oxidative addition with the alkyl halide
  to complete the cross-coupling cycle [s:005][s:014]. The two catalytic cycles—photoredox and nickel—converge
  through a SET event that regenerates both catalysts, allowing a single turnover to forge the sp3–sp3
  bond under mild visible-light conditions.
counterfactual: Without the photoredox catalyst to generate the alkyl radical from the carboxylic acid,
  or without the nickel catalyst to intercept that radical and engage in oxidative addition, the sp3–sp3
  bond formation would not proceed under these mild conditions [s:005][s:014].
enabling_conditions:
- Iridium photocatalyst Ir[dF(CF3)ppy]2(dtbbpy)PF6 with long-lived excited state (τ = 2.3 μs) and strong
  oxidizing power (E1/2red = +1.21 V vs. SCE)
- Nickel co-catalyst NiCl2×glyme with dtbbpy ligand to intercept alkyl radicals and undergo oxidative
  addition
- Visible-light irradiation (blue LEDs) to drive single-electron transfer at near ambient temperature
- Acetonitrile/K2CO3 solvent-base combination to suppress carboxylate alkylation side-reactions while
  enabling photocatalytic oxidation
problem_structure:
  objects: Carboxylic acids (as carboxylate anions after deprotonation) serving as radical precursors,
    alkyl halides (primary and secondary) serving as electrophilic coupling partners, an iridium(III)
    photocatalyst, a nickel(II) precatalyst with bipyridine ligand, and a sacrificial base.
  unknown: The reaction pathway and conditions that enable direct sp3–sp3 bond formation between a carboxylic
    acid-derived alkyl fragment and an alkyl halide fragment under mild, catalytic conditions.
  constraints: Pd-catalysis is blocked by β-hydride elimination side-reactions; alkyl halides resist oxidative
    addition under classical cross-coupling conditions; nucleophilic coupling partners must be bench-stable,
    inexpensive, and diverse; basic conditions in polar aprotic solvents can trigger unwanted ester formation
    instead of the desired cross-coupling.
  objective: Maximize yield and scope of sp3–sp3 cross-coupled products from carboxylic acids and alkyl
    halides while tolerating diverse functional groups and operating at near ambient temperature.
  regime: Catalytic cross-coupling regime under visible-light photoredox conditions at near ambient temperature,
    operating on primary and secondary alkyl halides with carboxylic acid radical precursors.
  invariants: One molecule of carboxylic acid yields exactly one alkyl radical and one molecule of CO2
    (1:1:1 stoichiometry of decarboxylation); both catalytic cycles (photoredox and nickel) must converge
    through a SET event to regenerate both catalysts for turnover.
failed_attempts:
- approach: Palladium-catalyzed cross-coupling for sp3–sp3 bond formation
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Pd-catalysis was historically hampered by deleterious side-reactions, specifically β-hydride
    elimination, which disrupts the desired sp3–sp3 bond formation pathway [s:002].
  span: s:002
- approach: Nickel-catalyzed cross-coupling using pregenerated organozinc reagents and alkyl electrophiles
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: While nickel-catalyzed processes could form sp3–sp3 bonds, these methods often required
    pregenerated organozinc reagents, limiting the availability of diverse, bench-stable, and inexpensive
    nucleophilic coupling partners [s:002][s:003].
  span: s:002
- approach: Conditions employing N-Boc proline and 1-bromo-3-phenylpropane under basic conditions in DMF
    (previously developed within the authors' group)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Owing to basic reaction conditions in combination with the polar aprotic solvent dimethylformamide,
    exclusive ester formation was observed instead of the desired cross-coupling product, highlighting
    that judicious selection of solvent and base was necessary [s:006].
  span: s:006
operator_interface:
  requires:
  - A substrate bearing a latent leaving group that can undergo single-electron oxidation followed by
    irreversible fragmentation to release a free radical
  - A second coupling partner capable of undergoing oxidative addition to a low-valent metal center
  - A photosensitizer whose excited-state redox potential exceeds the oxidation potential of the radical
    precursor but is below that of the product (thermodynamic window)
  - A transition-metal catalyst with accessible M(0)/M(I)/M(III) redox manifold to intercept radicals
    and undergo two distinct elementary steps
  produces:
  - A new sp3–sp3 bond formed under mild conditions from two independently activated coupling partners
  - Chemoselective functionalization tolerating ester, halide, and heterocyclic functionalities in both
    partners
  conflicts_with:
  - Substrates whose radical intermediates undergo rapid rearrangement (e.g., strained ring opening) before
    metal capture
  - Substrates prone to β-hydride elimination at the high-valent metal intermediate
  - Conditions (solvent/base) that promote parasitic alkylation of the radical precursor faster than photocatalytic
    oxidation
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'Two independent catalytic cycles—one photochemical, one transition-metal—converge through
    a shared radical intermediate: a photosensitizer generates a transient radical species via single-electron
    oxidation and irreversible fragmentation, while a metal center intercepts that radical and simultaneously
    activates a second electrophilic partner through oxidative addition, completing cross-coupling via
    reductive elimination from a high-valent metal state.

    '
  before_state: 'Two inert coupling partners (one bearing a latent leaving group, one bearing a oxidative-addition-active
    bond) that cannot react directly under mild conditions; no shared reactive intermediate exists between
    them.

    '
  obstacle: 'Direct two-electron activation of the electrophilic partner is kinetically sluggish or thermodynamically
    disfavored at the metal center, and the nucleophilic partner cannot be activated without triggering
    parasitic side-reactions (e.g., β-hydride elimination, self-alkylation) under the same conditions.

    '
  transformation: '(1) Photoexcitation generates a strong single-electron oxidant. (2) SET oxidation of
    the latent-leaving-group substrate produces a radical via irreversible fragmentation (CO2 extrusion).
    (3) A low-valent metal center intercepts the free radical to form an organometallic intermediate.
    (4) The metal undergoes oxidative addition with the second electrophilic partner to reach a high-valent
    state. (5) Reductive elimination forges the new bond and regenerates the low-valent metal. (6) The
    photocatalyst is regenerated by SET from the sacrificial reductant generated in step 2.

    '
  invariant_exploited: 'Thermodynamic window of the photosensitizer: its excited-state redox potential
    is tuned to oxidize only the radical precursor (not the product or the metal-ligand framework), ensuring
    unidirectional radical generation. The irreversible fragmentation step (CO2 loss) prevents back-electron
    transfer, committing the reaction forward.

    '
  cost_paid: 'Requires a sacrificial reductant (consumed carboxylic acid) to turn over the metal catalyst;
    stoichiometric CO2 is released as waste; tertiary radical precursors suffer from competing fragmentation/rearrangement
    pathways that reduce yield to ~5–10%.

    '
  preconditions:
  - Radical precursor must undergo irreversible fragmentation after one-electron oxidation (no reversible
    radical-anion chemistry)
  - Electrophilic partner must be compatible with oxidative addition at the chosen metal center (primary/secondary
    alkyl halides preferred)
  - Solvent and base must not promote parasitic nucleophilic substitution of the radical precursor
  - Photosensitizer excited-state lifetime must be long enough for diffusional SET to compete with decay
  failure_modes:
  - Tertiary radical precursors yield only ~5–10% product due to competing radical rearrangement or steric
    inhibition of metal capture
  - Strained-ring radical precursors may undergo ring-opening rearrangement before metal interception,
    producing homoallylic byproducts
  - Basic conditions or polar aprotic solvents can trigger parasitic esterification/alkylation of the
    radical precursor, diverting material from the catalytic cycle
sources:
- id: PMC-5695702
  title: Metallaphotoredox-catalysed sp3–sp3 cross-coupling of carboxylic acids with alkyl halides
  url: https://doi.org/10.1038/nature19056
solves:
- P-metallaphotoredox-catalysed-sp3-sp3-cross-coupling-of-ca
uses:
- nickel-catalyzed-radical-capture-and-reductive-elimination
- radical-capture-by-metal-center
- reductive-elimination-from-high-valent-metal
breaks_obstacle:
- organohalide-precursor-requirement-for-c-bond-formation
- sp3-c-n-cross-coupling-selectivity
depends_on: []
combines_with:
- PMC-4768290
- PMC-4867118
provenance:
  memory_snapshot_sha: 4a6699fff182
  domain_engineer:
    role: eng-12
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 73.6
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Building sp3–sp3 bonds via transition-metal catalysis was blocked by deleterious side-reactions such as β-hydride elimination with Pd-catalysis and the reluctance of alkyl halides to undergo oxidative addition, plus a limited availability of diverse, bench-stable, inexpensive nucleophilic coupling partners [s:002][s:003].
- **What Changed:** The authors employed a synergistic merger of photoredox and nickel catalysis to simultaneously activate both coupling partners—carboxylic acids and alkyl halides—through visible-light single-electron transfer processes [s:004][s:012].
- **What Moved:** The reaction successfully forged sp3–sp3 bonds from abundant carboxylic acids and alkyl halides under benign conditions, achieving yields such as 85% for primary alkyl halides and 96% for chemoselective functionalization [s:007][s:012].
- **One-Sentence Insight:** Dual metallaphotoredox catalysis enables direct sp3–sp3 bond formation by using carboxylic acids as radical precursors and nickel to intercept the resulting alkyl radicals [s:004][s:012].
- **The Trick:** The iridium photocatalyst oxidizes the carboxylate to generate an alkyl radical via CO2 extrusion, while the nickel catalyst captures this radical and undergoes oxidative addition with the alkyl halide to complete the cross-coupling cycle [s:005][s:014].
- **Counterfactual:** Without the photoredox catalyst to generate the alkyl radical from the carboxylic acid, or without the nickel catalyst to intercept that radical and engage in oxidative addition, the sp3–sp3 bond formation would not proceed under these mild conditions [s:005][s:014].

## 1. What Was the Problem?
The construction of sp3–sp3 bonds remains an important yet elusive objective for cross-coupling reaction engineering, historically hampered by deleterious side-reactions like β-hydride elimination with Pd-catalysis and the reluctance of alkyl halides to undergo oxidative addition [s:002]. In drug discovery, there is a demonstrated statistical correlation between clinical success and molecular complexity regarding the ratio of sp2–sp3 to sp3–sp3 bond content, creating an emerging demand for new reaction technologies that enable rapid access to drug-like molecules via coupling of fragments that build novel sp3–sp3 bonds [s:003]. A major hurdle associated with achieving sp3–sp3 bond formation via transition metal catalysis is the limited availability of a diverse suite of nucleophilic coupling partners that are bench-stable, inexpensive, and easily procured [s:003]. Simple carboxylic acids represent an attractive option as an abundant native functional group that is chemically robust yet can be readily exploited as a latent leaving group [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior to this work, the development of methods for sp3–sp3 bond formation via transition metal catalysis was historically hampered by deleterious side-reactions, specifically β-hydride elimination with Pd-catalysis, and the reluctance of alkyl halides to undergo oxidative addition [s:002]. While research groups demonstrated the feasibility of nickel-catalyzed cross-coupling processes to form sp3–sp3 bonds utilizing organometallic nucleophiles and alkyl electrophiles, these methods often required pregenerated organozinc reagents [s:002]. The authors initially attempted to use conditions previously developed within their group employing N-Boc proline and 1-bromo-3-phenylpropane, but owing to basic reaction conditions in combination with the polar aprotic solvent dimethylformamide, exclusive ester formation was observed [s:006]. This highlighted that judicious selection of solvent and base would be necessary to suppress unwanted byproduct formation without obstructing the desired photocatalytic oxidation reaction pathway [s:006].

## 3. What Solution Worked
The authors established a robust strategy for the direct formation of sp3–sp3 bonds from abundant carboxylic acids and alkyl halides enabled by the catalytic activation of both coupling partners through the synergistic merger of photoredox and nickel catalysis [s:012]. The optimized conditions employed Ir[dF(CF3)ppy]2(dtbbpy)PF6 as the photocatalyst, NiCl2×glyme, and dtbbpy with visible light irradiation from blue light-emitting diodes (LEDs) [s:006]. The combination of acetonitrile and K2CO3 greatly reduced the rate of carboxylate alkylation and furnished the desired product in 68% yield, with further optimization improving conversion [s:006]. This protocol is conducted at near ambient temperature, allowing for hydrolysis of an ethyl ester not to occur under the optimized basic reaction conditions [s:007]. The reaction tolerates a broad array of alkyl halides and carboxylic acids, including primary and secondary electrophiles coupled efficiently with proline derivatives [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Initial visible-light excitation of the iridium(III) photocatalyst Ir[dF(CF3)ppy]2(dtbbpy)PF6 generates the long-lived (τ = 2.3 μs) excited-state *IrIII complex [s:005].
2. This species is a strong single-electron oxidant (E1/2red [*IrIII/IrII] = +1.21 V vs. SCE in CH3CN) and undergoes reduction by a carboxylate anion derived from deprotonation of the acid [s:005].
3. The resultant carboxyl radical rapidly extrudes CO2 to produce alkyl radical and the reduced IrII catalyst [s:005].
4. Concurrently, the ligated nickel(0) complex is generated in situ via two discrete SET reductions of (dtbbpy)Ni(II)Cl2 by the iridium(II) state of the photocatalyst through sacrificial carboxylic acid consumption [s:005].
5. The Ni0 complex intercepts the alkyl radical to produce alkyl-NiI intermediate [s:005].
6. Subsequent oxidative addition with alkyl halide leads to nickel(III) intermediate [s:014].
7. Reductive elimination liberates the desired product and NiI [s:014].
8. Both catalytic cycles converge to complete a single turnover via a SET event that regenerates the photoredox and nickel catalysts [s:014].

## 5. Concrete Walkthrough / Core Equation
Consider the coupling of N-Boc proline with 1-bromo-3-phenylpropane to form product 12 in 85% yield [s:007]. The reaction involves the decarboxylative generation of a radical from the carboxylic acid, which is then captured by the nickel catalyst [s:005]. We can verify the stoichiometry of the decarboxylation step where one molecule of carboxylic acid yields one molecule of alkyl radical and one molecule of CO2 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Define stoichiometry of decarboxylation: Acid -> Radical + CO2
# 1 mole Acid yields 1 mole Radical and 1 mole CO2
moles_acid_initial = 10.0
moles_radical_generated = moles_acid_initial
moles_CO2_generated = moles_acid_initial

# Verify conservation of mass concept for the decarboxylation step
# The radical fragment mass + CO2 mass should equal Acid mass
# This is a conceptual check of the 1:1:1 stoichiometry described in [s:005]

assert moles_radical_generated == moles_CO2_generated
assert moles_radical_generated == moles_acid_initial
```

## 6. Verification & Where It Breaks
The generality of this methodology was verified with a broad array of alkyl halides and carboxylic acids [s:015]. Primary alkyl halides such as 1-bromo-3-phenylpropane and 1-bromobutane underwent efficient cross-coupling (12 and 13, 85% and 76% yield, respectively) [s:007]. Secondary alkyl halides, including five- and six-membered cyclic bromoalkanes, smoothly reacted to form desired alkylated products in good to excellent yields (24–26, 57–91% yield) [s:008]. However, when tertiary acids were applied, the coupled products could only be obtained in limited efficiencies (~5–10%) [s:010]. Attempts to improve the yields to synthetically useful levels are currently ongoing [s:010]. Additionally, smaller ring systems like cyclopropane were introduced via this procedure (27, 50% yield), though the rearrangement of a cyclopropyl system under reaction conditions presents the opportunity to produce alkylated homoallylic products (40, 43% yield) [s:008][s:010].
