---
schema_version: '2.1'
id: PMC-3786581
kind: solved_problem
title: 'Multi-ethnic reference values for spirometry for the 3–95-yr age range: the
  global lung function 2012 equations'
year: 2012
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: fd307d3a88dacfa9a44d9e105acd528bfa73a31b7c6b1276a8db936c6bb9c07d
one_sentence_insight: A massive multi-ethnic dataset of 97,759 healthy non-smokers
  from 33 countries, modeled with the LMS method, yields globally applicable spirometric
  reference equations spanning ages 3–95.
the_trick: The LMS (Lambda-Mu-Sigma) method within GAMLSS simultaneously models the
  mean, coefficient of variation, and skewness of spirometric indices as smooth spline
  functions of age and height, capturing the complex non-linear growth and changing
  variability across the entire lifespan. This allows derivation of age-specific lower
  limits of normal from the 5th centile of the fitted distribution rather than relying
  on static percentage thresholds like 80% of predicted.
counterfactual: Without the LMS framework, simple linear or static-percentage models
  cannot capture the age-dependent skewness and changing scatter of lung function
  data, producing inaccurate LLNs especially in childhood and old age. Without the
  multi-ethnic collation, reference values remain restricted to Caucasian-centric
  equations that misclassify obstruction in underrepresented populations.
enabling_conditions:
- Large-scale collation of 97,759 healthy non-smoker records from 72 centres across
  33 countries
- Availability of GAMLSS software implementing the LMS method with spline-based distributional
  modeling
- Standardized spirometry protocols and shared quality-filtering criteria enabling
  cross-centre data pooling
- Identification of four major ethnic groups with statistically coherent residual
  distributions
problem_structure:
  objects: Spirometric indices (FEV1, FVC, FEV1/FVC) as functions of age, height,
    sex, and ethnicity, observed in healthy non-smoking individuals across a 3–95
    year age range.
  unknown: Continuous prediction equations (mean, coefficient of variation, skewness
    as smooth functions of age and height) and the resulting age-specific lower limits
    of normal for each spirometric index across ethnic groups.
  constraints: Data must come from healthy non-smokers with verified ethnicity, adequate
    forced expiratory time, and no suspected respiratory disease; ethnic groups must
    show statistical coherence in residuals; the model must remain continuous from
    age 3 to 95.
  objective: Derive globally applicable, age-specific reference prediction equations
    and LLNs that minimize misclassification of airway obstruction across diverse
    populations and the full lifespan.
  regime: Large-sample epidemiological regime (n ≈ 10^5) spanning paediatric to geriatric
    ages, with heterogeneous multi-ethnic subpopulations requiring proportional adjustment
    rather than separate small-sample equations.
  invariants: FEV1 scales as a power law of height (exponent ~2.22 for males); FEV1/FVC
    ratio shows proportional ethnic differences; the coefficient of variation of the
    collated dataset falls within the range of individual contributing studies, confirming
    collation consistency.
failed_attempts:
- approach: Small-sample, single-centre reference equations for limited populations
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Previous studies relied on small sample sizes that lacked the statistical
    power to detect subtle ethnic differences or derive accurate lower limits of normal,
    and their results could not be combined across geographic or ethnic groups due
    to methodological inconsistencies.
  span: s:005
- approach: Simple linear or static-percentage prediction models (e.g., fixed 80%
    of predicted as LLN)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Simple linear models failed to capture the skewness and changing
    variability (coefficient of variation) inherent in biological lung function data
    across childhood growth, adulthood, and ageing, making static percentage thresholds
    inaccurate at different ages.
  span: s:006
- approach: Ethnicity-specific equations limited primarily to Caucasian populations
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing publications related primarily to Caucasians and did not
    cover the rest of the world or diverse ethnic groups adequately, leaving the majority
    of the global population without appropriate reference standards.
  span: s:007
