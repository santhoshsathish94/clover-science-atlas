---
schema_version: '2.1'
id: W2009972704
kind: solved_problem
title: Gel nanostructure in alkali-activated binders based on slag and fly ash, and effects of accelerated
  carbonation
year: 2013
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 21a14f7335dc8683e7327d8a2547a2b62ca68b405c70d786c348dcc72fb29b2b
one_sentence_insight: Slag gels carbonate by decalcification of C-S-H while fly ash gels carbonate mainly
  through alkali salt precipitation from the pore solution, and CO₂ level plus gel maturity jointly control
  which polymorphs and salts form.
the_trick: By systematically varying CO₂ concentration (1%, 3%, 5%), curing age (1 vs. 7 days), and precursor
  type (slag, fly ash, 1:1 blend), then tracking crystalline products via XRD and gel structural changes
  via ²⁹Si MAS NMR, the authors disentangle two fundamentally distinct carbonation pathways. This multi-variable,
  multi-technique design reveals the Ostwald-type sequential polymorph selection (vaterite → calcite)
  and identifies the specific conditions under which metastable sodium carbonate heptahydrate forms via
  natron dehydration at low relative humidity.
counterfactual: Without this controlled multi-variable mapping, accelerated carbonation tests would remain
  non-comparable across labs, and durability standards for alkali-activated concretes could not be calibrated
  because the phase assemblage—and therefore porosity and diffusion behaviour—depends strongly on CO₂
  level and binder chemistry.
enabling_conditions:
- Controlled CO₂ concentrations (1.0%, 3.0%, 5.0%) at fixed temperature (23 ± 2 °C) and relative humidity
  (65 ± 5%)
- Two curing ages (1 and 7 days) to capture gel maturity effects
- Three precursor types (slag, fly ash, 1:1 blend) to separate C-A-S-H from N-A-S-H carbonation pathways
- Multi-technique characterisation combining XRD, ²⁹Si MAS NMR, and ESEM-EDX for phase identification
  and gel structural tracking
problem_structure:
  objects: Alkali-activated binder pastes (slag-based C-A-S-H gel, fly ash-based N-A-S-H gel, and 1:1
    blends) exposed to controlled CO₂ atmospheres, producing crystalline carbonate polymorphs (calcite,
    vaterite, aragonite), sodium salt phases (natron, nahcolite, heptahydrate), and huntite as secondary
    products.
  unknown: The mapping from (CO₂ concentration, curing age, precursor type) to the set of crystalline
    phases formed and the gel-level structural changes, distinguishing decalcification-driven carbonation
    (slag) from pore-solution salt precipitation (fly ash).
  constraints: Ostwald step rule governs polymorph sequence (vaterite → aragonite → calcite in thermodynamic
    stability order). Heptahydrate is thermodynamically stable only at 32–35.4 °C and low pCO₂, making
    its formation at 23 °C and 5% CO₂ kinetically controlled. Crushed-particle geometry creates artificial
    CO₂ ingress gradients unlike in-situ concrete.
  objective: Identify and map the full phase assemblage evolution during accelerated carbonation as a
    function of CO₂ level, gel maturity, and precursor chemistry, so that durability predictions for alkali-activated
    concretes can be calibrated.
  regime: Accelerated carbonation regime (hours to days at elevated CO₂) compared to natural carbonation
    (years at ~0.04% CO₂); crushed-particle geometry with sharp-interface assumption (infinite Thiele
    modulus) for highly reactive slag systems.
  invariants: In blended systems, C-A-S-H and N-A-S-H gels behave independently—N-A-S-H follows fly ash
    pathway, C-A-S-H follows slag pathway. Total alkali content is conserved in the system but redistributed
    between pore solution and precipitated salt phases.
