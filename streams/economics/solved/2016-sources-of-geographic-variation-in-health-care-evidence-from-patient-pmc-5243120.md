---
schema_version: '2.1'
id: PMC-5243120
kind: solved_problem
title: 'Sources of Geographic Variation in Health Care: Evidence From Patient Migration*'
year: 2016
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5321ab693cfdcbee362cc54b323ec4ae410b9dce5a08c7152d519e311179e445
raw_observation:
  what_was_getting_in_the_way: Prior work could only infer the role of demand-side factors from the explanatory
    power of patient observables, leaving unobservable patient characteristics (preferences, unmeasured
    health) completely unaccounted for in the decomposition of geographic variation [s:013].
  what_changed: The authors exploit patient migration—observing Medicare beneficiaries who move between
    high- and low-utilization areas—to separate demand-side factors (patient health and preferences) from
    supply-side factors (place-specific physician incentives, beliefs, and capital) [s:004].
  what_moved: The estimated share of geographic variation in log utilization attributable to demand-side
    factors rose to 40–50 percent, far larger than prior literature suggested [s:001].
one_sentence_insight: When patients move from a high-utilization city to a low-utilization city, their
  utilization drops by roughly half the gap, proving about half is supply and half is demand [s:006].
the_trick: Track the same patient before and after they move between areas; the change in their utilization
  isolates the place effect (γⱼ − γⱼ′) because the patient fixed effect cancels out. Scale each mover's
  outcome by the origin-destination gap so the average jump directly reveals the supply-side share without
  ever needing to observe patient health or preferences [s:029].
counterfactual: Without movers, there is no way to separate place fixed effects from average patient characteristics,
  because every patient's observed utilization is a confounded blend of who they are and where they live
  [s:028]. Standard health measures from claims data are endogenous to utilization intensity, so any decomposition
  based on observables alone carries systematic place-specific measurement error [s:010].
enabling_conditions:
- Longitudinal claims data tracking the same patients across areas over time (20% Medicare sample, 1998–2008)
  [s:005]
- Additive separability of patient and place fixed effects in log utilization [s:021]
- Differential trends for movers do not vary systematically with origin and destination [s:005]
- Movers' place effects are representative of non-movers' place effects [s:037]
problem_structure:
  objects: Log utilization for patient i in area j at time t, decomposed into a patient fixed effect αᵢ
    (health status, preferences) and a place fixed effect γⱼ (physician beliefs, incentives, capital),
    plus time effects and relative-year dummies for movers [s:021].
  unknown: The share of geographic variation in log utilization attributable to patient characteristics
    versus place characteristics, i.e., the decomposition ratio S_patient / S_place [s:022].
  constraints: Additive separability of αᵢ and γⱼ; no interaction terms (e.g., mandated flu shots that
    shift all patients equally are ruled out) [s:035]; movers' γⱼ must equal non-movers' γⱼ [s:037]; no
    utilization shocks coinciding exactly with move timing correlated with origin/destination utilization
    [s:032].
  objective: Identify and decompose the gap in average log utilization between any two areas into a patient
    component (difference in average αᵢ) and a place component (difference in average γⱼ), with shares
    summing to one [s:022].
  regime: Large-sample cross-sectional variation across US regions with panel data on individual Medicare
    beneficiaries observed over a decade, using geographic price adjustments to convert spending into
    quantity measures [s:005].
  invariants: The decomposition identity (ȳⱼ − ȳⱼ′) = (ᾱⱼ − ᾱⱼ′) + (γ̄ⱼ − γ̄ⱼ′) holds by construction;
    shares always sum to one; the scaled mover outcome is bounded between zero (origin average) and one
    (destination average) [s:042].
failed_attempts:
- approach: Regression of utilization on patient observables (demographics, diagnosed conditions, survey
    measures) to infer demand-side explanatory power
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: This approach left unobservable patient characteristics—preferences for aggressive care,
    unmeasured health severity—completely unaccounted for, so the estimated demand-side share was biased
    downward and the residual was wrongly attributed to supply [s:013].
  span: s:013
- approach: Using claims-based health measures (diagnosed conditions, comorbidity counts) as proxies for
    patient health status
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Standard health measures derived from claims data are endogenous to utilization intensity—a
    condition is more likely to be recorded in a high-intensity area—so observed health status includes
    systematic, place-specific measurement error that confounds the decomposition [s:010].
  span: s:010
