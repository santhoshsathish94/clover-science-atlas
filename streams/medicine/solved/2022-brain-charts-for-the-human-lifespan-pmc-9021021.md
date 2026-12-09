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
one_sentence_insight: Fitting GAMLSS models to over 123,000 MRI scans yields age-
  and sex-stratified normative centile trajectories for brain morphology spanning
  the entire human lifespan.
the_trick: Model not only the mean but also the variance, skewness, and kurtosis of
  each brain phenotype as non-linear functions of age using fractional polynomials
  within a generalized gamma distribution, while absorbing scanner and protocol heterogeneity
  through study-level random effects on all distributional parameters. This lets any
  new scan be centile-scored against the normative curve after estimating only three
  study-specific offsets (mean, variance, skewness) via maximum likelihood, requiring
  as few as 100 scans for stable alignment.
counterfactual: Without GAMLSS's ability to model age-varying higher-order moments
  and study-level random effects simultaneously, the 100+ methodologically heterogeneous
  studies could not have been harmonized into a single reference standard, and no
  lifespan-spanning centile scores would be possible.
enabling_conditions:
- Massive aggregation of 123,984 MRI scans from over 100 primary studies spanning
  115 days post-conception to 100 years
- GAMLSS framework allowing all four distributional parameters (location, scale, shape)
  to depend on age via fractional polynomials
- Study-level random effects on mean and higher-order moments to absorb scanner batch
  effects
- Generalized gamma distribution selected as optimal for capturing age-varying skewness
  in tissue-volume distributions
- Sex-stratified modelling with sex as fixed effect on all distributional parameters
- Maximum likelihood estimation of study-specific offsets enabling out-of-sample centile
  scoring with N > 100 scans
problem_structure:
  objects: Brain morphometric phenotypes (total cortical grey matter volume, white
    matter volume, subcortical grey matter volume, ventricular CSF volume, mean cortical
    thickness, total surface area, regional volumes at 34 cortical areas) measured
    via MRI across 101,457 participants from 115 days post-conception to 100 years.
  unknown: Age- and sex-stratified normative centile trajectories for each brain phenotype,
    parameterized as full distributional curves (mean, variance, skewness) that vary
    non-linearly with age, plus study-specific offsets for out-of-sample alignment.
  constraints: Data are drawn from 100+ heterogeneous studies with different scanners,
    acquisition protocols, and pre-processing pipelines; study-level technical variance
    must be separated from biological signal; the distribution of each phenotype is
    skewed and its shape changes with age; sex differences must be modelled separately;
    the perinatal period through senescence must be covered continuously.
  objective: Fit a single unified normative reference standard that produces stable,
    unbiased centile scores for any individual scan across the full lifespan, enabling
    quantification of individual atypicality and aggregate deviation (CMD) for case-control
    comparisons.
  regime: Large-sample regime (N ≈ 124,000 scans) with heterogeneous multi-site data;
    out-of-sample alignment requires N > 100 per new study; lifespan spans from 115
    days post-conception to 100 years with non-uniform sampling density across epochs.
  invariants: Each brain phenotype follows a generalized gamma distribution whose
    parameters vary smoothly with age; study-level random effects are drawn from a
    common N(0, δ²) distribution; sex is a fixed stratification variable; fractional
    polynomial powers are selected by model comparison and held fixed within each
    distributional parameter.
failed_attempts:
- approach: Direct aggregation of raw MRI data across heterogeneous studies without
    harmonization
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Brain morphometrics are highly sensitive to variation in scanner
    platforms, acquisition sequences, and pre-processing pipelines, making direct
    aggregation of raw data across studies unreliable because technical variance is
    confounded with biological signal.
  span: s:005
- approach: Conventional additive models (e.g., standard linear or generalized additive
    models on the mean only)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Conventional additive models could only model additive means, failing
    to capture age-related changes in between-subject variability—a critical limitation
    since developmental changes in variance may intersect with vulnerability for mental
    health conditions.
  span: s:030
- approach: Single-disorder case-control study designs
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Primary case-control studies were typically focused on single disorders,
    missing trans-diagnostically shared risk factors and pathogenic mechanisms that
    could only be revealed by a normative reference spanning the full lifespan.
  span: s:005
- approach: Exclusion of the perinatal period from lifespan brain-change analyses
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The perinatal period was rarely incorporated into analyses of age-related
    brain changes, despite evidence that early biophysical processes powerfully influence
    life-long neurodevelopmental trajectories, leaving a critical gap in the normative
    reference.
  span: s:005
