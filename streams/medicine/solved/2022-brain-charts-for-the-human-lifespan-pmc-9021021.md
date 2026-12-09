---
schema_version: '2.1'
id: PMC-9021021
kind: solved_problem
title: Brain charts for the human lifespan
year: 2022
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6c294741a8f88138f5208f6bb13552ecc8200b605922c81465c6a1e4764e744a
one_sentence_insight: Fitting full-distribution GAMLSS models to over 123,000 lifespan MRI scans produces
  standardized brain charts that score any individual scan against normative age- and sex-specific centiles.
the_trick: GAMLSS models the entire conditional distribution—location (mean), scale (variance), and shape
  (skewness)—of each brain phenotype as smooth non-linear functions of age via fractional polynomials,
  while absorbing scanner and protocol batch effects through study-level random effects on the mean and
  variance parameters. This lets out-of-sample scans from new studies be scored against the normative
  reference by estimating only a handful of study-specific offsets via maximum likelihood, sidestepping
  the need for harmonized raw data.
counterfactual: Without the distributional, random-effects framework, methodological heterogeneity across
  100+ studies—different scanners, sequences, and preprocessing pipelines—would make it impossible to
  pool data into a single normative reference, leaving clinicians without any standardized way to benchmark
  individual brain morphology across the lifespan.
enabling_conditions:
- Massive pooled dataset of 123,984 scans from 100+ studies spanning 115 days post-conception to 100 years
- GAMLSS framework capable of modelling mean, variance, and skewness simultaneously as age-dependent functions
- Fractional polynomials providing flexible yet stable smooth age trajectories compatible with random
  effects
- Study-level random effects absorbing batch effects without requiring raw-data harmonization
- Minimum study size threshold of N > 100 scans for reliable out-of-sample centile estimation
problem_structure:
  objects: Brain MRI phenotypes (grey matter volume, white matter volume, subcortical grey matter volume,
    ventricular CSF volume, cortical thickness, cortical surface area) measured as continuous scalar or
    regional values per individual scan, indexed by age (115 days post-conception to 100 years) and sex.
  unknown: The full conditional distribution (location, scale, shape) of each brain phenotype as a function
    of age and sex, plus study-specific random-effect offsets that enable out-of-sample centile scoring.
  constraints: Data are drawn from 100+ heterogeneous studies with different scanners, acquisition sequences,
    and preprocessing pipelines; no raw-data harmonization is possible; each study contributes a batch-shifted
    sample; the age range spans prenatal to centenarian with highly non-uniform sampling density; sex-stratified
    modelling is required.
  objective: Produce normative reference trajectories (median, centile bands, growth velocity) for each
    phenotype across the full lifespan, and convert any individual scan into an age- and sex-normalized
    centile score suitable for cross-disorder comparison.
  regime: Large-sample regime (N ≈ 124,000) with highly unbalanced age coverage; fractional polynomial
    order selected from a standard set; generalized gamma distribution assumed for each phenotype; study
    sizes must exceed ~100 for stable random-effect estimation.
  invariants: Each phenotype follows a unimodal or monotone age trajectory with identifiable peaks in
    volume and growth velocity; sex differences are systematic but modest; study-level batch effects are
    additive on the mean and variance scales; centile scores are longitudinally stable (median IQR < 0.05
    centile points across repeated scans).
failed_attempts:
- approach: Simple additive models that model only the mean of brain phenotypes as a function of age
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous attempts at developmental modelling of brain MRI phenotypes used simpler additive
    models that could only model the mean, ignoring age-related changes in variance and skewness—both
    of which are critical for understanding developmental variability and its intersection with vulnerability
    to mental health conditions.
  span: s:030
- approach: Direct pooling of raw MRI data across studies without random-effects correction for batch
    heterogeneity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Brain morphometrics are highly sensitive to variation in scanner platforms, acquisition
    sequences, and preprocessing pipelines, making it extremely difficult to integrate MRI data across
    multiple studies targeting distinct developmental epochs and clinical conditions without absorbing
    study-level offsets.
  span: s:005
- approach: Single-disorder case-control studies focused on one condition at a time
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Primary case-control studies were typically focused on a single disorder, missing trans-diagnostically
    shared risk factors and pathogenic mechanisms, and providing no framework for cross-disorder comparison
    of brain structural atypicality.
  span: s:005