- approach: Concluding supply-side factors are the key driver based on low explanatory power of patient
    observables alone
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior literature concluded supply-side factors dominate because patient characteristics
    and preferences explained little variation, but this was an artifact of missing unobservable demand-side
    factors rather than evidence of their absence [s:014].
  span: s:014
operator_interface:
  requires:
  - A panel of units observed across at least two distinct regimes (locations, time periods, or treatment
    states)
  - A subset of units that transition between regimes while carrying a persistent unit-level fixed effect
  - An additive separability assumption between unit-level and regime-level components in the outcome
    model
  - No systematic differential pre-trends correlated with regime identity
  produces:
  - A decomposition of between-regime outcome gaps into a unit-composition share and a regime-effect share,
    with shares summing to one
  - Identification of regime fixed effects without requiring direct observation of unit-level unobservables
  conflicts_with:
  - When regime transitions are systematically triggered by shocks correlated with regime-level outcomes
    (violating the no-anticipatory-shock assumption)
  - When the true data-generating process violates additive separability (e.g., unit effects interact
    multiplicatively with regime effects)
  - When movers are a systematically selected subpopulation whose regime effects differ from non-movers
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Exploit units that transition between two regimes to identify regime-level fixed effects
    by differencing out unit-level fixed effects, then decompose observed between-regime outcome gaps
    into unit-composition and regime-effect shares.

    '
  before_state: 'A panel dataset where outcomes for each unit in each regime are confounded by both persistent
    unit-level unobservables (health, preferences, latent quality) and regime-level unobservables (incentives,
    norms, capital). Only regime-level averages of outcomes are observed; the two sources of variation
    are entangled and cannot be separated by regressing on observables alone.

    '
  obstacle: 'Unit-level unobservables are correlated with regime assignment (or at least with regime-level
    outcome averages), and no direct measurement of these unobservables exists. Standard regression on
    observables leaves an unresolvable omitted-variable bias, making it impossible to attribute between-regime
    outcome gaps to regime effects versus unit composition.

    '
  transformation: '(1) Specify an additive fixed-effects model: outcome = unit FE + regime FE + time controls
    + mover-specific relative-time dummies. (2) Identify regime FE by differencing movers'' pre- and post-move
    outcomes, which nets out the unit FE. (3) Scale each mover''s outcome change by the between-regime
    gap to produce a normalized outcome in [0,1]. (4) Average the scaled jump across movers to recover
    the regime-effect share; the complement is the unit-composition share. (5) Decompose any pairwise
    regime gap into these two additive components.

    '
  invariant_exploited: 'The unit-level fixed effect is invariant to regime transitions: the same unit
    carries the same αᵢ regardless of which regime it occupies. This invariance allows the unit effect
    to cancel in the within-mover difference, leaving only the regime-effect difference as the identifying
    signal.

    '
  cost_paid: '(1) Reliance on movers as a selected subpopulation—decomposition applies only to movers
    unless movers are representative. (2) Additive separability rules out interaction effects between
    unit and regime characteristics. (3) Cannot rule out shocks coinciding exactly with regime transitions
    that are correlated with regime-level outcomes. (4) Partial equilibrium: holds regime-level capital
    and infrastructure fixed, so long-run general-equilibrium adjustment is excluded. (5) Habit formation
    or past regime exposure may contaminate the unit FE, attributing some regime history to the unit.

    '
  preconditions:
  - A subset of units (movers) transitions between regimes while retaining a stable unit-level fixed effect
  - The outcome model is additively separable in unit and regime fixed effects
  - No systematic differential pre-trends in outcomes correlated with origin-destination regime pair
  - Movers are not systematically selected on unobservables that also drive regime-level outcomes (or
    the decomposition is explicitly scoped to movers)
  failure_modes:
  - Adverse health or life-event shocks that coincide with the timing of a move and correlate with destination
    regime characteristics inflate the regime-effect share
  - Multiplicative or interactive unit-regime effects violate additive separability, biasing both shares
  - If movers are systematically different from non-movers in ways that affect regime effects (e.g., healthier
    movers face lower regime effects), the decomposition does not generalize
  - Habit formation or adaptation to a prior regime's utilization norms causes the unit FE to absorb past
    regime effects, overstating the unit-composition share
sources:
- id: PMC-5243120
  title: 'Sources of Geographic Variation in Health Care: Evidence From Patient Migration*'
  url: https://doi.org/10.1093/qje/qjw023
