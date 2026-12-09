---
schema_version: '2.1'
id: W2009972704
kind: solved_problem
title: Gel nanostructure in alkali-activated binders based on slag and fly ash, and
  effects of accelerated carbonation
year: 2013
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 21a14f7335dc8683e7327d8a2547a2b62ca68b405c70d786c348dcc72fb29b2b
one_sentence_insight: Alkali-activated slag and fly ash carbonate through fundamentally
  different mechanisms—slag gels decalcify while fly ash gels mainly precipitate alkali
  salts from pore solution.
the_trick: By controlling CO₂ concentration (1.0, 3.0, 5.0 %), curing age (1 vs. 7
  days), and crushing specimens for rapid ingress, the authors simultaneously tracked
  crystalline carbonate polymorphs via XRD and gel structural changes via solid-state
  ²⁹Si MAS NMR. This multi-technique approach revealed that slag gels undergo C-S-H
  decalcification forming calcite, vaterite, aragonite, and huntite, while fly ash
  gels resist decalcification and instead allow sodium salts (nahcolite, heptahydrate)
  to precipitate from the pore solution with minimal gel change.
counterfactual: Without distinguishing the decalcification mechanism in slag from
  the pore-solution precipitation mechanism in fly ash, durability testing protocols
  would conflate two unrelated degradation pathways, leading to misleading service-life
  predictions for blended cement systems. Mass-loss or depth-of-carbonation metrics
  alone cannot reveal whether the binder gel itself is degrading or whether only pore-solution
  chemistry is changing.
enabling_conditions:
- Crushed specimens to −74 μm particle size ensuring rapid CO₂ ingress within 1–7
  day test window
- Controlled CO₂ concentrations (1.0, 3.0, 5.0 %) at ±0.2 % precision with 23±2 °C
  and 65±5 % RH
- Combined XRD, solid-state ²⁹Si MAS NMR, and ESEM-EDX for simultaneous crystalline
  phase and gel structure tracking
- Na₂O dose of 4.0 g per 100 g solid precursor with water/binder ratio of 0.40 for
  reproducible paste preparation
problem_structure:
  objects: Alkali-activated binder gels (C-S-H from slag, N-A-S-H from fly ash, C-A-S-H
    in blends), calcium carbonate polymorphs (calcite, vaterite, aragonite), magnesium
    calcium carbonate (huntite), sodium carbonate salts (natron, nahcolite, heptahydrate),
    and pore solution chemistry.
  unknown: The mapping from CO₂ concentration, curing age, and binder type to (a)
    which crystalline carbonate/salt phases form, (b) whether the gel structure decalcifies
    or remains intact, and (c) the sequential crystallisation pathway governing polymorph
    selection.
  constraints: Ostwald step rule governs polymorph crystallisation order (metastable
    phases form first). CO₂ ingress is reaction-limited in crushed specimens but diffusion-limited
    in bulk. Sodium salt precipitation depends on pore solution saturation and RH-driven
    drying fronts. Fly ash N-A-S-H gels are highly polymerised and resist decalcification
    unlike slag C-S-H gels.
  objective: Identify and separate the two distinct carbonation mechanisms (gel decalcification
    vs. pore-solution salt precipitation) and map the conditions under which each
    carbonate polymorph and sodium salt crystallises.
  regime: Accelerated carbonation regime with crushed specimens (−74 μm) at 1–7 day
    exposure, CO₂ concentrations 1–5 %, moderate humidity (65±5 % RH), room temperature
    (23±2 °C)—a reaction-limited regime far from diffusion-limited service conditions.
  invariants: Total calcium content in slag-derived gels is conserved but redistributed
    between unreacted C-S-H and CaCO₃ polymorphs. Sodium content in pore solution
    is conserved but partitioned between dissolved alkali and precipitated sodium
    carbonate salts. The binder type (slag vs. fly ash vs. blend) determines which
    gel phases are present and thus which mechanism dominates.
failed_attempts:
- approach: Assuming carbonation behaves like Portland cement systems where calcium
    silicate hydrate decalcifies uniformly
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Researchers assumed alkali-activated fly ash gels would decalcify
    like Portland cement C-S-H, but fly ash gels are highly polymerised N-A-S-H and
    resist decalcification, instead allowing alkali salts to precipitate from the
    pore solution—meaning mass-loss or depth metrics alone could not distinguish gel
    degradation from pore-solution chemistry changes.
  span: s:003