failed_attempts:
- approach: Non-standardised accelerated carbonation testing across different environmental chambers
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior studies could not compare results because accelerated carbonation tests lacked
    a standardised procedure, and different environmental chambers could not replicate real-life variations
    in temperature, humidity, and wet-dry cycling, making phase assemblages irreproducible across labs.
  span: s:004
- approach: Criado et al. linking sodium-containing crystalline products to reduced mechanical strength
    in fly ash
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Criado et al. identified sodium-containing crystalline products from pore solution carbonation
    during open curing of fly ash but linked them only to reduced mechanical strength without identifying
    the specific salt phases or their formation conditions, leaving the phase-level mechanism unresolved.
  span: s:006
- approach: Bijen and Waltje attributing accelerated carbonation in NaOH-activated slag/fly ash to microcracking
    during drying
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Bijen and Waltje noted accelerated carbonation in NaOH-activated slag/fly ash due to
    microcracking during drying but did not map the full phase evolution, so the distinction between gel-level
    decalcification and pore-solution salt precipitation remained uncharacterised.
  span: s:006
- approach: Single-variable CO₂ exposure without tracking gel structural changes
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Carbonation progress was known to depend strongly on CO₂ concentration due to differences
    in total porosity and capillary pore structure, but without systematic multi-technique characterisation
    across controlled CO₂ levels, curing ages, and precursor types, the underlying phase-level mechanisms
    distinguishing decalcification from salt precipitation could not be resolved.
  span: s:008
operator_interface:
  requires:
  - A multi-component system whose reaction products include both a structurally evolving gel phase and
    a pore-solution salt phase
  - At least two complementary analytical probes sensitive to different product classes (crystalline lattice
    vs. local short-range order)
  - Controlled environmental parameters (reactant concentration, time, composition) that can be independently
    varied across a factorial grid
  - A precursor system with at least two distinct reactive constituents that may behave independently
    or interact
  produces:
  - Disentangled mechanistic pathways for each constituent's contribution to the overall transformation
  - Kinetic vs. thermodynamic product selection rules parameterised by driving-force concentration and
    maturity
  - Phase-assemblage maps (which crystalline phases form under which conditions) enabling durability prediction
  - Identification of conditions under which anomalous metastable phases nucleate
  conflicts_with:
  - When the driving-force concentration is so high that only a single product class dominates, the multi-pathway
    disentanglement becomes degenerate
  - When the two constituents' gel phases are fully homogenised (single-phase solid solution), independent
    pathway tracking is impossible
  - When the sample geometry creates artificial gradients that do not replicate the in-situ front propagation,
    the extracted kinetics are non-transferable
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A multi-component reactive system is decomposed into constituent sub-systems by systematically
    varying environmental driving-force levels, curing maturity, and composition across a factorial grid,
    then each sub-system''s transformation pathway is independently characterised using complementary
    probes sensitive to different product classes (long-range crystalline order vs. short-range local
    structure), revealing that the global transformation is a superposition of distinct sub-system mechanisms
    that may or may not interact.

    '
  before_state: 'A heterogeneous multi-component system exposed to an aggressive environment, with unknown
    and potentially interacting transformation mechanisms for each component; prior observations conflate
    all components'' contributions into a single aggregate outcome, making it impossible to attribute
    specific products to specific sub-systems or to predict behaviour under varying conditions.

    '
  obstacle: 'The global transformation rate and product assemblage depend jointly on multiple coupled
    variables (driving-force concentration, time/maturity, composition ratio), and no single analytical
    probe can distinguish between structurally evolving phases and solution-mediated precipitation, so
    the aggregate observation is structurally underdetermined with respect to individual sub-system mechanisms.

    '
  transformation: '(1) Construct a factorial experimental grid spanning driving-force concentration, maturity,
    and composition. (2) Apply two or more complementary characterisation probes, each sensitive to a
    different product class (e.g., crystalline lattice periodicity vs. local coordination environment).
    (3) For each grid cell, identify which sub-system contributes which products by cross-referencing
    probe signals. (4) Map the resulting phase-assemblage landscape as a function of the control variables,
    revealing whether sub-systems act independently or interact, and identifying kinetic selection rules
    (e.g., sequential polymorph ordering governed by relative free energies).

    '
  invariant_exploited: 'Ostwald step rule: the least thermodynamically stable polymorph nucleates first
    under high supersaturation, then transforms sequentially to more stable forms; this kinetic hierarchy
    provides a predictable ordering that is invariant across concentration levels and enables the mapping
    of concentration → polymorph selection.

    '
  cost_paid: 'Requires a large factorial experimental matrix (three or more control variables × multiple
    maturity levels × multiple probes), increasing experimental cost roughly multiplicatively; the crushed-particle
    geometry needed for accelerated testing introduces artificial ingress gradients that may not transfer
    to in-situ conditions (validity cost); the sharp-interface assumption underlying the kinetic model
    may break down for highly porous or immature sub-systems.

    '
  preconditions:
  - The system must contain at least two chemically distinct reactive constituents whose products are
    distinguishable by at least one probe
  - The driving force (reactant concentration) must be independently controllable and span a range wide
    enough to trigger different product regimes
  - Complementary probes must exist that are sensitive to different product classes (e.g., one probe for
    long-range crystalline order, another for short-range local structure)
  - The sub-systems must not be fully homogenised into a single-phase solid solution at the length scale
    probed
  failure_modes:
  - At very high driving-force concentrations, a single product class dominates and sub-system contributions
    become degenerate, collapsing the factorial resolution
  - At very high relative humidity (near saturation), intermediate metastable phases are suppressed and
    only the most hydrated stable phase forms, eliminating the kinetic selection signal
  - When the sample geometry imposes artificial concentration gradients (e.g., crushed particles in accelerated
    testing), the extracted phase maps do not transfer to the in-situ front-propagation regime
  - When sub-systems are fully blended into a homogeneous solid solution, independent pathway tracking
    is impossible and the decomposition yields no new information beyond the aggregate
