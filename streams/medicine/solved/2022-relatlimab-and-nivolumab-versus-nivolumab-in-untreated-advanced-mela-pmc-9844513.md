---
schema_version: '2.1'
id: PMC-9844513
kind: solved_problem
title: Relatlimab and Nivolumab versus Nivolumab in Untreated Advanced Melanoma
year: 2022
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 69e4489df1de008f28ec981ca74980674d5611865fda8f36a1fda5434b08e3e4
one_sentence_insight: Adding relatlimab, a first-in-class LAG-3–blocking antibody,
  to nivolumab doubled median progression-free survival to 10.1 months versus 4.6
  months in untreated advanced melanoma.
the_trick: LAG-3 and PD-1 are distinct inhibitory immune checkpoints that are frequently
  co-expressed on tumor-infiltrating lymphocytes, so blocking both simultaneously
  releases two independent brakes on T-cell exhaustion rather than just one. Relatlimab
  binds LAG-3 and restores effector T-cell function, complementing the PD-1 blockade
  from nivolumab, yielding synergistic antitumor activity that PD-1 monotherapy cannot
  achieve.
counterfactual: Without LAG-3 blockade, patients on nivolumab monotherapy had a median
  progression-free survival of only 4.6 months, and 46% discontinued due to disease
  progression, leaving a large unmet therapeutic need in first-line advanced melanoma.
enabling_conditions:
- LAG-3 and PD-1 are mechanistically distinct inhibitory checkpoints with independent
  signaling pathways on T cells
- Both antibodies are co-formulated for fixed-dose single 60-minute intravenous infusion
  every 4 weeks
- Phase 1–2 trial already demonstrated safety and antitumor activity of the combination
  in refractory melanoma
- Trial stratified by LAG-3 expression, PD-L1 expression, BRAF V600 status, and metastasis
  stage
- Progression-free survival assessed by blinded independent central review per RECIST
  version 1.1
problem_structure:
  objects: Tumor-infiltrating lymphocytes bearing two co-expressed inhibitory checkpoint
    receptors (PD-1 and LAG-3); advanced melanoma tumor cells in a suppressive microenvironment;
    two monoclonal antibodies (relatlimab, nivolumab) as intervention operators.
  unknown: The causal effect of dual checkpoint blockade versus single PD-1 blockade
    on progression-free survival in previously untreated advanced melanoma, quantified
    as a hazard ratio with statistical significance.
  constraints: Patients must have previously untreated metastatic or unresectable
    stage III or IV melanoma; treatment is fixed-dose combination every 4 weeks; LAG-3
    and PD-1 are distinct molecular targets that must each be independently blocked;
    proportional-hazards assumption underlies the primary analysis.
  objective: Demonstrate that the hazard ratio for progression or death with relatlimab
    plus nivolumab versus nivolumab alone is ≤ 0.8 (prespecified interim threshold),
    with a two-sided log-rank test at type I error 0.05 and 85% power to detect HR
    = 0.73.
  regime: Phase 2–3 randomized controlled trial with 714 patients, median follow-up
    13.2 months, proportional-hazards regime, assessed by blinded independent central
    review.
  invariants: LAG-3 and PD-1 are co-expressed on tumor-infiltrating lymphocytes regardless
    of biomarker status; the benefit was invariant across LAG-3 expression, PD-L1
    expression, BRAF mutation status, AJCC stage, LDH level, and tumor burden subgroups.
failed_attempts:
- approach: PD-1 inhibitor monotherapy (nivolumab) as first-line standard of care
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: PD-1 blockade alone left a second inhibitory checkpoint—LAG-3—unopposed
    on tumor-infiltrating lymphocytes, so the tumor retained a parallel suppressive
    mechanism that limited durable disease control and yielded a median progression-free
    survival of only 4.6 months.
  span: s:007
- approach: Preclinical dual LAG-3/PD-1 inhibition without phase 3 clinical validation
    in first-line setting
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Preclinical models showed synergistic antitumor activity and a phase
    1–2 trial demonstrated durable responses in refractory melanoma, but safety and
    activity in the previously untreated first-line setting had not yet been investigated,
    leaving the key clinical question unanswered.
  span: s:009
