---
schema_version: '2.1'
id: PMC-3086499
kind: solved_problem
title: Intermolecular Atom Transfer Radical Addition to Olefins Mediated by Oxidative Quenching of Photoredox
  Catalysts
year: 2011
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5afd38e93e839ef4a9e3e2a8d90e16b4a67018171a3dd117a0985e53c756a3ef
raw_observation:
  what_was_getting_in_the_way: Prior photoredox radical chemistry relied on a reductive quenching cycle
    whose highly reactive intermediates trigger competitive side reactions, making intermolecular radical
    additions to olefins impractical [s:003]. Traditional ATRA initiators (peroxides, organotin reagents,
    triethylboron) are toxic and hazardous, and metal-based alternatives demand harsh conditions or lack
    functional group tolerance [s:002].
  what_changed: The authors switched to an oxidative quenching pathway in which the substrate itself (the
    haloalkane or α-halocarbonyl) acts as the excited-state quencher of Ir[(dF(CF₃)ppy)₂(dtbbpy)]PF₆,
    suppressing the side reactions that plagued reductive-quenching routes [s:004].
  what_moved: Yields jumped from 17% (no additive, tosylated allylamine) to 99% for Boc-protected allylamine
    and 5-hexen-1-ol under optimized conditions with LiBr and DMF/H₂O (1:4), all at 1.0 mol% catalyst
    loading under visible-light irradiation [s:005][s:016].
one_sentence_insight: Letting the substrate quench the excited photocatalyst via oxidative quenching eliminates
  the reactive intermediates that cause side reactions in reductive-quenching ATRA, enabling clean intermolecular
  radical addition to olefins [s:004].
the_trick: Use the haloalkane substrate as the excited-state quencher of a strongly oxidizing Ir(III)
  photocatalyst so that the radical and the Ir(IV) are generated in a controlled, pre-associated pair
  that delivers atom-transfer selectivity [s:013]. The substrate donates an electron to Ir(III)*, generating
  an electrophilic carbon radical and Ir(IV) bearing the halide as a counterion; after radical addition
  to the olefin, Ir(IV) oxidizes the resulting alkyl radical to a carbocation that is pre-associated with
  the halide, which then rebounds to give the atom-transfer product cleanly [s:013].
counterfactual: Without the oxidative quenching switch—i.e., sticking with reductive quenching—the reactive
  intermediates would continue to trigger competitive side reactions, and intermolecular ATRA to olefins
  would remain inaccessible under mild, broad-scope conditions [s:003].
enabling_conditions:
- LiBr additive (2.0 equiv) required for complete conversion within 24 h [s:006][s:016]
- DMF/H₂O (1:4) solvent mixture; pure DMF drops yield to 46% [s:016]
- Ir[(dF(CF₃)ppy)₂(dtbbpy)]PF₆ at 1.0 mol% loading under visible-light irradiation [s:005]
- Continuous photon input required; no radical chain propagation occurs in the dark [s:012]
problem_structure:
  objects: A haloalkane or α-halocarbonyl substrate (radical precursor), an olefin (radical acceptor),
    an Ir(III) photocatalyst with tunable redox potential, and a halide counterion (Br⁻ from LiBr).
  unknown: The reaction pathway and conditions that simultaneously deliver clean C–C bond formation and
    C–X bond formation (atom-transfer product) in a single intermolecular operation under mild, catalytic
    conditions.
  constraints: Every atom from both reactants must end up in the product (atom economy); no toxic stoichiometric
    reagents; broad functional group tolerance (free alcohols, silyl ethers, esters, enones, carbamates,
    aromatic rings); catalytic photocatalyst loading; mild visible-light irradiation at ambient temperature.
  objective: Maximize yield and selectivity of the intermolecular ATRA adduct while maintaining broad
    substrate scope and catalytic turnover.
  regime: Catalytic (1.0 mol% down to 0.01 mol%), ambient temperature, visible-light irradiation, mixed
    aqueous-organic solvent; preparative scale demonstrated at 15 mmol [s:009].
  invariants: Atom economy is exact—MW(substrate) + MW(olefin) = MW(adduct) with no byproduct lost [s:002].
    The photocatalyst is regenerated each cycle (Ir(IV) → Ir(III) turnover). The reaction is strictly
    photon-driven with no chain propagation [s:012].