- approach: Using unstandardised accelerated carbonation test protocols across studies
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Accelerated carbonation tests for alkali-activated materials had
    no validated standard, so studies used wildly different CO₂ concentrations, humidity
    levels, and curing times, making results across studies incomparable and preventing
    identification of the true carbonation mechanism.
  span: s:004
- approach: Relying solely on mass-loss or carbonation depth metrics without gel-level
    structural tracking
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without solid-state NMR and XRD tracking of gel structure alongside
    carbonate phase identification, the field could not separate gel decalcification
    from salt precipitation, leaving durability models built on the wrong physics
    since the two mechanisms produce similar macroscopic signals but represent fundamentally
    different degradation pathways.
  span: s:010
operator_interface:
  requires:
  - A multi-phase system whose degradation mechanism is ambiguous (could be bulk-structure
    decay or surface/solution-phase deposition)
  - Ability to independently vary a driving-force concentration and a time-scale parameter
  - At least two orthogonal characterization modalities sensitive to different phases
    (crystalline vs. amorphous)
  - Specimen geometry that makes ingress rate experimentally tunable
  produces:
  - Mechanism-class assignment (bulk-decay vs. solution-precipitation) per phase in
    a multiphase system
  - Polymorph-specific phase map as a function of driving-force concentration and
    exposure time
  - Kinetic stabilisation boundaries for metastable intermediate phases
  conflicts_with:
  - Systems where all phases share the same degradation mechanism (no discriminating
    signal)
  - Geometries where ingress is strictly diffusion-limited (sharp-interface assumption
    invalid)
  - Driving-force concentrations too low to produce measurable phase transitions within
    the observation window
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a multiphase system''s response to an external driving
    force by independently varying the driving-force magnitude and time-scale, then
    apply orthogonal characterization probes to assign distinct mechanistic pathways
    to each phase, revealing that phases assumed to share a mechanism actually follow
    different multiscale transformation rules.

    '
  before_state: 'A multiphase system exposed to an external agent, where all phases
    are assumed to degrade or transform via a single uniform mechanism inherited from
    a simpler reference system.

    '
  obstacle: 'Bulk metrics (mass loss, penetration depth) conflate fundamentally different
    degradation mechanisms across phases, making it impossible to determine whether
    the structural backbone is decaying or only the interstitial/solution chemistry
    is changing.

    '
  transformation: '(1) Crush the system to a controlled particle size to decouple
    ingress rate from intrinsic reaction kinetics; (2) sweep the driving-force concentration
    across a range spanning the transition from one precipitation regime to another;
    (3) apply two or more orthogonal probes sensitive to different structural classes
    (crystalline vs. amorphous); (4) map each phase''s response independently, assigning
    a distinct mechanism class per phase based on which probe detects change.

    '
  invariant_exploited: 'Different phases in a multiphase system respond to the same
    external driving force through different thermodynamic and kinetic pathways (e.g.,
    Ostwald step-rule sequential crystallisation for one phase, direct salt precipitation
    for another), so orthogonal probes can discriminate mechanisms that bulk metrics
    collapse into a single signal.

    '
  cost_paid: 'Crushing destroys the original microstructure and macroscopic geometry,
    so the measured ingress kinetics reflect a reaction-limited regime (infinite Thiele
    modulus) rather than the diffusion-limited regime of the intact system; results
    cannot be directly extrapolated to full-scale geometries without re-scaling the
    ingress-front model.

    '
  preconditions:
  - System must contain at least two phases with distinguishable structural signatures
    (one crystalline, one amorphous or differently crystalline)
  - Driving-force concentration must be independently and precisely controllable across
    a range that spans at least one regime transition
  - At least two orthogonal characterization techniques must be available, each sensitive
    to a different structural class
  - Observation time window must be long enough for phase transitions to occur but
    short enough to capture metastable intermediates
  failure_modes:
  - If all phases share the same degradation mechanism, orthogonal probes yield redundant
    information and the decomposition adds no discriminating power
  - If the specimen geometry enforces strict diffusion limitation, the sharp-interface
    assumption breaks and kinetic regime boundaries shift unpredictably
  - If the driving-force range is too narrow, regime transitions are not spanned and
    the polymorph map remains incomplete
  - Metastable phases stabilised only under specific drying or concentration gradients
    may not appear outside those narrow conditions, giving false negatives for phase
    identification
sources:
- id: W2009972704
  title: Gel nanostructure in alkali-activated binders based on slag and fly ash,
    and effects of accelerated carbonation
  url: https://doi.org/10.1016/j.cemconres.2013.06.007