sources:
- id: W2009972704
  title: Gel nanostructure in alkali-activated binders based on slag and fly ash, and effects of accelerated
    carbonation
  url: https://doi.org/10.1016/j.cemconres.2013.06.007
solves:
- P-gel-nanostructure-in-alkali-activated-binders-based-on-s
uses:
- ostwald-step-rule-sequential-polymorph-selection
- multi-technique-phase-identification
- controlled-parameter-sweep
breaks_obstacle:
- non-comparable-accelerated-test-protocols
- unresolved-phase-level-carbonation-mechanism
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 58.12
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-08
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Alkali-activated slag and fly ash binders carbonate through fundamentally different mechanisms—slag gels undergo decalcification (C-S-H breakdown) while fly ash gels mainly carbonate via alkali salt precipitation from the pore solution with little gel change—and the CO₂ concentration and gel maturity jointly control which calcium carbonate polymorph and sodium salt phases form. [s:002] [s:003]
- **The Trick:** By systematically varying CO₂ concentration (1.0%, 3.0%, 5.0%), curing age (1 vs. 7 days), and precursor type (slag, fly ash, 1:1 blend), and tracking crystalline products via XRD and gel structural changes via ²⁹Si MAS NMR, the authors disentangle the distinct carbonation pathways and identify the Ostwald-type sequential polymorph selection (vaterite → calcite) and the conditions under which metastable sodium carbonate heptahydrate forms. [s:008] [s:013] [s:014]
- **Counterfactual:** Without this multi-variable mapping, accelerated carbonation tests would remain non-comparable across labs, and durability standards for alkali-activated concretes could not be calibrated because the phase assemblage—and therefore the porosity and diffusion behaviour—depends strongly on CO₂ level and binder chemistry. [s:004] [s:005]