failed_attempts:
- approach: Reductive quenching photoredox cycle (MacMillan, Yoon, and authors' own group)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The strongly reducing radical intermediates generated during reductive quenching trigger
    competitive side reactions—over-reduction, uncontrolled radical coupling, and decomposition pathways—that
    destroy selectivity and yield in intermolecular radical additions to olefins [s:003].
  span: s:003
- approach: Peroxide and organotin radical initiators (classical ATRA)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Peroxide and organotin initiators are toxic and hazardous, limiting their practical utility
    and functional group compatibility in synthetic applications [s:002].
  span: s:002
- approach: Metal-based initiators (Cu, Fe, Cr(OAc)₂, bimetallic Rh–Ru, dimanganese decacarbonyl)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Metal-mediated initiators require harsh conditions (elevated temperatures, incompatible
    solvents) or tolerate only narrow functional group ranges, preventing broad-scope intermolecular ATRA
    under mild conditions [s:002].
  span: s:002
operator_interface:
  requires:
  - A substrate whose reduction potential permits direct oxidative quenching of the excited photocatalyst
    (no external reductant needed)
  - A catalytic relay species with accessible two-state redox cycling (oxidized and reduced forms both
    thermodynamically reachable under operating conditions)
  - A downstream acceptor whose reactivity is complementary to the transient intermediate generated by
    the first half-cycle (polarity-matched for selective addition)
  - A counterion or leaving group generated in situ during the first electron transfer that can rebound
    onto the oxidized downstream intermediate
  produces:
  - A single coupled product incorporating atoms from both reactants with no stoichiometric byproduct
    (100% atom economy)
  - Regioselective addition governed by the electronic character (electrophilic vs nucleophilic) of the
    transient intermediate
  - Catalytic turnover of the relay species under continuous photon or equivalent energy input
  conflicts_with:
  - Downstream acceptors with insufficient electron density to stabilize the post-addition radical intermediate
    (e.g., unactivated unstrained cyclic acceptors)
  - Conditions that promote radical chain propagation, which would bypass the selective relay-mediated
    closure and produce uncontrolled coupling
  - Substrates whose reduction potential is too anodic for direct oxidative quenching of the excited relay
    species
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'A bifunctional catalytic relay mediates two sequential single-electron transfers between
    a donor substrate and an acceptor: the first transfer generates a reactive intermediate from the donor
    and oxidizes the relay; the second transfer oxidizes the post-addition intermediate, which then collapses
    with a counterion released during the first transfer to yield a coupled product with full atom economy.

    '
  before_state: 'Two reactive components (a donor bearing a labile leaving group and an unsaturated acceptor)
    that cannot be coupled selectively under mild conditions because prior initiation strategies generate
    uncontrolled intermediates prone to side reactions.

    '
  obstacle: 'Prior initiation modes produce highly reactive intermediates via a reductive pathway that
    trigger competitive decomposition and uncontrolled coupling, destroying selectivity in intermolecular
    transformations; traditional stoichiometric initiators are toxic or incompatible with sensitive functional
    groups.

    '
  transformation: 'Replace the reductive quenching pathway with an oxidative quenching pathway in which
    the donor substrate itself directly quenches the excited-state relay, generating the reactive intermediate
    and the oxidized relay in a controlled pre-associated pair; the oxidized relay then performs a second
    electron transfer to close the cycle with selective counterion rebound.

    '
  invariant_exploited: 'Polarity reversal across the reaction coordinate: the initial radical generated
    from the donor is electrophilic (matching electron-rich acceptors), while the post-addition radical
    is nucleophilic (matching the oxidizing power of the oxidized relay), enabling selective two-step
    functionalization without radical chain propagation.

    '
  cost_paid: 'Requires continuous photon (or equivalent energy) input—no thermal chain propagation is
    available as a fallback; requires specific solvent and additive conditions (protic co-solvent plus
    halide salt) to maintain full catalytic activity; relay catalyst loading, while low, is non-zero and
    must be replenished at scale.

    '
  preconditions:
  - Donor substrate has a reduction potential compatible with direct oxidative quenching of the excited
    relay species
  - Acceptor has sufficient electron density to stabilize the post-addition radical intermediate for efficient
    oxidation by the relay
  - A counterion is generated stoichiometrically during the first electron transfer and remains available
    for rebound onto the oxidized post-addition intermediate
  - Operating conditions (solvent, additives) suppress radical chain propagation pathways
  failure_modes:
  - Acceptor lacks sufficient electron density to stabilize the post-addition intermediate (e.g., unactivated
    unstrained cyclic acceptors show zero conversion)
  - Donor reduction potential is too anodic for direct oxidative quenching, requiring an external sensitizer
    or different relay
  - Absence of required additive or protic co-solvent causes significant yield collapse (e.g., 99% → 46%)
  - If radical chain propagation competes, the selective relay-mediated closure is bypassed, producing
    uncontrolled coupling products
sources:
- id: PMC-3086499
  title: Intermolecular Atom Transfer Radical Addition to Olefins Mediated by Oxidative Quenching of Photoredox
    Catalysts
  url: https://doi.org/10.1021/ja108560e
solves:
- P-intermolecular-atom-transfer-radical-addition-to-olefins
uses:
- oxidative-single-electron-activation
- catalytic-radical-regeneration
breaks_obstacle:
- competing-radical-cation-decay-pathways
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 0092e4045e2e
  domain_engineer:
    role: eng-12
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 72.58
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior photoredox radical chemistry relied on a *reductive quenching* cycle, which generates highly reactive intermediates that trigger competitive side reactions, making intermolecular radical additions to olefins impractical [s:003]. Traditional ATRA initiators (peroxides, organotin reagents, triethylboron) are toxic and hazardous, and alternative metal-based initiators demand harsh conditions or lack functional group tolerance [s:002].
- **What Changed:** The authors switched to an *oxidative quenching* pathway in which the substrate itself (the haloalkane or α-halocarbonyl) acts as the excited-state quencher of Ir[(dF(CF₃)ppy)₂(dtbbpy)]PF₆, thereby suppressing the side reactions that plagued reductive-quenching routes [s:004].
- **What Moved:** Yields jumped from 17% (no additive, tosylated allylamine) to 99% for Boc-protected allylamine and 5-hexen-1-ol under optimized conditions with LiBr and DMF/H₂O (1:4), all at 1.0 mol% catalyst loading under mild visible-light irradiation [s:005][s:016].
- **One-Sentence Insight:** Letting the substrate quench the excited photocatalyst via oxidative quenching eliminates the reactive intermediates that cause side reactions in reductive-quenching ATRA, enabling clean intermolecular radical addition to olefins [s:004].
- **The Trick:** Use the haloalkane substrate as the excited-state quencher of a strongly oxidizing Ir(III) photocatalyst so that the radical and the Ir(IV) are generated in a controlled, pre-associated pair that delivers atom-transfer selectivity [s:013].
- **Counterfactual:** Without the oxidative quenching switch—i.e., sticking with reductive quenching—the reactive intermediates would continue to trigger competitive side reactions, and intermolecular ATRA to olefins would remain inaccessible under mild, broad-scope conditions [s:003].

## 1. What Was the Problem?

Atom transfer radical addition (ATRA) of haloalkanes and α-halocarbonyls to olefins is an atom-economical way to form both a C–C bond and a C–X bond in a single operation [s:002]. Since Kharasch's seminal work, chemists including Curran and Oshima had developed ATRA into a useful synthetic tool, but every existing initiation method carried serious drawbacks [s:002]. Peroxide and organotin initiators are toxic and hazardous; metal-based alternatives (Cu, Fe, Cr(II) acetate, bimetallic Rh–Ru complexes, dimanganese decacarbonyl) require harsh conditions or tolerate only narrow functional group ranges [s:002]. Photoredox catalysis had already been shown by MacMillan, Yoon, and the authors' own group to initiate radical transformations via reductive quenching cycles, but those intermolecular radical processes suffered from competitive side reactions caused by the highly reactive intermediates generated during reductive quenching [s:003]. The challenge was therefore to find a photoredox initiation mode that could drive intermolecular ATRA cleanly, under mild conditions, with broad functional group tolerance, and without toxic stoichiometric reagents [s:002][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was the *quenching mechanism* of the photocatalyst. In a reductive quenching cycle (Path A), an external reductant donates an electron to the excited photocatalyst, generating a strongly reducing radical intermediate that attacks the C–Br bond [s:003]. For intramolecular reactions this works, but for intermolecular radical additions to olefins, those same reactive intermediates trigger competitive side reactions—over-reduction, uncontrolled radical coupling, and decomposition pathways—that destroy selectivity and yield [s:003]. On the classical ATRA side, the initiation problem was equally severe: peroxides and organotin hydrides are toxic, and metal-mediated initiators (Cr(OAc)₂, Cu, Fe, Rh–Ru bimetallics) demand elevated temperatures or incompatible solvents, limiting functional group scope [s:002]. No existing method combined mild conditions, broad scope, and safe reagents for intermolecular ATRA. The authors recognized that the solution was not a better reductant or a better metal initiator, but a fundamentally different photocatalytic cycle—one in which the substrate itself controls the timing and identity of the radical [s:004].

## 3. What Solution Worked

The authors identified Ir[(dF(CF₃)ppy)₂(dtbbpy)]PF₆ (catalyst **1**) as a photocatalyst capable of mediating intermolecular ATRA through an oxidative quenching pathway [s:004]. In this cycle, the excited Ir(III)\* state is quenched by the haloalkane substrate (diethyl bromomalonate, **4**), which donates an electron to the photocatalyst, generating an electrophilic carbon radical and Ir(IV) bearing the halide as a counterion [s:013]. The radical adds to the olefin, and the resulting alkyl radical is then oxidized by Ir(IV) to a carbocation that is pre-associated with the halide counterion, collapsing to give the atom-transfer product selectively [s:013]. Optimization revealed that LiBr (2.0 equiv) and a DMF/H₂O (1:4) solvent mixture were critical: with tosylated allylamine (**2a**), yields rose from 17% to 67%; with Boc-protected allylamine (**2b**) and 5-hexen-1-ol (**2c**), yields reached 99% [s:005][s:016]. The reaction operates at 1.0 mol% catalyst loading under visible light, tolerates free alcohols, silyl ethers, benzyl ethers, alkyl bromides, esters, enones, carbamates, and aromatic rings, and works on a preparative scale (15 mmol, 97% isolated yield at 0.01 mol% catalyst) [s:007][s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Photoexcitation:** Visible light excites Ir(III) to its long-lived triplet excited state Ir(III)\* [s:013].
2. **Oxidative quenching by substrate:** The haloalkane (e.g., diethyl bromomalonate, **4**) donates an electron to Ir(III)\*, quenching the excited state and generating an electrophilic α-ester radical (•CH(CO₂Et)₂) plus Ir(IV) with bromide as counterion [s:013].
3. **Radical addition to olefin:** The electrophilic radical adds to the terminal or 1,1-disubstituted olefin, forming a new C–C bond and generating a nucleophilic alkyl radical intermediate [s:013]. Competition studies confirmed that 1,1-disubstituted olefins react faster than terminal olefins, consistent with electrophilic radical addition [s:011].
4. **Oxidation of alkyl radical by Ir(IV):** The alkyl radical (oxidation potential ~0.47 V vs SCE) is oxidized by Ir(IV) to a carbocation, which is pre-associated with the halide counterion [s:013].
5. **Halide rebound:** The pre-associated halide collapses onto the carbocation, delivering the atom-transfer product with clean regio- and stereocontrol [s:013].
6. **Catalyst turnover:** Ir(IV) is reduced back to Ir(III) by the substrate, closing the photoredox cycle [s:013].
7. **No radical chain propagation:** Dark-control experiments showed that when light was removed at 50% conversion, no further reaction occurred for 6 h; re-irradiation restored full conversion, ruling out a radical chain mechanism and confirming the need for continuous photon input [s:012].
8. **Carbocation trapping evidence:** During optimization with 4-penten-1-ol, a tetrahydrofuran byproduct (**8**) was isolated in 10% yield, consistent with competitive intramolecular trapping of the carbocation intermediate; resubjection of the ATRA product to reaction conditions or reflux in toluene did not regenerate **8**, confirming it forms during the catalytic cycle, not from product decomposition [s:011].
9. **Role of LiBr and H₂O:** Control experiments showed that LiBr and water are both required for complete conversion within 24 h; omitting either reduced yield significantly (72% without additive, 46% in pure DMF) [s:006][s:016].

## 5. Concrete Walkthrough / Core Equation

Let us verify a simple stoichiometric identity from the ATRA reaction: diethyl bromomalonate (C₇H₁₁BrO₄, MW ≈ 239.06) adds across the C=C double bond of 5-hexen-1-ol (C₆H₁₂O, MW ≈ 100.16) to give a single atom-transfer adduct (C₁₃H₂₃BrO₅, MW ≈ 339.23). The mass balance must be exact: MW(substrate) + MW(olefin) = MW(adduct). [d:toy_check]

```python
# [d:toy_check]
# Verify mass balance for ATRA adduct formation
# Diethyl bromomalonate: C7H11BrO4
# 5-Hexen-1-ol: C6H12O
# ATRA adduct: C13H23BrO5

# Atomic masses (standard)
C, H, Br, O = 12.011, 1.008, 79.904, 15.999

# Substrate: C7H11BrO4
mw_substrate = 7*C + 11*H + 1*Br + 4*O  # ~239.06

# Olefin: C6H12O
mw_olefin = 6*C + 12*H + 1*O  # ~100.16

# Adduct: C13H23BrO5 (sum of atoms, no loss)
mw_adduct = 13*C + 23*H + 1*Br + 5*O  # ~339.23

# Atom-economy check: substrate + olefin = adduct (no byproduct)
assert abs((mw_substrate + mw_olefin) - mw_adduct) < 0.01, "Mass balance failed"

# Atom count check
assert 7 + 6 == 13, "Carbon count mismatch"
assert 11 + 12 == 23, "Hydrogen count mismatch"
assert 1 + 0 == 1, "Bromine count mismatch"
assert 4 + 1 == 5, "Oxygen count mismatch"
```

This confirms the atom-economical nature of ATRA: every atom from both reactants ends up in the product, with no leaving group or byproduct lost [s:002]. The 99% isolated yields reported for this exact substrate pair (diethyl bromomalonate + 5-hexen-1-ol) demonstrate that the oxidative quenching mechanism delivers this theoretical atom economy in practice [s:016].

## 6. Verification & Where It Breaks

**Verified controls:** The authors ran rigorous control experiments. No conversion occurred without light (entry 8, 0% yield) or without photocatalyst (entry 9, 0% yield), confirming that both photons and Ir[(dF(CF₃)ppy)₂(dtbbpy)]PF₆ are strictly required [s:016]. Either component (olefin or diethyl bromomalonate) could serve as the limiting reagent with no loss in yield (entries 10–11: 97% and 95%), confirming clean 1:1 stoichiometry [s:016]. Dark-control experiments at 50% conversion showed zero further reaction for 6 h, ruling out a radical chain propagation mechanism [s:012].

**Where it breaks:** The reaction is sensitive to olefin nucleophilicity. Tosylated allylamine (**2a**) gave only 67% yield even under optimized conditions, while Boc-protected allylamine (**2b**) and 5-hexen-1-ol (**2c**) reached 99% [s:016]. Cyclohexene did not undergo coupling with diethyl bromomalonate at all, though it worked with ethyl bromodifluoroacetate (75% yield), indicating that unactivated, unstrained cyclic olefins can be poor radical acceptors [s:008][s:017]. The requirement for LiBr and H₂O is strict: omitting the additive drops yield to 72%, and switching to pure DMF drops it to 46% [s:016]. A radical chain transfer pathway remains a possibility alongside the Ir(IV) oxidation pathway, and the authors note that further mechanistic studies are underway [s:013][s:014]. Finally, the catalyst loading, while low at 1.0 mol%, can be pushed to 0.01 mol% only on specific substrate pairs at preparative scale [s:009].
