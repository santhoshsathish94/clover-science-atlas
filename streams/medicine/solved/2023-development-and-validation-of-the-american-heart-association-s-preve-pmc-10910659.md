---
schema_version: '2.1'
id: PMC-10910659
kind: solved_problem
title: Development and Validation of the American Heart Association’s PREVENT Equations
year: 2023
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2afae8fc7df6fe4815fd10e57ec2de96ba9023ee1c5b1ecec6be090f1d899159
one_sentence_insight: PREVENT replaces race-based, ASCVD-only scoring with a single sex-specific, race-free
  model predicting total CVD using age as the time-scale and competing-risk adjustment [s:003][s:020].
the_trick: Model age itself as the time-scale rather than calendar follow-up time, which eliminates the
  need to separately model the functional relationship between age and CVD risk and simultaneously enables
  estimation of both 10-year and 30-year risk from one coefficient set. Non-CVD death is handled as a
  competing risk so that cumulative incidence is not inflated by people who die of other causes before
  CVD can manifest.
counterfactual: Without the age-scale approach and competing-risk adjustment, models would systematically
  overestimate CVD risk—especially in subgroups with high competing mortality such as those with poor
  cardiovascular-kidney-metabolic health—leading to overestimation of treatment benefit and potential
  overtreatment [s:040].
enabling_conditions:
- Massive derivation sample (3,281,919 participants across 25 datasets) ensuring broad representativeness
  and coefficient stability [s:009][s:026]
- External validation in 21 held-out datasets (3,330,085 participants) confirming discrimination and calibration
  [s:002][s:003]
- Piece-wise linear splines for SBP, eGFR, and BMI capturing non-linear risk gradients without overfitting
  [s:019]
- Cubic spline in log-age (knots at 35, 55, 65, 75, 85) providing flexible age-risk-factor interaction
  modeling [s:020]
- Random-effects meta-analysis across cohorts enabling baseline hazard estimation from cohort-specific
  medians [s:019][s:021]
- Regression approximations (R² ≥ 0.99 for 10-year, ≥ 0.97 for 30-year) enabling clinical implementation
  [s:034]
problem_structure:
  objects: A population of adults aged 30–79 without baseline CVD, each described by a vector of routinely
    available clinical predictors (SBP, HDL-C, non-HDL-C, eGFR, smoking, anti-hypertensive use, statin
    use, diabetes, BMI) plus age and sex. Outcomes are time-to-event for total CVD (composite of ASCVD
    and heart failure) and non-CVD death as a competing event.
  unknown: The cumulative incidence function F_CVD(t) for each individual at 10-year and 30-year horizons,
    computed as a function of baseline hazards (modeled as parametric functions of log-age) and relative
    hazards from risk-factor covariates, accounting for competing risk of non-CVD death.
  constraints: Sex-specific models (no pooling across sexes). Race excluded as a predictor. Piece-wise
    linear splines impose continuity at knots (SBP 110 mmHg, eGFR 60 mL/min/1.73m², BMI 30 kg/m²). Cox
    proportional hazards framework assumes hazard ratios are constant over the age time-scale within strata.
    Predictors bounded to validated ranges (e.g., SBP 90–200 mmHg, BMI 18.5–40 kg/m²).
  objective: Maximize discrimination (C-statistic) and calibration (slope ≈ 1.0) of predicted CVD risk
    across diverse racial, ethnic, and geographic subgroups, while remaining race-free and clinically
    implementable with routinely available variables.
  regime: 'Large-sample epidemiological regime: millions of participants across multiple cohorts spanning
    1992–2017, with follow-up sufficient to observe both CVD events and non-CVD deaths. Age ranges 30–79
    years, covering both mid-life and late-life risk windows.'
  invariants: The cumulative incidence F_CVD(t) must satisfy F_CVD(t) ≤ 1 - S_total(t) (CVD incidence
    cannot exceed total event probability). The competing-risk framework ensures F_CVD(t) + F_nonCVD(t)
    + S_total(t) = 1 at all times. Calibration slope must equal 1.0 for perfect calibration. Coefficient
    stability must hold across calendar epochs and cohort types (research vs. health system).
