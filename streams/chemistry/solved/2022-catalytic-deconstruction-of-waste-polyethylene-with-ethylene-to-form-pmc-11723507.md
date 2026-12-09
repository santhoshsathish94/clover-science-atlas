---
schema_version: '2.1'
id: PMC-11723507
kind: solved_problem
title: Catalytic deconstruction of waste polyethylene with ethylene to form propylene
year: 2022
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: eff80efcae378ef1fd0cacade5bcd6a83e402386eff686bda8faeab2b0336b8d
one_sentence_insight: Waste polyethylene can be converted to propylene via a two-stage
  cascade that first dehydrogenates the polymer to create internal olefin sites, then
  cleaves those sites through tandem isomerizing ethenolysis.
the_trick: Because C–H bonds are more reactive than C–C bonds, selectively dehydrogenating
  PE to introduce internal alkene sites creates reactive handles that olefin metathesis
  can then cleave, bypassing the need to directly break inert alkyl C–C bonds. A dimeric
  Pd(I) bromide isomerization catalyst works in synergy with a Hoveyda-Grubbs metathesis
  catalyst to funnel all terminal olefin fragments toward propylene rather than a
  mixture of chain lengths.
counterfactual: Without the dehydrogenation step, direct C–C cleavage of PE chains
  would require processes like pyrolysis or hydrogenolysis that produce complex, hard-to-separate
  mixtures of hydrocarbons rather than a single valuable product. Without the isomerization
  catalyst paired with the metathesis catalyst, terminal olefins accumulate and propylene
  yields drop below 10%.
enabling_conditions:
- Dehydrogenation must introduce internal olefins at controlled levels (~1.9%) without
  excessive chain scission
- Tandem catalyst pairing of Hoveyda-Grubbs metathesis catalyst M1 with dimeric Pd(I)
  bromide isomerization catalyst I1 is essential; alternative pairings fail
- Large excess of ethylene (64 equivalents per methylene unit) provides thermodynamic
  driving force (ΔG ≈ −1.52 kcal/mol per propylene formed)
- Unsaturation must stay below ~2% to avoid conjugated diene formation that poisons
  the catalyst
problem_structure:
  objects: High-molecular-weight polyethylene chains (HDPE, Mn ~26 kDa) containing
    a controlled density of internal C=C double bonds, treated with metathesis and
    isomerization catalysts under ethylene atmosphere.
  unknown: The optimal combination of dehydrogenation extent, catalyst pairing, and
    reaction conditions that maximizes propylene selectivity and yield from PE depolymerization.
  constraints: C–H bonds are intrinsically more reactive than C–C bonds, so direct
    backbone cleavage is kinetically disfavored. Olefin density must be low enough
    to prevent conjugated diene formation (>~2% unsaturation poisons catalyst) but
    high enough to provide sufficient cleavage sites. Catalyst compatibility with
    ethylene and each other is a hard constraint.
  objective: Maximize propylene yield (molar selectivity) from depolymerization of
    waste polyethylene under mild catalytic conditions.
  regime: High-molecular-weight polymer regime (Mn > 20 kDa) with low but controlled
    unsaturation (0.6–3.2%), operated at moderate temperatures (60–130 °C) and elevated
    ethylene pressure (25 bar).
  invariants: Total carbon mass is conserved across the cascade; propylene carbon
    originates from polymer backbone (confirmed by ¹³C labeling), not from background
    ethylene reactions. Chain-length distribution shifts monotonically downward with
    increasing unsaturation up to the optimal window.
failed_attempts:
- approach: Pyrolysis and catalytic cracking of polyethylene
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: These thermal and catalytic processes break C–C bonds indiscriminately,
    producing complex mixtures of hydrocarbons with varying utility that are difficult
    to separate into a single valuable product.
  span: s:005
- approach: Hydrogenolysis and tandem hydrogenolysis-aromatization
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Hydrogenolytic cleavage of PE chains yields complex product mixtures
    rather than a single high-value commodity chemical, making downstream separation
    costly and product value low.
  span: s:005
- approach: Alkane metathesis of polyethylene
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Alkane metathesis produces complex mixtures of hydrocarbons with
    varying chain lengths and utility levels, failing to selectively funnel carbon
    fragments toward a single target product like propylene.
  span: s:005