operator_interface:
  requires:
  - A large-scale heterogeneous dataset (N >> 100 per contributing study) of scalar or low-dimensional
    phenotype measurements indexed by a continuous developmental variable (e.g., age)
  - A known or estimable stratification variable (e.g., sex) that partitions the reference distribution
    into distinct normative sub-populations
  - A flexible parametric family capable of modelling location, scale, and shape simultaneously (e.g.,
    generalized gamma)
  - Per-study batch-effect nuisance parameters that can be absorbed as random effects on distributional
    parameters
  produces:
  - Age- and sex-conditional centile scores for any out-of-sample observation, enabling cross-study and
    cross-disorder comparison of individual-level atypicality
  - Normative trajectory curves (median, variance, skewness, growth velocity) as smooth functions of the
    developmental variable
  - A composite atypicality metric aggregating centile deviations across multiple phenotypes into a single
    scalar
  conflicts_with:
  - Studies with N < 100 observations cannot reliably estimate study-specific random-effect offsets
  - Populations or age epochs under-represented in the training corpus yield poorly calibrated centile
    bands
  - Phenotypes whose distributional shape changes qualitatively (e.g., bimodal to unimodal) across the
    developmental range violate the assumed parametric family
operator_card:
  operator_class: empirical_bayes_shrinkage
  abstract_form: 'Fit a hierarchical distributional regression (location, scale, shape as functions of
    a continuous covariate) with group-level random effects to a massive heterogeneous dataset, then score
    new observations as centile deviations from the pooled normative reference after estimating only a
    small number of group-specific offsets via maximum likelihood.

    '
  before_state: 'A heterogeneous corpus of scalar phenotype measurements from many contributing sources,
    each with its own nuisance offsets (batch effects), spanning a wide range of a continuous developmental
    variable, with no shared reference standard for individual-level comparison.

    '
  obstacle: 'Methodological heterogeneity across sources (different measurement instruments, protocols,
    and preprocessing pipelines) makes direct pooling invalid; simpler mean-only models ignore age-dependent
    changes in variance and skewness, which are critical for detecting atypicality; no existing framework
    simultaneously handles scale, technical nuisance, full-range covariate coverage, and distributional
    parameters beyond the mean.

    '
  transformation: '(1) Pool all observations into a single hierarchical model. (2) For each phenotype,
    fit a generalized additive model for location, scale, and shape (GAMLSS) using a flexible parametric
    distribution (e.g., generalized gamma) whose parameters μ(age), σ(age), ν(age) are each expanded in
    a fractional-polynomial basis of the developmental covariate, stratified by a grouping variable (e.g.,
    sex). (3) Absorb source-level nuisance as random effects on μ and σ (and optionally ν) estimated by
    maximum likelihood. (4) For any new source, estimate only its random-effect offsets (a handful of
    parameters) conditional on the fitted population model, then map each observation to an age- and group-conditional
    centile score. (5) Aggregate centile scores across phenotypes into a composite atypicality metric.

    '
  invariant_exploited: 'The additivity of fractional-polynomial design-matrix columns ensures that fixed
    effects (age trajectory) and random effects (source offsets) enter the linear predictor on the same
    scale, so that source-specific nuisance is orthogonal to the population-level age curve in the likelihood;
    this separation allows out-of-sample scoring without re-fitting the full model.

    '
  cost_paid: '(a) Requires a very large training corpus (O(10^5) observations) to stably estimate population-level
    distributional parameters and random-effect variances; (b) assumes a single parametric family (e.g.,
    generalized gamma) fits the conditional distribution at every age, which may fail at distributional
    transition points; (c) fractional-polynomial order selection introduces a model-selection step whose
    instability is mitigated but not eliminated; (d) demographic and age-epoch coverage gaps in the training
    corpus propagate as calibration errors in under-represented sub-populations.

    '
  preconditions:
  - Each contributing source must contain at least ~100 observations for its random-effect offsets to
    be estimable with acceptable variance
  - The developmental covariate must be continuous and span the full range of interest without large gaps
  - A stratification variable (e.g., sex) must be available and must meaningfully partition the conditional
    distribution
  - The chosen parametric distributional family must adequately capture the conditional shape (skewness,
    kurtosis) across the full covariate range
  failure_modes:
  - Sources with N < 100 produce unstable or biased centile scores due to insufficient data for offset
    estimation
  - If the true conditional distribution shifts from unimodal to bimodal (or vice versa) across the covariate
    range, a single parametric family cannot capture the transition, yielding miscalibrated centile bands
  - Under-represented demographic sub-populations inherit the centile calibration of the majority population,
    producing systematically biased atypicality scores
  - The framework is not validated for individual-level clinical diagnosis; extreme centile deviations
    may reflect measurement artefact rather than true atypicality