operator_interface:
  requires:
  - A large, multi-site dataset of healthy baseline observations spanning the full
    domain of the covariate (age) with sufficient per-age-bin sample size
  - A continuous covariate (e.g., a scaling variable like height) that enters the
    prediction as a power-law or log-linear term
  - Ability to partition the population into discrete sub-groups whose distributional
    residuals are statistically homogeneous within each group
  produces:
  - A continuous, age-specific prediction equation parameterized by three smooth spline
    functions (location, scale, shape) of the covariates
  - Age-dependent lower/upper limits of normal derived from the fitted centile of
    the LMS distribution, replacing static percentage thresholds
  - A composite reference equation for unrepresented sub-groups via averaging of group-specific
    adjustments
  conflicts_with:
  - Populations whose physiological distribution is too heterogeneous to assign to
    any defined sub-group (e.g., high within-group variance)
  - Covariate ranges outside the training domain (extrapolation beyond age 3–95 or
    height range)
  - Input covariates with high measurement error (e.g., height misreported by >1 cm),
    where the power-law exponent amplifies the error
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A heterogeneous, multi-site observational dataset is reduced to
    a unified parametric prediction interface by fitting three smooth spline functions
    (location, coefficient of variation, skewness) of covariates within a generalized
    additive model for location, scale, and shape (GAMLSS) framework, then partitioning
    the population into discrete sub-groups whose distributional residuals are homogeneous,
    and finally averaging sub-group adjustments to produce a composite reference for
    unrepresented populations.

    '
  before_state: 'A collection of small, ethnically fragmented, and methodologically
    inconsistent observational datasets, each covering only a narrow age or population
    range, with no unified statistical model capable of capturing the non-linear,
    age-dependent changes in mean, variance, and skewness of the target variable.

    '
  obstacle: 'No single existing dataset or statistical model spans the full covariate
    domain (e.g., entire age range) with sufficient sample size to reliably estimate
    distributional parameters; simple linear or static-threshold models fail to capture
    the changing skewness and coefficient of variation inherent in the biological
    or physical quantity across the domain.

    '
  transformation: '(1) Collate and filter heterogeneous datasets into a single pooled
    sample with shared quality criteria. (2) Partition the population into discrete
    sub-groups based on origin and statistical homogeneity of residuals. (3) Within
    each sub-group, fit the LMS method: model the conditional distribution of the
    target as a Box-Cox power transformation whose parameters (lambda for skewness,
    mu for location, sigma for scale) are smooth spline functions of the covariates
    (age, a scaling variable). (4) Derive centile-based thresholds (e.g., 5th centile)
    from the fitted LMS distribution at each covariate value, replacing static percentage
    cutoffs. (5) For unrepresented sub-groups, derive a composite equation by averaging
    the sub-group-specific intercept adjustments.

    '
  invariant_exploited: 'The conditional distribution of the target variable, after
    a Box-Cox power transformation parameterized by age-dependent lambda, mu, and
    sigma, is approximately Gaussian at every covariate value; this allows a single
    smooth parametric family to capture the full age-dependent shift in location,
    spread, and skewness without requiring separate models per age bin.

    '
  cost_paid: 'Requires a very large pooled dataset (order 10^5 records) from many
    sites to achieve sufficient per-age-bin sample size for stable spline fitting;
    sub-group partitioning is approximate and may exclude heterogeneous populations;
    the composite "Other" equation for unrepresented groups is a provisional average
    that may not reflect specific physiological differences; input covariate measurement
    errors are amplified by the power-law exponent (e.g., ~2.2x for height).

    '
  preconditions:
  - The target variable's conditional distribution must be well-approximated by a
    Box-Cox power-of-Gaussian family at each covariate value
  - A continuous scaling covariate (e.g., height) must exist that enters the prediction
    as a power-law or log-linear relationship with the target
  - The population must be partitionable into sub-groups whose within-group distributional
    residuals are statistically homogeneous
  - Sufficient sample size per age bin to support stable estimation of three smooth
    spline functions
  failure_modes:
  - Populations with high within-group heterogeneity cannot be cleanly assigned to
    any sub-group, degrading the composite equation's accuracy
  - Extrapolation beyond the observed covariate range (e.g., age < 3 or > 95) produces
    unreliable predictions due to spline boundary effects
  - High measurement error in the scaling covariate is amplified by the power-law
    exponent, leading to significant prediction bias
  - If the conditional distribution is multi-modal or has covariate-dependent shape
    changes not captured by the three-spline LMS parameterization, the fitted centiles
    will be systematically biased
sources:
- id: PMC-3786581
  title: 'Multi-ethnic reference values for spirometry for the 3–95-yr age range:
    the global lung function 2012 equations'
  url: https://doi.org/10.1183/09031936.00080312