- approach: Catalytic dehydrogenation of low-molecular-weight PE (Mn = 606) or stoichiometric
    halogenation-elimination (Mn < 6.6 kDa)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior dehydrogenation efforts were restricted to very low molecular
    weight materials to ensure solubility, and no one had demonstrated the approach
    on commercially relevant high-molecular-weight PE or combined it with a selective
    C–C cleavage step.
  span: s:007
- approach: Substituting alternative metathesis catalysts (M2–M4) or alternative isomerization
    catalysts (I2–I4) in the tandem system
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Alternative metathesis catalysts paired with I1 gave <60% propylene,
    and alternative isomerization catalysts paired with M1 gave <10% propylene, because
    those catalysts were incompatible with either the metathesis catalyst or the ethylene
    environment, breaking the required synergy.
  span: s:012
operator_interface:
  requires:
  - A saturated linear backbone with accessible C–H bonds that can be selectively
    activated to introduce reactive sites at controlled density
  - A sacrificial hydrogen acceptor or equivalent thermodynamic sink to drive the
    activation step forward
  - A downstream catalyst system capable of both bond cleavage and positional isomerization
    of the introduced reactive sites, with mutual compatibility
  produces:
  - A single dominant short-chain product from a long saturated backbone, via selective
    cleavage at introduced reactive sites followed by isomerization-driven funneling
  - Controlled product-chain-length distribution tunable by reactive-site density
  conflicts_with:
  - Reactive-site density exceeding the threshold where adjacent sites form conjugated
    dienes that deactivate the cleavage catalyst
  - Branched backbone topologies that produce sterically hindered substituted sites
    incompatible with the isomerization step
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: selective_activation_then_catalytic_cascade
  abstract_form: 'Selectively introduce reactive sites into an inert saturated backbone
    at controlled density, then apply a dual-function catalytic cascade that simultaneously
    cleaves at those sites and isomerizes resulting fragments toward a single thermodynamically
    funneled product.

    '
  before_state: 'A long, chemically inert saturated backbone with uniform reactivity,
    where all bonds are kinetically and thermodynamically resistant to selective transformation
    and no internal reactive handles exist.

    '
  obstacle: 'The bonds most reactive (C–H) are not the bonds that need to be broken
    (C–C); direct cleavage of the backbone bonds produces uncontrolled complex mixtures
    rather than a single target product, and no prior method successfully combined
    selective activation with downstream selective cleavage on high-molecular-weight
    substrates.

    '
  transformation: 'Stage 1: Selective dehydrogenation introduces unsaturation at controlled,
    sub-critical density into the inert backbone, creating reactive handles without
    significant chain scission. Stage 2: A synergistic dual-catalyst system performs
    tandem bond-cleavage (via metathesis at the introduced sites) and positional isomerization
    (converting terminal fragments to internal positions for further cleavage cycles),
    funneling all carbon fragments toward a single short-chain product under excess
    small-molecule reagent that shifts equilibrium.

    '
  invariant_exploited: 'Differential bond reactivity hierarchy (C–H more reactive
    than C–C) is exploited in reverse: the more reactive bond is selectively broken
    first to create handles, enabling the less reactive bond to be cleaved selectively
    at those handles. Thermodynamic funneling via excess reagent and isomerization
    equilibrium drives all fragments to a single kinetic/thermodynamic endpoint.

    '
  cost_paid: 'Requires a sacrificial hydrogen acceptor (stoichiometric or catalytic)
    in stage 1; stage 2 requires high pressure of small-molecule reagent (ethylene
    at 25 bar, 64 equivalents per repeat unit); catalyst synergy is fragile—substituting
    either catalyst in the dual system causes severe yield collapse; optimal reactive-site
    density is narrow (~1–2%), with both under- and over-activation causing yield
    loss.

    '
  preconditions:
  - Backbone must contain accessible C–H bonds that can be selectively activated without
    backbone scission
  - The introduced reactive sites must be cleavable by a metathesis-type mechanism
    and isomerizable by a compatible co-catalyst
  - A thermodynamic driving force (excess small-molecule reagent, favorable free energy
    of ~−1.5 kcal/mol per product unit) must exist to push the cascade toward complete
    conversion
  - Reactive-site spacing must exceed a minimum threshold to prevent formation of
    conjugated deactivation products
  failure_modes:
  - Over-activation (reactive-site density > ~2%) causes adjacent sites to form conjugated
    dienes that irreversibly poison the cleavage catalyst
  - Branched or substituted backbone topologies produce sterically hindered sites
    that undergo slower isomerization, reducing selectivity toward the single target
    product
  - Catalyst incompatibility: substituting either catalyst in the dual system with
      a non-matched alternative causes yield to drop below 60% (metathesis) or 10%
      (isomerization)
  - Postconsumer feedstock contamination requires additional purification before stage
    1 activation succeeds