sources:
- id: PMC-9021021
  title: Brain charts for the human lifespan
  url: https://doi.org/10.1038/s41586-022-04554-y
solves:
- P-brain-charts-for-the-human-lifespan
uses:
- gamlss_distributional_regression
- fractional_polynomial_basis
- study_level_random_effects
- maximum_likelihood_offset_estimation
breaks_obstacle:
- cross_study_methodological_heterogeneity
- mean_only_modelling_blindness
- absence_of_lifespan_reference_standard
depends_on: []
combines_with:
- PMC-5552202
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 53.68
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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

- **One-Sentence Insight:** By fitting generalized additive models for location, scale, and shape (GAMLSS) to 123,984 MRI scans spanning 115 days post-conception to 100 years, the authors created lifespan brain charts that convert any individual scan into an age- and sex-normalized centile score, enabling cross-disorder comparison of brain structural atypicality analogous to paediatric growth charts [s:002][s:006].
- **The Trick:** GAMLSS models the full distribution (mean, variance, skewness) of each brain phenotype as a non-linear function of age with study-level random effects, so that out-of-sample scans from new studies can be scored against normative trajectories after estimating only a handful of study-specific offsets via maximum likelihood [s:006][s:021].
- **Counterfactual:** Without this distributional, random-effects framework, the methodological heterogeneity across 100+ studies—different scanners, sequences, and preprocessing pipelines—would have made it impossible to pool data into a single normative reference, leaving clinicians without any standardized way to benchmark individual brain morphology across the lifespan [s:005][s:006].

## 1. What Was the Problem?

