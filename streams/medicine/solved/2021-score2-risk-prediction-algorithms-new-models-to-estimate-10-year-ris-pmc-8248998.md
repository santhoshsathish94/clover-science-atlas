---
schema_version: '2.1'
id: PMC-8248998
kind: solved_problem
title: 'SCORE2 risk prediction algorithms: new models to estimate 10-year risk of cardiovascular disease
  in Europe'
year: 2021
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: a37e66cfd297be50aa2325254cb050c44ccde6cdb02c81b8180857ea95667b58
one_sentence_insight: SCORE2 replaces a fatal-CVD-only endpoint with a competing-risk-adjusted combined
  fatal-plus-non-fatal model, recalibrated to four European risk regions via mortality-to-incidence multipliers.
the_trick: The team derived sex-specific relative risks from 677,684 individuals across 45 cohorts using
  combined fatal and non-fatal CVD events with competing-risk adjustment, then recalibrated those relative
  risks to each of four European regions by applying sex- and age-specific mortality-to-incidence multipliers
  estimated from five large population registries. This two-layer design—pooled derivation of relative
  risks plus region-specific recalibration of baseline hazards—avoids re-deriving separate models per
  region while capturing a 15-fold spread in regional CVD burden.
counterfactual: Without competing-risk adjustment, CVD risk would be systematically over-estimated in
  older individuals who are more likely to die from non-CVD causes before a CVD event occurs. Without
  combining fatal and non-fatal events, total CVD burden—especially in younger populations where case-fatality
  rates are lower—would be severely underestimated, leaving the majority of preventable events invisible
  to the risk model.
enabling_conditions:
- Individual-participant data from 45 prospective cohorts (677,684 individuals, 30,121 CVD events) spanning
  13 European countries, providing sufficient statistical power for sex-specific competing-risk estimation.
- Five large population registries (CPRD, Finnish and Swedish registries, Estonian Biobank, HAPIEE) yielding
  stable sex- and age-specific mortality-to-incidence multipliers across calendar time and within regions.
- WHO-reported country-specific CVD mortality rates available for all European countries, enabling region-level
  recalibration without requiring sparse local incidence data.
- External validation cohort of 25 prospective cohorts (1,133,181 individuals, 43,492 CVD events) across
  15 countries confirming discrimination generalizes beyond derivation data.
problem_structure:
  objects: Individual-level risk-factor vectors (age, smoking status, systolic blood pressure, total cholesterol,
    HDL cholesterol) mapped through sex-specific linear predictors to absolute 10-year CVD risk, with
    region-specific baseline hazards serving as recalibration anchors.
  unknown: The absolute 10-year risk of fatal and non-fatal cardiovascular disease for each individual,
    stratified by sex, age, and European risk region (low, moderate, high, very high).
  constraints: The model must account for competing risks of non-CVD death (preventing over-estimation
    in older ages), must combine fatal and non-fatal endpoints (preventing under-estimation in younger
    ages), and must be recalibratable to regional mortality rates without re-deriving relative risks per
    region.
  objective: Maximize discrimination (C-index) and calibration accuracy of 10-year CVD risk estimates
    across heterogeneous European populations while maintaining a single derivation model with region-specific
    recalibration.
  regime: 'Large-sample epidemiological regime: hundreds of thousands of individuals with tens of thousands
    of events, spanning ages 40–69, across populations with 15-fold variation in regional CVD mortality
    rates.'
  invariants: Sex-specific relative risks (the ratios of hazard between risk-factor profiles) are assumed
    invariant across European regions; only the baseline hazard scales by region via the mortality-to-incidence
    multiplier. The mortality-to-incidence multiplier itself is assumed stable across calendar time and
    consistent within regions.
failed_attempts:
- approach: SCORE model using CVD mortality as sole endpoint
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: SCORE modeled only fatal CVD events, systematically underestimating total CVD burden
    because many CVD events are non-fatal; this underestimation is particularly severe in younger individuals
    where case-fatality rates are lower, meaning the majority of preventable events were invisible to
    the model.
  span: s:010
- approach: SCORE recalibrated to contemporary mortality rates without endpoint change
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: 'Simply updating SCORE''s calibration to post-1986 mortality rates would not solve the
    fundamental structural problem: a mortality-only model still misses non-fatal events, and the gap
    between mortality and total incidence widens as case-fatality decreases, so recalibration cannot recover
    the missing observable.'
  span: s:010