sources:
- id: PMC-11723507
  title: Catalytic deconstruction of waste polyethylene with ethylene to form propylene
  url: https://doi.org/10.1126/science.add1088
solves:
- P-catalytic-deconstruction-of-waste-polyethylene-with-ethy
uses: []
breaks_obstacle:
- inert-saturated-backbone-selective-cleavage
depends_on: []
combines_with:
- PMC-11426200
provenance:
  memory_snapshot_sha: e6e6a188e132
  domain_engineer:
    role: eng-12
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 61.76
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Waste polyethylene can be converted to propylene by a two-stage cascade—first dehydrogenating the polymer to introduce internal olefins, then cleaving those olefins via tandem isomerizing ethenolysis (I/E) to unravel the chain into propylene in yields as high as 80% [s:003][s:006].
- **The Trick:** Because C–H bonds are more reactive than C–C bonds, selectively dehydrogenating PE to create internal alkene sites enables subsequent C–C bond cleavage by olefin metathesis and isomerization, bypassing the need to directly break inert alkyl C–C bonds [s:005][s:006].
- **Counterfactual:** Without the dehydrogenation step, direct C–C cleavage of PE chains would require processes like pyrolysis or hydrogenolysis that produce complex, hard-to-separate mixtures of hydrocarbons rather than a single valuable product [s:005].

## 1. What Was the Problem?

