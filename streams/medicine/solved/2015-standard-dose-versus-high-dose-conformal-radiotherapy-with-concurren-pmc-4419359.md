---
schema_version: '2.1'
id: PMC-4419359
kind: solved_problem
title: 'Standard-dose versus high-dose conformal radiotherapy with concurrent and
  consolidation carboplatin plus paclitaxel with or without cetuximab for patients
  with stage IIIA or IIIB non-small-cell lung cancer (RTOG 0617): a randomised, two-by-two
  factorial phase 3 study'
year: 2015
streams:
- medicine
solved_by: Human
epistemic_status: trial_evidence
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 04bf712bb113ed913bef9aff4521878c5f6827dbde8f89d606605867a160e26e
one_sentence_insight: Escalating radiation dose from 60 Gy to 74 Gy in stage III NSCLC
  worsened median overall survival, and adding cetuximab provided no benefit but significantly
  more toxicity.
the_trick: A two-by-two factorial randomised design allowed simultaneous testing of
  dose escalation (60 Gy vs 74 Gy) and anti-EGFR addition (with or without cetuximab)
  in a single 544-patient trial across 185 institutions. Permuted-block randomisation
  stratified by radiotherapy technique, performance status, PET use, and histology
  ensured balanced arms, while prespecified futility boundaries at interim analyses
  stopped harmful or ineffective arms early.
counterfactual: Without the factorial design, answering both questions would have
  required two separate trials, doubling cost and time, or one question would have
  been left unresolved. Without futility boundaries, patients would have continued
  receiving the harmful 74 Gy dose or the toxic cetuximab combination long after the
  data showed clear detriment.
enabling_conditions:
- Large multicenter infrastructure (185 institutions) enabling adequate sample size
  for a definitive phase 3 answer
- Two-by-two factorial randomisation allowing two independent comparisons in one trial
  population
- Prespecified futility boundaries at interim analyses to halt inferior arms ethically
  and early
- PET-based staging incorporated for the first time in an RTOG phase 3 NSCLC trial,
  improving stage assignment accuracy
- Centralised radiation plan quality review with contouring scores for PTV, heart,
  and brachial plexus
problem_structure:
  objects: 'Two binary treatment factors (radiation dose level: 60 Gy vs 74 Gy; cetuximab:
    yes vs no) applied to a population of patients with unresectable stage IIIA/IIIB
    NSCLC, each receiving concurrent carboplatin/paclitaxel chemotherapy followed
    by consolidation chemotherapy.'
  unknown: The causal effect of each factor (and their interaction) on median overall
    survival, quantified as hazard ratios from Cox proportional hazards models, with
    secondary endpoints of toxicity rates, progression-free survival, and plan-quality
    metrics.
  constraints: Patients must have unresectable stage IIIA or IIIB NSCLC with adequate
    organ function; radiation dose must be delivered via conformal techniques (3D-CRT
    or IMRT); chemotherapy backbone (weekly carboplatin/paclitaxel) is fixed across
    all arms; randomisation stratified by RT technique, Zubrod PS, PET use, and histology.
  objective: Determine whether dose escalation to 74 Gy improves overall survival
    over 60 Gy, and whether adding cetuximab improves overall survival over chemotherapy
    plus radiation alone, each assessed by hazard ratio with prespecified futility
    stopping rules.
  regime: Phase 3 randomised controlled trial regime with N=544 patients, median follow-up
    approximately 4 years, powered to detect a hazard ratio difference in overall
    survival in a heterogeneous multicenter population.
  invariants: The chemotherapy backbone (concurrent carboplatin AUC 2 + paclitaxel
    45 mg/m² weekly, then consolidation paclitaxel 200 mg/m² + carboplatin AUC 6)
    is held constant across all four arms; radiation fractionation schedule (1.8–2.0
    Gy daily fractions) is fixed; the factorial structure guarantees that each factor
    is tested at both levels of the other factor.
failed_attempts:
- approach: Dose escalation to 74 Gy based on encouraging phase 1/2 safety and projected-survival
    data
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Phase 1/2 trials suggested 74 Gy was safe and might improve survival,
    but in the phase 3 setting across 185 institutions the higher dose proved harder
    to deliver—protocol non-compliance rose to 26% versus 17%, mean lung dose increased
    significantly (18.9 Gy vs 16.5 Gy), and heart dose-volume parameters worsened,
    leading to more treatment-related deaths and a 38% higher hazard of death rather
    than a survival benefit.
  span: s:005
