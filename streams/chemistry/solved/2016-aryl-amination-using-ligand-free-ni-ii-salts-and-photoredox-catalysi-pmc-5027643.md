---
schema_version: '2.1'
id: PMC-5027643
kind: solved_problem
title: Aryl amination using ligand-free Ni(II) salts and photoredox catalysis
year: 2016
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 3f7d4037cf691d35108512cda9788d20d4e2a88191c63917583c7a9af73ea522
raw_observation:
  what_was_getting_in_the_way: Nickel(II) amido complexes sit in a thermodynamic well — computations show
    C–N reductive elimination from Ni(II) alkyl amido species is disfavored, unlike the exothermic elimination
    from analogous Pd(II) species [s:005]. No amount of ligand tuning within the Ni(II) oxidation state
    can switch on the desired bond formation.
  what_changed: A photoredox catalyst performs a single-electron oxidation of the Ni(II) amido complex
    to a Ni(III) intermediate, which then undergoes facile reductive elimination without any supporting
    ligand [s:007]. Removing the ligand actually improved yield from 72 % to 96 %, confirming the photocatalyst
    replaces the ligand's function [s:008].
  what_moved: The ligand-free Ni-catalyzed amination proceeded in 96 % yield with optimal photocatalyst
    loading at ≤ 0.02 mol %, and 78 % of substrates in a Merck informer library gave successful cross-coupling
    hits [s:008][s:013].
one_sentence_insight: Visible-light-driven single-electron transfer oxidizes Ni(II) to Ni(III), switching
  on C–N reductive elimination that is otherwise thermodynamically blocked, eliminating the need for any
  supporting ligand.
the_trick: A long-lived triplet iridium photocatalyst (*Ir^III, τ = 2.3 µs) with an excited-state reduction
  potential of +1.21 V vs SCE oxidizes the Ni(II) amido complex to Ni(III) via single-electron transfer
  [s:007]. The Ni(III) intermediate then undergoes facile C–N reductive elimination, a step that is thermodynamically
  forbidden from the Ni(II) state. The photocatalyst also serves a second role at cycle onset, reducing
  the Ni(II) pre-catalyst salt to active Ni(0), making it a dual-duty redox shuttle across both entry
  and turnover.
counterfactual: Without light, even using pre-formed Ni(cod)₂ to bypass the pre-catalyst activation step,
  aniline formation dropped to 10 % yield, proving the photocatalyst's SET oxidation of Ni(II) amido to
  Ni(III) is the critical enabling step, not merely Ni(II)→Ni(0) reduction [s:012]. Without the photocatalyst
  entirely, zero product forms, confirming all three components — nickel salt, photocatalyst, and light
  — are essential [s:008].
enabling_conditions:
- A photocatalyst whose excited-state reduction potential (+1.21 V vs SCE) is sufficient to oxidize the
  Ni(II) amido complex to Ni(III)
- A long-lived triplet excited state (τ = 2.3 µs) allowing the SET step to compete kinetically with deactivation
- Amines possessing α-hydrogens to enable β-hydride elimination for pre-catalyst activation to Ni(0)
- A base (DABCO or MTBD) to mediate deprotonation of the coordinated amine to form the Ni(II)–aryl amido
  intermediate
- Visible-light irradiation to continuously regenerate the excited-state photocatalyst throughout the
  catalytic cycle
problem_structure:
  objects: A nickel center cycling through oxidation states +2, 0, +2, +2, +3, +1, 0; an iridium photocatalyst
    cycling between +3 and +2; an aryl halide substrate; an amine nucleophile; a base; and visible photons
    as the energy input.
  unknown: A viable mechanistic pathway that activates nickel for C–N reductive elimination under mild
    conditions without relying on structurally complex ligand frameworks or stoichiometric oxidants.
  constraints: C–N reductive elimination from Ni(II) amido complexes is thermodynamically disfavored (computationally
    confirmed), creating a hard barrier that cannot be overcome by ligand tuning within the Ni(II) oxidation
    state alone [s:005]. The system must operate catalytically with balanced electron flow across both
    the nickel and iridium cycles.
  objective: Achieve high-yield, broad-scope C–N cross-coupling between amines and aryl halides under
    mild, ligand-free conditions with a single catalyst system.
  regime: Mild solution-phase conditions (ambient temperature, visible light, acetonitrile solvent) operating
    on drug-like aryl halide substrates at catalytic loadings (≤ 0.02 mol % photocatalyst).
  invariants: 'Net oxidation-state change for nickel is zero per full catalytic cycle (+2 → 0 → +2 → +2
    → +3 → +1 → 0). Net oxidation-state change for iridium is zero per full cycle (+3 → +3 → +2 → +3).
    Electron count is balanced at every SET step: the +1 change at Ni is exactly offset by the −1 change
    at Ir.'