- approach: SCORE without competing-risk adjustment for non-CVD deaths
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: SCORE did not adjust for competing risks of non-CVD death, a statistical omission that
    inflates CVD risk estimates in older age groups where competing mortality is substantial, conflating
    the probability of dying from CVD with the probability of surviving long enough to experience a CVD
    event.
  span: s:010
operator_interface:
  requires:
  - A derivation model with sex-specific relative risks estimated from pooled individual-participant data
    with combined (fatal + non-fatal) endpoints
  - Region-specific baseline mortality rates from a reliable vital-registration source
  - Sex- and age-specific mortality-to-incidence multipliers estimated from population registries with
    sufficient event counts
  - Competing-risk (non-target-cause death) data to prevent overestimation in high-competing-mortality
    strata
  produces:
  - Region-calibrated absolute 10-year risk estimates for combined fatal and non-fatal events, with discrimination
    validated across independent external cohorts
  - A single derivation model adapted to multiple regional risk landscapes without re-derivation, via
    baseline-hazard rescaling
  conflicts_with:
  - Regions where mortality-to-incidence multipliers are unstable across calendar time or heterogeneous
    within region
  - Populations outside the derivation age range or with high prevalence of the excluded comorbidity conditions
  - Settings where baseline mortality data are unreliable due to incomplete vital registration
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'A derivation model''s baseline hazard is rescaled by empirically estimated, stratum-specific
    multiplier factors (mapping a proxy observable to the target observable) so that a single relative-risk
    structure produces calibrated absolute risk estimates across heterogeneous sub-populations without
    re-deriving the model.

    '
  before_state: 'A prediction model with sex-specific relative risks derived from pooled data, but whose
    baseline hazard is anchored to a single population''s outdated mortality rates and whose endpoint
    captures only one outcome type (fatal events), systematically mis-calibrating absolute risk across
    regions and age strata.

    '
  obstacle: 'The target observable (combined fatal + non-fatal event incidence) is not directly observable
    at the population level in most regions, while a proxy observable (mortality) is available but underestimates
    the target by a stratum-dependent, non-constant factor; additionally, competing risks from non-target-cause
    events inflate naive estimates in high-mortality strata.

    '
  transformation: '(1) Derive relative risks from pooled data using combined endpoints with competing-risk
    adjustment. (2) Estimate sex- and age-specific mortality-to-incidence multipliers from large population
    registries. (3) Rescale the derivation model''s baseline hazard by these multipliers for each target
    region, preserving the relative-risk structure while adapting absolute risk to regional incidence
    rates.

    '
  invariant_exploited: 'The mortality-to-incidence multiplier is approximately stable across calendar
    time and consistent within homogeneous risk regions, allowing a single multiplier set per stratum
    to serve as a reliable bridge between the observable proxy (mortality) and the unobservable target
    (total incidence).

    '
  cost_paid: 'Requires large-scale population registry data (millions of individuals) to estimate stable
    multipliers; assumes multiplier homogeneity within regions (unverifiable in data-sparse regions);
    multiplier data may embed treated populations, causing residual underestimation of contemporary risk;
    the model''s applicability is bounded to the derivation age range and comorbidity exclusions.

    '
  preconditions:
  - Pooled individual-participant data with combined endpoints and sufficient event counts for stable
    relative-risk estimation
  - Reliable region-specific mortality rates from a standardized vital-registration source
  - Population registries with enough events to estimate sex- and age-specific mortality-to-incidence
    multipliers that are temporally and spatially stable within each region
  - Competing-risk data (non-target-cause mortality) to adjust for overestimation in high-competing-mortality
    strata
  failure_modes:
  - Multiplier instability across calendar time or within heterogeneous sub-regions invalidates the recalibration
  - Incomplete vital registration in target regions produces unreliable baseline mortality inputs
  - Multiplier data sourced from populations with high prevalence of preventive treatments causes systematic
    underestimation of contemporary risk
  - Extrapolation beyond the derivation age range or to populations with excluded comorbidities yields
    uncalibrated estimates
sources:
- id: PMC-8248998
  title: 'SCORE2 risk prediction algorithms: new models to estimate 10-year risk of cardiovascular disease
    in Europe'
  url: https://doi.org/10.1093/eurheartj/ehab309