- approach: Adding cetuximab (anti-EGFR antibody) to concurrent chemoradiotherapy
    based on phase 2 RTOG 0324 results
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The phase 2 trial showing promise with cetuximab enrolled only 93
    patients without EGFR-based selection; in the phase 3 trial, most patients likely
    lacked EGFR mutations or amplified EGFR expression, diluting any true biological
    effect to undetectability, while grade 3 or higher toxic effects rose from 70%
    to 86%.
  span: s:006
- approach: Reliance on phase 1/2 projected-survival estimates without accounting
    for real-world multicenter delivery complexity
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The projected median survival of roughly 24 months at 74 Gy from
    smaller single-institution studies did not account for inter-institution variability
    in contouring quality, plan compliance, and normal-tissue sparing, all of which
    degraded in the high-dose arm when scaled to 185 centers.
  span: s:020
operator_interface:
  requires:
  - A two-by-two factorial randomised design with independent randomisation of two
    binary interventions
  - Prespecified futility boundaries at interim analyses for each factor
  - A primary endpoint (e.g., overall survival) measurable with adequate follow-up
    and censoring
  - Stratified permuted-block randomisation to balance known prognostic covariates
    across arms
  produces:
  - Definitive hazard ratios with confidence intervals for each main effect and interaction
    in a single trial
  - Early stopping of harmful or futile arms via futility boundaries, limiting patient
    exposure
  - Multivariate identification of secondary predictors (e.g., organ-specific dose-volume
    metrics) from the same dataset
  conflicts_with:
  - When the two interventions are mechanistically dependent (interaction-only effects
    may be missed without adequate power for interaction terms)
  - When the biomarker or patient-selection variable required for one factor is not
    measured at randomisation, diluting the factor effect toward null
  - When the higher-intensity arm requires delivery quality that cannot be standardised
    across sites, confounding the dose-effect with plan-quality artifacts
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A two-by-two factorial randomised design reduces two independent
    intervention questions into a single trial, enabling simultaneous estimation of
    each main effect (and interaction) on a shared survival endpoint with prespecified
    futility stopping rules.

    '
  before_state: 'Two separate therapeutic hypotheses (dose escalation and biomarker-targeted
    addition) each require independent phase 3 validation, but each individually demands
    large sample sizes and long follow-up, making sequential testing slow and resource-intensive.

    '
  obstacle: 'Each hypothesis, tested in isolation, would require its own adequately
    powered trial; the field risks adopting a harmful escalation based on underpowered
    phase 1/2 projections, or adding a targeted agent to an unselected population
    where the biomarker prevalence is too low to detect benefit.

    '
  transformation: 'Cross the two binary interventions (standard vs escalated intensity;
    with vs without targeted agent) into a single 2×2 factorial randomisation, stratify
    by known prognostic covariates, and apply prespecified futility boundaries at
    interim analyses so that each factor''s main effect is tested independently within
    the same cohort.

    '
  invariant_exploited: 'Independence of the two randomisation factors ensures that
    the main effect of each factor is estimated without confounding by the other factor,
    exploiting the orthogonality of the factorial design matrix (no interaction term
    needed for main-effect estimation under randomisation).

    '
  cost_paid: 'Power for detecting interaction effects is typically underpowered (the
    trial is powered for main effects, not interactions); the biomarker-selection
    factor may be diluted if patient selection is not enforced at randomisation; delivery-quality
    heterogeneity across sites can confound the intensity factor if quality control
    is not mandated.

    '
  preconditions:
  - Two interventions whose mechanisms are plausibly independent (no strong mechanistic
    interaction expected)
  - A single primary endpoint (e.g., time-to-event) measurable across all four arms
  - Ability to randomise patients independently to both factors (permuted-block, stratified)
  - Prespecified statistical futility boundaries for early stopping of each factor
  failure_modes:
  - If the two interventions interact synergistically or antagonistically, main-effect
    estimates may mask clinically important interaction effects
  - If one factor requires a patient-selection biomarker not measured at randomisation,
    the factor effect is diluted toward null (as seen with unselected EGFR status)
  - If the higher-intensity arm cannot be delivered with uniform quality across sites,
    the dose-effect is confounded by plan-quality artifacts rather than reflecting
    the true biological effect of intensity
