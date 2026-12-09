---
schema_version: '2.1'
id: PMC-5451258
kind: solved_problem
title: Bariatric Surgery versus Intensive Medical Therapy for Diabetes — 5-Year Outcomes
year: 2017
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b0cad8ec3baf2f3249be579919910d87d00d3c0a09edbc47fadf6dcfb218c7b9
one_sentence_insight: Adding bariatric surgery to intensive medical therapy achieved
  durable glycemic control in roughly a quarter of obese type 2 diabetes patients
  at five years, far exceeding the five percent achieved by medical therapy alone.
the_trick: The trial paired every surgical arm with the identical intensive medical
  therapy protocol—target HbA1c ≤6.0% with medication adjustment every three to six
  months—so the only variable separating arms was the anatomical gut alteration itself.
  This design isolated the additive metabolic effect of surgery from the confounding
  intensity of medical management, which prior trials could not disentangle.
counterfactual: Without the shared medical-therapy backbone, any observed glycemic
  improvement in surgical patients could be attributed to more aggressive medication
  titration rather than the surgical mechanism, making causal attribution impossible.
  Without five-year follow-up, transient early glycemic gains could not be distinguished
  from durable remission.
enabling_conditions:
- Randomized three-arm design with stratification by baseline insulin use ensuring
  comparable cohorts
- Identical intensive medical therapy protocol applied to all three arms to isolate
  surgical effect
- Five-year follow-up duration sufficient to establish durability of glycemic outcomes
- Single standardized surgical technique per arm allowing mechanistic attribution
- Primary endpoint of HbA1c ≤6.0% with and without medications capturing both controlled
  and remission states
problem_structure:
  objects: 'Obese patients (BMI 27–43) with type 2 diabetes and HbA1c >7.0%, each
    assigned to one of three treatment arms: intensive medical therapy alone, gastric
    bypass plus medical therapy, or sleeve gastrectomy plus medical therapy.'
  unknown: The proportion of patients achieving HbA1c ≤6.0% at five years in each
    arm, and the causal additive contribution of surgical anatomical alteration beyond
    intensive medical management.
  constraints: Patients must maintain BMI 27–43, age 20–60, and HbA1c >7.0% at enrollment;
    medical therapy protocol is fixed across all arms; stratification by insulin use
    at baseline; single-center design limits generalizability to hard cardiovascular
    endpoints.
  objective: Demonstrate that bariatric surgery combined with intensive medical therapy
    produces statistically superior durable glycemic control compared to intensive
    medical therapy alone at five years.
  regime: Moderate obesity (BMI 27–43) with established type 2 diabetes, five-year
    longitudinal follow-up, N=150 single-center randomized trial—insufficient for
    hard endpoint detection but adequate for glycemic outcome comparison.
  invariants: Intensive medical therapy protocol (target HbA1c ≤6.0%, medication adjustment
    every 3–6 months) is held constant across all arms; randomization stratified by
    insulin use preserves baseline comparability; HbA1c measurement methodology is
    consistent across time points.
failed_attempts:
- approach: Observational studies of bariatric surgery for diabetes in severely obese
    populations
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Observational designs limited to severely obese patients (mean BMI
    ~44) with short duration made it impossible to separate the surgical effect from
    confounding by indication or to assess whether glycemic improvements were durable
    over time.
  span: s:022
- approach: Mingrone et al. five-year RCT comparing medical therapy to biliopancreatic
    diversion
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The trial enrolled only 60 severely obese patients and compared medical
    therapy at a laxer target (HbA1c <7.0%) against more aggressive surgical procedures
    carrying higher adverse-event rates, conflating surgical aggressiveness with medical
    under-treatment rather than isolating the additive surgical effect.
  span: s:022
- approach: Short-term trials of bariatric surgery for glycemic control
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior short-term trials could demonstrate early glycemic improvement
    but could not determine whether surgical benefits persisted at five years or whether
    intensive medical therapy could eventually catch up, leaving the durability question
    entirely open.
  span: s:004
- approach: Intensive medical therapy alone as long-term glycemic management
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Despite a protocol designed for aggressive medication titration,
    medication use in the medical-therapy arm dropped over three years due to economic
    deterrents, unacceptable side effects, and behavioral maladaptation, producing
    a mean HbA1c reduction of only −0.3% over five years and creating a non-linear
    adherence collapse that no protocol adjustment could overcome.
  span: s:027