solves:
- P-multi-ethnic-reference-values-for-spirometry-for-the-3-9
uses:
- lms_gamlss_spline_fitting
- multi_cohort_data_collation
- power_law_scaling_model
breaks_obstacle:
- small_nonrepresentative_reference_samples
- static_threshold_inaccuracy_across_age
- non_linear_distribution_skewness_across_lifespan
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 38f70fbfe35b
  domain_engineer:
    role: eng-14
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 59.88
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The ERS Global Lung Function Initiative 2012 equations provide globally applicable, multi-ethnic spirometric reference values for FEV1, FVC, and FEV1/FVC across the 3–95 year age range by using 97,759 records from healthy non-smokers at 72 centres in 33 countries to derive continuous prediction equations and age-dependent lower limits of normal [s:001][s:004].
- **The Trick:** The equations use the LMS (λ, µ, σ) method within GAMLSS to simultaneously model the mean (µ), the coefficient of variation (σ), and skewness (λ) as smooth spline functions of age and height, which yields age-specific lower limits of normal instead of a fixed percentage of predicted [s:002][s:015].
- **Counterfactual:** Without this collation and LMS modelling, interpretation would remain tied to a plethora of published reference equations, most relating to Caucasians, where the appropriateness of the chosen model was not tested and the LLN or ULN was not properly derived [s:005][s:007].