sources:
- id: PMC-4419359
  title: 'Standard-dose versus high-dose conformal radiotherapy with concurrent and
    consolidation carboplatin plus paclitaxel with or without cetuximab for patients
    with stage IIIA or IIIB non-small-cell lung cancer (RTOG 0617): a randomised,
    two-by-two factorial phase 3 study'
  url: https://doi.org/10.1016/s1470-2045(14)71207-0
solves:
- P-standard-dose-versus-high-dose-conformal-radiotherapy-wi
uses:
- factorial-randomized-comparative-trial-design
- prespecified-interim-futility-boundaries
- multivariate-dose-response-survival-analysis
breaks_obstacle:
- dose-escalation-hypothesis-refuted-by-phase3
- unselected-biomarker-addition-futility
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: df0b7f8e35ae
  domain_engineer:
    role: eng-14
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 56.03
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In stage IIIA/IIIB non-small-cell lung cancer, escalating conformal radiation dose from 60 Gy to 74 Gy with concurrent carboplatin/paclitaxel worsened median overall survival (20·3 months vs 28·7 months; hazard ratio [HR] 1·38, 95% CI 1·09–1·76; p=0·004), and adding cetuximab provided no overall survival benefit (HR 1·07, 95% CI 0·84–1·35; p=0·29) [s:003].
- **The Trick:** The trial used a two-by-two factorial randomised design (60 Gy vs 74 Gy, with or without cetuximab) so both questions—dose escalation and anti-EGFR addition—could be answered simultaneously, with permuted-block randomisation stratified by radiotherapy technique, Zubrod performance status, PET use, and histology [s:002][s:009].
- **Counterfactual:** Had the trial not been conducted, the field might have adopted 74 Gy as standard based on phase 1/2 data showing a projected median survival of roughly 24 months, potentially exposing patients to a harmful dose escalation [s:005][s:035].