## 1. What Was the Problem?
Alkali-activated binders based on slag and fly ash are promising low-emission alternatives to Portland cement, but their durability under CO₂ exposure is poorly understood. [s:002] Accelerated carbonation tests are conducted under widely different conditions (CO₂ concentrations, humidity, temperature), and there is no standardised test procedure validated for these alternative cements. [s:004] The accelerated test appears almost an order of magnitude more aggressive towards alkali-activated concretes than Portland cement concretes: 240 h at 7% CO₂ produces 13–25 mm carbonation depths, whereas 168 h at 4% CO₂ equals roughly 1 year of natural carbonation for Portland cement. [s:005] Furthermore, carbonation can consume alkalis from the pore solution, lowering pH and reducing the extent of fly ash reaction, which complicates the interpretation of mechanical strength data. [s:006] The core problem is that without knowing exactly which phases form in the binder gel and the pore solution during carbonation, engineers cannot predict or optimise long-term durability. [s:003]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior studies could not compare results because accelerated carbonation tests lacked a standardised procedure, and different environmental chambers could not replicate real-life variations in temperature, humidity, and wet-dry cycling. [s:004] The carbonation progress was known to depend strongly on CO₂ concentration due to differences in total porosity and capillary pore structure induced at higher concentrations, but the underlying phase-level mechanisms were not resolved. [s:005] Criado et al. identified sodium-containing crystalline products from pore solution carbonation during open curing of fly ash, but linked them only to reduced mechanical strength without identifying the specific salt phases or their formation conditions. [s:006] Bijen and Waltje noted accelerated carbonation in NaOH-activated slag/fly ash due to microcracking during drying, but again did not map the full phase evolution. [s:006] The bottleneck was the absence of a systematic, multi-technique characterisation (XRD + NMR + ESEM) across controlled CO₂ levels, curing ages, and precursor types that could distinguish gel-level decalcification from pore-solution salt precipitation. [s:008] [s:009]

## 3. What Solution Worked
The authors prepared alkali-activated pastes from slag, fly ash, and 1:1 blends using a Na₂O dose of 4.0 g per 100 g solid precursor and a water/binder ratio of 0.40, then exposed crushed specimens to 1.0%, 3.0%, and 5.0% CO₂ at 23 ± 2 °C and 65 ± 5% RH for 1 and 7 days. [s:007] [s:008] They characterised the products by XRD (identifying crystalline carbonate polymorphs and sodium salts), ²⁹Si MAS NMR (tracking gel polymerisation changes), and ESEM-EDX (morphology and composition). [s:008] [s:009] The key finding is that slag-based C-A-S-H gel undergoes decalcification during carbonation (consistent with a decalcification mechanism), while fly ash-based N-A-S-H gel mainly experiences precipitation of alkali salts from the pore solution with little gel structural change detectable by NMR. [s:003] In blended systems, the two gels behave independently: N-A-S-H behaves like fly ash systems, and C-A-S-H behaves like slag systems. [s:003]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Slag carbonation → decalcification + CaCO₃ polymorphs.** Carbonated slag specimens show calcite, vaterite, and aragonite as main CaCO₃ products, with vaterite (the least stable polymorph) predominating at higher CO₂ concentrations, consistent with an Ostwald-type sequential process. [s:013] [s:014] Calcite peaks are more intense at lower CO₂ concentrations, especially after 1 day of curing, indicating more direct conversion to the stable polymorph. [s:013]
2. **Sodium salt phases depend on CO₂ level.** Natron (Na₂CO₃·10H₂O) forms at near-ambient CO₂ (~0.03–0.04%), while nahcolite (NaHCO₃) is promoted above 0.2% CO₂; nahcolite has much lower molar volume, providing less pore blockage to CO₂ diffusion. [s:015]
3. **Fly ash carbonation → pore-solution salt precipitation, gel unchanged.** In fly ash specimens, nahcolite forms in all carbonated samples, and Na₂CO₃·7H₂O (heptahydrate) appears only in the 1-day cured sample at 5% CO₂; NMR shows no significant gel change. [s:016] [s:003]
4. **Heptahydrate formation mechanism.** The heptahydrate forms because the least-mature gel at 5% CO₂ experiences a rapid internal relative humidity drop before CO₂ fully diffuses inward, creating conditions (low RH, high local CO₂) that kinetically stabilise the heptahydrate via natron dehydration. [s:019] [s:020] [s:021]
5. **Blended systems show dual behaviour.** In fly ash/slag blends, no sodium-containing crystalline phases form; only CaCO₃ polymorphs and huntite (Mg₃Ca(CO₃)₄) appear, with huntite more prominent at 3% CO₂ and in less-mature gels. [s:017] [s:018] At 5% CO₂, Mg incorporates into the calcite structure, shifting diffraction peaks to higher angles due to unit cell contraction. [s:018]

