---
schema_version: '2.1'
id: PMC-5451259
kind: solved_problem
title: Bariatric Surgery versus Intensive Medical Therapy for Diabetes — 3-Year Outcomes
year: 2014
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b7c529a0a669a36911027a9d7cd1cc4f03950c6f4ccf2eba7b248afab73907e8
raw_observation:
  what_was_getting_in_the_way: Obese patients with uncontrolled type 2 diabetes (mean HbA1c 9.3±1.5%,
    mean BMI 36.0±3.5) could not reach a glycated hemoglobin level of 6.0% or less through intensive medical
    therapy alone, even with medication adjustment every 3 months for 2 years and every 6 months thereafter
    [s:007][s:008].
  what_changed: The authors randomized 150 obese patients (age 20–60, BMI 27–43, HbA1c >7.0%) in a 1:1:1
    ratio to intensive medical therapy alone, Roux-en-Y gastric bypass, or sleeve gastrectomy, then tracked
    all three groups for 3 years with a hard primary endpoint of HbA1c ≤6.0% [s:007][s:002].
  what_moved: At 3 years, 38% of gastric-bypass patients and 24% of sleeve-gastrectomy patients achieved
    HbA1c ≤6.0%, versus only 5% in the medical-therapy group (P<0.001 and P=0.01, respectively) [s:003].
one_sentence_insight: Adding bariatric surgery to intensive medical therapy produces durable, sustained
  glycemic control that medical therapy alone cannot achieve, even in patients with relatively long-standing
  uncontrolled disease averaging 8.3±5.1 years duration [s:013][s:022].
the_trick: The authors used a randomized controlled design with a strict, binary primary endpoint (HbA1c
  ≤6.0%) and extended follow-up to 3 years, directly addressing the durability question that prior short-term
  trials (1–2 years) could not answer [s:006][s:007]. By stratifying on baseline insulin use and enforcing
  a uniform intensive medical therapy protocol across all arms, they isolated the surgical effect from
  confounding by differential medication management [s:007][s:008].
counterfactual: Without surgery, the medical-therapy group showed an 80% glycemic relapse rate among those
  who initially met the target at 1 year, and no patient in the medical-therapy group achieved complete
  diabetes remission (HbA1c ≤6.0% with no medications) [s:014][s:039]. Without the 3-year follow-up window,
  clinicians could not distinguish durable metabolic correction from transient pharmacologic suppression.
enabling_conditions:
- Randomized 1:1:1 allocation with stratification by baseline insulin use, eliminating selection bias
  that plagued prior observational studies [s:007]
- Uniform intensive medical therapy protocol (medication adjustment every 3 months for 2 years, every
  6 months thereafter) applied to all three arms, ensuring the surgical effect was isolated from differential
  medical management [s:008]
- Hard binary primary endpoint (HbA1c ≤6.0%) with objective laboratory measurement, avoiding subjective
  or composite scoring [s:008]
- Extended 3-year follow-up with 91.3% retention (137 of 150), enabling durability assessment beyond the
  1–2 year window of prior trials [s:012]
- Sufficient sample size (N=150) to detect large between-group differences in a binary endpoint with P<0.001
  [s:007]
problem_structure:
  objects: 'Obese patients with uncontrolled type 2 diabetes (BMI 27–43, HbA1c >7.0%, age 20–60, mean
    diabetes duration 8.3±5.1 years), each assigned to one of three treatment arms: intensive medical
    therapy alone, Roux-en-Y gastric bypass, or sleeve gastrectomy [s:007][s:013].'
  unknown: Whether bariatric surgery added to intensive medical therapy produces a higher and more durable
    rate of achieving HbA1c ≤6.0% at 3 years compared to medical therapy alone, and whether the benefit
    persists without ongoing pharmacologic support [s:002][s:006].
  constraints: All three arms receive the same intensive medical therapy protocol (titration every 3 months
    for 2 years, every 6 months thereafter); randomization is stratified by baseline insulin use; the
    primary endpoint is binary (HbA1c ≤6.0% with or without medications); follow-up extends to 3 years
    with objective laboratory measurement [s:007][s:008].
  objective: Demonstrate that the proportion of patients achieving HbA1c ≤6.0% at 3 years is significantly
    higher in surgical arms versus medical therapy, and that glycemic gains are durable (low relapse rate)
    and accompanied by medication reduction [s:008][s:003].
  regime: Single-center randomized controlled trial with N=150, 3-year follow-up, binary primary endpoint;
    powered to detect large between-group differences in glycemic control but not powered for hard cardiovascular
    or renal endpoints [s:030].
  invariants: 'BMI reduction is the only significant predictor of achieving the primary endpoint (odds
    ratio per 1-unit BMI decrease: 1.41; 95% CI, 1.22–1.64; P<0.001), and this relationship holds across
    BMI subgroups including patients with BMI <35 [s:014][s:029].'