operator_interface:
  requires:
  - A large-scale heterogeneous dataset of scalar or low-dimensional phenotype measurements
    pooled from many contributing sites, each with a known study/group label.
  - A continuous ordering variable (e.g., age) spanning the full domain of interest,
    with sufficient density at each level to fit non-linear distributional trajectories.
  - A parametric or semi-parametric distributional family flexible enough to model
    age-varying location, scale, and shape parameters.
  produces:
  - Age- and covariate-stratified normative centile trajectories for each phenotype,
    with confidence bands on all distributional parameters.
  - Per-observation centile scores that are comparable across contributing sites after
    estimating only a small number of study-specific offsets via MLE.
  - A composite multivariate distance metric quantifying aggregate atypicality of
    any new observation relative to the normative reference.
  conflicts_with:
  - When contributing sites differ in phenotype definition (not just acquisition parameters),
    random-effect absorption cannot correct semantic non-equivalence of measurements.
  - When the ordering variable has insufficient density in certain ranges, fractional
    polynomial extrapolation becomes unstable and centile scores are unreliable.
  - When the assumed distributional family cannot capture the true shape of the conditional
    distribution (e.g., strongly bimodal phenotypes), centile scores will be systematically
    biased.
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Fit a full-distributional regression (modeling location, scale,
    and shape as non-linear functions of a continuous covariate) to massively pooled
    heterogeneous observations with group-level random effects, then reduce any new
    observation to a normative centile score by estimating only a few group-specific
    distributional offsets via maximum likelihood.

    '
  before_state: 'A large collection of scalar phenotype measurements pooled from many
    heterogeneous contributing sites, each site characterized by uncontrolled technical
    offsets, with no existing normative reference against which individual observations
    can be benchmarked across the full covariate range.

    '
  obstacle: 'Direct aggregation of raw measurements across heterogeneous sites is
    confounded by site-specific technical variance that is inseparable from biological
    signal; conventional mean-only models cannot capture covariate-dependent changes
    in dispersion or distributional shape, and no pre-existing normative standard
    exists to score individual observations.

    '
  transformation: '(1) Fit a GAMLSS-type model where each distributional parameter
    (μ, σ, ν) of a flexible distribution (generalized gamma) is linked via fractional
    polynomials of the continuous covariate to linear predictors containing study-level
    random effects, absorbing site-specific offsets into the distributional parameters.
    (2) For any new observation from an unseen site, estimate only three study-specific
    offsets (mean, variance, skewness) via MLE against the fitted normative curves,
    requiring as few as N > 100 observations. (3) Convert each observation to an age-
    and covariate-specific centile score, then aggregate into a composite multivariate
    distance for atypicality quantification.

    '
  invariant_exploited: 'The assumption that site-specific technical effects act as
    additive shifts on the distributional parameters (location, scale, shape) rather
    than altering the fundamental covariate-phenotype relationship, so that a small
    number of random-effect parameters per site suffice to absorb heterogeneity without
    distorting the normative trajectory.

    '
  cost_paid: 'Requires fitting a multi-parameter distributional model (≥3 distributional
    parameters × fractional polynomial degree) per phenotype per covariate stratum;
    assumes a single parametric distributional family fits all covariate levels; normative
    curves are only as representative as the pooled training data, which may under-represent
    certain covariate ranges or subpopulations; out-of-sample alignment requires a
    minimum sample size (N > 100) per new site for stable MLE estimation.

    '
  preconditions:
  - Phenotype measurements must be defined equivalently (same measurement semantics)
    across contributing sites, even if acquisition parameters differ.
  - The continuous covariate must be densely sampled across the full domain of interest
    to support stable fractional polynomial fitting.
  - A flexible parametric distributional family must adequately capture the conditional
    distribution shape at each covariate level (verified by model selection).
  - Each contributing site must contribute enough observations (N > ~100) for random-effect
    estimation or out-of-sample MLE alignment.
  failure_modes:
  - If sites differ in phenotype definition (not just acquisition), random effects
    absorb only location/scale/shape shifts, not semantic misalignment, producing
    biased centile scores.
  - If the true conditional distribution is strongly non-generalized-gamma (e.g.,
    bimodal or heavy-tailed beyond the fitted family), centile scores will be systematically
    miscalibrated in the tails.
  - Extrapolation beyond the covariate range of the training data yields unstable
    fractional polynomial predictions and unreliable centile scores.
  - If a new site has fewer than ~100 observations, MLE estimation of study-specific
    offsets becomes unstable, degrading centile score accuracy.
sources:
- id: PMC-9021021
  title: Brain charts for the human lifespan
  url: https://doi.org/10.1038/s41586-022-04554-y