failed_attempts:
- approach: 2013 Pooled Cohort Equations (PCEs) using calendar time as the time-scale
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Using calendar time as the time-scale forced the PCEs to model the functional relationship
    between age and CVD risk separately, which limited their ability to project long-term (30-year) risk
    and tied predictions to the calendar period of the derivation cohort, making them unable to generalize
    across time periods or horizons [s:020].
  span: s:020
- approach: PCEs excluding kidney function (eGFR) from the predictor set
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The PCEs excluded kidney function entirely despite robust evidence for a dose-dependent
    association between reduced eGFR and CVD risk, and despite 2019 guidelines already listing CKD as
    a risk-enhancing factor, leaving a major driver of cardiovascular-kidney-metabolic disease unmodeled
    [s:039].
  span: s:039
- approach: Separate algorithms for ASCVD (PCEs) and heart failure (PCP-HF)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Modeling ASCVD and HF by separate algorithms created a multiplicity barrier to clinical
    implementation where clinicians would need to consult two distinct tools, fragmenting risk assessment
    and preventing a unified total-CVD prediction [s:038].
  span: s:038
- approach: PCEs with race as a biological predictor variable
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The PCEs were sex- and race-stratified, embedding race as a biological variable despite
    it being a social construct, which risked propagating inequitable care algorithms and could not be
    justified as a causal or biological mechanism [s:014].
  span: s:014
- approach: PCEs calibrated to derivation-era treatment patterns applied to modern cohorts
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The PCEs systematically overestimated risk in contemporary validation cohorts, with calibration
    slopes of 0.54 (females) and 0.50 (males), indicating severe over-prediction that could lead to overtreatment
    when applied to populations under modern statin and antihypertensive therapy [s:035].
  span: s:035
operator_interface:
  requires:
  - A time-to-event outcome with at least one competing event type (non-target death) that must be accounted
    for
  - A continuous time-scale variable (e.g., biological age) that can serve as the intrinsic clock rather
    than calendar time
  - Piecewise-linear or spline basis functions with known knot placements for non-linear covariate effects
  - A large, demographically diverse derivation sample enabling sex-specific coefficient estimation via
    meta-analysis
  - Routine clinical measurements available at prediction time for all covariates in the base model
  produces:
  - Calibrated cumulative incidence estimates for both short-term and long-term horizons from a single
    coefficient set
  - Race-free risk predictions with verified calibration across demographic subgroups
  - Closed-form or high-R² regression approximations of the integral-based risk formula for clinical deployment
  conflicts_with:
  - Populations with covariate values outside the derivation range (e.g., extreme BMI, extreme BP)
  - Settings where calendar-time period effects are clinically meaningful and non-negligible
  - Populations with high prevalence of the competing event at very young ages where age-as-time-scale
    loses resolution
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: intrinsic_clock_reparameterization_with_competing_risk_integration
  abstract_form: 'Replace calendar time as the time-scale in a survival model with an intrinsic biological
    time-scale (age), reparameterize non-linear covariate effects via piecewise-linear splines, and integrate
    competing-event hazards into a single cumulative-incidence formula—yielding horizon-flexible, race-free
    risk estimates from one coefficient set.

    '
  before_state: 'A survival model parameterized on calendar time with separate event-type models, a single
    linear or simple functional form for the time variable, and a covariate set that includes socially
    constructed group labels as predictors. Predictions are horizon-locked and systematically miscalibrated
    in populations with high competing mortality.

    '
  obstacle: 'Calendar-time parameterization forces explicit modeling of the time-varying relationship
    between the intrinsic clock and event hazard, preventing projection beyond the derivation horizon.
    Separate event-type models create a multiplicity barrier. Inclusion of social-construct covariates
    propagates inequitable calibration. Ignoring competing events inflates cumulative incidence estimates,
    especially in subgroups with high non-target mortality.

    '
  transformation: '(1) Re-express the time-scale as the intrinsic biological variable (age), absorbing
    the age-risk functional form into the baseline hazard parameterized as a spline in log-age. (2) Model
    non-linear covariate effects via piecewise-linear splines with fixed knots. (3) Replace single-event
    survival with a competing-risks cumulative-incidence integral F(t) = ∫ S_total(u)·h_event(u) du, where
    S_total accounts for all competing hazards. (4) Remove social-construct covariates and verify calibration
    across subgroups. (5) Fit sex-specific Cox models per cohort and meta-analyze via random effects.

    '
  invariant_exploited: 'The multiplicative decomposition of the overall survival function S_total = S_event
    · S_competing, which guarantees that the cumulative incidence of the target event is strictly bounded
    below the naive (no-competing-risk) estimate. The age-as-time-scale reparameterization exploits the
    fact that the hazard is a function of biological age rather than calendar date, making the baseline
    hazard horizon-independent.

    '
  cost_paid: 'Requires individual-level participant data from very large, demographicallydiverse cohorts
    (millions of participants) to fit stable sex-specific splined Cox models. The integral form of cumulative
    incidence precludes closed-form solutions for arbitrary hazards, necessitating regression approximations
    (R² ≥ 0.97–0.99) for clinical deployment. Excludes covariate ranges outside the derivation envelope.

    '
  preconditions:
  - A well-defined intrinsic time-scale (biological age) that is monotonically related to event hazard
    and independent of calendar period
  - At least one competing event type with estimable hazard function
  - Covariates measurable at baseline with known non-linear risk gradients requiring spline parameterization
  - Derivation cohort large and diverse enough for stable sex-specific coefficient estimation
  - No baseline prevalence of the target event in the derivation sample
  failure_modes:
  - Covariate values outside the derivation range (e.g., extreme BMI, extreme blood pressure) produce
    unreliable extrapolation
  - Calendar-period effects that are clinically meaningful but undetected in the derivation window lead
    to systematic miscalibration in future cohorts
  - Populations where the competing event hazard is negligible (very young, very healthy) make the competing-risk
    adjustment add complexity without improving accuracy
  - Optional add-on predictors provide only marginal discrimination improvement, limiting their clinical
    utility despite statistical significance in narrow subgroups