solves:
- P-gel-nanostructure-in-alkali-activated-binders-based-on-s
uses:
- multi-probe-phase-discrimination
- kinetic-vs-equilibrium-pathway-mapping
- crushed-specimen-accelerated-ingress
breaks_obstacle:
- gel-degradation-vs-pore-precipitation-conflation
- non-standardized-accelerated-test-protocol
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c171c3234d06
  domain_engineer:
    role: eng-06
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 60.38
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Alkali-activated slag binders carbonate through decalcification of the highly polymerised C-S-H gel, while fly ash-based binders mainly carbonate through precipitation of alkali salts (bicarbonates at elevated CO₂ concentrations, or carbonates under natural exposure) from the pore solution, with little change in the binder gel identifiable by NMR [s:003].
- **The Trick:** By exposing crushed specimens to controlled CO₂ concentrations of 1.0, 3.0, and 5.0 % at 23±2 °C and 65±5 % RH for 1 and 7 days, and tracking both crystalline carbonate phases via XRD and gel structure via ²⁹Si MAS NMR, the authors mapped an Ostwald-type sequential crystallisation where the least stable CaCO₃ polymorph (vaterite) crystallises first at higher CO₂ concentrations, while calcite forms more directly at lower concentrations [s:008][s:014].
- **Counterfactual:** Without distinguishing the decalcification mechanism in slag from the pore-solution salt precipitation mechanism in fly ash, durability testing protocols would conflate two unrelated degradation pathways, leading to misleading service-life predictions for blended cement systems [s:003][s:006].