solves:
- P-score2-risk-prediction-algorithms-new-models-to-estimate
uses:
- competing_risk_survival_estimation
- mortality_to_incidence_multiplier_recalibration
- pooled_individual_participant_data_derivation
breaks_obstacle:
- fatal_only_endpoint_underestimation
- outdated_baseline_calibration
- competing_risk_omission_inflation
depends_on: []
combines_with:
- W2225109326
provenance:
  memory_snapshot_sha: 6ad6e44aaa52
  domain_engineer:
    role: eng-14
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 69.17
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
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
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** SCORE2 replaces the old SCORE algorithm's fatal-CVD-only endpoint with a competing-risk-adjusted model for combined fatal and non-fatal CVD events, recalibrated to contemporary European incidence rates across four risk regions, yielding better discrimination (C-index improvement of 0.0100 over SCORE, P < 0.001) and more accurate risk estimates especially at younger ages [s:007][s:010].
- **The Trick:** The authors derived sex-specific relative risks from 677,684 individuals across 45 cohorts, then recalibrated those models to each European region's contemporary CVD mortality rates using sex- and age-specific mortality-to-incidence multipliers estimated from five large population registries, thereby adapting a single derivation model to four distinct regional risk landscapes without re-deriving from scratch [s:004][s:006].
- **Counterfactual:** Without competing-risk adjustment for non-CVD deaths, CVD risk would be over-estimated in older individuals; without combining fatal and non-fatal events, total CVD burden—particularly in younger populations with lower case-fatality rates—would be systematically underestimated [s:010].

## 1. What Was the Problem?
Cardiovascular disease caused an estimated 18.6 million deaths globally in 2019 and remained the leading cause of morbidity and mortality in Europe [s:003]. The ESC's existing risk prediction algorithm, SCORE, had two critical limitations: it modeled only fatal CVD outcomes, thereby underestimating total CVD risk (especially non-fatal events), and it was based on data collected before 1986, making it outdated relative to contemporary CVD incidence patterns [s:003][s:010]. Additionally, SCORE did not account for competing risks from non-CVD deaths, which could lead to over-estimation of CVD risk in older populations [s:010]. The goal was to develop an updated model—SCORE2—that estimates 10-year fatal and non-fatal CVD risk in individuals aged 40–69 without prior CVD or diabetes, tailored to the full spectrum of European regional risk variation [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The original SCORE model suffered from three compounding deficiencies. First, it used CVD mortality as its sole endpoint, which systematically underestimates total CVD burden because many CVD events are non-fatal; this underestimation is particularly severe in younger individuals where case-fatality rates are lower [s:010]. Second, SCORE's calibration was anchored to data collected before 1986, meaning it could not reflect contemporary CVD mortality patterns across Europe [s:010]. Third, SCORE did not adjust for competing risks of non-CVD death, a statistical omission that inflates CVD risk estimates in older age groups where competing mortality is substantial [s:010]. Simply recalibrating SCORE to contemporary mortality rates would not have solved the fundamental problem: a mortality-only model still misses non-fatal events, and the gap between mortality and total incidence widens as case-fatality decreases [s:010]. The bottleneck was therefore structural—requiring a new derivation with combined endpoints and competing-risk methodology, not just a recalibration of the old model [s:010].

