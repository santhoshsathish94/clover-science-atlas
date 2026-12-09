---
schema_version: '2.1'
id: PMC-4406487
kind: solved_problem
title: Single-electron transmetalation in organoboron cross-coupling by photoredox/nickel dual catalysis
year: 2014
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: da188e67460759523209a556cd9a34304665c7f27b02809f7b766b50762a77b6
one_sentence_insight: Replacing slow two-electron transmetalation with a single-electron transfer pathway—photoredox
  oxidation of trifluoroborates to radicals captured by nickel—enables selective Csp³ cross-coupling under
  mild conditions.
the_trick: An iridium photoredox catalyst with a sufficiently high excited-state reduction potential (+1.21
  V) oxidizes alkyltrifluoroborates (E_ox = −1.10 V) via single-electron transfer, generating a carbon
  radical that bypasses the heterolytic C–B bond cleavage required in conventional transmetalation. This
  radical is then captured by a Ni(II) species formed from oxidative addition, yielding a Ni(III) intermediate
  that undergoes reductive elimination to form the C–C bond. Because homolytic radical stability favors
  Csp³ centers, the reactivity hierarchy is inverted relative to the two-electron pathway.
counterfactual: Without the photoredox catalyst, no excited-state oxidant is generated and no radical
  forms; without nickel, there is no radical capture or C–C bond formation; without light, the catalytic
  cycle never initiates—each component is individually essential and their removal yields zero product.
enabling_conditions:
- Iridium photocatalyst with excited-state reduction potential (+1.21 V) exceeding trifluoroborate oxidation
  potential (−1.10 V)
- Nickel catalyst with bipyridine ligand capable of oxidative addition and radical capture
- Visible-light irradiation to generate the excited-state oxidant
- Potassium organotrifluoroborates as air-stable radical precursors with accessible single-electron oxidation
- Ambient temperature and mild (or absent) base conditions compatible with sensitive functional groups
problem_structure:
  objects: Organoboron reagents (alkyltrifluoroborates), aryl or heteroaryl halides, a nickel catalyst
    (Ni(0)/Ni(II)/Ni(III)/Ni(I) manifold), and an iridium photoredox catalyst with defined redox potentials.
  unknown: A viable catalytic cycle and reaction manifold that couples Csp³-hybridized carbon centers
    to Csp² electrophiles under mild conditions with broad functional group tolerance.
  constraints: Heterolytic C–B bond strength for Csp³ boron reagents is intrinsically high, making two-electron
    transmetalation thermodynamically disfavored; harsh conditions (excess base, high temperature) destroy
    base-sensitive and protic functional groups; radical precursors must have oxidation potentials below
    the photocatalyst's excited-state reduction potential.
  objective: Maximize yield and selectivity of Csp³–Csp² cross-coupled products while minimizing reliance
    on harsh conditions, and demonstrate complementary reactivity relative to the two-electron pathway.
  regime: Mild-condition organic synthesis at ambient temperature with visible-light irradiation; applicable
    to complex molecule synthesis where base-sensitive or protic functional groups are present.
  invariants: The nickel catalyst cycles through oxidation states (0 → II → III → I → 0) and the photocatalyst
    cycles between oxidized and reduced states; both cycles must close for turnover; total electron count
    is conserved across the dual catalytic system.
failed_attempts:
- approach: Conventional two-electron transmetalation of organoboron reagents in Pd-catalyzed Suzuki–Miyaura
    coupling
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Transmetalation requires heterolytic cleavage of the C–B bond, and Csp³ boron reagents
    have intrinsically high heterolytic bond strengths, making this step inherently slow and the reaction
    regime fundamentally unsuitable for Csp³ centers.
  span: s:005
- approach: Excess base and elevated temperature to force transmetalation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Most strategies to accelerate transmetalation rely on excess base and high temperature,
    which limit functional group tolerance and promote deleterious side reactions incompatible with complex
    molecule synthesis.
  span: s:004
- approach: Stoichiometric Ag and Cu salt additives to promote transmetalation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Silver and copper salts can improve transmetalation efficiency in some systems, but the
    mechanism of acceleration remains unclear, restricting their widespread and rational use.
  span: s:004
- approach: Prior cross-coupling of benzylboron compounds with aryl halides under forcing conditions
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Previous cross-coupling of benzylboron compounds with aryl halides required excess (3
    equiv) aqueous base and temperatures no lower than 60 °C, conditions incompatible with base-sensitive
    substrates.
  span: s:012