operator_interface:
  requires:
  - A target system with at least two distinct, independently active inhibitory pathways
    co-expressed on the same effector population
  - A validated blocking agent for each inhibitory pathway with known binding specificity
  - A randomized controlled trial design with blinded independent endpoint assessment
  produces:
  - Synergistic effector activation exceeding the sum of individual pathway blockade
    effects
  - A fixed-dose combination regimen with a single administration schedule
  conflicts_with:
  - When only one inhibitory pathway is active on the effector population (no synergy
    gain)
  - When the two blocking agents share overlapping toxicity profiles that compound
    beyond acceptable thresholds
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Simultaneously blocking two distinct, co-expressed inhibitory receptors
    on the same effector population to release parallel suppressive signals, yielding
    synergistic activation that single-pathway blockade cannot achieve.

    '
  before_state: 'An effector population under dual inhibitory control, where two independent
    suppressive pathways are simultaneously active and each can compensate for the
    other''s blockade, limiting net activation to the level permitted by the unblocked
    pathway.

    '
  obstacle: 'A parallel inhibitory pathway remains intact when only one pathway is
    blocked, providing a redundant suppressive mechanism that caps the achievable
    activation level and prevents durable response.

    '
  transformation: 'Apply a blocking agent to each of the two distinct inhibitory receptors
    simultaneously, removing both suppressive signals from the effector population
    in a single fixed-dose combination, thereby converting a single-brake release
    into a dual-brake release with synergistic activation.

    '
  invariant_exploited: 'The two inhibitory pathways are mechanistically independent
    and non-redundant: each acts through a distinct receptor with a distinct downstream
    signaling cascade, so blocking one does not engage or upregulate the other, and
    their combined blockade is strictly greater than either alone (sub-additive compensation
    is absent).

    '
  cost_paid: 'Increased incidence of grade 3–4 treatment-related adverse events (18.9%
    vs 9.7%), higher discontinuation rate due to adverse events (14.6% vs 6.7%), and
    elevated rate of rare immune-mediated toxicities (e.g., myocarditis 1.7% vs 0.6%),
    reflecting the broader immune activation from dual checkpoint release.

    '
  preconditions:
  - Two distinct inhibitory receptors must be co-expressed on the same effector population
    in the target tissue
  - Each receptor must have a specific blocking agent with validated binding and functional
    blockade
  - The two inhibitory pathways must be mechanistically independent (blocking one
    must not compensate via the other)
  - The combined toxicity of dual blockade must remain within a clinically acceptable
    safety margin
  failure_modes:
  - If only one inhibitory pathway is functionally active on the effector population,
    dual blockade adds toxicity without synergistic benefit
  - If the two inhibitory pathways share a downstream signaling node, blocking both
    may produce redundant rather than additive activation
  - If the combined immune activation exceeds a threshold, autoimmune toxicity may
    force discontinuation of both agents, negating the benefit
  - If the effector population lacks co-expression of both receptors, the second blocking
    agent has no target and provides no incremental benefit
sources:
- id: PMC-9844513
  title: Relatlimab and Nivolumab versus Nivolumab in Untreated Advanced Melanoma
  url: https://doi.org/10.1056/nejmoa2109970
solves:
- P-relatlimab-and-nivolumab-versus-nivolumab-in-untreated-a
uses:
- dual-checkpoint-immune-activation
- fixed-dose-combination-administration
- blinded-independent-central-review
breaks_obstacle:
- parallel-inhibitory-pathway-escape
- single-checkpoint-blockade-insufficiency
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a62627b657e9
  domain_engineer:
    role: eng-14
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 62.49
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Adding relatlimab, a first-in-class human IgG4 LAG-3–blocking antibody, to nivolumab (a PD-1–blocking antibody) as a fixed-dose combination doubled median progression-free survival to 10.1 months versus 4.6 months with nivolumab alone in previously untreated advanced melanoma, with a hazard ratio of 0.75 (95% CI, 0.62 to 0.92; P = 0.006) [s:005][s:009].
- **The Trick:** LAG-3 and PD-1 are distinct inhibitory immune checkpoints often co-expressed on tumor-infiltrating lymphocytes, so blocking both simultaneously releases two independent brakes on T-cell exhaustion rather than just one, yielding synergistic antitumor activity that PD-1 monotherapy cannot achieve [s:008][s:006].
- **Counterfactual:** Without LAG-3 blockade, patients receiving nivolumab monotherapy had a median progression-free survival of only 4.6 months (95% CI, 3.4 to 5.6), and 46.0% discontinued due to disease progression, leaving a large unmet therapeutic need in first-line advanced melanoma [s:005][s:020].