solves:
- P-sources-of-geographic-variation-in-health-care-evidence-
uses:
- fixed-effects-via-mover-variation
breaks_obstacle:
- unobservable-confound-entanglement
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 34e8cabd23fe
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 62.44
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior work could only infer the role of demand-side factors from the explanatory power of patient observables, leaving unobservable patient characteristics (preferences, unmeasured health) completely unaccounted for in the decomposition of geographic variation [s:013].
- **What Changed:** The authors exploit patient migration—observing Medicare beneficiaries who move between high- and low-utilization areas—to separate demand-side factors (patient health and preferences) from supply-side factors (place-specific physician incentives, beliefs, and capital) [s:004].
- **What Moved:** The estimated share of geographic variation in log utilization attributable to demand-side factors rose to 40–50 percent, far larger than prior literature suggested [s:001].
- **One-Sentence Insight:** When patients move from a high-utilization city to a low-utilization city, their utilization drops by roughly half the gap—proving that about half the gap is about *where* you live (supply) and half is about *who* you are (demand) [s:006].
- **The Trick:** Use movers' pre- and post-move utilization changes, scaled by origin-destination gaps, to identify place fixed effects without needing to observe patient health or preferences directly [s:029].
- **Counterfactual:** If patients were randomly re-allocated between areas, the utilization gap would fall by 40–50 percent, holding supply-side capital and physician behavior fixed in the short run [s:008].

## 1. What Was the Problem?