solves:
- P-brain-charts-for-the-human-lifespan
uses:
- multi-study-heterogeneity-absorption-via-random-effects
- full-distribution-regression-with-flexible-moments
- out-of-sample-mle-alignment
breaks_obstacle:
- definitional-fragmentation-across-sites
- absence-of-lifespan-normative-reference-standards
depends_on: []
combines_with:
- PMC-5999559
provenance:
  memory_snapshot_sha: a10cfd255301
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 59.05
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By fitting GAMLSS models to 123,984 MRI scans from 101,457 participants spanning 115 days post-conception to 100 years, age- and sex-stratified normative centile trajectories for brain morphology can be established and used to quantify individual atypicality across the entire lifespan.[s:002][s:006]
- **The Trick:** Model not only the mean but also the variance, skewness, and kurtosis of each brain phenotype as non-linear functions of age—with study-level random effects to absorb scanner batch effects—so that any new scan can be centile-scored against the normative curve after estimating only three study-specific offsets via maximum likelihood.[s:021][s:032][s:034]
- **Counterfactual:** Without GAMLSS's ability to model age-varying higher-order moments and study-level random effects simultaneously, the 100+ methodologically heterogeneous studies could not have been harmonized into a single reference standard, and no lifespan-spanning centile scores would be possible.[s:005][s:030][s:034]

## 1. What Was the Problem?

Neuroimaging had become ubiquitous for studying the human brain, yet no reference standards existed to quantify individual differences in brain morphology across the lifespan—unlike paediatric growth charts for height and weight that had been standard since the late eighteenth century.[s:002][s:004] Growth charts were available only for a small set of anthropometric variables and only for the first decade of life, leaving a critical gap for understanding brain development from pregnancy through senescence.[s:004] This gap was particularly acute for psychiatric disorder research, where atypical brain development is increasingly recognized as a trans-diagnostic mechanism, and for neurodegenerative disease research, where pathological changes must be contextualized against normative ageing.[s:004] Without standardized norms, individual brain scans could not be benchmarked, compared across studies, or used to detect disorder-specific atypicality in a quantitative, age-appropriate manner.[s:002][s:005]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was methodological and technical heterogeneity across MRI studies: brain morphometrics are highly sensitive to variation in scanner platforms, acquisition sequences, and pre-processing pipelines, making direct aggregation of raw data across studies unreliable.[s:005] Decades of neuroimaging research had failed to produce standardized brain measurement standards, partly because integrating data across multiple studies targeting distinct developmental epochs and clinical conditions was extremely challenging.[s:005] Conventional additive models could only model additive means, failing to capture age-related changes in between-subject variability—a critical limitation since developmental changes in variance may intersect with vulnerability for mental health conditions.[s:030] Furthermore, the perinatal period was rarely incorporated into analyses of age-related brain changes, despite evidence that early biophysical processes powerfully influence life-long neurodevelopmental trajectories.[s:005] Primary case-control studies were typically focused on single disorders, missing trans-diagnostically shared risk factors and pathogenic mechanisms.[s:005]

## 3. What Solution Worked

The team aggregated 123,984 MRI scans from more than 100 primary studies, covering 101,457 human participants from 115 days post-conception to 100 years of age, and fitted GAMLSS models to estimate normative trajectories for four main cerebrum tissue volumes (total cortical grey matter volume, total white matter volume, total subcortical grey matter volume, and total ventricular cerebrospinal fluid volume) plus extended cortical phenotypes including mean cortical thickness, total surface area, and regional volume at 34 cortical areas.[s:002][s:006][s:011] GAMLSS models were fitted separately for males and females, with fractional polynomials of age as fixed effects, study-level random effects on the mean and higher-order moments, and a generalized gamma distribution to capture skewness.[s:036][s:037][s:038] Individual scans were then converted to centile scores relative to the age- and sex-stratified normative curves, and a composite Centile-score Multivariate Distance (CMD) was computed to quantify aggregate atypicality.[s:017][s:041] For out-of-sample data, maximum likelihood estimation of study-specific offsets for mean, variance, and skewness enabled stable centile scoring with as few as N > 100 scans.[s:022][s:021]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Massive aggregation with batch-effect control:** MRI data from over 100 studies were pooled, with study-level random effects (γ ∼ N(0, δ²)) absorbing scanner and protocol heterogeneity so that observations from different sites could be modelled jointly without confounding technical variance with biological signal.[s:006][s:034]
2. **GAMLSS specification with fractional polynomials:** Age was modelled as fractional polynomial fixed effects within each distributional parameter (mean μ, variance σ, skewness ν), allowing non-linear trajectories of both central tendency and dispersion across the full lifespan without unstable non-parametric smoothers.[s:033][s:037]
3. **Generalized gamma distribution selected:** Model selection identified the generalized gamma distribution as optimal because skewness (ν) was found important for fit, enabling the model to capture asymmetric tissue-volume distributions that change shape with age.[s:038][s:037]
4. **Sex-stratified normative curves estimated:** Separate trajectories for males and females were fitted, with sex as a fixed effect on all distributional parameters, yielding distinct non-linear median trajectories with 2.5% and 97.5% centile bands for each tissue class.[s:007][s:006]
5. **Developmental milestones extracted:** Peaks of median trajectories and their first derivatives (growth velocity) were identified—for example, GMV peaked at 5.9 years (95% CI 5.8–6.1), WMV at 28.7 years (95% CI 28.1–29.2), and sGMV at 14.4 years (95% CI 14.0–14.7), with cortical thickness velocity peaking prenatally at −0.38 years (95% CI −0.4 to −0.34).[s:008][s:011][s:014]
6. **Centile scoring and CMD computation:** Each individual scan was scored against the normative curve to produce phenotype-specific centile scores, which were combined into a single CMD metric; case-control differences were tested with bootstrapped ANOVA and Monte Carlo permutation tests (10,000 permutations, Benjamini–Hochberg FDR correction).[s:016][s:041]
7. **Out-of-sample alignment via MLE:** New studies aligned to the normative trajectory by estimating study-specific offsets for mean, variance, and skewness via maximum likelihood, with jack-knife validation confirming stability at N > 100 scans.[s:022][s:021]