operator_interface:
  requires:
  - A population with a measurable continuous biomarker (e.g., glycemic index) and
    a threshold-based binary endpoint
  - A shared intensive baseline protocol applied to all arms to isolate the incremental
    effect of the structural intervention
  - Sufficient follow-up duration (>=5 years) to distinguish durable from transient
    effects
  - Randomization with stratification on a key baseline covariate (e.g., insulin use)
  produces:
  - Causal attribution of the structural intervention's additive effect over the shared
    baseline protocol
  - Binary and continuous endpoint proportions at a prespecified time horizon with
    ITT and completers analyses
  - Subgroup durability evidence stratified by baseline severity
  conflicts_with:
  - When baseline protocol adherence degrades asymmetrically across arms, inflating
    the apparent intervention effect
  - When sample size is insufficient to detect hard clinical endpoints (mortality,
    organ failure)
  - When the intervention cannot be blinded, introducing performance and detection
    bias
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Randomize subjects into arms sharing an identical intensive baseline
    protocol, then add a structural intervention to selected arms, isolating the intervention''s
    additive causal effect on a longitudinal biomarker endpoint over a prespecified
    time horizon.

    '
  before_state: 'A population with a chronic condition characterized by a continuously
    measurable biomarker exceeding a clinical threshold, where the standard intensive
    management protocol yields only marginal biomarker improvement over time.

    '
  obstacle: 'Prior evidence cannot disentangle whether observed improvement stems
    from the intensity of the baseline protocol or from the added structural intervention,
    because earlier studies either lacked a shared-protocol control arm, used observational
    designs confounded by indication, or followed patients for insufficient duration
    to assess durability.

    '
  transformation: 'Randomize subjects 1:1:1 into (A) intensive baseline protocol alone,
    (B) baseline protocol + structural intervention X, (C) baseline protocol + structural
    intervention Y, stratified by a key covariate; measure a binary biomarker endpoint
    and continuous biomarker change at a prespecified long-term horizon; compute arm-specific
    proportions and mean deltas with ITT imputation and multiple-comparison adjustment.

    '
  invariant_exploited: 'The shared baseline protocol is held constant across all arms,
    so any between-arm difference in outcome is attributable solely to the added structural
    intervention—randomization ensures exchangeability of unmeasured confounders across
    arms.

    '
  cost_paid: 'Irreversible structural alteration to the input system (surgical/anatomical
    change); single-center generalizability limited by N≈150; inability to blind subjects
    or investigators; asymmetric adherence decay in the control arm may inflate effect
    size; insufficient power for hard clinical endpoints.

    '
  preconditions:
  - Subjects must share a common baseline protocol that is protocolizable and titratable
  - The structural intervention must be feasible and ethically offerable to the randomized
    population
  - A validated continuous biomarker with a clinically meaningful binary threshold
    must exist
  - Follow-up duration must be long enough to distinguish durable from transient effects
    (>=5 years for chronic conditions)
  failure_modes:
  - Asymmetric dropout or adherence decay in the control arm inflates the apparent
    intervention effect
  - Small sample size yields insufficient power for hard clinical endpoints (mortality,
    organ failure)
  - Inability to blind introduces performance bias and differential co-intervention
  - Structural intervention adverse-event profile may shift the risk-benefit calculus
    in subpopulations not captured by the biomarker endpoint alone
sources:
- id: PMC-5451258
  title: Bariatric Surgery versus Intensive Medical Therapy for Diabetes — 5-Year
    Outcomes
  url: https://doi.org/10.1056/nejmoa1600869