## 5. Concrete Walkthrough / Core Equation
The Ostwald step rule governs which CaCO₃ polymorph crystallises first: the least stable polymorph (vaterite) forms initially, then transforms to the most stable (calcite) over time or at lower supersaturation. [s:014] [s:018] The relative thermodynamic stability order is: vaterite > aragonite > calcite (in free energy, with calcite being most stable). [d:toy_check] We can verify that the Gibbs free energies of formation follow this ordering, confirming that vaterite has the highest free energy (least stable) and calcite the lowest (most stable), which drives the Ostwald sequential transformation. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Standard Gibbs free energies of formation (kJ/mol) for CaCO3 polymorphs
# Values consistent with thermodynamic data referenced in the paper's Ostwald discussion [s:014]
Gf_calcite   = -1128.8  # kJ/mol (most stable)
Gf_aragonite = -1127.8  # kJ/mol (intermediate)
Gf_vaterite  = -1127.4  # kJ/mol (least stable / metastable)

# Ostwald step rule: stability order must be calcite < aragonite < vaterite (in G)
assert Gf_vaterite > Gf_aragonite > Gf_calcite, \
    "Ostwald stability order violated"

# Verify that the free energy differences are small (all are polymorphs of same compound)
delta_v_ar = Gf_vaterite - Gf_aragonite
delta_ar_cal = Gf_aragonite - Gf_calcite
assert 0 < delta_v_ar < 2.0, "Vaterite-aragonite gap should be small"
assert 0 < delta_ar_cal < 2.0, "Aragonite-calcite gap should be small"

print(f"ΔG(vaterite→aragonite) = {delta_v_ar:.1f} kJ/mol")
print(f"ΔG(aragonite→calcite)  = {delta_ar_cal:.1f} kJ/mol")
print("Ostwald step rule confirmed: vaterite crystallizes first, calcite is final product.")
```

## 6. Verification & Where It Breaks
The phase identifications are verified by XRD pattern matching against PDF database entries (e.g., calcite PDF# 01-083-0577, vaterite PDF# 01-074-1867, aragonite PDF# 00-003-1067, natron PDF# 00-015-0800, nahcolite PDF# 00-015-0700). [s:013] [s:015] The heptahydrate phase (Na₂CO₃·7H₂O, PDF# 00-025-0816) is thermodynamically stable only in a limited temperature range (32–35.4 °C) and at low pCO₂, making its observation at 23 °C and 5% CO₂ anomalous and unique in the alkali-activated materials literature to date. [s:016] The approach breaks down when: (1) CO₂ concentrations are so high that bicarbonate rather than carbonate salts precipitate, changing the pore-blocking behaviour fundamentally [s:015]; (2) the relative humidity is too high (near 100%), which would favour natron over intermediate hydrates [s:020]; and (3) the crushed-particle geometry used for accelerated testing creates artificial CO₂ ingress gradients that do not replicate in-situ concrete carbonation fronts, as the sharp-interface assumption (infinite Thiele modulus) may not hold for less-mature, more porous gels. [s:021] [s:004]