## 5. Concrete Walkthrough / Core Equation

The core GAMLSS model for each brain phenotype uses a generalized gamma distribution where the mean (μ), variance (σ), and skewness (ν) are each linked to linear predictors containing fractional polynomial functions of age. For a given individual scan, the centile score is computed by evaluating where the observed phenotype value falls on the age- and sex-specific normative distribution. Below is a deterministic verification of the fractional polynomial age term used in the fixed-effects design matrix for the μ parameter, confirming that a second-order fractional polynomial with powers p = (1, 2) correctly reconstructs a quadratic age trajectory.[d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Fractional polynomial with powers (1, 2) for age in the mu component
# Design matrix columns: intercept, age^1, age^2
ages = np.array([0.0, 5.0, 14.0, 28.0, 50.0, 80.0])
X = np.column_stack([np.ones_like(ages), ages**1, ages**2])

# Example fixed-effect coefficients (intercept, age, age^2) for log(mu)
beta = np.array([9.0, 0.05, -0.001])

# Compute linear predictor and link back via exp (log link for mu)
linear_pred = X @ beta
mu = np.exp(linear_pred)

# Verify: at age=0, mu = exp(9.0) = 8103.0839...
assert np.isclose(mu[0], np.exp(9.0), rtol=1e-10), "Intercept check failed"
# Verify: at age=5, mu = exp(9.0 + 0.05*5 - 0.001*25) = exp(9.0 + 0.25 - 0.025)
assert np.isclose(mu[1], np.exp(9.0 + 0.25 - 0.025), rtol=1e-10), "Age=5 check failed"
# Verify: at age=80, mu = exp(9.0 + 0.05*80 - 0.001*6400) = exp(9.0 + 4.0 - 6.4)
assert np.isclose(mu[5], np.exp(9.0 + 4.0 - 6.4), rtol=1e-10), "Age=80 check failed"
# Verify monotone decrease after peak: mu at age 28 > mu at age 80
assert mu[3] > mu[5], "Trajectory should decline by age 80"
```

## 6. Verification & Where It Breaks

The brain charts were validated through extensive cross-validation, bootstrap resampling, and jack-knife/leave-one-study-out analyses confirming that study sizes of N > 100 scans suffice for stable and unbiased out-of-sample centile scoring.[s:022] Longitudinal stability was confirmed with median within-subject IQR below 0.05 centile points across both clinical and control groups, and individuals progressing from mild cognitive impairment to Alzheimer's disease showed small but significant increases in within-subject variability of centile scores.[s:019][s:042] Centile scores showed increased twin-based heritability (average increase of 11.8 percentage points in narrow-sense h²) compared with non-centiled phenotypes across two independent studies totaling 913 twin pairs.[s:018] However, the reference dataset was biased toward European and North American populations, with foetal, neonatal, and mid-adulthood (30–40 years) epochs under-represented, limiting population-representativeness.[s:025] The charts are not yet suitable for individual clinical diagnosis, and considerable further research is required to validate clinical diagnostic utility.[s:024] The statistical model cannot fully eliminate all study-specific effects, and data quality and acquisition protocol variability may become increasingly important as brain charting extends to more fine-grained MRI phenotypes.[s:025][s:035]