- approach: Coupling of secondary (α-alkoxy)alkyltrifluoroborates under prior conditions
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior conditions for secondary alkyltrifluoroborates demanded 5 equiv CsOH at 105 °C
    for 24 hours, which are incompatible with amino acid derivatives, phenols, and other protic or electrophilic
    functional groups.
  span: s:014
operator_interface:
  requires:
  - A substrate whose bond-cleavage barrier is high under heterolytic (two-electron) pathway but low under
    homolytic (one-electron) pathway
  - A redox-active mediator whose excited-state reduction potential exceeds the substrate oxidation potential
    (ΔE > 0)
  - A capture catalyst that can accept a free radical intermediate and form a higher-valent species amenable
    to reductive elimination
  - An external energy source (e.g., photon flux) to generate the oxidizing excited state
  produces:
  - Selective bond formation between two coupling partners whose reactivity hierarchy is inverted relative
    to the two-electron pathway
  - Stereoconvergent product from racemic or diastereomeric starting material via planar radical intermediate
  - Catalytic turnover of both the redox mediator and the capture catalyst through complementary potential-matched
    electron shuttling
  conflicts_with:
  - Substrates whose oxidation potential exceeds the mediator's excited-state reduction potential (SET
    step becomes endergonic)
  - Conditions where the capture catalyst cannot stabilize the higher-valent radical adduct or where reductive
    elimination is kinetically blocked
  - Substrates with functional groups sensitive to radical intermediates or to the external energy source
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: single_electron_pathway_inversion
  abstract_form: 'Replace a kinetically blocked two-electron heterolytic bond-cleavage pathway with a
    thermodynamically gated single-electron transfer pathway, inverting the reactivity hierarchy so that
    substrates disfavored by the original mechanism become preferred.

    '
  before_state: 'A catalytic cycle in which a key bond-forming step requires heterolytic cleavage of a
    bond whose strength scales inversely with the desired reactivity, causing the most useful substrates
    to react slowest.

    '
  obstacle: 'The two-electron heterolytic mechanism imposes a reactivity ordering (stronger bond → slower
    step) that is exactly opposite to the desired ordering (weaker bond → faster step), making the most
    valuable substrates intrinsically incompatible with the cycle.

    '
  transformation: 'Introduce an external-energy-driven single-electron oxidation step whose feasibility
    is governed by a redox-potential threshold (ΔE = E_red − E_ox > 0), converting the bond-cleavage selectivity
    from heterolytic-bond-strength-controlled to homolytic-bond-strength-controlled, then capture the
    resulting radical intermediate with a secondary catalyst for bond formation.

    '
  invariant_exploited: 'The thermodynamic inequality ΔE = E_red(mediator*) − E_ox(substrate) > 0 acts
    as a binary gate: only substrates below the potential threshold undergo activation, providing chemoselectivity
    orthogonal to the original heterolytic pathway. The homolytic bond-dissociation energy ordering is
    opposite to the heterolytic ordering, enabling reactivity inversion.

    '
  cost_paid: 'Requires an external energy source (photon flux) to sustain the oxidizing excited state;
    requires a secondary catalytic cycle for radical capture and catalyst regeneration; substrate scope
    is bounded by the mediator''s redox window (substrates with E_ox above the threshold cannot be activated);
    radical intermediates may undergo uncontrolled side reactions if capture kinetics are slow relative
    to decomposition.

    '
  preconditions:
  - Substrate must have an accessible oxidation potential below the mediator's excited-state reduction
    potential
  - A capture catalyst must exist that efficiently traps the free radical and undergoes productive reductive
    elimination
  - The external energy source must be compatible with all functional groups present (no photolabile groups
    if photons are used)
  - Both catalytic cycles must be potential-matched so that electron shuttling is thermodynamically favorable
    in both directions
  failure_modes:
  - Substrate oxidation potential exceeds the mediator's excited-state reduction potential, rendering
    the SET step endergonic and the reaction inert
  - Radical intermediate undergoes unproductive side reactions (dimerization, H-atom abstraction) faster
    than capture by the secondary catalyst
  - Steric or electronic mismatch at the capture catalyst prevents formation of the higher-valent intermediate
    or blocks reductive elimination
  - External energy source is incompatible with substrate functional groups (e.g., photolabile protecting
    groups under visible light)
sources:
- id: PMC-4406487
  title: Single-electron transmetalation in organoboron cross-coupling by photoredox/nickel dual catalysis
  url: https://doi.org/10.1126/science.1253647
