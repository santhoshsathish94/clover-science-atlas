---
schema_version: '2.1'
id: PMC-4416404
kind: solved_problem
title: Randomized Trial of Peanut Consumption in Infants at Risk for Peanut Allergy
year: 2015
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c5a6ccdad0823be0cc4412b5a9b755106d92868e2403402c9216a66b669d8c43
one_sentence_insight: Early sustained oral peanut exposure in high-risk infants reduces
  peanut allergy prevalence by 70–86% compared to continued avoidance.
the_trick: The LEAP trial inverted the prevailing avoidance paradigm by testing whether
  deliberate early oral introduction of peanut protein (≥6 g/week) from 4–11 months
  of age could induce oral tolerance before allergic sensitization became established.
  This hypothesis was grounded in the epidemiological observation that peanut allergy
  was ten times higher in UK Jewish children who avoided peanuts versus Israeli children
  who consumed them from approximately 7 months of age.
counterfactual: Without the inversion from avoidance to active consumption, the trial
  would have merely confirmed that allergen elimination fails to prevent IgE-mediated
  allergy—a result already known but never rigorously tested in a properly powered
  RCT. The avoidance group's worsening sensitization markers (increasing wheal sizes,
  rising IgE, declining IgG4:IgE ratios) would have remained an unexplained observation
  rather than a mechanistic confirmation that avoidance actively promotes allergy.
enabling_conditions:
- Properly powered randomized controlled trial with 640 high-risk infants stratified
  by skin-prick test results (0 mm vs. 1–4 mm wheal)
- Epidemiological signal from UK versus Israeli Jewish children showing 10× allergy
  difference correlating with peanut introduction timing
- Oral food challenge as blinded primary outcome at 60 months, mitigating open-label
  design limitations
- Objective adherence verification via bed-dust peanut measurements (median 91.1 µg/g
  consumption vs. 4.1 µg/g avoidance)
- Sustained intervention duration from 4–11 months through 60 months allowing tolerance
  induction to consolidate
problem_structure:
  objects: High-risk infants (severe eczema, egg allergy, or both) aged 4–11 months,
    stratified by skin-prick test wheal size (0 mm vs. 1–4 mm), assigned to binary
    peanut consumption or avoidance intervention over 56 months.
  unknown: Causal effect of early oral peanut exposure on peanut allergy prevalence
    at 60 months, measured by double-blind placebo-controlled oral food challenge,
    in both non-sensitized (primary prevention) and sensitized (secondary prevention)
    subpopulations.
  constraints: Participants must be 4–11 months old with severe eczema, egg allergy,
    or both; skin-prick wheal must be ≤4 mm; baseline oral food challenge must be
    negative; open-label intervention design with blinded outcome assessment; sustained
    consumption ≥6 g peanut protein per week required for intervention validity.
  objective: Demonstrate statistically significant reduction in peanut allergy prevalence
    at 60 months in the consumption group versus the avoidance group, with relative
    risk reduction quantified per skin-prick stratum.
  regime: Moderate-sample randomized trial (N=640) in a pediatric high-risk population
    with 98.4% retention over 56 months, operating in the regime where peanut allergy
    prevalence is 1.4–3.0% in the general population but substantially elevated in
    the target cohort.
  invariants: Peanut allergy once established is rarely outgrown, making prevention
    the only viable strategy; IgE-mediated sensitization is the mechanistic pathway;
    IgG4:IgE ratio serves as a proxy marker for tolerance versus sensitization trajectory.
failed_attempts:
- approach: Allergen avoidance guidelines (UK 1998, US 2000) recommending exclusion
    of peanuts from high-risk infants' diets
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Studies eliminating food allergens from the diet consistently failed
    to show that elimination prevented IgE-mediated food allergy, and the avoidance
    strategy had never been validated in a properly powered randomized trial, leading
    to withdrawal of recommendations in 2008.
  span: s:005
- approach: Maternal dietary exclusion during pregnancy and lactation for high-risk
    women
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Guidelines recommended excluding allergenic foods from the diets
    of high-risk infants and their mothers during pregnancy and lactation, but this
    practice had no evidence of efficacy and could not be isolated from confounding
    factors in observational data.
  span: s:005
- approach: Oral immunotherapy in older children with established peanut allergy
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Oral immunotherapy studies in older children with established allergies
    showed promise during treatment but most children lost tolerance within months
    of stopping therapy, indicating the approach operated in the wrong regime—after
    sensitization was already established rather than preventing it.
  span: s:007