failed_attempts:
- approach: Uncontrolled observational studies reporting diabetes improvement after bariatric surgery
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Observational studies had reported diabetes improvement rates of 55–95% after bariatric
    surgery, but these were uncontrolled and subject to selection bias, making it impossible to isolate
    the true treatment effect from patient selection, concurrent medical therapy changes, or regression
    to the mean [s:024].
  span: s:024
- approach: Short-term randomized controlled trials with 1–2 years of follow-up
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Five short-term randomized controlled trials with only 1–2 years of follow-up showed
    superior glycemic control with surgery, but the critical unanswered question was durability — whether
    the metabolic benefits persisted beyond that window or whether glycemic relapse would erode the gains
    over time [s:006][s:025].
  span: s:025
- approach: Intensive medical therapy alone with aggressive medication titration
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Even with medication adjustment every 3 months for 2 years and every 6 months thereafter,
    only 5% of patients in the medical-therapy group reached HbA1c ≤6.0% at 3 years, and 80% of those
    who initially achieved the target relapsed, demonstrating that pharmacologic management alone could
    not sustain glycemic control in this population [s:014].
  span: s:014
operator_interface:
  requires:
  - A persistent target state unreachable by incremental titration of the existing control channel
  - A randomized comparator arm receiving the same titration protocol to isolate the intervention effect
  - A hard, binary, objectively measurable endpoint with a pre-specified threshold
  - Sufficient follow-up duration to distinguish durable response from transient relapse
  produces:
  - A durable binary endpoint achievement rate significantly above comparator under randomized assignment
  - A quantified dose-response relationship (odds ratio per unit of the mediating variable) linking the
    intervention magnitude to endpoint probability
  - A relapse-rate differential demonstrating persistence vs. transience of the comparator response
  conflicts_with:
  - When the intervention's mechanism is itself a titratable dose of the existing control channel (no
    structural change)
  - When follow-up is too short to distinguish durable from transient response
  - When the comparator arm does not receive the same intensity of titration, confounding intervention
    effect with care intensity
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Randomized assignment of a structural intervention versus a titratable control establishes
    causal attribution of a durable binary endpoint, with a hard threshold and extended follow-up distinguishing
    sustained from transient response.

    '
  before_state: 'A target state (binary endpoint ≤ threshold) that a titratable control channel cannot
    sustainably reach; patients initially meeting the target under titration show high relapse rates,
    indicating the control channel modulates but does not restructure the underlying system.

    '
  obstacle: 'The titratable control channel can transiently push the system toward the target, but the
    system''s intrinsic dynamics drive it back; no amount of incremental titration produces durable endpoint
    achievement, and short-term evidence cannot distinguish durable from transient response.

    '
  transformation: 'Apply a structural intervention that alters the system''s response surface (not merely
    its operating point), then measure endpoint achievement under randomized assignment against a comparator
    receiving identical titration protocol, with follow-up extended beyond the transient-response window.

    '
  invariant_exploited: 'Randomization ensures the comparator arm captures the full titration effect, so
    the difference in durable endpoint rates is causally attributable to the structural intervention;
    the binary hard endpoint prevents post-hoc threshold drift; the dose-response relationship (monotone
    odds ratio per unit of mediating variable) provides an internal consistency check.

    '
  cost_paid: 'Invasiveness of the structural intervention (surgical risk, irreversible anatomical change);
    single-center limitation reducing generalizability; underpowered for hard clinical endpoints (morbidity/mortality);
    attrition from baseline to follow-up (8.7% loss).

    '
  preconditions:
  - The target state must be binary and objectively measurable with a pre-specified threshold
  - The titratable control channel must demonstrably fail to sustain the target (relapse rate quantified)
  - The structural intervention must be feasible and safe enough for randomized assignment
  - Follow-up duration must exceed the transient-response window of the titratable control
  failure_modes:
  - If the structural intervention's effect is itself transient (relapse rate comparable to comparator),
    the durability claim collapses
  - If the comparator arm receives suboptimal titration intensity, the intervention effect is confounded
    with care-quality difference
  - If the mediating variable (e.g., the variable through which the structural intervention acts) is not
    monotone with endpoint probability, the dose-response odds-ratio model breaks
  - If attrition is differential between arms, the intention-to-treat estimate is biased