failed_attempts:
- approach: Ligated palladium catalysis with sterically encumbered, electronically tuned ligand frameworks
    (bulky phosphines, NHCs, bipyridyl variants)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: While this approach worked for palladium by destabilizing the Pd(II) amido complex to
    push reductive elimination over the barrier, it could not be transferred to nickel because Ni(II)
    amido complexes sit in a thermodynamic well where C–N reductive elimination is disfavored regardless
    of ligand design [s:003][s:005].
  span: s:003
- approach: Traditional nickel catalysis using air-sensitive Ni(0) complexes with harsh reductants
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Traditional nickel catalysis for aryl amination required harsh reductants and air-sensitive
    Ni(0) complexes, limiting practical utility and failing to provide a complementary mechanistic pathway
    to activate nickel for C–N reductive elimination under mild conditions [s:005].
  span: s:005
- approach: Exposure of Ni(II) amido complexes to external stoichiometric oxidants (Hillhouse and others)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: While exposure of Ni(II) amido complexes to external oxidants could trigger reductive
    elimination by oxidizing Ni(II) to Ni(III), no one had connected that insight to a clean, catalytic,
    light-driven electron-transfer cycle operating under mild conditions without stoichiometric oxidants
    or bespoke ligands [s:005][s:006].
  span: s:005
operator_interface:
  requires:
  - A substrate whose target bond-forming step is thermodynamically blocked at the resting oxidation state
    but accessible at a higher oxidation state reachable by single-electron oxidation
  - A redox relay whose excited-state potential exceeds the oxidation potential of the blocked intermediate
  - A closed catalytic cycle where both the relay and the substrate catalyst return to their initial states
    (balanced electron bookkeeping)
  - A pathway to generate the active low-valent catalyst from a stable high-valent precatalyst (e.g.,
    via β-hydride elimination or chemical reduction)
  produces:
  - A thermodynamically blocked bond-forming step activated by transient one-electron oxidation to a higher-valent
    intermediate
  - Ligand-free operation where the redox relay replaces the electronic/steric role of a supporting ligand
  - Broad functional-group tolerance enabled by removal of ligand-substrate competitive binding
  conflicts_with:
  - Substrates lacking a viable pathway to generate the active low-valent catalyst from the precatalyst
    (e.g., no β-hydride elimination route)
  - Substrates whose oxidation potential exceeds the relay's excited-state oxidizing power
  - Conditions where the relay's reduced form is not re-oxidizable by the post-reductive-elimination intermediate,
    breaking cycle closure
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'A dual-cycle catalytic relay in which a photoexcited redox shuttle performs a transient
    single-electron oxidation of a thermodynamically blocked intermediate to a higher-valent state, enabling
    a bond-forming reductive elimination that is inaccessible at the resting oxidation state, while both
    cycles close through a complementary electron-transfer step.

    '
  before_state: 'A catalytic intermediate sits in a thermodynamic well at its resting oxidation state;
    the desired bond-forming elimination is endergonic or has a prohibitive barrier at this valence, and
    no ligand modification within this oxidation state can switch on the reaction.

    '
  obstacle: 'The target bond-forming step (reductive elimination) is thermodynamically disfavored at the
    resting oxidation state of the catalyst center, creating a deep energy well that ligand tuning alone
    cannot escape because the barrier is intrinsic to the oxidation state, not to the coordination environment.

    '
  transformation: 'An external redox relay (photoexcited sensitizer) donates one electron away from the
    resting-state intermediate via single-electron transfer, promoting it to a higher-valent oxidation
    state where the bond-forming elimination becomes kinetically facile and exergonic; after elimination,
    a complementary electron transfer between the post-elimination low-valent species and the oxidized
    relay closes both catalytic cycles.

    '
  invariant_exploited: 'The oxidation-state-dependent thermodynamics of reductive elimination: raising
    the metal center''s valence by exactly one electron inverts the sign of the elimination free energy,
    converting a thermodynamic dead-end into a kinetically accessible pathway without altering the ligand
    sphere.

    '
  cost_paid: 'Requires a stoichiometric photon flux to sustain the relay''s excited-state population;
    the relay must operate at catalytic loading (≤0.02 mol%) and its excited-state lifetime must exceed
    the bimolecular encounter timescale with the substrate intermediate; a viable precatalyst activation
    pathway (e.g., β-hydride elimination) is required to enter the cycle.

    '
  preconditions:
  - The resting-state intermediate must be oxidizable by one electron to a state where reductive elimination
    is exergonic
  - The redox relay's excited-state reduction potential must exceed the intermediate's oxidation potential
  - The post-elimination reduced relay must be re-oxidizable by the post-elimination low-valent catalyst
    species to close both cycles
  - A pathway must exist to generate the active low-valent catalyst from the stable precatalyst salt
  failure_modes:
  - Substrates lacking a viable precatalyst activation route (e.g., no β-hydride elimination pathway)
    fail to enter the catalytic cycle
  - If the relay's excited-state potential is insufficient to oxidize the intermediate, no SET occurs
    and the thermodynamic block persists
  - Sterically or electronically deactivated substrates may not coordinate or may undergo competitive
    side reactions (e.g., protodehalogenation) at low relay loading
  - If the post-elimination electron transfer between relay and catalyst is kinetically slow, both cycles
    stall and the relay is consumed in a parasitic side reaction