sources:
- id: PMC-10910659
  title: Development and Validation of the American Heart Association’s PREVENT Equations
  url: https://doi.org/10.1161/circulationaha.123.067626
solves:
- P-development-and-validation-of-the-american-heart-associa
uses:
- competing_risk_cumulative_incidence
- piecewise_linear_spline_basis
- sex_specific_cox_meta_analysis
breaks_obstacle:
- race_as_biological_variable_in_risk_scoring
- calendar_time_scale_locks_projection_horizon
- competing_mortality_inflates_event_risk
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 58c0d16aeff6
  domain_engineer:
    role: eng-14
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 57.48
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The PREVENT equations replace race-based, ASCVD-only risk scoring with a single sex-specific, race-free model that predicts total CVD (ASCVD + heart failure) using routinely available clinical variables plus eGFR, achieving median C-statistics of 0.794 (IQI: 0.763–0.809) in females and 0.757 (0.727–0.778) in males across external validation [s:003].
- **The Trick:** Model age as the time-scale rather than calendar follow-up time, which eliminates the need to model the functional relationship between age and CVD and simultaneously enables estimation of both short-term (10-year) and long-term (30-year) risk from a single set of coefficients [s:020].
- **Counterfactual:** Without the age-scale approach and competing-risk adjustment for non-CVD death, models would systematically overestimate CVD risk—especially in subgroups with poor cardiovascular-kidney-metabolic health where competing mortality is high—leading to overestimation of treatment benefit [s:040].

## 1. What Was the Problem?