## 1. What Was the Problem?
Patients with unresectable stage IIIA or IIIB non-small-cell lung cancer faced a therapeutic plateau: the commonly accepted radiation therapy dose (60–63 Gy in 1·8–2·0 Gy fraction sizes) had remained unchanged for more than 30 years since RTOG 7301 [s:005]. Phase 1 and 2 trials had suggested that escalating to 74 Gy with concurrent weekly paclitaxel and carboplatin was safe and resulted in a median overall survival of roughly 24 months, versus a median overall survival of around 17·1 months at 60 Gy in RTOG 9410 [s:005]. Separately, cetuximab—a chimerised IgG1 antibody blocking EGF and TGFα binding to EGFR—had shown promise in the phase 2 RTOG 0324 trial, yielding a median survival of 22·7 months and 24-month overall survival of 49·3% in 93 patients [s:006]. The critical question was whether either intervention would translate into a real overall survival benefit in a definitive phase 3 setting [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The dose-escalation hypothesis rested on phase 1/2 safety and projected-survival data, but those smaller studies could not account for the real-world complexity of delivering 74 Gy with concurrent chemotherapy across 185 institutions [s:005][s:020]. Higher dose plans were harder to execute: protocol non-compliance with radiation therapy was significantly greater in the high-dose group (26% vs 17%; p=0·02), treatment delays were more frequent, and contouring scores for the planning target volume, heart, and brachial plexus were poorer [s:021]. The mean lung dose was significantly higher in the high-dose group (18·9 Gy vs 16·5 Gy; p<0·0001), and lung V20 was also higher (30·9% vs 28·7%; p=0·0012) [s:024]. For cetuximab, the bottleneck was the lack of patient selection by EGFR status—most patients probably did not have EGFR mutations or amplified EGFR expression, diluting any potential benefit [s:036].

## 3. What Solution Worked
The standard-dose arm—60 Gy in 2 Gy daily fractions with concurrent weekly carboplatin (AUC 2) and paclitaxel (45 mg/m²), followed by two cycles of consolidation paclitaxel (200 mg/m²) and carboplatin (AUC 6)—achieved a median overall survival of 28·7 months (95% CI 24·1–36·9), with 116 (58%) of 217 patients alive at 2 years [s:003][s:023][s:011]. This exceeded the anticipated ~17·1 months from RTOG 9410 and set a new benchmark for inoperable stage III NSCLC [s:031]. Cetuximab added no survival benefit (25·0 months vs 24·0 months; HR 1·07, 95% CI 0·84–1·35; p=0·29) and was associated with significantly more grade ≥3 toxic effects (86% vs 70%; p<0·0001) [s:003][s:028][s:030]. The conclusion was definitive: 60 Gy with concurrent chemotherapy remains the standard of care, and cetuximab should not be added [s:035][s:037].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Standard dose outperformed high dose because of toxicity and plan quality:** The 74 Gy arm had more treatment-related deaths (eight vs three), more chemotherapy completion difficulties, and poorer PTV coverage by the 95% isodose line (median 99·3% vs 99·8%) [s:021][s:024][s:032]. Even in a subset analysis restricted to protocol-compliant plans, the 60 Gy group still showed significant overall survival benefit, confirming that the dose result was not an artifact of poor delivery [s:026].
2. **Heart dose was a key predictor of death:** Multivariate analysis identified heart V5 and heart V30 as significant predictors of overall survival, suggesting that the larger low-to-intermediate dose volumes to the heart at 74 Gy contributed to excess mortality [s:025][s:033].
3. **Cetuximab failed because of unselected populations and added toxicity:** Patients were not chosen by EGFR status, and the retrospective H-score analysis showed no clear subgroup benefit—patients with H-score <200 actually had worse median survival with cetuximab (19·5 months vs 29·6 months; p=0·056) [s:029][s:036].
4. **PET staging improved stage assignment:** This was the first RTOG phase 3 trial incorporating diagnostic PET for staging, and stage migration may have contributed to the better-than-expected outcomes in the 60 Gy arm [s:031].
5. **Futility boundaries stopped ineffective arms early:** The high-dose radiation groups were closed at the first interim analysis (June 2011), and the cetuximab comparison crossed its futility boundary at the third interim analysis (June 2013), preventing further patient exposure to inferior or harmful interventions [s:018].

## 5. Concrete Walkthrough / Core Equation
The hazard ratio (HR) from a Cox proportional hazards model relates the log-hazard of two groups. For the radiation dose comparison, HR = 1·38 (95% CI 1·09–1·76) means the high-dose group had 38% higher instantaneous risk of death [s:003]. We can verify the relationship between HR and median survival using the exponential survival model: if S(t) = exp(−λt), then median survival = ln(2)/λ. For two groups, HR = λ_high / λ_low. Given median OS of 28·7 months (standard dose) and 20·3 months (high dose), we can check whether the implied HR is consistent with 1·38 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Median OS from RTOG 0617 (s:003)
median_os_60 = 28.7   # months, standard dose
median_os_74 = 20.3   # months, high dose

# Under exponential model: lambda = ln(2) / median
lambda_60 = np.log(2) / median_os_60
lambda_74 = np.log(2) / median_os_74

# Implied hazard ratio (74 Gy vs 60 Gy)
implied_hr = lambda_74 / lambda_60

# The paper reports HR = 1.38 (95% CI 1.09-1.76)
# Check that implied HR is in the right ballpark (exponential is an approximation)
assert 1.2 < implied_hr < 1.6, f"Implied HR {implied_hr:.3f} outside expected range"

# Verify the direction: HR > 1 means high dose is worse
assert implied_hr > 1.0, "HR should exceed 1 (high dose is harmful)"

# Verify median OS ratio consistency
os_ratio = median_os_60 / median_os_74
assert os_ratio > 1.0, "Standard dose median OS should exceed high dose"
print(f"Implied HR from exponential model: {implied_hr:.3f}")
print(f"OS ratio (60 Gy / 74 Gy): {os_ratio:.3f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The trial's conclusions are verified by several internal consistency checks. First, the futility boundaries were crossed at prespecified interim analyses, providing strong statistical stopping rules rather than post-hoc interpretation [s:016][s:018]. Second, the subset analysis restricted to protocol-compliant radiation plans confirmed that the 60 Gy advantage was not caused by poor delivery in the high-dose arm [s:026]. Third, the cetuximab result was consistent across histological subgroups, with no difference in survival by histology [s:028]. However, the trial has limitations: treatment technique (3D conformal vs IMRT) was not mandated, normal tissue dose constraints were encouraged but not required, and specific heart toxicity outcomes were not tracked [s:010][s:033]. The EGFR H-score analysis was a planned retrospective analysis with limited statistical power (0·36 for the H-score <200 subgroup), so the suggestion of detriment in low-EGFR patients remains hypothesis-generating [s:029]. The finding that heart V5 and V30 predict survival is a major contribution but has not been prospectively validated within this trial's framework [s:033]. Future NRG Oncology trials will incorporate strict heart dose constraints based on these findings [s:035].