solves:
- P-bariatric-surgery-versus-intensive-medical-therapy-for-d
uses:
- randomized-three-arm-comparative-trial-design
- additive-intervention-isolation-via-shared-control
- longitudinal-durability-follow-up
breaks_obstacle:
- durable-glycemic-control-gap-in-obese-type-2-diabetes
- inability-to-separate-surgical-effect-from-medical-intensity
depends_on: []
combines_with:
- PMC-4356534
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 57.55
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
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
- **One-Sentence Insight:** At 5 years, bariatric surgery (gastric bypass or sleeve gastrectomy) combined with intensive medical therapy achieved a glycated hemoglobin level of 6.0% or less in 29% and 23% of patients, respectively, versus only 5% with intensive medical therapy alone, proving durable glycemic superiority over medical management in type 2 diabetes [s:002].
- **The Trick:** Rather than comparing surgery to standard care, the trial paired every surgical arm with the *same* intensive medical therapy protocol (target HbA1c ≤6.0%, medication adjustment every 3–6 months), isolating the additive metabolic effect of the anatomical gut alteration from the intensity of medical management [s:005][s:006].
- **Counterfactual:** Without surgery, even aggressive medication titration yielded a mean HbA1c reduction of only −0.3% over 5 years, while both surgical arms achieved −2.1%, and 89% of surgical patients were off insulin versus 61% in the medical group [s:002][s:013].