solves:
- P-single-electron-transmetalation-in-organoboron-cross-cou
uses:
- single-electron-transfer-redox-cascade
- dual-catalytic-cycle-regeneration
- thermodynamic-potential-matching
breaks_obstacle:
- slow-heterolytic-bond-cleavage
- reactivity-inversion-of-nucleophile-types
depends_on:
- id: W1978890358
  span: s:003
  reason: Span s:003 explicitly frames the Suzuki–Miyaura Pd-catalyzed cross-coupling cycle (oxidative
    addition → transmetalation → reductive elimination) as the prior catalytic framework whose sluggish
    two-electron transmetalation step for Csp³ nucleophiles is the bottleneck this paper overcomes.
combines_with:
- W1978890358
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 66.22
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Replacing the slow two-electron transmetalation of organoboron reagents with a single-electron transfer (SET) pathway—enabled by visible-light photoredox oxidation of trifluoroborates to alkyl radicals captured by a nickel center—reverses the reactivity hierarchy so that Csp³ nucleophiles couple selectively even in the presence of Csp² organometallics [s:005][s:015].
- **The Trick:** An iridium photoredox catalyst with a sufficiently high reduction potential (E_red = +1.21 V) oxidizes the trifluoroborate (E_ox = −1.10 V) to a carbon radical, which is then captured by a Ni(II) species generated from oxidative addition, bypassing the heterolytic C–B bond cleavage that cripples conventional transmetalation [s:007].
- **Counterfactual:** Without the photoredox catalyst, no detectable product forms; without nickel, no radical capture or C–C bond formation occurs; without light, the excited-state oxidant is never generated—each component is essential [s:008].