- approach: Single prior human study attempting oral tolerance induction with egg
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: A single prior human study attempted oral tolerance induction with
    egg but lacked statistical power to draw definitive conclusions, leaving the hypothesis
    of early oral exposure untested at scale.
  span: s:007
operator_interface:
  requires:
  - A high-risk subpopulation identifiable by objective baseline biomarker (e.g.,
    skin-prick wheal size) enabling stratified randomization
  - A prevailing clinical convention (avoidance/deferral) that has never been tested
    in a powered RCT
  - A blinded, gold-standard primary outcome assessor independent of the open-label
    intervention arm
  - Sustained intervention duration spanning the full risk window (not a short-term
    surrogate)
  produces:
  - Stratified relative risk reduction with absolute risk reduction per stratum, validated
    by worst-case imputation
  - Immunological corroboration (biomarker trajectory divergence between arms) supporting
    mechanistic plausibility
  - Objective adherence validation decoupled from self-report
  conflicts_with:
  - Populations with baseline biomarker values exceeding the safety threshold (e.g.,
    very large wheals) where the intervention itself may trigger adverse events
  - Settings where the intervention cannot be sustained over the full risk window
    (adherence collapse)
  - Subpopulations where a non-trivial fraction already has established disease at
    baseline, making primary-prevention logic inapplicable
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Randomized parallel-arm trial that inverts a prevailing but untested
    clinical convention by assigning a high-risk population to receive the hypothesized
    protective exposure versus the conventional withholding, with stratification by
    a baseline biomarker, to establish causal direction of a prevention strategy.

    '
  before_state: 'A prevailing clinical convention (withholding a specific exposure)
    is widely followed but has never been validated in a properly powered randomized
    trial; the convention may be actively harmful, but this is unknown.

    '
  obstacle: 'The dominant strategy (avoidance/withholding) persists by default without
    causal evidence; epidemiological correlations suggest harm but cannot establish
    causation due to confounding; no prior RCT has been powered to detect a prevention
    effect in the target high-risk population.

    '
  transformation: '(1) Identify a high-risk subpopulation via objective baseline biomarker
    stratification. (2) Randomize within strata to sustained exposure vs. sustained
    withholding of the hypothesized protective factor. (3) Measure a blinded gold-standard
    outcome at a fixed endpoint spanning the full risk window. (4) Validate adherence
    with an objective independent biomarker. (5) Confirm robustness via worst-case
    imputation.

    '
  invariant_exploited: 'The epidemiological observation that exposure frequency inversely
    correlates with disease incidence across populations with similar genetic ancestry
    but different environmental exposures provides the causal hypothesis; randomization
    within biomarker strata ensures exchangeability, allowing the observed risk difference
    to be attributed to the exposure rather than confounders.

    '
  cost_paid: 'Open-label intervention (no placebo for the exposure vehicle) introduces
    performance bias, partially mitigated by blinded outcome assessment; long follow-up
    duration (multi-year) incurs high attrition risk; exclusion of extreme-baseline-biomarker
    individuals limits generalizability; sustained adherence burden on participants.

    '
  preconditions:
  - A high-risk population identifiable by a validated objective baseline biomarker
    (enabling stratification)
  - A prevailing clinical convention that has never been tested in a powered RCT (leaving
    causal direction unknown)
  - A blinded, gold-standard primary outcome assessor independent of the intervention
    assignment
  - Intervention must be sustainably deliverable over the full risk window to the
    target population
  - The hypothesized protective exposure must have a plausible mechanistic pathway
    supported by prior observational or immunological evidence
  failure_modes:
  - If the baseline biomarker threshold excludes a large fraction of the target population,
    generalizability collapses
  - If adherence to the sustained intervention drops below a critical threshold, the
    intention-to-treat estimate dilutes toward null
  - If the prevailing convention is actually protective (i.e., the hypothesis is wrong),
    the trial actively harms the intervention arm
  - If the blinded outcome assessor is unblinded in practice (e.g., visible side effects
    of the intervention), outcome bias inflates the effect estimate
  - If the risk window is shorter than the intervention duration, the intervention
    may miss the critical susceptibility period
sources:
- id: PMC-4416404
  title: Randomized Trial of Peanut Consumption in Infants at Risk for Peanut Allergy
  url: https://doi.org/10.1056/nejmoa1414850