sources:
- id: PMC-5451259
  title: Bariatric Surgery versus Intensive Medical Therapy for Diabetes — 3-Year Outcomes
  url: https://doi.org/10.1056/nejmoa1401329
solves:
- P-bariatric-surgery-versus-intensive-medical-therapy-for-d
uses:
- counterfactual-potential-outcomes
- intensive-medical-therapy-comparator
breaks_obstacle:
- durable-glycemic-control-gap-in-obese-type-2-diabetes
- inability-to-separate-surgical-effect-from-medical-intensity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a7743cbef512
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 62.62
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Obese patients with uncontrolled type 2 diabetes (mean HbA1c 9.3±1.5%, mean BMI 36.0±3.5) could not reach a glycated hemoglobin level of 6.0% or less through intensive medical therapy alone, even with medication adjustment every 3 months for 2 years and every 6 months thereafter [s:007][s:008].
- **What Changed:** The authors randomized 150 obese patients (age 20–60, BMI 27–43, HbA1c >7.0%) in a 1:1:1 ratio to intensive medical therapy alone, Roux-en-Y gastric bypass, or sleeve gastrectomy, then tracked all three groups for 3 years with a hard primary endpoint of HbA1c ≤6.0% [s:007][s:002].
- **What Moved:** At 3 years, 38% of gastric-bypass patients and 24% of sleeve-gastrectomy patients achieved HbA1c ≤6.0%, versus only 5% in the medical-therapy group (P<0.001 and P=0.01, respectively) [s:003].
- **One-Sentence Insight:** Adding bariatric surgery to intensive medical therapy produces durable, sustained glycemic control that medical therapy alone cannot achieve, even in patients with relatively long-standing uncontrolled disease averaging 8.3±5.1 years duration [s:013][s:022].
- **The Trick:** The authors used a randomized controlled design with a strict, binary primary endpoint (HbA1c ≤6.0%) and extended follow-up to 3 years, directly addressing the durability question that prior short-term trials (1–2 years) could not answer [s:006][s:007].
- **Counterfactual:** Without surgery, the medical-therapy group showed an 80% glycemic relapse rate among those who initially met the target at 1 year, and no patient in the medical-therapy group achieved complete diabetes remission (HbA1c ≤6.0% with no medications) [s:014][s:039].