## 3. What Solution Worked
The SCORE2 team executed a four-phase strategy [s:004]. First, they derived sex-specific, competing-risk-adjusted prediction models for fatal and non-fatal CVD using individual-participant data from 45 prospective cohorts spanning 13 European countries, encompassing 677,684 individuals and 30,121 CVD events [s:002][s:004]. The model incorporated age, smoking status, and other conventional CVD risk factors [s:002]. Second, they recalibrated these models to each of four European risk regions (low, moderate, high, very high) using WHO-reported country-specific CVD mortality rates combined with sex- and age-specific mortality-to-incidence multipliers derived from five large population data sources including CPRD, Finnish and Swedish registries, the Estonian Biobank, and HAPIEE [s:004][s:005]. Third, they externally validated the recalibrated models using individual-participant data from 25 additional prospective cohorts involving 1,133,181 individuals across 15 European countries with 43,492 observed CVD events [s:004][s:007]. Fourth, they applied the recalibrated models to simulated contemporary populations to illustrate regional risk distributions [s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Derivation of relative risks from massive pooled data.** The team pooled individual-participant data from 45 cohorts (677,684 individuals, 30,121 CVD events) to estimate sex-specific relative risks for combined fatal and non-fatal CVD, achieving a C-index of 0.739 (95% CI 0.736–0.741) in the derivation dataset [s:006].
2. **Competing-risk adjustment.** The models accounted for non-CVD deaths as competing events, preventing over-estimation of CVD risk in older individuals where non-CVD mortality is high [s:010].
3. **Regional recalibration via mortality-to-incidence multipliers.** WHO country-specific CVD mortality rates were converted to estimated CVD incidence using sex- and age-specific multipliers derived from five population registries (5,256,013 men and 5,520,453 women, with 731,265 CVD events), which were found to be stable across calendar time and consistent within regions [s:006][s:011].
4. **External validation confirmed discrimination.** In 25 validation cohorts (1,133,181 individuals, 43,492 CVD events), cohort-specific C-indices ranged from 0.67 (0.65–0.68) to 0.81 (0.76–0.86), with moderate-to-good discrimination in all four risk regions [s:007].
5. **SCORE2 outperformed SCORE.** The difference in C-index between SCORE2 and SCORE was 0.0100 (95% CI 0.0085, 0.0115; P < 0.001), with the greatest improvement at ages 40–50 years (difference in C-index: 0.0213) [s:007].
6. **Regional risk variation illustrated.** When applied to simulated populations, the proportion of individuals aged 40–69 with estimated risk >10% ranged from 3.4% in the low-risk region to 51% in the very high-risk region for men, and from 0.1% to 32% for women [s:008].

## 5. Concrete Walkthrough / Core Equation
The core of SCORE2's recalibration is converting a model's baseline hazard (derived from pooled cohort data) to a region-specific baseline by applying a mortality-to-incidence multiplier. The recalibrated absolute risk for an individual follows a standard survival-model form: R_region(t) = 1 − exp(−λ_region(t) · exp(Σ βᵢxᵢ)), where λ_region(t) is the region- and age-specific baseline hazard adjusted by the mortality-to-incidence multiplier, and Σ βᵢxᵢ is the linear predictor from the individual's risk factors [d:toy_check]. Below is a deterministic numpy check verifying that applying a multiplier to a baseline hazard correctly scales the cumulative hazard and produces the expected recalibrated risk [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy baseline hazard rate (per year) from derivation cohort
lambda_base = 0.012

# Mortality-to-incidence multiplier for a moderate-risk region, age 55, male
multiplier = 1.8

# Recalibrated baseline hazard
lambda_region = lambda_base * multiplier

# Time horizon: 10 years
t = 10.0

# Linear predictor (sum of beta_i * x_i) for a hypothetical individual
linear_predictor = 0.5

# Cumulative hazard
H_base = lambda_base * t * np.exp(linear_predictor)
H_region = lambda_region * t * np.exp(linear_predictor)

# Absolute 10-year risk (competing-risk-free simplified form)
R_base = 1 - np.exp(-H_base)
R_region = 1 - np.exp(-H_region)

# Verify: recalibrated risk is higher than base risk
assert R_region > R_base, "Recalibrated risk must exceed base risk"

# Verify: ratio of cumulative hazards equals the multiplier exactly
assert np.isclose(H_region / H_base, multiplier), "Hazard ratio must equal multiplier"

# Verify: risk transformation is monotone and bounded in (0,1)
assert 0 < R_base < 1 and 0 < R_region < 1, "Risk must be in (0,1)"

# Verify: specific numeric check
expected_H_base = 0.012 * 10 * np.exp(0.5)
expected_H_region = 0.012 * 1.8 * 10 * np.exp(0.5)
assert np.isclose(H_base, expected_H_base), "Base cumulative hazard mismatch"
assert np.isclose(H_region, expected_H_region), "Region cumulative hazard mismatch"
```

## 6. Verification & Where It Breaks
SCORE2 was externally validated in 25 prospective cohorts from 15 European countries (1,133,181 individuals, 43,492 CVD events), demonstrating moderate-to-good discrimination with cohort-specific C-indices from 0.67 (0.65–0.68) to 0.81 (0.76–0.86) [s:007]. The model's improvement over SCORE was statistically robust (C-index difference 0.0100, 95% CI 0.0085–0.0115; P < 0.001) and most pronounced at younger ages where the fatal-only endpoint of SCORE was most deficient [s:007]. However, several limitations are acknowledged. The mortality-to-incidence multipliers were assumed valid across countries within each risk region—an assumption difficult to verify due to sparse incidence data in high- and very-high-risk regions [s:011]. The multiplier data likely included some individuals already on CVD prevention therapies (statins, antihypertensives), which may cause the model to underestimate contemporary CVD risk [s:011]. The model applies only to individuals aged 40–69 without prior CVD or diabetes, so it does not address secondary prevention populations or younger age groups [s:002]. Finally, the model's regional recalibration depends on WHO mortality data being representative of each country, which may not hold for countries with incomplete vital registration [s:011].