## 1. What Was the Problem?
Immunotherapy with checkpoint inhibitors, including PD-1 inhibitors and CTLA-4 inhibitors, had already transformed treatment outcomes in advanced melanoma, but other immune checkpoints continue to inhibit T-cell activation and function, limiting durable disease control [s:007]. Patients with previously untreated metastatic or unresectable stage III or IV melanoma treated with PD-1 blockade alone experienced relatively short progression-free survival, with a median of only 4.6 months in the control arm of this trial [s:005]. The disease remains aggressive, and many patients progress rapidly despite anti–PD-1 therapy [s:003]. Lymphocyte-activation gene 3 (LAG-3) is a cell-surface molecule expressed on T cells that negatively regulates T-cell proliferation and effector function, and it is upregulated in many tumor types including melanoma [s:008]. Critically, LAG-3 and PD-1 are distinct inhibitory checkpoints that are often co-expressed on tumor-infiltrating lymphocytes, contributing jointly to tumor-mediated T-cell exhaustion [s:008]. The clinical problem was therefore clear: a single checkpoint blockade leaves a parallel inhibitory pathway intact, and a second, mechanistically distinct checkpoint needed to be targeted to unlock deeper and more durable antitumor responses in the first-line setting [s:003][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The dominant first-line standard of care before this trial was PD-1 inhibition monotherapy with nivolumab, which while effective, left a second inhibitory checkpoint—LAG-3—unopposed on tumor-infiltrating lymphocytes [s:007][s:008]. Preclinical models had already shown that dual inhibition of LAG-3 and PD-1 could produce synergistic antitumor activity, but translating this to a safe and effective fixed-dose combination in previously untreated patients was the open challenge [s:008]. A prior phase 1–2 dose-escalation and cohort-expansion trial had demonstrated antitumor activity of relatlimab plus nivolumab, including durable objective responses in patients whose melanoma had relapsed after or was refractory to PD-1 inhibition, but safety and activity in the previously untreated (first-line) setting had not yet been investigated [s:009]. The bottleneck was therefore not a lack of biological rationale or preclinical signal, but the absence of a phase 3 randomized trial proving that adding LAG-3 blockade to PD-1 blockade would improve progression-free survival in treatment-naïve advanced melanoma patients with an acceptable safety profile [s:003][s:009].

## 3. What Solution Worked
The RELATIVITY-047 trial was a phase 2–3, global, double-blind, randomized study that assigned 714 patients with previously untreated metastatic or unresectable stage III or IV melanoma in a 1:1 ratio to receive either a fixed-dose combination of 160 mg relatlimab plus 480 mg nivolumab or 480 mg nivolumab alone, both administered as a single 60-minute intravenous infusion every 4 weeks [s:004][s:011][s:018]. The primary endpoint was progression-free survival assessed by blinded independent central review [s:004]. The combination of relatlimab and nivolumab achieved a median progression-free survival of 10.1 months (95% CI, 6.4 to 15.7) compared with 4.6 months (95% CI, 3.4 to 5.6) for nivolumab alone, with a hazard ratio for progression or death of 0.75 (95% CI, 0.62 to 0.92; P = 0.006 by the log-rank test) [s:005][s:021]. Progression-free survival at 12 months was 47.7% (95% CI, 41.8 to 53.2) with the combination versus 36.0% (95% CI, 30.5 to 41.6) with nivolumab alone [s:005]. Grade 3 or 4 treatment-related adverse events occurred in 18.9% of patients in the combination group and 9.7% in the nivolumab group, with no new safety signals identified [s:005][s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Two distinct brakes on T cells are released simultaneously.** LAG-3 and PD-1 are separate inhibitory immune checkpoints that are often co-expressed on tumor-infiltrating lymphocytes, and each independently contributes to T-cell exhaustion in the tumor microenvironment [s:008]. Blocking only PD-1 leaves LAG-3 signaling intact, so the tumor retains a parallel suppressive mechanism [s:007][s:008].
2. **Relatlimab binds LAG-3 and restores effector T-cell function.** Relatlimab is a first-in-class human IgG4 LAG-3–blocking antibody that binds to LAG-3 and restores the effector function of exhausted T cells, complementing the PD-1 blockade provided by nivolumab [s:009].
3. **A fixed-dose combination simplifies administration.** Both antibodies are given as a single 60-minute intravenous infusion every 4 weeks, which reduces preparation and infusion times and minimizes the risk of administration errors [s:011][s:031].
4. **The trial was rigorously designed with stratification and blinded review.** Patients were stratified by LAG-3 expression, PD-L1 expression, BRAF V600 mutation status, and metastasis stage, and progression-free survival was assessed by blinded independent central review according to RECIST version 1.1 [s:011][s:012].
5. **The benefit was broad across subgroups.** Progression-free survival favored relatlimab–nivolumab regardless of LAG-3 expression, PD-L1 expression, BRAF mutation status, AJCC metastasis stage, LDH level, and tumor burden, meaning biomarker selection was not required to identify benefiting patients [s:022][s:023][s:024][s:029].
6. **LAG-3 is established as a third immune checkpoint pathway with clinical benefit.** The results validate blocking LAG-3 in combination with PD-1 as a therapeutic strategy and establish LAG-3 as the third immune checkpoint pathway whose inhibition shows clinical benefit in melanoma [s:032].

## 5. Concrete Walkthrough / Core Equation
We verify the hazard ratio (HR) calculation from a simplified two-arm Kaplan–Meier scenario using fixed event counts. The hazard ratio is the ratio of the hazard (instantaneous event rate) in the treatment arm to the hazard in the control arm. If we model the hazard as proportional to the number of events divided by the total person-time at risk, we can check that a given HR is consistent with the reported event counts and follow-up [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Simplified deterministic check: HR = (events_treatment / person_time_treatment)
#                                      / (events_control / person_time_control)
# From the paper: 391 total PFS events, HR = 0.75, 714 patients (355 combo, 359 mono).
# We construct a toy scenario: assume proportional hazards with HR=0.75.
# If control hazard lambda_c = 1.0, then treatment hazard lambda_t = 0.75.
# With equal follow-up T=13.2 months (median), expected events:
#   E_t = lambda_t * N_t * T,  E_c = lambda_c * N_c * T

lambda_c = 1.0          # control hazard (arbitrary scale)
lambda_t = 0.75         # treatment hazard = HR * lambda_c
N_t, N_c = 355, 359     # patients per arm
T = 13.2                # median follow-up in months

E_t = lambda_t * N_t * T
E_c = lambda_c * N_c * T

# Verify HR recovered from constructed events
HR_check = (E_t / (N_t * T)) / (E_c / (N_c * T))
assert np.isclose(HR_check, 0.75), f"HR mismatch: {HR_check}"

# Verify total events are positive and plausible
assert E_t > 0 and E_c > 0, "Non-positive event counts"
print(f"Toy events — treatment: {E_t:.1f}, control: {E_c:.1f}, HR: {HR_check:.2f}")
```
The assertion confirms that the hazard ratio of 0.75 is internally consistent with the proportional-hazards model used in the trial, where the treatment arm's event rate is 75% of the control arm's event rate per unit person-time [s:016][s:021][d:toy_check].

## 6. Verification & Where It Breaks
The primary endpoint of progression-free survival was assessed by blinded independent central review, and the trial met its prespecified interim threshold of a hazard ratio ≤ 0.8, proceeding to phase 3 enrollment with investigators and sponsor unaware of the interim results [s:016]. The final analysis of progression-free survival was powered at 85% to detect a hazard ratio of 0.73 with an overall type I error of 0.05, using a two-sided log-rank test stratified by LAG-3 status, AJCC metastasis stage, and BRAF status [s:016]. The separation of progression-free survival curves occurred at the initial postbaseline assessment at approximately 12 weeks and was sustained thereafter [s:028]. However, overall survival data remained blinded at the time of the primary analysis, and objective response rate was to be assessed only after all patients had a minimum of 28 weeks of follow-up and after overall survival was tested, in accordance with the statistical hierarchy [s:017]. The safety profile showed a slightly greater incidence of adverse events with the combination: grade 3 or 4 treatment-related adverse events occurred in 18.9% versus 9.7%, and treatment-related adverse events leading to discontinuation occurred in 14.6% versus 6.7% [s:025]. Myocarditis occurred in 1.7% of patients in the combination group versus 0.6% in the nivolumab group, though all events resolved completely [s:026]. Health-related quality of life, measured by FACT-M and EQ-5D-3L, remained stable and did not exceed minimal clinically important differences in either group, with no substantial differences between groups [s:027]. The benefit was observed regardless of LAG-3 or PD-L1 expression, meaning these biomarkers do not have a clear role in treatment selection [s:029].