## 1. What Was the Problem?
Patients with type 2 diabetes and a BMI of 27–43 face a stubborn glycemic control gap. Intensive medical therapy—frequent medication adjustments, lifestyle counseling, and insulin titration—remains the standard first-line approach, yet long-term data on whether it can achieve durable HbA1c targets comparable to surgical intervention were lacking [s:001]. Prior short-term trials showed bariatric surgery improved glycemic control, but no randomized controlled trial had followed patients for 5 years to determine whether surgical benefits persisted or whether medical therapy could catch up [s:004]. The STAMPEDE trial was designed to close this evidence gap: a three-arm, randomized, controlled, single-center study of 150 obese patients comparing intensive medical therapy alone versus intensive medical therapy plus Roux-en-Y gastric bypass or sleeve gastrectomy, with a primary endpoint of HbA1c ≤6.0% with or without diabetes medications [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Most earlier studies evaluating bariatric surgery for diabetes were observational, limited to severely obese patients (mean BMI ~44), and short in duration, making it impossible to separate the surgical effect from confounding by indication or to assess durability [s:022]. The one prior 5-year RCT (Mingrone et al.) enrolled only 60 severely obese patients and compared medical therapy (target HbA1c <7.0%) against more aggressive surgical procedures (biliopancreatic diversion), which carried higher adverse-event rates [s:022]. Critically, no trial had tested whether patients with *milder* obesity (BMI 27–34, who constitute 36% of the STAMPEDE cohort and are excluded from most insurance coverage policies) could benefit durably from surgery [s:026]. Additionally, the medical-therapy arm itself suffered from declining adherence: despite the protocol's intent to maintain intensive medical management, medication use dropped over 3 years due to economic deterrents, unacceptable side effects, and behavioral maladaptation, potentially inflating the apparent efficacy gap [s:027].

## 3. What Solution Worked
The STAMPEDE trial demonstrated that adding bariatric surgery to intensive medical therapy produced dramatically superior 5-year glycemic outcomes. Gastric bypass achieved HbA1c ≤6.0% in 29% of patients (14/49) and sleeve gastrectomy in 23% (11/47), versus 5% (2/38) in the medical-therapy group (unadjusted P=0.01 and P=0.03, respectively) [s:002]. Both surgical procedures also achieved remission (HbA1c ≤6.0% without any diabetes medications) in 22% and 15% of patients, respectively, while zero medical-therapy patients achieved this [s:031]. Mean HbA1c dropped by 2.1 percentage points in both surgical arms versus 0.3 points in the medical group (P=0.003) [s:002]. Beyond glycemic control, surgical patients showed greater weight loss, reduced waist circumference, improved triglycerides and HDL cholesterol, fewer diabetes and cardiovascular medications, and significant improvements in quality-of-life scores on the RAND 36-Item Health Survey [s:014][s:015][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Randomization and design:** 150 patients (age 20–60, BMI 27–43, HbA1c >7.0%) were randomized 1:1:1 to intensive medical therapy alone, gastric bypass plus medical therapy, or sleeve gastrectomy plus medical therapy, stratified by baseline insulin use [s:005].
2. **Surgical mechanism:** Roux-en-Y gastric bypass and sleeve gastrectomy alter gut anatomy and hormone signaling, producing rapid and sustained reductions in HbA1c, fasting plasma glucose, BMI, and glucose-lowering medication needs that medical therapy could not replicate over 5 years [s:012][s:013].
3. **Medication reduction:** At 5 years, approximately 89% of surgical patients were off insulin with an average HbA1c of 7.0%, compared to only 61% of medical-therapy patients off insulin with an average HbA1c of 8.5% [s:013].
4. **Cardiometabolic co-benefits:** Surgical groups showed significant reductions in triglycerides, increases in HDL cholesterol, and fewer antihypertensive and lipid-lowering medications needed, despite no significant between-group differences in blood pressure or LDL levels [s:015].
5. **Renal and ophthalmologic safety:** Sleeve gastrectomy significantly reduced urinary albumin-to-creatinine ratio from baseline (P<0.001), and no group showed significant worsening of retinopathy scores or visual acuity, addressing concerns that rapid glycemic improvement might accelerate retinopathy [s:016][s:017][s:023].
6. **Quality of life:** Surgical patients showed significant improvements in general health and bodily pain domains, while medical-therapy patients showed no significant improvement and worsening in bodily pain and emotional well-being [s:018][s:024].
7. **Durability in mild obesity:** Patients with BMI 27–34 (36% of the cohort) showed durable glycemic improvement after surgery comparable to those with BMI ≥35, challenging insurance coverage policies that exclude BMI <35 [s:026].

## 5. Concrete Walkthrough / Core Equation
We verify the primary endpoint proportions reported in the paper. The primary outcome is the fraction of patients achieving HbA1c ≤6.0% at 5 years in each arm. From Table 1, the completers analysis reports: medical therapy 2/38, gastric bypass 14/49, sleeve gastrectomy 11/47 [s:031]. We compute these proportions and verify the reported percentages (5.3%, 28.6%, 23.4%) match exactly.

```python
# [d:toy_check]
import numpy as np

# Completers data from Table 1 [s:031]
med_num, med_den = 2, 38
gbyp_num, gbyp_den = 14, 49
sleeve_num, sleeve_den = 11, 47

# Compute proportions
p_med = med_num / med_den
p_gbyp = gbyp_num / gbyp_den
p_sleeve = sleeve_num / sleeve_den

# Verify reported percentages (rounded to one decimal)
assert round(p_med * 100, 1) == 5.3, f"Medical: got {p_med*100:.1f}%"
assert round(p_gbyp * 100, 1) == 28.6, f"Gastric bypass: got {p_gbyp*100:.1f}%"
assert round(p_sleeve * 100, 1) == 23.4, f"Sleeve: got {p_sleeve*100:.1f}%"

# Verify mean HbA1c change from baseline (surgical arms vs medical)
# Medical: -0.3, Gastric bypass: -2.1, Sleeve: -2.1 [s:031]
delta_med = -0.3
delta_gbyp = -2.1
delta_sleeve = -2.1
assert delta_gbyp == delta_sleeve, "Both surgical arms should have same mean delta"
assert delta_med > delta_gbyp, "Medical delta should be less negative (worse)"
print("All checks passed.")
```

## 6. Verification & Where It Breaks
**Strengths of evidence:** This is a randomized, controlled, single-center trial with prespecified primary and secondary endpoints, an imputed intention-to-treat analysis, and adjustment for multiple comparisons [s:005][s:008]. The 5-year follow-up captured 134 of 150 randomized patients (89%), providing strong durability data [s:002]. The trial was investigator-initiated with independent data access and sponsor independence [s:007].

**Where it breaks down:** The sample size (N=150) and single-center design are inadequate to detect differences in hard cardiovascular endpoints (myocardial infarction, stroke, renal failure, blindness, death) or to distinguish small but clinically meaningful differences between gastric bypass and sleeve gastrectomy [s:027][s:025]. The intention-to-treat analysis was not prespecified, and P-values weakened under multiple-comparison adjustment (gastric bypass: P=0.03; sleeve: P=0.07) and further under imputed ITT (P=0.08 and P=0.17) [s:011]. Medication nonadherence in the medical-therapy arm may have inflated the efficacy gap [s:027]. Adverse events included anemia (49% in sleeve gastrectomy), excessive weight gain (19% in medical therapy), and one fatal myocardial infarction in the medical group and one stroke in the sleeve group [s:019][s:034]. Larger, multicenter trials with longer follow-up are needed to assess hard clinical endpoints [s:028].