solves:
- P-randomized-trial-of-peanut-consumption-in-infants-at-ris
uses:
- randomized-controlled-parallel-arm-assignment
- stratified-randomization-by-baseline-biomarker
- blinded-adjudicated-primary-outcome
- worst-case-imputation-sensitivity-analysis
- objective-adherence-biomarker-validation
breaks_obstacle:
- untested-clinical-convention-maintained-by-default
- absence-of-powered-rct-for-prevention-strategy
- epidemiological-clue-requires-rigorous-causal-verification
depends_on: []
combines_with:
- PMC-4356534
- PMC-4569751
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 57.53
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Randomly assigning 640 high-risk infants (severe eczema, egg allergy, or both) to consume or avoid peanuts from 4–11 months of age until 60 months showed that early sustained peanut consumption reduced peanut allergy prevalence by 86.1% in skin-prick-test-negative infants (1.9% vs. 13.7%) and by 70.0% in skin-prick-test-positive infants (10.6% vs. 35.3%) [s:003][s:018][s:019].
- **The Trick:** Instead of testing whether allergen avoidance prevents allergy—a strategy that had been standard practice since 1998 UK and 2000 US guidelines but had never been shown to work—the LEAP trial inverted the hypothesis: early oral exposure to peanut protein (≥6 g/week) could induce oral tolerance, mirroring the epidemiological observation that peanut allergy was 10× higher in UK Jewish children who avoided peanuts versus Israeli children who ate them from ~7 months [s:005][s:006][s:011].
- **Counterfactual:** Had the avoidance strategy been effective, the avoidance group would have shown lower allergy rates at 60 months; instead, avoidance was associated with significantly larger skin-prick wheals, higher peanut-specific IgE, and lower IgG4:IgE ratios, confirming that deliberate avoidance actively promoted allergic sensitization rather than preventing it [s:026][s:027][s:035].