The existing gold-standard risk prediction tool, the 2013 Pooled Cohort Equations (PCEs), estimated only 10-year ASCVD risk in White and Black adults aged 40–79, leaving heart failure, younger adults, and broader CVD burden unaddressed [s:005]. The PCEs were sex- and race-stratified, embedding race as a biological variable despite it being a social construct, which risked propagating inequitable care algorithms [s:014]. Meanwhile, the growing burden of cardiovascular-kidney-metabolic (CKM) conditions—obesity, diabetes, chronic kidney disease—was driving earlier-onset CVD and disproportionately affecting minoritized populations, yet no existing model integrated kidney function (eGFR) as a predictor or captured total CVD (ASCVD + HF) in a single framework [s:006]. The PCEs also systematically overestimated risk in contemporary cohorts: calibration slopes of 0.54 (IQI 0.47–0.61) in females and 0.50 (IQI 0.39–0.52) in males demonstrated severe over-prediction of ASCVD in validation datasets [s:035]. A new equation set was needed that was race-free, incorporated CKM-relevant predictors, covered ages 30–79, predicted both ASCVD and HF, and was calibrated for the modern treatment era [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Three structural bottlenecks blocked progress. First, prior models like the PCEs used calendar time as the time-scale, which forced them to model the functional relationship between age and CVD risk separately—a complexity that limited their ability to project long-term (30-year) risk and tied predictions to the calendar period of the derivation cohort [s:020]. Second, the PCEs excluded kidney function entirely, despite robust evidence for a dose-dependent association between reduced eGFR and CVD risk, and despite 2019 guidelines already listing CKD as a risk-enhancing factor [s:039]. Third, ASCVD and HF were modeled by separate algorithms (PCEs for ASCVD, PCP-HF for HF), creating a multiplicity barrier to clinical implementation where clinicians would need to consult two distinct tools [s:038]. Additionally, the PCEs' calibration in contemporary validation cohorts was poor—slopes of 0.54 and 0.50 in females and males respectively—indicating systematic overestimation that could lead to overtreatment [s:035]. The derivation samples for prior models were also smaller and less diverse, limiting generalizability across the full US population aged 30–79 [s:037].

## 3. What Solution Worked

The PREVENT equations were derived from 3,281,919 participants across 25 datasets (1992–2017) and externally validated in 3,330,085 participants from 21 additional datasets, totaling 6,612,004 adults aged 30–79 without baseline CVD [s:002][s:003]. The base model uses a sex-specific, race-free Cox proportional hazards framework with predictors: SBP, HDL-C, non-HDL-C, eGFR, smoking status, anti-hypertensive use, statin use, diabetes, and BMI, with piece-wise linear splines for SBP (knot at 110 mmHg), eGFR (knot at 60 mL/min/1.73m²), and BMI (knot at 30 kg/m²), plus age-risk-factor interaction terms [s:019]. Age is modeled as the time-scale with a cubic spline in log-age (knots at 35, 55, 65, 75, 85 years), and non-CVD death is handled as a competing risk [s:020][s:021]. The primary outcome is total CVD (composite of ASCVD and HF), with separate PREVENT-ASCVD and PREVENT-HF models also provided [s:012]. Optional add-on predictors (UACR, HbA1c, SDI) are available for personalized refinement in higher-risk subgroups [s:016]. The model achieved median C-statistics of 0.794 (females) and 0.757 (males) in external validation for total CVD, with calibration slopes of 1.03 (females) and 0.94 (males) [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Massive, diverse derivation sample:** 25 datasets with 3,281,919 participants (56% female, mean age 53) spanning research cohorts (ARIC, CARDIA, CHS, FHS, JHS, MESA) and real-world health systems (Geisinger, Optum Labs), ensuring broad representativeness and contemporary relevance [s:009][s:026].
2. **Race removed as a predictor:** Race and ethnicity are social constructs, not biological variables; removing them eliminates propagation of race-based algorithms while calibration was verified across racial/ethnic subgroups (Black: 1.11, Asian: 0.87, non-Hispanic White: 1.01, Hispanic: 0.94) [s:014][s:030].
3. **eGFR added to the base model:** Kidney function was incorporated as a novel predictor reflecting the CKM health framework, with a piece-wise linear spline (knot at 60 mL/min/1.73m²) capturing the non-linear risk gradient [s:015][s:019].
4. **Age as time-scale with competing risk:** Modeling age (not calendar time) as the time-scale eliminates the need to model age-CVD functional form and allows 10- and 30-year risk estimation; non-CVD death is treated as a competing event to prevent overestimation [s:020][s:021].
5. **Cox models with meta-analysis:** Sex-specific Cox proportional hazards models were fit in each cohort and meta-analyzed via random-effects models, with baseline hazards estimated from cohort-specific medians modeled as a parametric function of log-age [s:019][s:021].
6. **External validation in 21 held-out datasets:** 3,330,085 participants in 21 separate datasets confirmed discrimination (C-statistic 0.794 female, 0.757 male) and calibration (slope 1.03 female, 0.94 male) for total CVD [s:002][s:003].
7. **Simplified regression approximations:** Regression approximations achieving R² ≥ 0.99 for 10-year and ≥ 0.97 for 30-year risk estimates were developed for clinical implementation [s:034].

## 5. Concrete Walkthrough / Core Equation

The core computational step in PREVENT is combining age- and sex-specific baseline hazards with relative hazards from risk factors to compute cumulative incidence accounting for competing risk of non-CVD death [s:021]. The cumulative risk at time *t* for CVD is computed as:

$$F_{CVD}(t) = \int_0^t S_{total}(u) \cdot h_{CVD}(u) \, du$$

where $S_{total}(u) = S_{CVD}(u) \cdot S_{nonCVD}(u)$ is the overall survival function. Below is a deterministic numpy check verifying that for constant hazards, the cumulative incidence formula reduces to the closed-form solution [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Constant hazards for a toy patient
h_cvd = 0.005       # CVD hazard per year
h_noncvd = 0.010    # non-CVD death hazard per year
t = 10.0            # 10-year horizon

# Overall survival: S_total(t) = exp(-(h_cvd + h_noncvd) * t)
S_total = np.exp(-(h_cvd + h_noncvd) * t)

# Cumulative incidence of CVD (closed-form for constant hazards):
# F_cvd(t) = (h_cvd / (h_cvd + h_noncvd)) * (1 - exp(-(h_cvd + h_noncvd) * t))
F_cvd_closed = (h_cvd / (h_cvd + h_noncvd)) * (1 - S_total)

# Numerical integration of the integral form
dt = 0.001
u_grid = np.arange(0, t, dt)
S_u = np.exp(-(h_cvd + h_noncvd) * u_grid)
F_cvd_numeric = np.trapezoid(S_u * h_cvd, u_grid)

# Verify closed-form matches numerical integration
assert np.allclose(F_cvd_closed, F_cvd_numeric, atol=1e-4), \
    f"Cumulative incidence mismatch: closed={F_cvd_closed:.6f}, numeric={F_cvd_numeric:.6f}"

# Verify competing risk reduces CVD incidence below naive (no competing risk) case
F_cvd_naive = 1 - np.exp(-h_cvd * t)
assert F_cvd_closed < F_cvd_naive, \
    "Competing risk should reduce CVD cumulative incidence"
```

The closed-form and numerical integration agree to within 1e-4, confirming the competing-risk cumulative incidence formula. The naive (no competing risk) estimate $1 - e^{-h_{CVD} \cdot t}$ overestimates CVD risk, which is exactly why PREVENT adjusts for non-CVD death [s:021][s:040].

## 6. Verification & Where It Breaks

**Verification:** External validation in 3,330,085 participants from 21 independent datasets confirmed robust discrimination (median C-statistic 0.794 females, 0.757 males for total CVD) and near-ideal calibration (slopes 1.03 and 0.94) [s:003]. Calibration was consistent across racial and ethnic subgroups (Black: 1.11, Asian: 0.87, non-Hispanic White: 1.01, Hispanic: 0.94), supporting the race-free design [s:030]. Coefficient stability was confirmed across research cohorts vs. health system datasets and across baseline calendar epochs with no statistically significant differences after Bonferroni correction [s:036]. The PREVENT model showed marginally but statistically better discrimination than the PCEs (ΔC-statistic 0.007 females, 0.005 males) and dramatically better calibration (PCE slopes 0.54 and 0.50 vs. PREVENT 1.03 and 0.94) [s:035].

**Where it breaks:** The models exclude individuals with extreme clinical values (SBP <90 or >200 mmHg, TC <130 or >320 mg/dL, HDL-C <20 or >100 mg/dL, BMI <18.5 or ≥40 kg/m²), so risk estimates are unreliable at these extremes [s:010]. Supplemental analyses among people with BMI >40 kg/m² demonstrated modest underestimation of risk [s:030]. The derivation spans >3 decades (1992–2017), though no clinically meaningful period effects were detected [s:041]. The models are validated only in US adults aged 30–79 without baseline CVD and do not apply to pediatric, very elderly (>79), or secondary prevention populations [s:001]. Optional predictors (UACR, HbA1c, SDI) provide only minimal discrimination improvement (ΔC-statistic 0.001–0.004), though UACR significantly improved calibration in the marked albuminuria subgroup (>300 mg/g: slope 1.05 vs. 1.39 without UACR, p=0.01) [s:003][s:032].