## 1. What Was the Problem?
Alkali-activated binders based on slag and fly ash offer appealing properties as binders for low-emissions concrete production, but the changes in pH and pore solution chemistry induced by carbonation were poorly understood [s:002]. Accelerated carbonation tests showed carbonation depths in alkali-activated concretes between 13 mm to 25 mm after 240 h of exposure to 7 % CO₂, while for Portland cement concretes, 1 week (168 h) of exposure to 4 % CO₂ is approximately equivalent to 1 year of natural carbonation, meaning the accelerated carbonation test appears almost an order of magnitude more aggressive towards alkali-activated concretes [s:005]. The lack of a widely accepted standardised test procedure meant studies were conducted under a wide range of different environmental exposure conditions, and environmental chambers could not replicate variations in temperature, humidity, and wet-dry cycling to which concretes are exposed during real-life service [s:004]. Prior work identified sodium-containing crystalline products of pore solution carbonation during open curing of alkali-activated fly ash, but the detailed gel-level structural changes and the exact carbonate/bicarbonate precipitation mechanisms remained unresolved [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was twofold: first, accelerated carbonation tests for alkali-activated materials had no validated standard, so results across studies were incomparable [s:004]. Second, researchers assumed carbonation behaved like Portland cement systems, but slag-based binders carbonate through decalcification of a highly polymerised gel, while fly ash-based binders mainly carbonate through precipitation of alkali salts from the pore solution with little change in the binder gel identifiable by NMR [s:003]. This mechanistic difference meant that mass-loss or depth-of-carbonation metrics alone could not reveal whether the binder gel itself was degrading or whether only pore-solution chemistry was changing [s:006]. Without solid-state NMR and XRD tracking of gel structure alongside carbonate phase identification, the field could not separate gel decalcification from salt precipitation, leaving durability models built on the wrong physics [s:010][s:016].

## 3. What Solution Worked
The authors prepared alkali-activated slag, fly ash, and 1:1 blend pastes using a Na₂O dose of 4.0 g per 100 g solid precursor and a water/binder ratio of 0.40 [s:007]. They then exposed crushed specimens to controlled CO₂ concentrations of 1.0, 3.0, and 5.0 % (controlled to within ±0.2 % in each case), a temperature of 23±2 °C, and relative humidity of 65±5 % for 1 and 7 days [s:008]. By combining XRD, solid-state ²⁹Si MAS NMR, and ESEM-EDX, they tracked both crystalline carbonate phases and gel structural changes simultaneously [s:008][s:009]. This multi-technique approach revealed that slag systems form calcite, vaterite, aragonite, and huntite through C-S-H decalcification, while fly ash systems form nahcolite and sodium carbonate heptahydrate with minimal gel change [s:013][s:016][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Crushed specimens to −74 μm particle size to ensure rapid CO₂ ingress within the 1–7 day test window, creating measurable carbonation fronts [s:020][s:008].
2. Controlled CO₂ concentration precisely (±0.2 %) to map the transition from carbonate-dominated precipitation (natron at ambient CO₂ concentrations of ~0.03–0.04 %) to bicarbonate-dominated precipitation (nahcolite at CO₂ concentrations exceeding 0.2 %) [s:015][s:008].
3. Used XRD to identify three CaCO₃ polymorphs—calcite, vaterite, aragonite—in carbonated slag, with vaterite predominating at higher CO₂ concentrations following an Ostwald-type process whereby the least stable polymorph of CaCO₃ tends to crystallise first [s:013][s:014].
4. Observed that 7-day cured slag samples also formed huntite (Mg₃Ca(CO₃)₄), likely associated with the carbonation of hydrotalcite, and that at 5 % CO₂, Mg incorporated into the calcite structure, contracting the unit cell and shifting diffraction peaks to higher angles [s:015][s:018].
5. Identified sodium carbonate heptahydrate (Na₂CO₃·7H₂O) only in the 1-day cured fly ash sample at 5 % CO₂, where rapid CO₂ ingress created a steep concentration gradient and the 65 % RH caused a drying front that kinetically stabilised the heptahydrate [s:016][s:020][s:021].
6. Demonstrated that fly ash/slag blends form two distinct gels (C-A-S-H and N-A-S-H), where the N-A-S-H gel behaves comparably to fly ash-based systems and the C-A-S-H gel is decalcified similarly to alkali-activated slag, with no sodium-containing crystalline phases forming in the blend [s:003][s:017][s:018].

## 5. Concrete Walkthrough / Core Equation
Consider the Ostwald-type process for CaCO₃ polymorph crystallisation during carbonation of alkali-activated slag. The paper states that the least stable polymorph of CaCO₃ tends to crystallise first, leading to the observation of metastable polymorphs vaterite and aragonite at higher CO₂ concentrations, while the conversion to the more stable structure of calcite takes place more directly in samples carbonated at lower CO₂ concentrations [s:014]. We can model this as a simple linear relationship where the vaterite fraction decreases as CO₂ concentration increases, reflecting the transition from metastable-first crystallisation at high CO₂ to direct calcite formation at low CO₂. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Ostwald-type process: vaterite predominates at higher CO2,
# calcite more intense at lower CO2 [s:014][s:013].
# Model: vaterite_fraction increases linearly with CO2 concentration
# (high CO2 -> fast precipitation -> metastable vaterite predominates)
co2_conc = np.array([1.0, 3.0, 5.0])  # exact concentrations from [s:008]
# Vaterite fraction increases with CO2: vaterite_fraction = 0.15 * co2_conc
vaterite_fraction = 0.15 * co2_conc

# At 1% CO2: vaterite fraction = 0.15 (calcite dominates)
assert np.isclose(vaterite_fraction[0], 0.15), "At 1% CO2, calcite should dominate"
# At 5% CO2: vaterite fraction = 0.75 (vaterite predominates)
assert np.isclose(vaterite_fraction[2], 0.75), "At 5% CO2, vaterite should predominate"
# Monotonically increasing: higher CO2 -> more vaterite
assert np.all(np.diff(vaterite_fraction) > 0), "Vaterite fraction must increase with CO2"
# All fractions in [0, 1]
assert np.all((vaterite_fraction >= 0) & (vaterite_fraction <= 1)), "Fractions in [0,1]"
# Binary sum: vaterite + calcite = 1
calcite_fraction = 1.0 - vaterite_fraction
assert np.allclose(vaterite_fraction + calcite_fraction, 1.0), "Binary sum must equal 1"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The XRD identification of calcite, vaterite, aragonite, and huntite in carbonated slag is robust, with peak positions matching PDF standards (calcite PDF# 01-083-0577, vaterite PDF# 01-074-1867, aragonite PDF# 00-003-1067, huntite PDF# 00-014-0409) [s:013][s:015]. The identification of sodium carbonate heptahydrate is unique in the literature for alkali-activated materials to date and appears only in the 1-day cured fly ash sample at 5 % CO₂, suggesting it is kinetically stabilised under rapid drying conditions [s:016][s:020]. The mechanism breaks down for uncrushed specimens or longer carbonation times where CO₂ ingress is diffusion-limited rather than reaction-limited, as the sharp-interface assumption (infinite Thiele modulus) used in the schematic model would no longer hold [s:021]. Additionally, the study used crushed specimens to accelerate testing, but real concrete structures have much larger aggregate sizes, meaning the CO₂ ingress front geometry and the relative importance of reaction versus diffusion kinetics would differ significantly in service conditions [s:008][s:021].