## 1. What Was the Problem?
Peanut allergy prevalence in Western countries had doubled over the preceding decade, reaching 1.4–3.0% of children, and was emerging in Africa and Asia [s:001][s:004]. It is the leading cause of anaphylaxis and death from food allergy, imposing substantial psychosocial and economic burdens [s:004]. Critically, peanut allergy develops early in life and is rarely outgrown, making prevention the only viable strategy [s:005]. Infants with severe eczema, egg allergy, or both represent the highest-risk population, yet clinical guidelines from 1998 (UK) and 2000 (US) recommended excluding allergenic foods from their diets—a practice with no evidence of efficacy [s:005][s:010]. The LEAP trial targeted exactly this population: 640 infants aged 4–11 months with severe eczema, egg allergy, or both, stratified by skin-prick test results (wheal 0 mm vs. 1–4 mm) [s:002][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The dominant clinical paradigm from 1998–2008 was allergen avoidance: guidelines recommended excluding peanuts from the diets of high-risk infants and their mothers during pregnancy and lactation [s:005]. However, studies eliminating food allergens from the diet consistently failed to show that elimination prevented IgE-mediated food allergy, leading to the withdrawal of avoidance recommendations in 2008 [s:005]. Oral immunotherapy studies in older children with established allergies showed promise but most children lost tolerance within months of stopping therapy [s:007]. The fundamental bottleneck was the absence of a properly powered randomized trial testing whether early oral introduction could prevent allergy before sensitization became established—primary prevention in non-sensitized infants and secondary prevention in already-sensitized infants [s:007][s:008]. A single prior human study attempted oral tolerance induction with egg but lacked statistical power [s:007]. The epidemiological clue—that peanut allergy was 10× higher in UK versus Israeli children of similar ancestry, correlating with differential peanut introduction timing—provided the hypothesis but required rigorous RCT verification [s:006].

## 3. What Solution Worked
The LEAP trial randomized 640 high-risk infants (4–11 months old, severe eczema/egg allergy) into two cohorts based on skin-prick test results: negative (no wheal) and positive (1–4 mm wheal) [s:002][s:010]. Within each cohort, infants were assigned to either consume peanut (≥6 g peanut protein/week via Bamba snack or peanut butter until 60 months) or avoid peanut entirely until 60 months [s:011]. The primary outcome—peanut allergy at 60 months assessed by oral food challenge—showed that in the skin-prick-negative cohort, allergy prevalence was 1.9% in the consumption group versus 13.7% in the avoidance group (absolute risk reduction 11.8 percentage points, P<0.001) [s:018]. In the skin-prick-positive cohort, allergy prevalence was 10.6% versus 35.3% (absolute risk reduction 24.7 percentage points, P=0.004) [s:019]. The intervention was effective for both primary prevention (non-sensitized: 1.0% vs. 6.0%, P=0.008) and secondary prevention (sensitized: 6.8% vs. 33.1%, P<0.001) [s:021]. No deaths occurred, and there were no significant differences in serious adverse events between groups [s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Early oral exposure induces tolerance rather than sensitization.** Infants consuming peanut from 4–11 months of age developed significantly higher peanut-specific IgG and IgG4 levels over time, with IgG4:IgE ratios increasing up to 30 months in the consumption group but remaining relatively constant in the avoidance group [s:027]. This immunologic profile mirrors changes seen in successful allergen immunotherapy [s:033].
2. **Avoidance drives allergic sensitization.** In the avoidance group, wheal sizes on skin-prick testing increased significantly from baseline, and participants who became allergic showed more pronounced wheal enlargement and higher peanut-specific IgE levels over time [s:026]. All avoidance-group participants with peanut-specific IgE >10.0 kU/L at month 60 were allergic, regardless of IgG4 level [s:028].
3. **IgG4 is associated with protection.** Elevated IgG4 levels in the avoidance group were associated with absence of allergic reaction unless IgE was very high, suggesting IgG4 plays a protective role—though the study notes this association does not establish clinical causality [s:033].
4. **The dual allergen exposure hypothesis is supported.** Early skin exposure (without oral consumption) leads to sensitization, while early oral exposure leads to tolerance; the LEAP results confirm that oral introduction prevents allergy in both non-sensitized and sensitized high-risk infants [s:034].
5. **Sustained consumption is required.** The consumption group maintained a median weekly intake of 7.7 g peanut protein in the first 2 years, corroborated by bed-dust peanut measurements (median 91.1 µg/g in consumption vs. 4.1 µg/g in avoidance) [s:022].

## 5. Concrete Walkthrough / Core Equation
We verify the **relative risk reduction (RRR)** formula reported in the LEAP trial. RRR is defined as (Risk_control − Risk_treatment) / Risk_control, which equals the absolute risk reduction divided by the control-group risk [d:toy_check]. For the skin-prick-negative cohort: control (avoidance) risk = 13.7%, treatment (consumption) risk = 1.9%, yielding RRR = (13.7 − 1.9) / 13.7 = 11.8 / 13.7 ≈ 0.8613, matching the paper's stated 86.1% relative reduction [s:018]. For the skin-prick-positive cohort: control risk = 35.3%, treatment risk = 10.6%, yielding RRR = (35.3 − 10.6) / 35.3 = 24.7 / 35.3 ≈ 0.6997, matching the paper's stated 70.0% relative reduction [s:019].

```python
# [d:toy_check]
import numpy as np

# LEAP trial: relative risk reduction verification
# Skin-prick-negative cohort (s:018)
risk_avoid_neg = 13.7  # percent
risk_consume_neg = 1.9  # percent
arr_neg = risk_avoid_neg - risk_consume_neg  # absolute risk reduction
rrr_neg = arr_neg / risk_avoid_neg
assert np.isclose(rrr_neg, 0.861, atol=0.001), f"RRR neg: {rrr_neg}"

# Skin-prick-positive cohort (s:019)
risk_avoid_pos = 35.3  # percent
risk_consume_pos = 10.6  # percent
arr_pos = risk_avoid_pos - risk_consume_pos
rrr_pos = arr_pos / risk_avoid_pos
assert np.isclose(rrr_pos, 0.700, atol=0.001), f"RRR pos: {rrr_pos}"

# Verify absolute risk reductions match paper
assert np.isclose(arr_neg, 11.8, atol=0.05), f"ARR neg: {arr_neg}"
assert np.isclose(arr_pos, 24.7, atol=0.05), f"ARR pos: {arr_pos}"
```

## 6. Verification & Where It Breaks
The trial achieved a 98.4% retention rate with 617 of 640 participants (96.4%) assessed by oral food challenge at 60 months—the most stringent determination of food allergy [s:031]. Worst-case imputation analysis (assuming all missing consumption-group participants were allergic and all missing avoidance-group participants were non-allergic) confirmed the main results [s:020][s:038]. Adherence was validated both by food-frequency questionnaires and by objective bed-dust peanut measurements [s:022][s:031]. However, the study has important limitations: it was open-label with no placebo for the Bamba snack, partially mitigated by blinded oral food challenges as the primary outcome [s:009][s:032]. The study excluded low-risk infants and those with large skin-prick wheals (>4 mm), meaning 9.1% of screened infants (76 of 834) were excluded, and the safety of early peanut consumption in that population remains unknown [s:030][s:032]. Seven participants assigned to consumption had a positive baseline food challenge and could not consume peanut, indicating the intervention is not universally feasible even among eligible infants [s:024][s:030]. Finally, whether protection persists after cessation of peanut consumption remains under investigation in the LEAP-On follow-up study (NCT01366846) [s:035].