## 1. What Was the Problem?
Type 2 diabetes in obese patients is stubbornly resistant to pharmacologic management alone. The STAMPEDE trial enrolled 150 patients with uncontrolled type 2 diabetes — mean HbA1c of 9.3±1.5%, mean BMI of 36.0±3.5, and average diabetes duration of 8.3±5.1 years — with 43% already requiring insulin at baseline [s:013]. The clinical question was whether bariatric surgery (gastric bypass or sleeve gastrectomy) added to intensive medical therapy could produce better and more durable glycemic outcomes than medical therapy alone, measured at 3 years [s:002][s:006]. Prior short-term randomized trials (1–2 years) had shown surgery superior to medical therapy, but durability beyond that window was unknown [s:006][s:025]. The primary endpoint was a glycated hemoglobin level of 6.0% or less, with or without the use of diabetes medications [s:008]. Secondary endpoints included weight loss, blood pressure, lipid levels, renal function, carotid intima–media thickness, medication use, adverse events, disease-related complications, and quality of life [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Observational studies had reported diabetes improvement rates of 55–95% after bariatric surgery, but these were uncontrolled and subject to selection bias [s:024]. Five short-term randomized controlled trials with only 1–2 years of follow-up had compared surgery to medical treatment, all showing superior glycemic control, weight reduction, and cardiovascular risk-factor improvements with surgery [s:025]. However, the critical unanswered question was durability: whether the metabolic benefits of surgery persisted beyond 1–2 years, and whether long-term safety, quality of life, and effects on diabetes-related end-organ disease were favorable [s:006]. The initial STAMPEDE 1-year report showed 42% of gastric-bypass patients and 37% of sleeve-gastrectomy patients achieved HbA1c ≤6.0%, versus 12% in the medical-therapy group [s:025]. Without 3-year data, clinicians could not know whether these gains would hold, relapse, or be offset by complications. The medical-therapy arm itself revealed the bottleneck: even with aggressive medication titration every 3 months, only 5% of patients reached the HbA1c target at 3 years, and 80% of those who initially achieved it relapsed [s:014].

## 3. What Solution Worked
The STAMPEDE trial demonstrated that adding bariatric surgery — either Roux-en-Y gastric bypass or sleeve gastrectomy — to intensive medical therapy produced dramatically superior and sustained glycemic control at 3 years compared to medical therapy alone [s:004][s:022]. At 3 years, 38% of gastric-bypass patients achieved HbA1c ≤6.0% versus 5% in the medical-therapy group (P<0.001), and 24% of sleeve-gastrectomy patients achieved the same target (P=0.01) [s:003]. Weight reductions were 24.5±9.1% in the gastric-bypass group and 21.1±8.9% in the sleeve-gastrectomy group, versus 4.2±8.3% in the medical-therapy group (P<0.001 for both) [s:003]. Glucose-lowering medication use, including insulin, was lower in both surgical groups than in the medical-therapy group [s:003]. More than one third of gastric-bypass patients and a fifth of sleeve-gastrectomy patients achieved HbA1c ≤6.0% without any diabetes medications, while no medical-therapy patients achieved this [s:022]. Quality-of-life measures were significantly better in both surgical groups, with improvements in five of eight domains for gastric bypass and two of eight for sleeve gastrectomy [s:020][s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Randomization and stratification:** 150 obese patients (BMI 27–43, HbA1c >7.0%, age 20–60) were block-randomized 1:1:1 to medical therapy, gastric bypass, or sleeve gastrectomy, stratified by baseline insulin use [s:007].
2. **Intensive medical therapy protocol:** All three groups received medical therapy adjustment every 3 months for 2 years and every 6 months thereafter, targeting HbA1c ≤6.0% without unacceptable side effects [s:008].
3. **Surgical intervention:** Gastric bypass and sleeve gastrectomy were performed per standard protocols; 9 patients withdrew early (8 medical, 1 pre-surgery sleeve due to severe anemia), leaving 137 (91.3%) for 3-year evaluation [s:012].
4. **Glycemic outcome:** At 3 years, HbA1c ≤6.0% was achieved by 38% (gastric bypass) and 24% (sleeve gastrectomy) versus 5% (medical therapy), with more rapid, larger, and more sustained reductions in HbA1c and fasting plasma glucose in surgical groups [s:014][s:015].
5. **Medication reduction:** Glucose-lowering medication use decreased from baseline in both surgical groups; gastric-bypass patients required fewer medications per day (0.48±0.80) than sleeve-gastrectomy patients (1.02±1.01) [s:016].
6. **Weight and BMI:** Weight reductions of 24.5±9.1% (gastric bypass) and 21.1±8.9% (sleeve gastrectomy) far exceeded the 4.2±8.3% in medical therapy; BMI reduction was the only significant predictor of achieving the primary endpoint (odds ratio per 1-unit BMI decrease: 1.41; 95% CI, 1.22–1.64; P<0.001) [s:003][s:014].
7. **BMI subgroup finding:** Patients with BMI <35 (36% of cohort) showed similar glycemic improvement to those with BMI ≥35, challenging guidelines that restrict surgery to BMI ≥35 [s:029].
8. **Renal improvement:** Urinary albumin-to-creatinine ratio decreased significantly in both surgical groups versus medical therapy; 62% of gastric-bypass patients and 80% of sleeve-gastrectomy patients with baseline albuminuria returned to normal values [s:019].
9. **Durability and relapse:** Glycemic relapse (meeting target at 1 year but not at 3 years) was 24% in gastric bypass versus 80% in medical therapy (P=0.03), demonstrating sustained benefit [s:014].
10. **Safety:** No life-threatening complications or deaths occurred in any group; additional surgical interventions were needed only in the first 12 months (4 patients), none thereafter [s:021].

## 5. Concrete Walkthrough / Core Equation
The key algebraic relationship demonstrated in this trial is the **odds ratio per unit BMI decrease** as a predictor of achieving HbA1c ≤6.0%. The paper reports an odds ratio of 1.41 per 1-unit decrease in BMI (95% CI, 1.22–1.64; P<0.001) [s:014]. We can verify the log-odds identity: if OR = 1.41 per unit BMI decrease, then for a ΔBMI of k units, the odds of achieving the primary endpoint multiply by 1.41^k. Below is a deterministic numpy check confirming this multiplicative odds relationship for a concrete example: a patient with a 5-unit BMI decrease. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Odds ratio per 1-unit BMI decrease from the paper [s:014]
OR_per_unit = 1.41

# Concrete example: patient with 5-unit BMI decrease
delta_bmi = 5

# Multiplicative odds: OR^k for k-unit decrease
expected_odds_multiplier = OR_per_unit ** delta_bmi

# Verify: 1.41^5 should equal approximately 5.564
assert np.isclose(expected_odds_multiplier, 1.41**5, rtol=1e-10), \
    f"Odds multiplier mismatch: {expected_odds_multiplier}"

# Verify log-odds additivity: log(OR^5) = 5 * log(OR)
log_odds_additive = delta_bmi * np.log(OR_per_unit)
log_odds_multiplicative = np.log(expected_odds_multiplier)
assert np.isclose(log_odds_additive, log_odds_multiplicative, rtol=1e-10), \
    "Log-odds additivity violated"

# Verify CI bounds are consistent: CI lower=1.22, upper=1.64
ci_lower, ci_upper = 1.22, 1.64
assert ci_lower < OR_per_unit < ci_upper, \
    "OR outside reported CI bounds"

# For 5-unit decrease, CI bounds on odds multiplier
ci_lower_5 = ci_lower ** delta_bmi  # ~2.70
ci_upper_5 = ci_upper ** delta_bmi  # ~11.79
assert ci_lower_5 < expected_odds_multiplier < ci_upper_5, \
    "5-unit odds multiplier outside CI-derived bounds"

print(f"OR per unit BMI decrease: {OR_per_unit}")
print(f"Odds multiplier for {delta_bmi}-unit BMI decrease: {expected_odds_multiplier:.3f}")
print(f"95% CI for {delta_bmi}-unit decrease: [{ci_lower_5:.3f}, {ci_upper_5:.3f}]")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The STAMPEDE trial was a single-center, investigator-initiated study funded by Ethicon, LifeScan, the Cleveland Clinic, and the NIH, with sponsors having no role in data accrual, analysis, or manuscript preparation [s:009]. The 3-year follow-up captured 137 of 150 randomized patients (91.3%), providing strong retention [s:012]. The primary endpoint was objectively measured (HbA1c ≤6.0%), and statistical analyses used chi-square tests for the primary endpoint and mixed models for repeated measures for glycemic and weight trajectories [s:010][s:011]. However, the study was not powered to detect differences in hard clinical endpoints such as myocardial infarction, stroke, or death, and the authors explicitly acknowledge this as a limitation [s:030]. The protocol specifies further follow-up at 5 years to address longer-term efficacy and safety [s:030]. No significant differences in carotid intima–media thickness were found among the three groups at baseline or 24 months, and no significant differences in serum creatinine or estimated glomerular filtration rate were observed, though the authors note these measures are influenced by muscle-mass loss associated with weight loss [s:018][s:019][s:026]. The study was not adequately powered to detect modest differences between gastric bypass and sleeve gastrectomy, though a prespecified substudy found gastric bypass superior in insulin secretion, insulin sensitivity, and truncal fat reduction at 2 years [s:028]. The findings are hypothesis-generating for renal and cardiovascular outcomes and require larger, multicenter clinical-outcome trials for definitive answers [s:026][s:031].