## 1. What Was the Problem?
Cross-coupling reactions involving Csp³-hybridized nucleophiles remain an unsolved challenge in organic chemistry [s:002]. The Suzuki–Miyaura reaction and related Pd-catalyzed processes work well for Csp²–Csp² bond construction, but extending them to Csp³ centers is difficult because transmetalation of organoboron reagents is sluggish [s:003]. The root cause is mechanistic: in the conventional two-electron transmetalation pathway, reactivity is inversely proportional to heterolytic C–B bond strength, which means Csp³ boron reagents—having stronger heterolytic C–B bonds—are intrinsically predisposed to failure [s:005]. Practitioners have long been forced to abandon readily available, air-stable boronic acids and instead use alkylboranes, alkylzincs, or Grignard reagents, all of which lack functional group tolerance and are unstable to air [s:004]. This severely limits the scope of alkyl cross-coupling in complex molecule synthesis, especially when base-sensitive or protic functional groups are present [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck is the two-electron transmetalation mechanism itself. In the standard catalytic cycle, transmetalation requires heterolytic cleavage of the C–B bond, and Csp³ boron reagents have high heterolytic bond strengths, making this step inherently slow [s:005]. Strategies to accelerate this step have been largely rudimentary: most rely on excess base and high temperature, which limit functional group tolerance and promote deleterious side reactions [s:004]. Stoichiometric Ag and Cu salts can improve transmetalation efficiency in some systems, but the mechanism of acceleration is unclear, restricting their widespread use [s:004]. For example, previous cross-coupling of benzylboron compounds with aryl halides required excess (3 equiv) aqueous base and temperatures no lower than 60 °C [s:012]. For secondary (α-alkoxy)alkyltrifluoroborates, prior conditions demanded 5 equiv CsOH at 105 °C for 24 hours [s:014]. These harsh conditions are incompatible with base-sensitive substrates such as amino acid derivatives, phenols, and other protic or electrophilic functional groups [s:010].

## 3. What Solution Worked
The authors developed a mechanistically distinct single-electron transmetalation strategy using dual photoredox/nickel catalysis [s:002]. An iridium photocatalyst, Ir[dFCF₃ppy]₂(bpy)PF₆, under visible-light irradiation generates an excited-state complex with a reduction potential of +1.21 V, sufficient to oxidize activated alkyltrifluoroborates (E_ox = −1.10 V) via single-electron transfer, producing a carbon radical [s:007]. This radical is captured by a Ni(II) species formed from oxidative addition of an aryl halide to a Ni(0) catalyst, yielding a high-valent Ni(III) intermediate that undergoes reductive elimination to form the C–C product and regenerate Ni(I), which is reduced back to Ni(0) by the reduced photocatalyst [s:007]. The reaction operates under exceptionally mild conditions—visible light, ambient temperature, no strong base [s:002]—and uses air-stable, inexpensive bipyridine ligands with low nickel catalyst loading [s:012]. Potassium organotrifluoroborates serve as the radical precursors, leveraging their known ability to undergo single-electron oxidation [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Oxidative addition:** A monomeric Ni(0) catalyst reacts with an aryl halide to generate a Ni(II) aryl-halide species [s:007].
2. **Photocatalyst excitation:** Visible-light irradiation of Ir[dFCF₃ppy]₂(bpy)PF₆ produces the excited-state complex 5, which has a reduction potential of +1.21 V [s:007].
3. **Single-electron oxidation of trifluoroborate:** The excited photocatalyst oxidizes the alkyltrifluoroborate (E_ox = −1.10 V) via SET, generating an alkyl radical 7 upon fragmentation [s:007].
4. **Radical capture at Ni(II):** The alkyl radical is captured by the Ni(II) intermediate, yielding a high-valent Ni(III) species 9 [s:007].
5. **Reductive elimination:** Ni(III) undergoes reductive elimination to release the cross-coupled product 10 and a Ni(I) complex 11 [s:007].
6. **Catalyst regeneration:** The reduced photocatalyst (E_ox = +1.37 V) reduces Ni(I) back to Ni(0), closing both catalytic cycles [s:007].
7. **Complementary reactivity:** Because homolytic C–B bond strengths favor Csp³ radicals, the SET pathway shows reactivity trends opposite to the two-electron pathway—demonstrated by selective coupling of benzyltrifluoroborate over phenyltrifluoroborate (91% yield of diarylmethane, no biaryl) [s:015].
8. **Stereoconvergence:** For secondary trifluoroborates, the prochiral alkyl radical adds to a chiral-ligand-bound Ni center, enabling stereoconvergent coupling (racemic substrate 44 → product 45 in 52% yield, 75:25 er) [s:017].

## 5. Concrete Walkthrough / Core Equation
The key quantitative identity in this paper is the thermodynamic driving force for the single-electron oxidation step: the photocatalyst's excited-state reduction potential must exceed the trifluoroborate's oxidation potential. Specifically, E_red(excited Ir photocatalyst) = +1.21 V and E_ox(trifluoroborate) = −1.10 V, so the driving force ΔE = E_red − E_ox is positive, confirming the SET step is thermodynamically favorable [s:007]. Similarly, the Ni(I) reduction step requires E_red(Ni(I)) > −1.10 V, satisfied by the reduced photocatalyst at E_ox = +1.37 V [s:007]. Below is a verification of these potential-difference identities:

```python
# [d:toy_check]
# Verify SET driving-force identities from the paper
E_red_excited_Ir = 1.21   # V, reduction potential of excited photocatalyst [s:007]
E_ox_trifluoroborate = -1.10  # V, oxidation potential of trifluoroborate [s:007]
E_ox_reduced_Ir = 1.37    # V, oxidation potential of reduced photocatalyst [s:007]

# Driving force for trifluoroborate oxidation by excited photocatalyst
delta_E_ox = E_red_excited_Ir - E_ox_trifluoroborate
assert delta_E_ox > 0, "SET oxidation of trifluoroborate must be thermodynamically favorable"

# Driving force for Ni(I) reduction by reduced photocatalyst
# Ni(I) reduction potential must be > -1.10 V (paper states E_red > -1.10 V)
E_red_Ni_I_lower_bound = -1.10  # V
delta_E_NiRed = E_ox_reduced_Ir - E_red_Ni_I_lower_bound
assert delta_E_NiRed > 0, "Ni(I) reduction must be thermodynamically favorable"

# Confirm both SET steps are exergonic (positive driving force)
assert delta_E_ox > 0 and delta_E_NiRed > 0, "Both SET steps must be favorable"
```

## 6. Verification & Where It Breaks
Control reactions performed in the absence of photocatalyst, Ni catalyst, or light resulted in no detectable product formation, confirming the essential role of each component [s:008]. The competition experiment between benzyltrifluoroborate and phenyltrifluoroborate yielded diarylmethane in 91% isolated yield with no observable biaryl formation, directly demonstrating the complementary reactivity of the SET pathway versus two-electron transmetalation [s:015]. Competing homocoupling of the trifluoroborate to afford bibenzyl derivatives was undetectable by crude HPLC, allowing use of only 1.2 equiv of the trifluoroborate partner [s:013]. However, five-membered heterocyclic bromides generally exhibited poor reactivity, and substrates with ortho substituents gave diminished yields [s:011][s:010]. The asymmetric stereoconvergent result achieved only 75:25 er under slightly modified, unoptimized conditions, indicating that further ligand optimization is needed for high enantioselectivity [s:017]. The method relies on trifluoroborates with sufficiently low oxidation potentials; unactivated or non-stabilized radical precursors may not be oxidizable by the +1.21 V excited-state photocatalyst [s:007].