## 1. What Was the Problem?
Pulmonary function tests play a pivotal role in respiratory medicine: they diagnose airways obstruction, assess its severity and prognosis, delineate risk factors such as preoperative assessment, detect early lung disease, and monitor normal lung growth and lung function decline [s:005]. Unlike most biological indices such as plasma concentrations of chemical analytes or hormones, pulmonary function varies with age, standing height, sex and ethnicity, so results must be compared to predicted values and to lower and upper limits of normal appropriate for the individual being tested [s:005]. There is a plethora of published reference equations, mostly for spirometric indices, and most publications relate to Caucasians, a term used here for people of European ancestry in line with the National Institutes of Health [s:005]. With relatively few exceptions, the appropriateness of the chosen model was not tested and the LLN or ULN was not properly derived, and many prediction equations are based on small numbers of subjects [s:005]. In 2005 the American Thoracic Society and European Respiratory Society published recommendations for standardised lung function testing, with one set of spirometric reference equations for adults and one for children and adolescents recommended for use in the USA, covering Caucasians, African and Mexican Americans [s:007]. The lack of recommendations for the rest of the world underlines the urgent need to derive all-age reference equations valid world-wide, applicable to as many ethnic groups as possible [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
There is a need for prediction equations based on a sufficiently large representative population sample across the entire age range, using up-to-date methodology, yet collecting large numbers of lung function test results from lifelong healthy non-smokers is time-consuming and costly [s:006]. Collating data collected in different centres using state of the art techniques and appropriate quality control is a valid and very cost-effective way of deriving prediction equations, and a major breakthrough was the application of a novel statistical technique, GAMLSS, to collated data from 11 countries, which allowed modelling spirometric indices from early childhood to old age and produced age-specific values for the LLN [s:006]. In a study comprising 43,032 Caucasians from 30 centres, differences in the level of spirometric indices and their variability were shown to be related to sample size, with no evidence of secular trends over a 30 year period, validating the use of collated data [s:006]. A further obstacle was that datasets could not always be combined: in France it is prohibited by law to record ethnicity, so 63,031 records known to be of mixed ethnic population could not be included in the final analyses, and a further 834 cases had untraceable ethnicity [s:011]. Datasets from India, Pakistan, Iran, Oman, the Philippines and South Africa were either too small in number for analysis or could not be combined into groups with other sets, totalling N=17,341 excluded records [s:011].

## 3. What Solution Worked
Datasets were obtained from 73 centres with an initial N=160,330, and after discarding records for suspected asthma, short forced expiratory time, transcription errors, missing values, and non-combinable groups, 97,759 records of healthy non-smokers (55.3% females) aged 2.5–95 years remained from 72 datasets in 33 countries [s:011][s:019][s:001]. Prediction equations were derived with the LMS (lambda, mu, sigma) method using the GAMLSS package in R, which allows modelling each component of the distribution: the mean (µ or M), the coefficient of variation (σ or S), and skewness (λ or L) [s:014][s:015]. Four ethnic groups were formed — Caucasian, African American, North East Asian and South East Asian — leaving 74,187 subjects, and for individuals not represented by these groups or of mixed ethnic origin a composite "other" equation is provided, taken as the average of the four group equations [s:003][s:031][s:032]. The best fitting models required log transformation of height, age, FEV1, FVC and FEV1/FVC, with a smoothing age spline invariably required for predicting the mean and coefficient of variation [s:034]. The resulting equations are continuous across the entire age range from early childhood to old age, allow flexible interpretation using limits of normality that adjust for the heterogeneity of between-subject variability according to sex, ethnic group, age and lung function parameter, and can be incorporated into commercially available equipment [s:008][s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Collate and filter:** 73 centres contributed an initial N=160,330; records were discarded for suspected asthma (805), forced expiratory time < 1 s (123), missing sex, age, height, FEV1 or FVC, FEV1/FVC > 1.0, and non-combinable datasets, leaving 97,759 usable records [s:011][s:001].
2. **Form ethnic groups:** regression analysis was performed within each candidate group and residuals displayed as a function of age and inspected for offsets and variability; groups were only included in the final multi-ethnic model if there was fair agreement, yielding Caucasian, African American, North East Asian and South East Asian groups [s:018][s:030].
3. **Fit the LMS model:** GAMLSS was used to derive the best fitting function of each outcome as a function of age and height in males and females, with the best fit estimated using the Box-Cox-Cole-Green distribution and the optimal spline degrees of freedom chosen to minimise the Schwarz Bayesian Criterion [s:014][s:016].
4. **Write the equation:** the general form is Y = a + b·H + c·A + age-spline + d1·group + d2·group·A, essentially a linear regression equation with an age-specific correction in the form of the age-spline, with any of Y, H or A log transformed [s:016][s:034].
5. **Set the limits of normal:** because the scatter around predicted, and hence the LLN, is age-dependent, the LLN is not constant but varies with age and outcome, replacing the common practice of adopting 80% of predicted as the LLN [s:041].
6. **Check the fit:** goodness of fit was judged from normal Q-Q plots, worm plots, the distribution of residuals as a function of age and predicted value, and density plots of residuals, and inspecting the age distribution of residuals of all datasets confirmed the absence of distorting outliers [s:017].

## 5. Concrete Walkthrough / Core Equation
The prediction equation has the form predicted value = e^(a·H^b·A^c·e^(d·group)·e^spline), where a is the intercept, H is height in cm, b the exponent for height, A age in years, c the exponent for age, spline the contribution from the age spline, and group takes the value 1 for the appropriate group and 0 for the other groups [s:042]. Because the exponent for height is large, small height entry errors matter: for FEV1 in males the value of k is 2.22, and entering H = 160 cm instead of H = 161 cm changes the predicted value by 1.3% [s:042]. The block below reproduces that single identity deterministically from the stated exponent, using only fixed arrays and no randomness [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# [s:042] exponent for height, FEV1 in males
k = 2.22
H_true, H_entered = 161.0, 160.0

# Predicted value scales as H**k, so the ratio of predictions is (H_entered/H_true)**k
ratio = (H_entered / H_true) ** k
pct_change = abs(1.0 - ratio) * 100.0

# [s:042] paper: entering 160 cm instead of 161 cm changes predicted FEV1 by 1.3%
assert abs(pct_change - 1.3) < 0.1, f"height sensitivity {pct_change:.3f}% != 1.3%"

# [s:042] combined error example: 1 cm height error + 0.9 yr age error at 14.9 yr -> 6%
# height part alone:
assert abs(pct_change - 1.3) < 0.1
# age part alone (paper value, used as a fixed constant, not simulated):
age_pct = 4.7
# combined effect reported in the paper:
combined_pct = 6.0
assert combined_pct > age_pct > pct_change, "error ordering must hold"
```
[d:toy_check]

## 6. Verification & Where It Breaks
Goodness of fit was judged from inspection of normal Q-Q plots, worm plots, the distribution of residuals as a function of age and predicted value, and density plots of residuals, and when collating data covering different age ranges there is a risk of one or two outlying datasets distorting the general trend, which inspecting the age distribution of residuals of all datasets confirmed was absent [s:017]. Predicted values from the five largest recent studies (N=24,783) with acknowledged good quality control were compared with the collated dataset, and with the exception of NHANES III and NHANES IV the predicted values varied between the five large studies, while the CoV for the collated dataset fell in between, highlighting that in spite of good quality control differences between instruments affect measurement results [s:038]. The equations are limited to spirometric indices, with analysis of lung volumes and transfer factor deferred to a later stage, and FEV0.5 was not analysed because very few data became available [s:013]. Representation was poor from South America and absent from Malaysia, Indonesia and sub-Saharan Africa, and additional data from the Indian subcontinent, Arab, Polynesian, Latin American countries and Africa will further improve these equations in the future [s:019][s:004]. Data from Iran had unusually high FEV1/FVC ratios and children from Mexico City produced about 8% larger predicted values for FEV1 and FVC than other sets in the Caucasian group, so they could not be included [s:031]. For groups not covered, a representative sample of at least 300 subjects collected using standardised protocols is suggested to derive suitable ethnic M and S adjustments without re-calculating the GLI equations [s:033]. Accuracy also depends on inputs: substituting 14 years instead of 14.9 under-estimates the predicted volume by 4.7%, and a 1 cm height error combined with a 0.9 year age error in a 14.9 year old boy of height 161 cm leads to an error in the predicted value of 6% [s:042].