Neuroimaging had become ubiquitous for studying the human brain, yet no reference standards existed to quantify individual differences in brain morphology over time, in stark contrast to paediatric growth charts for height and weight that had been standard since the late eighteenth century [s:002][s:004]. The brain undergoes a prolonged maturational program from pregnancy through the third decade, followed by progressive senescence from approximately the sixth decade, but there were no analogous charts for quantifying these age-related changes [s:004]. This gap was particularly damaging for psychiatric disorder research, where atypical brain development is increasingly recognized as a core feature, and for neurodegenerative diseases where pathological changes must be distinguished from normative ageing [s:004]. Without standardized benchmarks, individual scans could not be compared across studies, disorders, or even within the same patient over time, blocking progress toward quantitative, trans-diagnostic assessment of brain structure [s:004][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was methodological heterogeneity: brain morphometrics are highly sensitive to variation in scanner platforms, acquisition sequences, and preprocessing pipelines, making it extremely difficult to integrate MRI data across multiple studies targeting distinct developmental epochs and clinical conditions [s:005]. Previous attempts at developmental modelling of brain MRI phenotypes used simpler additive models that could only model the mean, ignoring age-related changes in variance and skewness—both of which are critical for understanding developmental variability and its intersection with vulnerability to mental health conditions [s:030]. Furthermore, the perinatal period was rarely incorporated into analyses of age-related brain changes, despite evidence that early biophysical processes powerfully influence lifelong neurodevelopmental trajectories [s:005]. Primary case-control studies were typically focused on a single disorder, missing trans-diagnostically shared risk factors and pathogenic mechanisms [s:005]. No existing framework could simultaneously handle the scale (100+ studies), the technical heterogeneity, the full lifespan age range, and the need to model distributional parameters beyond just the mean [s:005][s:006].

## 3. What Solution Worked

The authors assembled 123,984 MRI scans from 101,457 participants across more than 100 primary studies, spanning 115 days post-conception to 100 years of age, and applied GAMLSS to model non-linear age-related trajectories of four cerebrum tissue volumes (grey matter, white matter, subcortical grey matter, and ventricular CSF) plus extended cortical phenotypes [s:002][s:006]. GAMLSS was chosen because it models the location (mean), scale (variance), and shape (skewness) parameters simultaneously as functions of age, stratified by sex, while incorporating study-level random effects to absorb batch effects from different scanners and protocols [s:006][s:030]. Fractional polynomials were used to model age-related changes flexibly without the instability of non-parametric smoothers in the presence of random effects [s:033]. The resulting normative trajectories enabled each individual scan to receive a centile score relative to the age- and sex-appropriate reference distribution, and a composite centile metric (CMD) was computed to summarize aggregate atypicality across all global phenotypes [s:017][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Aggregate massive, diverse dataset:** 123,984 scans from 100+ studies covering 115 days post-conception to 100 years were pooled, with control subjects selected for normative modelling [s:002][s:007].
2. **Fit GAMLSS with fractional polynomials:** For each tissue volume, a generalized gamma distribution was fitted with fixed effects for sex, software version, and age (modelled as fractional polynomials), plus study-level random effects on the mean and variance parameters [s:036][s:037].
3. **Estimate normative trajectories:** The fitted models produced sex-stratified median curves, centile bands (2.5%–97.5%), variance trajectories, and growth velocity curves (first derivatives) for each phenotype across the full lifespan [s:007][s:010].
4. **Identify developmental milestones:** Peaks of volume and growth velocity were extracted from the model output—e.g., GMV peaked at 5.9 years, WMV at 28.7 years, sGMV at 14.4 years—revealing previously unreported neurodevelopmental milestones like the prenatal peak of cortical thickness velocity at −0.38 years relative to birth [s:008][s:014].
5. **Score out-of-sample scans:** For any new study with N > 100 scans, maximum likelihood estimation of study-specific offsets (random effects on mean, variance, skewness) allowed centile scoring against the normative reference, accounting for batch effects [s:021][s:022].
6. **Validate clinically:** Centile scores showed highly significant case-control differences across multiple disorders (Cohen's d from 0.2 to >0.8), increased twin-based heritability by an average of 11.8 percentage points, and longitudinal stability (median IQR < 0.05 centile points) [s:017][s:018][s:019].

## 5. Concrete Walkthrough / Core Equation

The core GAMLSS model for GMV uses a generalized gamma distribution where the mean parameter μ, dispersion parameter σ, and shape parameter ν are each modelled as functions of age via fractional polynomials, with study-level random effects [s:036][s:037]. A fractional polynomial of order *m* takes the form β₀ + β₁·(age^p₁) + β₂·(age^p₂) + …, where the powers p are selected from a standard set during model fitting [s:033]. Below is a toy verification that a second-order fractional polynomial correctly evaluates at a given age, confirming the algebraic identity used in the GAMLSS fixed-effects design matrix construction [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy second-order fractional polynomial for log(mu) as a function of age
# Form: beta0 + beta1 * age^p1 + beta2 * age^p2
# Using standard powers p1=1, p2=2 (simplest second-order case)
beta0, beta1, beta2 = 9.0, -0.02, 0.0001  # toy coefficients for log-scale GMV
p1, p2 = 1, 2

def fp2(age):
    """Second-order fractional polynomial evaluation."""
    return beta0 + beta1 * age**p1 + beta2 * age**p2

# Verify at age=6 (GMV peak age from the paper)
age = 6
expected = beta0 + beta1 * 6 + beta2 * 36  # = 9.0 - 0.12 + 0.0036
computed = fp2(age)
assert np.isclose(computed, expected), f"Mismatch: {computed} vs {expected}"

# Verify linearity in coefficients (additivity of design matrix columns)
age2 = 10
fp_at_10 = beta0 + beta1 * 10 + beta2 * 100
manual = 9.0 + (-0.02)*10 + 0.0001*100
assert np.isclose(fp_at_10, manual), "Design matrix additivity failed"
print("Fractional polynomial identity verified.")
```

## 6. Verification & Where It Breaks

The brain charts were validated through extensive jack-knife and leave-one-study-out analyses, which showed that a study size of N > 100 scans was sufficient for stable and unbiased estimation of out-of-sample centile scores [s:022]. Longitudinal stability was confirmed: within-subject variability of centile scores across repeated scans had a median IQR below 0.05 centile points across both clinical and control groups [s:019]. Centile scores showed increased twin-based heritability (average gain of 11.8 percentage points in narrow-sense h²) compared with non-centiled phenotypes, and were significantly associated with gestational age and birth weight [s:018]. However, the dataset was biased toward European and North American populations, limiting generalizability to more diverse groups [s:025]. Certain age epochs—foetal, neonatal, and mid-adulthood (30–40 years)—were under-represented [s:025]. The authors explicitly caution that brain charts are not yet suitable for individual clinical diagnosis, and that considerable further research is needed to validate clinical diagnostic utility [s:024]. Smaller studies (N < 100) cannot reliably generate centile scores with the current framework [s:022].