sources:
- id: PMC-5027643
  title: Aryl amination using ligand-free Ni(II) salts and photoredox catalysis
  url: https://doi.org/10.1126/science.aag0209
solves:
- P-aryl-amination-using-ligand-free-ni-ii-salts-and-photore
uses:
- photoredox-single-electron-transfer
- catalytic-redox-relay-dual-cycle
breaks_obstacle:
- insufficient-reductive-elimination-rate
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6443d52c2035
  domain_engineer:
    role: eng-12
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 68.54
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Nickel(II) amido complexes do not undergo C–N reductive elimination at ambient temperature because computations show the elimination is thermodynamically disfavored for Ni(II) alkyl amido species, in contrast to the exothermic reductive elimination from analogous Pd(II) alkyl amido complexes [s:005].
- **What Changed:** The authors used a photoredox catalyst to perform a single-electron oxidation of the Ni(II) amido complex to a Ni(III) intermediate, which then undergoes facile reductive elimination without any supporting ligand [s:007].
- **What Moved:** The ligand-free Ni-catalyzed amination proceeded in 96 % yield with the optimal photocatalyst loading at ≤ 0.02 mol %, and 78 % of substrates in a Merck informer library gave successful cross-coupling hits [s:008][s:013].
- **One-Sentence Insight:** Visible-light-driven single-electron transfer can replace the role of a carefully designed ligand by oxidizing Ni(II) to Ni(III), switching on C–N reductive elimination that is otherwise thermodynamically blocked [s:002][s:014].
- **The Trick:** Use a long-lived triplet iridium photocatalyst (*Ir^III, τ = 2.3 µs) whose excited-state reduction potential (+1.21 V vs SCE) is sufficient to oxidize the Ni(II) amido complex to Ni(III), enabling reductive elimination without exogenous ligands [s:007].
- **Counterfactual:** Without light, even using the pre-formed Ni(cod)₂ catalyst, aniline formation dropped to 10 % yield, proving the photocatalyst's role extends beyond mere Ni(II)→Ni(0) reduction to the critical SET oxidation step [s:012].

## 1. What Was the Problem?