Polyolefins account for 36% of global plastic production, yet only ~14% of polyethylene waste is recovered by recycling as of 2015 [s:004]. Their mechanical durability and chemical inertness—precisely the properties that make them useful—also make them extremely difficult to break down chemically [s:004]. The main-chain carbon–carbon bonds resist selective transformations, and accumulated additives and contaminants from mechanical recycling further degrade material performance [s:004]. A process was needed by which PE undergoes depolymerization to form a single, high-value product rather than a complex mixture [s:005]. Propylene is a critical commodity chemical used as a precursor to acrylic acid, acrylonitrile, cumene, and polypropylene, and its demand has grown steadily since the 1990s [s:021]. Converting waste PE into propylene would create a valuable carbon feedstock from the largest fraction of waste plastic [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior methods for cleaving PE chains—including pyrolysis, catalytic cracking, hydrogenolysis, tandem hydrogenolysis-aromatization, and alkane metathesis—all produce complex mixtures of hydrocarbons that are difficult to separate and have varying levels of utility [s:005]. Catalytic dehydrogenation of PE had been reported only with materials of low molecular weight (Mn = 606) to ensure solubility, and even a stoichiometric halogenation-elimination approach was limited to material with Mn below 6.6 kDa [s:007]. The fundamental bottleneck is that C–H bonds are more reactive than C–C bonds, so introducing unsaturation onto the polymer chain is easier than cleaving the backbone, but no one had successfully combined dehydrogenation with a selective C–C cleavage step on high-molecular-weight PE [s:005][s:006]. Additionally, it was unclear whether high-molecular-weight unsaturated PE would even undergo ethenolysis to form chain fragments amenable to further conversion [s:010].

## 3. What Solution Worked

The solution is a two-stage cascade called DIE (Dehydrogenation and Isomerizing Ethenolysis) [s:006]. Stage one dehydrogenates high-density polyethylene (HDPE) using either an iridium-pincer complex (Ir-tBuPOCOP) with tert-butyl ethylene as hydrogen acceptor, or a heterogeneous Pt/Zn catalyst on silica, yielding dehydrogenated material containing up to 3.2% internal olefins [s:003][s:007][s:008]. Stage two subjects the desaturated polymer to isomerizing ethenolysis using a combination of second-generation Hoveyda-Grubbs metathesis catalyst M1 and dimeric Pd(I) bromide catalyst I1, which simultaneously cleaves C–C bonds via metathesis and isomerizes terminal olefins to internal positions to funnel all fragments toward propylene [s:006][s:011]. The optimized I/E conditions—6 mol% M1 and 3 mol% I1 at 60°C for 16 hours under 25 bar ethylene—converted 1-octadecene to propylene in 95% yield [s:011]. Applied to dehydrogenated HDPE with 1.9% unsaturation, the full DIE process achieved 87% propylene yield [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Dehydrogenation of PE:** HDPE (Mn = 26.1 kDa) is heated with Ir-tBuPOCOP catalyst (0.42 mol%) and NaOtBu base with tert-butyl ethylene as sacrificial hydrogen acceptor in p-xylene, producing internal olefins at controlled levels (0.6–3.2%) with minimal chain scission (Mn drops only slightly) [s:007][s:026].
2. **Ethenolysis chain cleavage:** The unsaturated PE is treated with Hoveyda-Grubbs catalyst M1 under 25 bar ethylene at 130°C, which cleaves at internal alkene sites via cross-metathesis, reducing Mn dramatically (e.g., from 18.1 to 1.6 kDa, corresponding to ~114-carbon average chain length) [s:010][s:026].
3. **Isomerization to propylene:** The dimeric Pd(I) bromide catalyst I1 isomerizes terminal olefins produced by ethenolysis to internal olefins, which can undergo further metathesis cycles, ultimately funneling all carbon fragments to propylene [s:011][s:012].
4. **Catalyst synergy is critical:** Alternative metathesis catalysts (M2–M4) with I1 gave <60% propylene, and alternative isomerization catalysts (I2–I4) with M1 gave <10% propylene, because those catalysts were incompatible with either the metathesis catalyst or ethylene [s:012].
5. **Thermodynamic driving force:** The free energy of isomerizing ethenolysis is estimated at −1.52 kcal/mol of propylene formed, and a large excess of ethylene (64 equivalents per methylene unit) drives the reaction toward full consumption [s:013].
6. **Postconsumer compatibility:** HDPE from a milk jug yielded 57% propylene (only 20% lower than virgin HDPE), and LDPE food packaging generated >50% yield, demonstrating real-world applicability [s:016].

## 5. Concrete Walkthrough / Core Equation

Consider the relationship between PE unsaturation level and propylene yield from the DIE process. The paper reports that HDPE with 0.68% unsaturation yields ~60% propylene, while HDPE with 1.9% unsaturation yields 87% propylene [s:014]. We can verify the yield increase and the turnover number scaling as a simple algebraic check [d:toy_check].

```python
# [d:toy_check]
# Verify propylene yield and TON scaling with PE unsaturation [s:014]
# HDPE at 0.68% unsaturation: ~60% yield, TON_M1=34, TON_I1=55
# HDPE at 1.9% unsaturation: 87% yield, TON_M1=48, TON_I1=79
yield_low = 60.0   # % propylene at 0.68% unsaturation
yield_high = 87.0  # % propylene at 1.9% unsaturation
yield_gain = yield_high - yield_low
assert abs(yield_gain - 27.0) < 0.5, f"Yield gain {yield_gain:.1f} should be ~27"
# TON ratio for M1 catalyst
ton_m1_low, ton_m1_high = 34.0, 48.0
ton_ratio_m1 = ton_m1_high / ton_m1_low
assert abs(ton_ratio_m1 - 1.41) < 0.05, f"M1 TON ratio {ton_ratio_m1:.2f} should be ~1.41"
# TON ratio for I1 catalyst
ton_i1_low, ton_i1_high = 55.0, 79.0
ton_ratio_i1 = ton_i1_high / ton_i1_low
assert abs(ton_ratio_i1 - 1.44) < 0.05, f"I1 TON ratio {ton_ratio_i1:.2f} should be ~1.44"
print("All checks passed.")
```

## 6. Verification & Where It Breaks

The DIE process was verified through ¹³C-labeled PE experiments that confirmed propylene originates from polymer chains rather than background ethylene dimerization/oligomerization [s:015]. Background ethylene alone produced only 0.13 mmol of propylene at 60°C and 1.01 mmol at 130°C over 16 hours, far less than the polymer-derived yields [s:015]. The process works on both virgin and postconsumer PE, though some postconsumer samples (can tops, food packaging) require precipitation purification before dehydrogenation succeeds [s:016]. The process breaks down in two specific scenarios: (1) LDPE consistently gives lower propylene yields than HDPE at the same unsaturation level because branching leads to trisubstituted alkenes that undergo slower isomerization or ethenolysis [s:018]; and (2) high degrees of PE unsaturation (>~2%) are detrimental because closely spaced olefins isomerize to conjugated 1,3-dienes that poison the catalyst, evidenced by immediate black precipitate formation when I1 is added to conjugated diene 1f [s:019][s:020]. The optimal unsaturation window appears to be around 1.9%, balancing sufficient cleavage sites against diene-induced catalyst deactivation [s:014][s:019].