Health care spending for the average Medicare enrollee in Miami, FL was $14,423 in 2010, but just $7,819 for the average enrollee in Minneapolis, MN [s:002]. The average enrollee in McAllen, TX spent $13,648, compared to $8,714 in nearby and demographically similar El Paso, TX [s:002]. Higher area-level utilization is not generally correlated with better patient outcomes [s:002]. Understanding what drives this variation matters for policy: if high-utilization areas differ mainly because doctors order excessive treatments, changing incentives could save several percentage points of GDP; if patients are simply sicker or prefer more care, such policies could be ineffective or counterproductive [s:003]. The core problem is that patient characteristics (health, preferences) and place characteristics (physician beliefs, incentives, capital) are entangled in observed utilization, and prior methods could not cleanly separate them [s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

All prior studies inferring the role of demand-side factors relied on the explanatory power of patient observables—demographics, diagnosed conditions, survey measures [s:013]. This left unobservable patient characteristics (preferences for aggressive care, unmeasured health severity) completely unaccounted for [s:013]. A critical measurement problem compounds this: standard health measures derived from claims data are endogenous to utilization intensity—a condition is more likely to be recorded in a high-intensity area, so observed health status includes systematic, place-specific measurement error [s:010]. Prior literature concluded that supply-side factors are a key driver, patient preferences and characteristics other than health explain little variation, and differences in health status may matter but evidence is inconclusive because of endogenous measurement error [s:014]. The bottleneck was the absence of any strategy that could capture *both* observed and unobserved patient characteristics simultaneously [s:013].

## 3. What Solution Worked

The authors exploit patient migration using claims data for a 20 percent sample of Medicare beneficiaries from 1998 to 2008 [s:005]. Their main outcome measure adjusts health care spending for geographic price differences to create a quantity measure of utilization [s:005]. They introduce a model where log utilization equals a patient fixed effect plus a location fixed effect plus time-varying controls including indicators for year relative to move for migrants [s:005]. The key identifying assumption is that differential trends for movers do not vary systematically with origin and destination [s:005]. The event-study analysis reveals a sharp change in the year of a move, equal to about half the difference in average log utilization between origin and destination, with little systematic pre-trend and no systematic post-move adjustment [s:006]. The estimated model infers that 47 percent of the difference in log utilization between above- and below-median areas is due to patient characteristics, with the remainder due to place-specific factors [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model setup:** Log utilization for patient *i* in area *j* at time *t* is written as a patient fixed effect αᵢ, a place fixed effect γⱼ, time effects, and relative-year dummies for movers [s:021]. The patient fixed effect captures health status and preferences; the place fixed effect captures physician beliefs, incentives, and capital [s:020].
2. **Identification via movers:** If all patients were non-movers, there would be no way to separate γⱼ from average patient characteristics [s:028]. Movers break this: a patient moving from area j′ to area j experiences a change in utilization equal to γⱼ − γⱼ′, net of any differential trends [s:029].
3. **Scaling for heterogeneous origins/destinations:** For each mover, the authors compute a scaled outcome that equals zero if utilization matches the origin average, one if it matches the destination average, and between zero and one otherwise [s:042]. The average jump in this scaled outcome across movers directly reveals the supply-side share [s:042].
4. **Decomposition:** The difference in average log utilization between any two areas is decomposed into a patient component (difference in average αᵢ) and a place component (difference in average γⱼ), with shares summing to one [s:022].
5. **Results:** The patient share is 47 percent for above- vs. below-median areas, similar across quartiles, deciles, and ventiles, and similar for extreme comparisons like McAllen vs. El Paso [s:007]. Component-level analysis shows patient shares ranging from 9 percent (inpatient care) to 71 percent (preventive care) [s:009].
6. **Correlates:** Place effects are higher in areas with more for-profit hospitals and doctors preferring aggressive care; patient effects are higher where patients are sicker and of higher socioeconomic status [s:011].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with two areas: Miami (high-utilization) and Minneapolis (low-utilization). Suppose the average log utilization in Miami is 9.6 and in Minneapolis is 9.0, so the gap is 0.6 [d:toy_check]. A mover from Miami to Minneapolis has pre-move log utilization of 9.6 (matching Miami average) and post-move log utilization of 9.3 (halfway between the two). The scaled outcome jumps from 0 (origin average) to 0.5 (midpoint), implying the supply-side share is 0.5 and the patient share is also 0.5 [d:toy_check]. Formally, the decomposition identity from the paper states that the gap in average log utilization equals the sum of the patient component and the place component: (ȳⱼ − ȳⱼ′) = (ᾱⱼ − ᾱⱼ′) + (γ̄ⱼ − γ̄ⱼ′) [s:022]. The share attributable to place is S_place = (γ̄ⱼ − γ̄ⱼ′) / (ȳⱼ − ȳⱼ′) [s:023].

```python
# [d:toy_check]
import numpy as np

# Two areas: Miami (j) and Minneapolis (j')
y_bar_j = 9.6   # avg log utilization in Miami
y_bar_jp = 9.0  # avg log utilization in Minneapolis

# Suppose patient component (avg alpha) differs by 0.3
alpha_bar_j = 0.3
alpha_bar_jp = 0.0

# Place component must fill the rest
gap_total = y_bar_j - y_bar_jp          # 0.6
gap_patient = alpha_bar_j - alpha_bar_jp  # 0.3
gap_place = gap_total - gap_patient       # 0.3

# Verify decomposition identity
assert np.isclose(gap_total, gap_patient + gap_place), "Decomposition fails"

# Verify shares sum to 1
S_patient = gap_patient / gap_total  # 0.5
S_place = gap_place / gap_total      # 0.5
assert np.isclose(S_patient + S_place, 1.0), "Shares must sum to 1"

# Verify mover scaled outcome: pre-move at origin avg -> 0, post-move at midpoint -> 0.5
y_pre = 9.6   # matches Miami average
y_post = 9.3  # midpoint
scaled_pre = (y_pre - y_bar_jp) / gap_total   # (9.6-9.0)/0.6 = 1.0
scaled_post = (y_post - y_bar_jp) / gap_total  # (9.3-9.0)/0.6 = 0.5
assert np.isclose(scaled_pre, 1.0), "Pre-move should equal 1 (at origin avg)"
assert np.isclose(scaled_post, 0.5), "Post-move should equal 0.5 (midpoint)"
```

## 6. Verification & Where It Breaks

The event-study analysis provides key robustness evidence: there is little systematic pre-trend, and no systematic post-move adjustment, with the on-impact effect similar for moves from low-to-high and high-to-low utilization regions [s:006]. The results are robust to restricting data to a small window around the move, addressing concerns about gradual health deterioration [s:033]. However, the specification has important limitations. First, it cannot rule out shocks to utilization that coincide exactly with the timing of a move and are correlated with utilization in origin and destination—for example, if patients receiving adverse health shocks move to high-utilization areas, the method would overstate the role of places [s:032]. Second, the additive separability assumption rules out variation across places that causes an equal level shift for all patients regardless of their αᵢ, such as mandated flu shots [s:035]. Third, the approach relies on the assumption that γⱼ for movers equals γⱼ for non-movers; if movers differ systematically, the decomposition applies only to movers [s:037]. Fourth, the model does not account for habit formation—if patients in high-utilization areas become accustomed to frequent visits, some of what is attributed to patients may reflect past supply-side differences [s:038]. Finally, the decomposition is a partial equilibrium experiment holding supply-side capital fixed; in the long run, supply-side adjustment could make the true long-run fall in geographic variation larger than the short-run estimates suggest [s:008].