Forming C–N bonds between amines and aryl halides to produce anilines is a foundational transformation found in medicinal agents, natural product isolates, and fine chemicals [s:003]. Over two decades, ligated palladium catalysis had been elevated to an essential transformation through carefully designed ligand frameworks employing sterically encumbered architectures, hemilabile coordinating groups, and electronically tuned substituents [s:003]. These ligands work by destabilizing the palladium(II) amido complex, which induces reductive elimination to form the C–N bond [s:003]. However, nickel — which has a known proclivity to participate in one-electron processes — resisted this ligand-based approach because nickel(II) amido complexes simply do not undergo reductive elimination under ambient conditions [s:005]. Computational studies confirmed that C–N reductive elimination from Ni(II) alkyl amido complexes is thermodynamically disfavored, in sharp contrast to the exothermic reductive elimination from analogous Pd(II) species [s:005]. Additionally, traditional nickel catalysis for aryl amination often required harsh reductants and air-sensitive Ni(0) complexes, limiting practical utility [s:005]. The challenge was to find a complementary mechanistic pathway that could activate nickel for C–N reductive elimination without relying on structurally complex ligand systems [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was thermodynamic, not kinetic. Palladium(II) amido complexes undergo exothermic C–N reductive elimination because the Pd center is sufficiently destabilized by carefully designed ligands — sterically encumbered architectures, hemilabile coordinating groups, and electronically tuned substituents — to push the reaction over the barrier [s:003]. Nickel(II) amido complexes, by contrast, sit in a thermodynamic well: computations reveal that C–N reductive elimination from Ni(II) alkyl amido species is disfavored, meaning no amount of ligand tuning within the Ni(II) oxidation state can easily switch on the desired bond formation [s:005]. Hillhouse and others had shown that exposure of Ni(II) amido complexes to external oxidants could trigger reductive elimination, presumably by oxidizing Ni(II) to Ni(III) [s:005]. But prior to this work, no one had connected that insight to a clean, catalytic, light-driven electron-transfer cycle that could operate under mild conditions without stoichiometric oxidants or bespoke ligands [s:004][s:006]. The key realization was that photoredox catalysis could serve double duty: reducing Ni(II) salt to active Ni(0) at cycle onset and then oxidizing the Ni(II) amido intermediate to Ni(III) at the critical reductive-elimination step [s:006].

## 3. What Solution Worked

The authors developed a metallaphotoredox catalytic system using a heteroleptic iridium(III) photocatalyst — specifically Ir[dF(CF₃)ppy]₂(dtbbpy)PF₆ — combined with ligand-free nickel(II) salts (NiBr₂·glyme) under visible-light irradiation [s:007][s:008]. The critical finding was that removing the supporting ligand (di-tert-butyl-2,2′-bipyridine) actually enhanced reactivity: the reaction yield jumped from 72 % with ligand to 96 % without it, confirming that the photocatalyst's SET oxidation of Ni(II) to Ni(III) replaces the ligand's role in promoting reductive elimination [s:008]. The system tolerated a wide range of functional groups on both amine and aryl bromide partners, including protected amines, alcohols, sulfonamides, nitriles, esters, and heterocycles [s:009][s:011]. Chemoselective N-arylation was achieved in the presence of free alcohols with no C–O coupling observed [s:009]. The photocatalyst was required at remarkably low loadings (≤ 0.02 mol %), and high-throughput screening on a Merck informer library of 18 drug-like aryl halides showed 78 % success rate, representing one of the most broadly applicable aryl amination platforms evaluated at Merck [s:009][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Photocatalyst excitation:** Irradiation of Ir[dF(CF₃)ppy]₂(dtbbpy)PF₆ with visible light generates the long-lived triplet excited state *Ir^III with a lifetime of τ = 2.3 µs and a reduction potential E₁/₂ = +1.21 V vs SCE in acetonitrile [s:007].
2. **Oxidative addition:** Ni(0) complex (generated in situ from Ni(II) salt reduction) inserts into the aryl bromide to form a Ni(II)–aryl bromide complex [s:007].
3. **Ligand exchange and deprotonation:** The Ni(II) aryl bromide undergoes ligand exchange with the amine nucleophile followed by deprotonation (mediated by DABCO or MTBD base) to arrive at the Ni(II)–aryl amido complex [s:007].
4. **Single-electron transfer (the key step):** The photoexcited *Ir^III oxidizes the Ni(II) amido complex via SET, generating a Ni(III) intermediate and the reduced Ir^II photocatalyst [s:007].
5. **Reductive elimination:** The Ni(III) complex undergoes facile C–N reductive elimination to yield the aniline product and a Ni(I) bromide species [s:007].
6. **Catalyst turnover:** Both the photoredox and nickel cycles close through a SET event between Ni(I) and Ir^II, regenerating Ni(0) and the ground-state Ir^III photocatalyst [s:007].
7. **Pre-catalyst activation:** A substoichiometric amount of amine possessing α-hydrogens (e.g., pyrrolidine) can initiate the cycle via β-hydride elimination to access active Ni(0), explaining why amines lacking α-hydrogens fail to react [s:010].

## 5. Concrete Walkthrough / Core Equation

The core mechanistic identity is the two-step electron-transfer cycle: the photocatalyst must both reduce Ni(II)→Ni(0) (cycle entry) and oxidize Ni(II) amido→Ni(III) (reductive elimination trigger). We can verify the redox bookkeeping with a simple fixed-array check. [d:toy_check]

Consider the oxidation-state arithmetic across the catalytic cycle: Ni starts at +2 (salt), is reduced to 0 (oxidative addition), then the amido complex is at +2 again before SET oxidizes it to +3, reductive elimination drops it to +1, and a final SET returns it to 0. The net change per cycle is zero for nickel. For iridium, the photocatalyst is oxidized from +3 to +2 by the SET to nickel, then reduced back from +2 to +3 by Ni(I). The net change per cycle is also zero. This is a closed catalytic cycle with balanced electron flow. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Oxidation states tracked through one full catalytic cycle for Ni
# Ni(II) salt -> Ni(0) -> Ni(II) aryl -> Ni(II) amido -> Ni(III) -> Ni(I) -> Ni(0)
ni_states = [2, 0, 2, 2, 3, 1, 0]

# The cycle closes when Ni(0) is regenerated (same as post-oxidative-addition state)
# NOT when it returns to the Ni(II) salt (that's the pre-catalyst entry point)
assert ni_states[1] == ni_states[-1], "Ni catalytic cycle not closed: Ni(0) not regenerated"

# Iridium cycle: Ir(III) -> *Ir(III) -> Ir(II) -> Ir(III)
ir_states = [3, 3, 2, 3]
assert ir_states[-1] - ir_states[0] == 0, "Ir cycle not closed"

# Verify the critical SET step: Ni(II)->Ni(III) is +1, Ir(III)->Ir(II) is -1
set_ni_change = ni_states[4] - ni_states[3]   # 3 - 2 = +1
set_ir_change = ir_states[2] - ir_states[1]   # 2 - 3 = -1
assert set_ni_change == 1, "SET should oxidize Ni by +1"
assert set_ir_change == -1, "SET should reduce Ir by -1"
assert set_ni_change + set_ir_change == 0, "Electrons not balanced in SET"

# Verify reductive elimination drops Ni by 2 (Ni(III) -> Ni(I))
re_elim_change = ni_states[5] - ni_states[4]  # 1 - 3 = -2
assert re_elim_change == -2, "Reductive elimination should reduce Ni by 2"
```

## 6. Verification & Where It Breaks

The authors validated the mechanism through several critical control experiments. First, removing the photocatalyst or nickel or light entirely gave zero product, confirming all three components are essential [s:008]. Second, using pre-formed Ni(cod)₂ (bypassing the Ni(II)→Ni(0) reduction step) still gave only 10 % yield without light versus 91 % with standard conditions, proving the photocatalyst's role is not limited to pre-catalyst activation but is essential for the SET-driven reductive elimination step [s:012]. Third, removing the supporting ligand (dtbbpy) improved yield from 72 % to 96 %, directly confirming that the photocatalyst replaces the ligand's function [s:008].

The system has clear limitations. Amines lacking α-hydrogens fail to react, consistent with the requirement for β-hydride elimination to generate active Ni(0) from the Ni(II) salt [s:010]. Hindered amines such as tert-butylamine do not productively couple [s:010]. Less nucleophilic amines (trifluoroethylamine, allylamine, furfurylamine) require extended reaction times exceeding 24 hours [s:010]. Certain aryl bromides — select heterocycles and 2,6-disubstituted arenes — failed to couple under these conditions [s:011]. For electron-rich arenes, lowering the photocatalyst loading to 0.002 mol % was necessary to suppress competitive protodehalogenation [s:011]. The expense of MTBD as an alternative base often limits practicality for amine hydrochloride salts, though DABCO works in most cases [s:009].
